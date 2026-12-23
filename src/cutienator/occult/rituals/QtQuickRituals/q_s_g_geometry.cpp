//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsggeometry.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, rituals for functions the generator leaves out: 2. Kept as it is
//  when the generator runs again. Edited by hand on 2026-12-22 (the ledger's
//  P205): the ritual of the constructor makes a CuteQSGGeometry. Edited by
//  hand on 2026-12-22 (the ledger's P215): the Cute++ class tells Python of
//  its end.
#include <QtQuick/QtQuick>
#include <QtQuick/qsggeometry.h>
#include <QtCore/qlist.h>
#include <QtCore/qmutex.h>
#include <QtCore/qrect.h>
#include <cstring>
#include <memory>
#include <utility>

//  Tells Python that an object of the scene graph goes; written by hand in
//  cute_scene_ends.cpp.
void cuteSceneEnd(const void *object);

//  A copy of an attribute set and of the attributes it names.
struct CuteAttributes {
  explicit CuteAttributes(const QSGGeometry::AttributeSet &given)
      : attributes(given.attributes, given.attributes + given.count),
        set{given.count, given.stride, attributes.constData()} {}

  bool holds(const QSGGeometry::AttributeSet &given) const {
    return set.count == given.count && set.stride == given.stride
        && !std::memcmp(set.attributes, given.attributes,
                        given.count * sizeof(QSGGeometry::Attribute));
  }

  const QList<QSGGeometry::Attribute> attributes;
  const QSGGeometry::AttributeSet set;
};

//  What a geometry Python makes reads in the place of the set it is given:
//  Qt's own set where it is one of those, which stay, and else a copy, which
//  goes with the last geometry reading it. Equal sets are one and the same
//  here, as Qt's renderer draws geometries at one go only where the address
//  of their attributes is the same (Renderer::prepareAlphaBatches in
//  qsgbatchrenderer.cpp), and one it takes for the same has to have the same
//  stride. Nodes are made in the threads of their windows, hence the mutex.
struct CuteAttributesHeld {
  explicit CuteAttributesHeld(const QSGGeometry::AttributeSet &given) {
    for (const QSGGeometry::AttributeSet *own : {
             &QSGGeometry::defaultAttributes_Point2D(),
             &QSGGeometry::defaultAttributes_TexturedPoint2D(),
             &QSGGeometry::defaultAttributes_ColoredPoint2D()}) {
      if (own->attributes == given.attributes && own->count == given.count
          && own->stride == given.stride) {
        read = own;
        return;
      }
    }
    static QMutex mutex;
    static QList<std::weak_ptr<const CuteAttributes>> known;
    const QMutexLocker locker(&mutex);
    known.removeIf([](const std::weak_ptr<const CuteAttributes> &each) {
      return each.expired();
    });
    for (const auto &each : std::as_const(known)) {
      held = each.lock();
      if (held && held->holds(given)) break;
      held.reset();
    }
    if (!held) {
      held = std::make_shared<const CuteAttributes>(given);
      known.append(held);
    }
    read = &held->set;
  }

  std::shared_ptr<const CuteAttributes> held;
  const QSGGeometry::AttributeSet *read = nullptr;
};

//  A QSGGeometry reads its attribute set as long as it lives, and keeps no
//  more than a reference. One Python makes holds what it reads, from before
//  it is made until after it is removed, whoever removes it: Python, or a
//  node of Qt that owns its geometry.
class CuteQSGGeometry : private CuteAttributesHeld, public QSGGeometry {
 public:
  CuteQSGGeometry(
      const QSGGeometry::AttributeSet &given,
      int vertexCount,
      int indexCount,
      int indexType)
      : CuteAttributesHeld(given),
        QSGGeometry(*read, vertexCount, indexCount, indexType) {}
  ~CuteQSGGeometry() override {
    cuteSceneEnd(static_cast<const QSGGeometry *>(this));
  }
};

//  const AttributeSet &QSGGeometry::defaultAttributes_Point2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::AttributeSet *ritual_ZN11QSGGeometry25defaultAttributes_Point2DEv() {
  return new QSGGeometry::AttributeSet(
      QSGGeometry::defaultAttributes_Point2D());
}

//  const AttributeSet &QSGGeometry::defaultAttributes_TexturedPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::AttributeSet *ritual_ZN11QSGGeometry33defaultAttributes_TexturedPoint2DEv() {
  return new QSGGeometry::AttributeSet(
      QSGGeometry::defaultAttributes_TexturedPoint2D());
}

//  const AttributeSet &QSGGeometry::defaultAttributes_ColoredPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::AttributeSet *ritual_ZN11QSGGeometry32defaultAttributes_ColoredPoint2DEv() {
  return new QSGGeometry::AttributeSet(
      QSGGeometry::defaultAttributes_ColoredPoint2D());
}

//  QSGGeometry::QSGGeometry(const QSGGeometry::AttributeSet &attribs, int
//      vertexCount, int indexCount, int indexType)
extern "C" Q_DECL_EXPORT
QSGGeometry *ritual_ZN11QSGGeometryC1ERKNS_12AttributeSetEiii(
    const QSGGeometry::AttributeSet *attribs,
    int vertexCount,
    int indexCount,
    int indexType) {
  return new CuteQSGGeometry(*attribs, vertexCount, indexCount, indexType);
}

//  QSGGeometry::~QSGGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometryD1Ev(QSGGeometry *self) {
  delete self;
}

//  void QSGGeometry::setDrawingMode(unsigned int mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry14setDrawingModeEj(
    QSGGeometry *self,
    unsigned int mode) {
  self->setDrawingMode(mode);
}

//  unsigned int QSGGeometry::drawingMode() const
extern "C" Q_DECL_EXPORT
unsigned int ritual_ZNK11QSGGeometry11drawingModeEv(
    const QSGGeometry *self) {
  return self->drawingMode();
}

//  void QSGGeometry::allocate(int vertexCount, int indexCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry8allocateEii(
    QSGGeometry *self,
    int vertexCount,
    int indexCount) {
  self->allocate(vertexCount, indexCount);
}

//  int QSGGeometry::vertexCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry11vertexCountEv(const QSGGeometry *self) {
  return self->vertexCount();
}

//  void QSGGeometry::setVertexCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry14setVertexCountEi(QSGGeometry *self, int count) {
  self->setVertexCount(count);
}

//  void *QSGGeometry::vertexData()
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QSGGeometry10vertexDataEv(QSGGeometry *self) {
  return self->vertexData();
}

//  Point2D *QSGGeometry::vertexDataAsPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::Point2D *ritual_ZN11QSGGeometry19vertexDataAsPoint2DEv(
    QSGGeometry *self) {
  return self->vertexDataAsPoint2D();
}

//  TexturedPoint2D *QSGGeometry::vertexDataAsTexturedPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::TexturedPoint2D *ritual_ZN11QSGGeometry27vertexDataAsTexturedPoint2DEv(
    QSGGeometry *self) {
  return self->vertexDataAsTexturedPoint2D();
}

//  ColoredPoint2D *QSGGeometry::vertexDataAsColoredPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::ColoredPoint2D *ritual_ZN11QSGGeometry26vertexDataAsColoredPoint2DEv(
    QSGGeometry *self) {
  return self->vertexDataAsColoredPoint2D();
}

//  const void *QSGGeometry::vertexData() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK11QSGGeometry10vertexDataEv(const QSGGeometry *self) {
  return self->vertexData();
}

//  const Point2D *QSGGeometry::vertexDataAsPoint2D() const
extern "C" Q_DECL_EXPORT
const QSGGeometry::Point2D *ritual_ZNK11QSGGeometry19vertexDataAsPoint2DEv(
    const QSGGeometry *self) {
  return self->vertexDataAsPoint2D();
}

//  const TexturedPoint2D *QSGGeometry::vertexDataAsTexturedPoint2D() const
extern "C" Q_DECL_EXPORT
const QSGGeometry::TexturedPoint2D *ritual_ZNK11QSGGeometry27vertexDataAsTexturedPoint2DEv(
    const QSGGeometry *self) {
  return self->vertexDataAsTexturedPoint2D();
}

//  const ColoredPoint2D *QSGGeometry::vertexDataAsColoredPoint2D() const
extern "C" Q_DECL_EXPORT
const QSGGeometry::ColoredPoint2D *ritual_ZNK11QSGGeometry26vertexDataAsColoredPoint2DEv(
    const QSGGeometry *self) {
  return self->vertexDataAsColoredPoint2D();
}

//  int QSGGeometry::indexType() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry9indexTypeEv(const QSGGeometry *self) {
  return self->indexType();
}

//  int QSGGeometry::indexCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry10indexCountEv(const QSGGeometry *self) {
  return self->indexCount();
}

//  void QSGGeometry::setIndexCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry13setIndexCountEi(QSGGeometry *self, int count) {
  self->setIndexCount(count);
}

//  void *QSGGeometry::indexData()
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QSGGeometry9indexDataEv(QSGGeometry *self) {
  return self->indexData();
}

//  int QSGGeometry::sizeOfIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry11sizeOfIndexEv(const QSGGeometry *self) {
  return self->sizeOfIndex();
}

//  const void *QSGGeometry::indexData() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK11QSGGeometry9indexDataEv(const QSGGeometry *self) {
  return self->indexData();
}

//  const uint *QSGGeometry::indexDataAsUInt() const
extern "C" Q_DECL_EXPORT
const uint *ritual_ZNK11QSGGeometry15indexDataAsUIntEv(
    const QSGGeometry *self) {
  return self->indexDataAsUInt();
}

//  const quint16 *QSGGeometry::indexDataAsUShort() const
extern "C" Q_DECL_EXPORT
const quint16 *ritual_ZNK11QSGGeometry17indexDataAsUShortEv(
    const QSGGeometry *self) {
  return self->indexDataAsUShort();
}

//  int QSGGeometry::attributeCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry14attributeCountEv(const QSGGeometry *self) {
  return self->attributeCount();
}

//  const Attribute *QSGGeometry::attributes() const
extern "C" Q_DECL_EXPORT
const QSGGeometry::Attribute *ritual_ZNK11QSGGeometry10attributesEv(
    const QSGGeometry *self) {
  return self->attributes();
}

//  int QSGGeometry::sizeOfVertex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry12sizeOfVertexEv(const QSGGeometry *self) {
  return self->sizeOfVertex();
}

//  void QSGGeometry::updateRectGeometry(QSGGeometry *g, const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry18updateRectGeometryEPS_RK6QRectF(
    QSGGeometry *g,
    const QRectF *rect) {
  QSGGeometry::updateRectGeometry(g, *rect);
}

//  void QSGGeometry::updateTexturedRectGeometry(QSGGeometry *g, const QRectF
//      &rect, const QRectF &sourceRect)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry26updateTexturedRectGeometryEPS_RK6QRectFS3_(
    QSGGeometry *g,
    const QRectF *rect,
    const QRectF *sourceRect) {
  QSGGeometry::updateTexturedRectGeometry(g, *rect, *sourceRect);
}

//  void QSGGeometry::updateColoredRectGeometry(QSGGeometry *g, const QRectF
//      &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry25updateColoredRectGeometryEPS_RK6QRectF(
    QSGGeometry *g,
    const QRectF *rect) {
  QSGGeometry::updateColoredRectGeometry(g, *rect);
}

//  void QSGGeometry::setIndexDataPattern(DataPattern p)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry19setIndexDataPatternENS_11DataPatternE(
    QSGGeometry *self,
    QSGGeometry::DataPattern p) {
  self->setIndexDataPattern(p);
}

//  DataPattern QSGGeometry::indexDataPattern() const
extern "C" Q_DECL_EXPORT
QSGGeometry::DataPattern ritual_ZNK11QSGGeometry16indexDataPatternEv(
    const QSGGeometry *self) {
  return self->indexDataPattern();
}

//  void QSGGeometry::setVertexDataPattern(DataPattern p)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry20setVertexDataPatternENS_11DataPatternE(
    QSGGeometry *self,
    QSGGeometry::DataPattern p) {
  self->setVertexDataPattern(p);
}

//  DataPattern QSGGeometry::vertexDataPattern() const
extern "C" Q_DECL_EXPORT
QSGGeometry::DataPattern ritual_ZNK11QSGGeometry17vertexDataPatternEv(
    const QSGGeometry *self) {
  return self->vertexDataPattern();
}

//  void QSGGeometry::markIndexDataDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry18markIndexDataDirtyEv(QSGGeometry *self) {
  self->markIndexDataDirty();
}

//  void QSGGeometry::markVertexDataDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry19markVertexDataDirtyEv(QSGGeometry *self) {
  self->markVertexDataDirty();
}

//  float QSGGeometry::lineWidth() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK11QSGGeometry9lineWidthEv(const QSGGeometry *self) {
  return self->lineWidth();
}

//  void QSGGeometry::setLineWidth(float w)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry12setLineWidthEf(QSGGeometry *self, float w) {
  self->setLineWidth(w);
}

//  quint16 *QSGGeometry::indexDataAsUShort()
extern "C" Q_DECL_EXPORT
quint16 *ritual_ZN11QSGGeometry17indexDataAsUShortEv(
    QSGGeometry *self) {
  return self->indexDataAsUShort();
}

//  uint *QSGGeometry::indexDataAsUInt()
extern "C" Q_DECL_EXPORT
uint *ritual_ZN11QSGGeometry15indexDataAsUIntEv(
    QSGGeometry *self) {
  return self->indexDataAsUInt();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.






























//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGeometry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGeometry() {
  return new QMetaType(QMetaType::fromType<QSGGeometry>());
}
