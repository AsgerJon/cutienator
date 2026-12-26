//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P280): whoever names a part in a scene of Qt 3D has it in that scene.
//
//  A material names its parameters, an effect its techniques, a geometry its
//  attributes, a QLogicalDevice its actions. Qt gives a part that has no
//  parent the one who names it, and leaves any other where it is. What draws
//  looks for each part by its name in the scene. For one that is outside of it
//  there is nothing, which nobody looks for: the program ended with the next
//  frame. So a part that is outside, or leaves, gets the one who names it as
//  its parent, for as long as that is in a scene itself; as the skeleton of an
//  armature does (P277, see cute_skeletons.cpp).
//
//  One that would leave by 'setParent' gets it before it does: a part that is
//  out of the scene and in again within one frame is a new one to what draws,
//  which may be drawing by the old one just then.
//
//  The buffer of a QAttribute is such a part, and one with none at all ended
//  the program as well: it has one of a few empty bytes then, of which nobody
//  is told. A QGeometryView with no geometry has an empty one in the same way:
//  Qt reads through it before it looks whether there is one.
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qset.h>
#include <Qt3DCore/qattribute.h>
#include <Qt3DCore/qbuffer.h>
#include <Qt3DCore/qgeometry.h>
#include <Qt3DCore/qgeometryview.h>
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/private/qnode_p.h>
#include <memory>
#include <utility>

//  Hears for the tables of these files what a node says. It is no node
//  itself: a program that ends each connection of one node to another, or to
//  itself, ended these as well, and a table kept the address of a node that
//  was gone (the ledger's P283). Never removed.
QObject *cuteHearsNodes() {
  static auto *const one = new QObject;
  return one;
}

//  Of cute_points.cpp.
void cuteLookAtPoints(Qt3DCore::QNode *node);
void cuteDropPoints(
    Qt3DCore::QGeometry *geometry, Qt3DCore::QAttribute *attribute);

namespace {

using Qt3DCore::QNode;
using Qt3DCore::QNodePrivate;

const QNode *topOf(const QNode *node) {
  while (node->parentNode()) node = node->parentNode();
  return node;
}

const Qt3DCore::QScene *sceneOf(const QNode *node) {
  return QNodePrivate::get(node)->m_scene;
}

bool isInside(const QNode *node, const QNode *top) {
  while (node && node != top) node = node->parentNode();
  return node;
}

//  Gives a part to the one who names it.
void giveTo(QNode *user, QNode *part) {
  if (sceneOf(user) == sceneOf(part))
    QNodePrivate::get(user)->_q_ensureBackendNodeCreated();
  part->setParent(user);
}

typedef std::pair<QNode *, QNode *> CutePair;

//  One who names a part, and that part.
class CuteHeldPart final : public QObject {
public:
  CuteHeldPart(QNode *user, QNode *part) : m_user(user), m_part(part) {
    connect(user, &QNode::nodeDestroyed, this, &CuteHeldPart::end);
    connect(part, &QNode::nodeDestroyed, this, &CuteHeldPart::end);
    look();
  }

  void look() {
    m_isToLook = true;
    if (m_isLooking) return;
    m_isLooking = true;
    //  A program may hear of a change below, and make another.
    while (!m_isOver && std::exchange(m_isToLook, false)) lookOnce();
    m_isLooking = false;
  }

  void end();

private:
  void lookOnce() {
    const auto *scene = sceneOf(m_user), *other = sceneOf(m_part);
    //  One that another scene draws by stays there.
    if (scene && (!other || other == scene) &&
        (!other || topOf(m_part) != topOf(m_user)) &&
        !isInside(m_user, m_part))
      giveTo(m_user, m_part);
    if (m_isOver) return;
    for (const auto &link : std::as_const(m_links)) disconnect(link);
    m_links.clear();
    hearUp(m_user);
    hearUp(m_part);
  }

  void hearUp(QNode *node) {
    for (; node; node = node->parentNode())
      m_links.append(connect(
          node, &QNode::parentChanged, this, &CuteHeldPart::look));
  }

  QNode *const m_user;
  QNode *const m_part;
  QList<QMetaObject::Connection> m_links;
  bool m_isLooking = false;
  bool m_isToLook = false;
  bool m_isOver = false;
};

//  Never removed itself: a node may go after everything of this file has.
QHash<CutePair, CuteHeldPart *> &heldParts() {
  static auto *const held = new QHash<CutePair, CuteHeldPart *>;
  return *held;
}

void CuteHeldPart::end() {
  if (std::exchange(m_isOver, true)) return;
  heldParts().remove({m_user, m_part});
  //  It may be in the midst of a look.
  QObject::disconnect(m_user, nullptr, this, nullptr);
  QObject::disconnect(m_part, nullptr, this, nullptr);
  for (const auto &link : std::as_const(m_links)) disconnect(link);
  deleteLater();
}

}  // namespace

//  Looks after the buffer of an attribute from here on.
extern "C" Q_DECL_EXPORT
void ritual_cute_attribute_always(Qt3DCore::QAttribute *attribute);

//  Looks after the geometry of a view from here on.
extern "C" Q_DECL_EXPORT
void ritual_cute_view_always(Qt3DCore::QGeometryView *view);

//  Called as a node was given a part it names.
extern "C" Q_DECL_EXPORT
void ritual_cute_hold_part(QNode *user, QNode *part) {
  if (auto *attribute = qobject_cast<Qt3DCore::QAttribute *>(part))
    ritual_cute_attribute_always(attribute);
  if (auto *view = qobject_cast<Qt3DCore::QGeometryView *>(part))
    ritual_cute_view_always(view);
  if (qobject_cast<Qt3DCore::QGeometryView *>(part)) cuteLookAtPoints(part);
  else cuteLookAtPoints(user);
  if (!user || !part || user == part || heldParts().contains({user, part}))
    return;
  heldParts().insert({user, part}, nullptr);
  auto *held = new CuteHeldPart(user, part);
  if (heldParts().contains({user, part}))
    heldParts().insert({user, part}, held);
}

//  Called as it names that part no more.
extern "C" Q_DECL_EXPORT
void ritual_cute_let_part(QNode *user, QNode *part) {
  if (auto *held = heldParts().value({user, part})) held->end();
  if (auto *geometry = qobject_cast<Qt3DCore::QGeometry *>(user))
    if (auto *attribute = qobject_cast<Qt3DCore::QAttribute *>(part))
      cuteDropPoints(geometry, attribute);
}

//  The buffer of an attribute that has none.
class CuteNoBuffer final : public Qt3DCore::QBuffer {
public:
  explicit CuteNoBuffer(QNode *parent) : Qt3DCore::QBuffer(parent) {
    setData(QByteArray(64, '\0'));
  }
};

extern "C" Q_DECL_EXPORT
void ritual_cute_attribute_always(Qt3DCore::QAttribute *attribute) {
  static auto *const known = new QSet<const Qt3DCore::QAttribute *>;
  if (known->contains(attribute)) return;
  known->insert(attribute);
  QObject::connect(attribute, &QNode::nodeDestroyed, cuteHearsNodes(),
                   [attribute] { known->remove(attribute); });
  //  By hand on 2026-12-26 (the ledger's P333): what nobody is told of is
  //  set with the signals blocked, and what draws is told alone.
  const auto had = std::make_shared<QPointer<Qt3DCore::QBuffer>>();
  const auto look = [attribute, had] {
    //  What it has, whatever a program says as it emits the signal itself.
    Qt3DCore::QBuffer *buffer = attribute->buffer();
    if (*had && *had != buffer) {
      if (dynamic_cast<CuteNoBuffer *>(had->data())) (*had)->deleteLater();
      else ritual_cute_let_part(attribute, *had);
    }
    if (!buffer) {
      buffer = new CuteNoBuffer(attribute);
      const QSignalBlocker quiet(attribute);
      attribute->setBuffer(buffer);
      Qt3DCore::QNodePrivate::get(attribute)->update();
    }
    *had = buffer;
    if (!dynamic_cast<CuteNoBuffer *>(buffer))
      ritual_cute_hold_part(attribute, buffer);
  };
  QObject::connect(
      attribute, &Qt3DCore::QAttribute::bufferChanged, cuteHearsNodes(),
      look);
  look();
}

//  The geometry of a view that has none.
class CuteNoGeometry final : public Qt3DCore::QGeometry {
public:
  using Qt3DCore::QGeometry::QGeometry;
};

extern "C" Q_DECL_EXPORT
void ritual_cute_view_always(Qt3DCore::QGeometryView *view) {
  static auto *const known = new QSet<const Qt3DCore::QGeometryView *>;
  if (known->contains(view)) return;
  known->insert(view);
  QObject::connect(view, &QNode::nodeDestroyed, cuteHearsNodes(),
                   [view] { known->remove(view); });
  const auto none = std::make_shared<QPointer<Qt3DCore::QGeometry>>();
  const auto look = [view, none] {
    const Qt3DCore::QGeometry *geometry = view->geometry();
    if (*none && *none != geometry) (*none)->deleteLater();
    if (geometry) return;
    *none = new CuteNoGeometry(view);
    const QSignalBlocker quiet(view);
    view->setGeometry(*none);
    Qt3DCore::QNodePrivate::get(view)->update();
  };
  QObject::connect(
      view, &Qt3DCore::QGeometryView::geometryChanged, cuteHearsNodes(),
      look);
  look();
}

extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometry *ritual_cute_geometry_told(
    Qt3DCore::QGeometry *geometry) {
  return dynamic_cast<CuteNoGeometry *>(geometry) ? nullptr : geometry;
}

//  What a program is told of it: nothing.
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_cute_buffer_told(Qt3DCore::QBuffer *buffer) {
  return dynamic_cast<CuteNoBuffer *>(buffer) ? nullptr : buffer;
}

//  Called before a node gets another parent. Where that takes it out of its
//  scene, each part inside of it that one who stays there names is given to
//  that one first. Says whether the node was such a part itself, and stays.
bool cuteKeepHeldParts(QNode *node, QNode *parent) {
  const auto *scene = sceneOf(node);
  if (!scene || (parent && sceneOf(parent))) return false;
  const auto all = heldParts().keys();
  for (const CutePair &pair : all) {
    auto [user, part] = pair;
    if (!heldParts().contains(pair) || sceneOf(user) != scene ||
        isInside(user, node) || !isInside(part, node))
      continue;
    giveTo(user, part);
    if (part == node) return true;
  }
  return false;
}

//  Called as an engine has got its scene, of which no node tells; see
//  'ritual_cute_scene_given'.
void cuteLookAtHeldParts() {
  const auto all = heldParts().keys();
  for (const CutePair &pair : all)
    if (auto *held = heldParts().value(pair)) held->look();
}
