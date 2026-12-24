//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P287): Qt 3D reads no point that is not there.
//
//  With each frame Qt computes the bounds of the shapes that have changed,
//  and looks for the triangle under the mouse where it is asked to. It reads
//  as many points as an attribute, a view and the indexes say there are, and
//  asks nowhere how long the buffer is: with one number too large it read
//  past the end, and the program ended or was given nonsense.
//
//  So each geometry is looked at as anything of it changes, before a frame
//  can come. One that names points its buffers do not hold gives up its
//  attributes, and gets them back as soon as they fit: whoever reads it finds
//  nothing meanwhile, and nothing is drawn. The program is told its own
//  attributes all the time, and why nothing is drawn, once.
//
//  A program gives the parts of a geometry in any order: a number of points
//  before there are any is nothing wrong.
#include <QtCore/qbytearray.h>
#include <QtCore/qdebug.h>
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmutex.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qsignalmapper.h>
#include <QtCore/qtimer.h>
#include <QtCore/qvariant.h>
#include <Qt3DCore/qattribute.h>
#include <Qt3DCore/qboundingvolume.h>
#include <Qt3DCore/qbuffer.h>
#include <Qt3DCore/qgeometry.h>
#include <Qt3DCore/qgeometryview.h>
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/private/qnode_p.h>
#include <algorithm>
#include <cstring>
#include <utility>

namespace {

using Qt3DCore::QAttribute;
using Qt3DCore::QGeometry;
using Qt3DCore::QNode;
using Qt3DCore::QNodePrivate;

class CutePoints;

//  A program may make a geometry in a thread of its own.
QRecursiveMutex &pointsLock() {
  static auto *const lock = new QRecursiveMutex;
  return *lock;
}

//  Each geometry that is looked after. Never removed itself: a node may go
//  after everything of this file has.
QHash<const QGeometry *, CutePoints *> &pointsOf() {
  static auto *const all = new QHash<const QGeometry *, CutePoints *>;
  return *all;
}

//  How many bytes a number has; 0 for a type Qt computes nothing from.
quint64 sizeOf(QAttribute::VertexBaseType type) {
  switch (type) {
  case QAttribute::Byte:
  case QAttribute::UnsignedByte:
    return 1;
  case QAttribute::Short:
  case QAttribute::UnsignedShort:
    return 2;
  case QAttribute::Int:
  case QAttribute::UnsignedInt:
  case QAttribute::Float:
    return 4;
  case QAttribute::Double:
    return 8;
  default:
    return 0;
  }
}

//  Whether the point of that number is inside of its buffer.
bool holdsPoint(const QAttribute *place, quint32 number) {
  const quint64 size =
      sizeOf(place->vertexBaseType()) * std::min(place->vertexSize(), 16u);
  const auto all = quint64(place->buffer()->data().size());
  const quint64 from = place->byteOffset();
  const quint64 step = place->byteStride() ? place->byteStride() : size;
  if (from > all || size > all - from)
    return false;
  return !number || !step || number <= (all - from - size) / step;
}

//  What the ones who draw a geometry say of it.
struct CuteUse {
  quint32 drawn = 0;
  bool isRestarting = false;
  //  The index that names no point, but has a strip begin anew.
  quint32 restart = 0;
  //  Nobody known draws it: the largest index there is may be that one.
  bool isUnknown = true;
};

//  What the indexes of an attribute name, until something of it changes.
struct CuteNamed {
  quint32 count = 0;
  CuteUse use;
  bool isThere = false;
  bool isAny = false;
  quint32 highest = 0;
};

template <typename Index>
void readIndexes(CuteNamed &named, const QByteArray &data, quint64 from) {
  const auto all = quint64(data.size());
  if (from > all || named.count > (all - from) / sizeof(Index))
    return;
  named.isThere = true;
  const auto last = quint32(Index(~Index(0)));
  const char *at = data.constData() + from;
  for (quint32 number = 0; number < named.count; ++number) {
    Index index;
    std::memcpy(&index, at + number * sizeof(Index), sizeof(Index));
    if (named.use.isUnknown && quint32(index) == last)
      continue;
    if (named.use.isRestarting && quint32(index) == named.use.restart)
      continue;
    named.isAny = true;
    named.highest = std::max(named.highest, quint32(index));
  }
}

//  Looks after one geometry.
class CutePoints final : public QObject {
public:
  explicit CutePoints(QGeometry *geometry) : m_geometry(geometry) {
    connect(geometry, &QNode::nodeDestroyed, this, [this, geometry] {
      const QMutexLocker locker(&pointsLock());
      m_isOver = true;
      pointsOf().remove(geometry);
      deleteLater();
    }, Qt::DirectConnection);
    connect(geometry, &QGeometry::boundingVolumePositionAttributeChanged,
            this, [this] { look(); }, Qt::DirectConnection);
  }

  void addUser(QNode *user) {
    if (!m_users.contains(user))
      m_users.append(user);
  }

  void dropUser(QNode *user) { m_users.removeAll(user); }

  //  The program takes an attribute out of it.
  void drop(QAttribute *attribute) { m_kept.removeAll(attribute); }

  //  The program names the one the bounds are computed from.
  void nameBounding(QAttribute *attribute) {
    if (m_isKept)
      m_bounding = attribute;
  }

  bool isKept() const { return m_isKept; }

  //  The attributes the program gave it, in their order.
  QList<QAttribute *> told() const {
    QList<QAttribute *> all = m_kept;
    const auto there = m_geometry->attributes();
    for (QAttribute *each : there) {
      if (!all.contains(each))
        all.append(each);
    }
    return all;
  }

  QAttribute *bounding() const {
    QAttribute *there = m_geometry->boundingVolumePositionAttribute();
    return there ? there : m_bounding;
  }

  //  Looks whether all that is read of it is there.
  void look() {
    const QMutexLocker locker(&pointsLock());
    m_isToLook = true;
    if (std::exchange(m_isLooking, true))
      return;
    while (!m_isOver && std::exchange(m_isToLook, false)) {
      hear();
      const bool isFit = fits();
      if (isFit && m_isKept)
        giveBack();
      else if (!isFit && (!m_isKept || !m_geometry->attributes().isEmpty() ||
                          m_geometry->boundingVolumePositionAttribute()))
        keep();
    }
    m_isLooking = false;
  }

private:
  //  Hears of all that has a say in it.
  void hear() {
    QList<const QObject *> heard;
    QList<QAttribute *> all = told();
    if (QAttribute *place = bounding(); place && !all.contains(place))
      all.append(place);
    for (const QAttribute *each : std::as_const(all)) {
      heard.append(each);
      heard.append(each->buffer());
    }
    if (heard == m_heard)
      return;
    m_heard = heard;
    for (const auto &link : std::as_const(m_links))
      disconnect(link);
    m_links.clear();
    m_named.clear();
    for (QAttribute *each : std::as_const(all)) {
      const auto changes = [this, each] {
        m_named.remove(each);
        look();
      };
      const auto direct = Qt::DirectConnection;
      m_links
          << connect(each, &QAttribute::bufferChanged, this, changes, direct)
          << connect(each, &QAttribute::nameChanged, this, changes, direct)
          << connect(each, &QAttribute::countChanged, this, changes, direct)
          << connect(each, &QAttribute::vertexBaseTypeChanged, this, changes,
                     direct)
          << connect(each, &QAttribute::vertexSizeChanged, this, changes,
                     direct)
          << connect(each, &QAttribute::byteStrideChanged, this, changes,
                     direct)
          << connect(each, &QAttribute::byteOffsetChanged, this, changes,
                     direct)
          << connect(each, &QAttribute::attributeTypeChanged, this, changes,
                     direct)
          << connect(each, &QNode::nodeDestroyed, this,
                     [this, each] { goes(each); }, direct);
      if (Qt3DCore::QBuffer *buffer = each->buffer())
        m_links << connect(buffer, &Qt3DCore::QBuffer::dataChanged, this,
                           changes, direct);
    }
  }

  //  One of its attributes is gone. Qt takes it out of the geometry itself,
  //  before or after this, and goes on computing the bounds from it.
  void goes(QAttribute *attribute) {
    const QMutexLocker locker(&pointsLock());
    //  Those of a geometry go after it.
    if (m_isOver)
      return;
    m_kept.removeAll(attribute);
    if (m_bounding == attribute)
      m_bounding = nullptr;
    m_geometry->removeAttribute(attribute);
    m_heard.clear();
    if (m_geometry->boundingVolumePositionAttribute() == attribute)
      m_geometry->setBoundingVolumePositionAttribute(nullptr);
    else
      look();
  }

  CuteUse use() const {
    CuteUse found;
    bool isFirst = true;
    for (const QNode *user : std::as_const(m_users)) {
      found.isUnknown = false;
      found.drawn = std::max(
          found.drawn, quint32(user->property("vertexCount").toInt()));
      const bool isRestarting =
          user->property("primitiveRestartEnabled").toBool();
      const auto restart =
          quint32(user->property("restartIndexValue").toInt());
      if (isFirst)
        found.isRestarting = isRestarting;
      else if (!isRestarting || restart != found.restart)
        found.isRestarting = false;
      found.restart = restart;
      isFirst = false;
    }
    return found;
  }

  const CuteNamed &named(const QAttribute *index, const CuteUse &use) {
    const quint32 count = std::max(use.drawn, index->count());
    auto known = m_named.constFind(index);
    if (known != m_named.constEnd() && known->count == count &&
        known->use.isUnknown == use.isUnknown &&
        known->use.isRestarting == use.isRestarting &&
        (!use.isRestarting || known->use.restart == use.restart))
      return *known;
    CuteNamed named;
    named.count = count;
    named.use = use;
    const QByteArray data = index->buffer()->data();
    const quint64 from = index->byteOffset();
    switch (sizeOf(index->vertexBaseType())) {
    case 1:
      readIndexes<quint8>(named, data, from);
      break;
    case 2:
      readIndexes<quint16>(named, data, from);
      break;
    case 4:
      if (index->vertexBaseType() != QAttribute::Float)
        readIndexes<quint32>(named, data, from);
      break;
    default:
      break;
    }
    return *m_named.insert(index, named);
  }

  bool fits() {
    const auto all = told();
    const QAttribute *own = bounding(), *byName = nullptr;
    const QString name = QAttribute::defaultPositionAttributeName();
    QList<const QAttribute *> indexes;
    for (const QAttribute *each : all) {
      if (!byName && each->name() == name)
        byName = each;
      if (each->attributeType() == QAttribute::IndexAttribute &&
          each->buffer())
        indexes.append(each);
    }
    const CuteUse said = use();
    bool isRead = false;
    for (const QAttribute *place : {byName, own}) {
      if (!place || !place->buffer() || !sizeOf(place->vertexBaseType()))
        continue;
      isRead = true;
      quint32 count = 0;
      if (indexes.isEmpty())
        count = std::max(said.drawn, place->count());
      else if (place == own)
        count = place->count();
      if (count && !holdsPoint(place, count - 1))
        return false;
      for (const QAttribute *index : std::as_const(indexes)) {
        const CuteNamed &points = named(index, said);
        if (points.isAny && !holdsPoint(place, points.highest))
          return false;
      }
    }
    if (!isRead)
      return true;
    for (const QAttribute *index : std::as_const(indexes)) {
      if (!named(index, said).isThere)
        return false;
    }
    return true;
  }

  //  Sets the one the bounds are computed from, and tells what draws alone.
  void setBounding(QAttribute *attribute) {
    {
      const QSignalBlocker blocker(m_geometry);
      m_geometry->setBoundingVolumePositionAttribute(attribute);
    }
    QNodePrivate::get(m_geometry)->update();
  }

  void keep() {
    const auto all = told();
    m_bounding = bounding();
    m_kept = all;
    m_isKept = true;
    setBounding(nullptr);
    for (QAttribute *each : all)
      m_geometry->removeAttribute(each);
    QTimer::singleShot(0, this, [this] { say(); });
  }

  void giveBack() {
    const auto all = told();
    QAttribute *place = bounding();
    m_isKept = false;
    m_kept.clear();
    m_bounding = nullptr;
    const auto there = m_geometry->attributes();
    for (QAttribute *each : there)
      m_geometry->removeAttribute(each);
    for (QAttribute *each : all)
      m_geometry->addAttribute(each);
    if (place)
      setBounding(place);
  }

  void say() {
    if (!m_isKept || m_isSaid || m_isOver)
      return;
    m_isSaid = true;
    qWarning().noquote()
        << "A" << m_geometry->metaObject()->className()
        << "names points its buffers do not hold, and is not drawn until "
           "they do: look at 'count', 'byteOffset' and 'byteStride' of its "
           "attributes, at 'vertexCount' of what draws it, and at the "
           "indexes.";
  }

  QGeometry *const m_geometry;
  QList<QNode *> m_users;
  QList<QAttribute *> m_kept;
  QAttribute *m_bounding = nullptr;
  QHash<const QAttribute *, CuteNamed> m_named;
  QList<const QObject *> m_heard;
  QList<QMetaObject::Connection> m_links;
  bool m_isKept = false;
  bool m_isSaid = false;
  bool m_isOver = false;
  bool m_isLooking = false;
  bool m_isToLook = false;
};

CutePoints *pointsHere(QGeometry *geometry) {
  CutePoints *&points = pointsOf()[geometry];
  if (!points)
    points = new CutePoints(geometry);
  return points;
}

//  The geometry a view or a renderer draws.
QGeometry *drawnBy(const QObject *user) {
  return user->property("geometry").value<QGeometry *>();
}

//  Hears of what a view or a renderer says of its geometry. By the names of
//  its properties: a QGeometryRenderer is of another part of Qt.
class CuteUser final : public QObject {
public:
  explicit CuteUser(QNode *user) : m_user(user) {
    m_mapper.setMapping(user, user);
    const QMetaObject *meta = user->metaObject();
    const QMetaObject *own = m_mapper.metaObject();
    const QMetaMethod map = own->method(own->indexOfSlot("map()"));
    for (const char *name : {"geometry", "vertexCount", "restartIndexValue",
                             "primitiveRestartEnabled"}) {
      const auto property = meta->property(meta->indexOfProperty(name));
      connect(user, property.notifySignal(), &m_mapper, map,
              Qt::DirectConnection);
    }
    connect(&m_mapper, &QSignalMapper::mappedObject, this, [this] { look(); },
            Qt::DirectConnection);
    connect(user, &QNode::nodeDestroyed, this, [this] {
      const QMutexLocker locker(&pointsLock());
      known().remove(m_user);
      if (CutePoints *points = pointsOf().value(m_had)) {
        points->dropUser(m_user);
        points->look();
      }
      m_mapper.disconnect(this);
      deleteLater();
    }, Qt::DirectConnection);
  }

  static QHash<const QNode *, CuteUser *> &known() {
    static auto *const all = new QHash<const QNode *, CuteUser *>;
    return *all;
  }

  void look() {
    const QMutexLocker locker(&pointsLock());
    QGeometry *geometry = drawnBy(m_user);
    const QGeometry *had = std::exchange(m_had, geometry);
    if (had != geometry) {
      if (CutePoints *points = pointsOf().value(had)) {
        points->dropUser(m_user);
        points->look();
      }
    }
    if (!geometry)
      return;
    CutePoints *points = pointsHere(geometry);
    points->addUser(m_user);
    points->look();
  }

private:
  QNode *const m_user;
  QSignalMapper m_mapper;
  //  Never read through: it may be gone.
  const QGeometry *m_had = nullptr;
};

}  // namespace

//  Looks after the geometry a node is, draws or is a part of, from here on.
void cuteLookAtPoints(QNode *node) {
  if (!node)
    return;
  const QMutexLocker locker(&pointsLock());
  const QMetaObject *meta = node->metaObject();
  if (meta->indexOfProperty("geometry") >= 0 &&
      meta->indexOfProperty("restartIndexValue") >= 0) {
    CuteUser *&user = CuteUser::known()[node];
    if (!user)
      user = new CuteUser(node);
    user->look();
    return;
  }
  if (!qobject_cast<QGeometry *>(node) && !qobject_cast<QAttribute *>(node) &&
      !qobject_cast<Qt3DCore::QBuffer *>(node))
    return;
  for (QNode *up = node; up; up = up->parentNode()) {
    auto *geometry = qobject_cast<QGeometry *>(up);
    if (!geometry)
      continue;
    QNode *above = geometry->parentNode();
    if (above && above->metaObject()->indexOfProperty("geometry") >= 0 &&
        drawnBy(above) == geometry && !CuteUser::known().contains(above))
      cuteLookAtPoints(above);
    pointsHere(geometry)->look();
    return;
  }
}

//  An attribute is no more of a geometry, by the word of the program.
void cuteDropPoints(QGeometry *geometry, QAttribute *attribute) {
  const QMutexLocker locker(&pointsLock());
  if (CutePoints *points = pointsOf().value(geometry)) {
    points->drop(attribute);
    points->look();
  }
}

//  What a program is told of its geometry.
QList<QAttribute *> cuteAttributesTold(const QGeometry *geometry) {
  const QMutexLocker locker(&pointsLock());
  const CutePoints *points = pointsOf().value(geometry);
  return points ? points->told() : geometry->attributes();
}

QAttribute *cuteBoundingTold(const QGeometry *geometry) {
  const QMutexLocker locker(&pointsLock());
  const CutePoints *points = pointsOf().value(geometry);
  return points ? points->bounding()
                : geometry->boundingVolumePositionAttribute();
}

//  Whether a geometry has given up its attributes.
bool cuteLacksPoints(const QGeometry *geometry) {
  const QMutexLocker locker(&pointsLock());
  const CutePoints *points = pointsOf().value(geometry);
  return points && points->isKept();
}

extern "C" Q_DECL_EXPORT
bool ritual_cute_lacks_points(const QGeometry *geometry) {
  return cuteLacksPoints(geometry);
}

//  In place of 'QGeometry::setBoundingVolumePositionAttribute'.
void cuteNameBounding(QGeometry *geometry, QAttribute *attribute) {
  const QMutexLocker locker(&pointsLock());
  CutePoints *points = pointsHere(geometry);
  points->nameBounding(nullptr);
  geometry->setBoundingVolumePositionAttribute(attribute);
  points->look();
}
