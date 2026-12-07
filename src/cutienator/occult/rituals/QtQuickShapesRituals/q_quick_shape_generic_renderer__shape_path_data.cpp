//  Written by dev_tooling.RitualGenerator from the records of QtQuickShapes/
//  6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshapegenericrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpen.h>
#include <QtGui/qpainterpath.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsggradientcache_p.h>
#include <QtQuick/private/qsgtransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/qsggeometry.h>
#include <QtCore/qlist.h>

//  QQuickShapeGenericRenderer::ShapePathData::ShapePathData()
extern "C" Q_DECL_EXPORT
QQuickShapeGenericRenderer::ShapePathData *ritual_ZN26QQuickShapeGenericRenderer13ShapePathDataC1Ev() {
  return new QQuickShapeGenericRenderer::ShapePathData();
}

//  reads the data member float
//      QQuickShapeGenericRenderer::ShapePathData::strokeWidth
extern "C" Q_DECL_EXPORT
float ritual_get_26QQuickShapeGenericRenderer13ShapePathData11strokeWidth(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return self->strokeWidth;
}

//  writes the data member float
//      QQuickShapeGenericRenderer::ShapePathData::strokeWidth
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData11strokeWidth(
    QQuickShapeGenericRenderer::ShapePathData *self,
    float value) {
  self->strokeWidth = value;
}

//  reads the data member float
//      QQuickShapeGenericRenderer::ShapePathData::triangulationScale
extern "C" Q_DECL_EXPORT
float ritual_get_26QQuickShapeGenericRenderer13ShapePathData18triangulationScale(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return self->triangulationScale;
}

//  writes the data member float
//      QQuickShapeGenericRenderer::ShapePathData::triangulationScale
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData18triangulationScale(
    QQuickShapeGenericRenderer::ShapePathData *self,
    float value) {
  self->triangulationScale = value;
}

//  reads the data member QPen QQuickShapeGenericRenderer::ShapePathData::pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_26QQuickShapeGenericRenderer13ShapePathData3pen(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return &self->pen;
}

//  writes the data member QPen
//      QQuickShapeGenericRenderer::ShapePathData::pen
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData3pen(
    QQuickShapeGenericRenderer::ShapePathData *self,
    const QPen *value) {
  self->pen = *value;
}

//  reads the data member Color4ub
//      QQuickShapeGenericRenderer::ShapePathData::strokeColor
extern "C" Q_DECL_EXPORT
QQuickShapeGenericRenderer::Color4ub *ritual_get_26QQuickShapeGenericRenderer13ShapePathData11strokeColor(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return &self->strokeColor;
}

//  writes the data member Color4ub
//      QQuickShapeGenericRenderer::ShapePathData::strokeColor
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData11strokeColor(
    QQuickShapeGenericRenderer::ShapePathData *self,
    const QQuickShapeGenericRenderer::Color4ub *value) {
  self->strokeColor = *value;
}

//  reads the data member Color4ub
//      QQuickShapeGenericRenderer::ShapePathData::fillColor
extern "C" Q_DECL_EXPORT
QQuickShapeGenericRenderer::Color4ub *ritual_get_26QQuickShapeGenericRenderer13ShapePathData9fillColor(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return &self->fillColor;
}

//  writes the data member Color4ub
//      QQuickShapeGenericRenderer::ShapePathData::fillColor
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData9fillColor(
    QQuickShapeGenericRenderer::ShapePathData *self,
    const QQuickShapeGenericRenderer::Color4ub *value) {
  self->fillColor = *value;
}

//  reads the data member Qt::FillRule
//      QQuickShapeGenericRenderer::ShapePathData::fillRule
extern "C" Q_DECL_EXPORT
Qt::FillRule ritual_get_26QQuickShapeGenericRenderer13ShapePathData8fillRule(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return self->fillRule;
}

//  writes the data member Qt::FillRule
//      QQuickShapeGenericRenderer::ShapePathData::fillRule
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData8fillRule(
    QQuickShapeGenericRenderer::ShapePathData *self,
    Qt::FillRule value) {
  self->fillRule = value;
}

//  reads the data member QPainterPath
//      QQuickShapeGenericRenderer::ShapePathData::path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_26QQuickShapeGenericRenderer13ShapePathData4path(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return &self->path;
}

//  writes the data member QPainterPath
//      QQuickShapeGenericRenderer::ShapePathData::path
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData4path(
    QQuickShapeGenericRenderer::ShapePathData *self,
    const QPainterPath *value) {
  self->path = *value;
}

//  reads the data member QSGGradientCache::GradientDesc
//      QQuickShapeGenericRenderer::ShapePathData::fillGradient
extern "C" Q_DECL_EXPORT
QSGGradientCache::GradientDesc *ritual_get_26QQuickShapeGenericRenderer13ShapePathData12fillGradient(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return &self->fillGradient;
}

//  writes the data member QSGGradientCache::GradientDesc
//      QQuickShapeGenericRenderer::ShapePathData::fillGradient
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData12fillGradient(
    QQuickShapeGenericRenderer::ShapePathData *self,
    const QSGGradientCache::GradientDesc *value) {
  self->fillGradient = *value;
}

//  reads the data member QSGGradientCache::GradientDesc
//      QQuickShapeGenericRenderer::ShapePathData::strokeGradient
extern "C" Q_DECL_EXPORT
QSGGradientCache::GradientDesc *ritual_get_26QQuickShapeGenericRenderer13ShapePathData14strokeGradient(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return &self->strokeGradient;
}

//  writes the data member QSGGradientCache::GradientDesc
//      QQuickShapeGenericRenderer::ShapePathData::strokeGradient
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData14strokeGradient(
    QQuickShapeGenericRenderer::ShapePathData *self,
    const QSGGradientCache::GradientDesc *value) {
  self->strokeGradient = *value;
}

//  reads the data member QQuickItem *
//      QQuickShapeGenericRenderer::ShapePathData::fillTextureProviderItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_26QQuickShapeGenericRenderer13ShapePathData23fillTextureProviderItem(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return self->fillTextureProviderItem;
}

//  writes the data member QQuickItem *
//      QQuickShapeGenericRenderer::ShapePathData::fillTextureProviderItem
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData23fillTextureProviderItem(
    QQuickShapeGenericRenderer::ShapePathData *self,
    QQuickItem *value) {
  self->fillTextureProviderItem = value;
}

//  reads the data member QSGTransform
//      QQuickShapeGenericRenderer::ShapePathData::fillTransform
extern "C" Q_DECL_EXPORT
QSGTransform *ritual_get_26QQuickShapeGenericRenderer13ShapePathData13fillTransform(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return &self->fillTransform;
}

//  writes the data member QSGTransform
//      QQuickShapeGenericRenderer::ShapePathData::fillTransform
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData13fillTransform(
    QQuickShapeGenericRenderer::ShapePathData *self,
    const QSGTransform *value) {
  self->fillTransform = *value;
}

//  reads the data member VertexContainerType
//      QQuickShapeGenericRenderer::ShapePathData::fillVertices
extern "C" Q_DECL_EXPORT
QList<QSGGeometry::ColoredPoint2D> *ritual_get_26QQuickShapeGenericRenderer13ShapePathData12fillVertices(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return &self->fillVertices;
}

//  writes the data member VertexContainerType
//      QQuickShapeGenericRenderer::ShapePathData::fillVertices
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData12fillVertices(
    QQuickShapeGenericRenderer::ShapePathData *self,
    const QList<QSGGeometry::ColoredPoint2D> *value) {
  self->fillVertices = *value;
}

//  reads the data member IndexContainerType
//      QQuickShapeGenericRenderer::ShapePathData::fillIndices
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_26QQuickShapeGenericRenderer13ShapePathData11fillIndices(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return &self->fillIndices;
}

//  writes the data member IndexContainerType
//      QQuickShapeGenericRenderer::ShapePathData::fillIndices
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData11fillIndices(
    QQuickShapeGenericRenderer::ShapePathData *self,
    const QList<unsigned int> *value) {
  self->fillIndices = *value;
}

//  reads the data member QSGGeometry::Type
//      QQuickShapeGenericRenderer::ShapePathData::indexType
extern "C" Q_DECL_EXPORT
QSGGeometry::Type ritual_get_26QQuickShapeGenericRenderer13ShapePathData9indexType(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return self->indexType;
}

//  writes the data member QSGGeometry::Type
//      QQuickShapeGenericRenderer::ShapePathData::indexType
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData9indexType(
    QQuickShapeGenericRenderer::ShapePathData *self,
    QSGGeometry::Type value) {
  self->indexType = value;
}

//  reads the data member VertexContainerType
//      QQuickShapeGenericRenderer::ShapePathData::strokeVertices
extern "C" Q_DECL_EXPORT
QList<QSGGeometry::ColoredPoint2D> *ritual_get_26QQuickShapeGenericRenderer13ShapePathData14strokeVertices(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return &self->strokeVertices;
}

//  writes the data member VertexContainerType
//      QQuickShapeGenericRenderer::ShapePathData::strokeVertices
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData14strokeVertices(
    QQuickShapeGenericRenderer::ShapePathData *self,
    const QList<QSGGeometry::ColoredPoint2D> *value) {
  self->strokeVertices = *value;
}

//  reads the data member int
//      QQuickShapeGenericRenderer::ShapePathData::syncDirty
extern "C" Q_DECL_EXPORT
int ritual_get_26QQuickShapeGenericRenderer13ShapePathData9syncDirty(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return self->syncDirty;
}

//  writes the data member int
//      QQuickShapeGenericRenderer::ShapePathData::syncDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData9syncDirty(
    QQuickShapeGenericRenderer::ShapePathData *self,
    int value) {
  self->syncDirty = value;
}

//  reads the data member int
//      QQuickShapeGenericRenderer::ShapePathData::effectiveDirty
extern "C" Q_DECL_EXPORT
int ritual_get_26QQuickShapeGenericRenderer13ShapePathData14effectiveDirty(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return self->effectiveDirty;
}

//  writes the data member int
//      QQuickShapeGenericRenderer::ShapePathData::effectiveDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData14effectiveDirty(
    QQuickShapeGenericRenderer::ShapePathData *self,
    int value) {
  self->effectiveDirty = value;
}

//  reads the data member QQuickShapeFillRunnable *
//      QQuickShapeGenericRenderer::ShapePathData::pendingFill
extern "C" Q_DECL_EXPORT
QQuickShapeFillRunnable *ritual_get_26QQuickShapeGenericRenderer13ShapePathData11pendingFill(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return self->pendingFill;
}

//  writes the data member QQuickShapeFillRunnable *
//      QQuickShapeGenericRenderer::ShapePathData::pendingFill
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData11pendingFill(
    QQuickShapeGenericRenderer::ShapePathData *self,
    QQuickShapeFillRunnable *value) {
  self->pendingFill = value;
}

//  reads the data member QQuickShapeStrokeRunnable *
//      QQuickShapeGenericRenderer::ShapePathData::pendingStroke
extern "C" Q_DECL_EXPORT
QQuickShapeStrokeRunnable *ritual_get_26QQuickShapeGenericRenderer13ShapePathData13pendingStroke(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  return self->pendingStroke;
}

//  writes the data member QQuickShapeStrokeRunnable *
//      QQuickShapeGenericRenderer::ShapePathData::pendingStroke
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickShapeGenericRenderer13ShapePathData13pendingStroke(
    QQuickShapeGenericRenderer::ShapePathData *self,
    QQuickShapeStrokeRunnable *value) {
  self->pendingStroke = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQuickShapeGenericRenderer::ShapePathData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickShapeGenericRenderer::ShapePathData> *ritual_list_make_QQuickShapeGenericRenderer__ShapePathData() {
  return new QList<QQuickShapeGenericRenderer::ShapePathData>();
}

//  void QList<QQuickShapeGenericRenderer::ShapePathData>::append(const
//      QQuickShapeGenericRenderer::ShapePathData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickShapeGenericRenderer__ShapePathData(
    QList<QQuickShapeGenericRenderer::ShapePathData> *self,
    const QQuickShapeGenericRenderer::ShapePathData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickShapeGenericRenderer::ShapePathData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickShapeGenericRenderer__ShapePathData(
    const QList<QQuickShapeGenericRenderer::ShapePathData> *self) {
  return self->size();
}

//  const QQuickShapeGenericRenderer::ShapePathData
//      &QList<QQuickShapeGenericRenderer::ShapePathData>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuickShapeGenericRenderer::ShapePathData *ritual_list_at_QQuickShapeGenericRenderer__ShapePathData(
    const QList<QQuickShapeGenericRenderer::ShapePathData> *self,
    long long index) {
  return new QQuickShapeGenericRenderer::ShapePathData(self->at(index));
}

//  QList<QQuickShapeGenericRenderer::ShapePathData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickShapeGenericRenderer__ShapePathData(
    QList<QQuickShapeGenericRenderer::ShapePathData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickShapeGenericRenderer::ShapePathData::~ShapePathData()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickShapeGenericRenderer13ShapePathDataD1Ev(
    QQuickShapeGenericRenderer::ShapePathData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickShapeGenericRenderer::ShapePathData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShapeGenericRenderer_ShapePathData() {
  return new QMetaType(QMetaType::fromType<QQuickShapeGenericRenderer::ShapePathData>());
}

//  the QMetaType of QList<QQuickShapeGenericRenderer::ShapePathData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickShapeGenericRenderer__ShapePathData() {
  return new QMetaType(QMetaType::fromType<QList<QQuickShapeGenericRenderer::ShapePathData>>());
}

//  the QMetaSequence of QList<QQuickShapeGenericRenderer::ShapePathData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickShapeGenericRenderer__ShapePathData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickShapeGenericRenderer::ShapePathData>>());
}
