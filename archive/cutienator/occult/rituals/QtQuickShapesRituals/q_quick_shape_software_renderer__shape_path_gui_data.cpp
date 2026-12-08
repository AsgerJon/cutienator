//  Written by dev_tooling.RitualGenerator from the records of QtQuickShapes/
//  6.12.0/QtQuickShapes/private/qquickshapesoftwarerenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshapesoftwarerenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#include <QtGui/qpen.h>
#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>

//  QQuickShapeSoftwareRenderer::ShapePathGuiData::ShapePathGuiData()
extern "C" Q_DECL_EXPORT
QQuickShapeSoftwareRenderer::ShapePathGuiData *ritual_ZN27QQuickShapeSoftwareRenderer16ShapePathGuiDataC1Ev() {
  return new QQuickShapeSoftwareRenderer::ShapePathGuiData();
}

//  reads the data member int
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::dirty
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData5dirty(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self) {
  return self->dirty;
}

//  writes the data member int
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData5dirty(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self,
    int value) {
  self->dirty = value;
}

//  reads the data member QPainterPath
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData4path(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self) {
  return &self->path;
}

//  writes the data member QPainterPath
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::path
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData4path(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self,
    const QPainterPath *value) {
  self->path = *value;
}

//  reads the data member QPen
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData3pen(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self) {
  return &self->pen;
}

//  writes the data member QPen
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::pen
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData3pen(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self,
    const QPen *value) {
  self->pen = *value;
}

//  reads the data member float
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::strokeWidth
extern "C" Q_DECL_EXPORT
float ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData11strokeWidth(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self) {
  return self->strokeWidth;
}

//  writes the data member float
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::strokeWidth
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData11strokeWidth(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self,
    float value) {
  self->strokeWidth = value;
}

//  reads the data member float
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::triangulationScale
extern "C" Q_DECL_EXPORT
float ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData18triangulationScale(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self) {
  return self->triangulationScale;
}

//  writes the data member float
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::triangulationScale
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData18triangulationScale(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self,
    float value) {
  self->triangulationScale = value;
}

//  reads the data member QColor
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData9fillColor(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self) {
  return &self->fillColor;
}

//  writes the data member QColor
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillColor
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData9fillColor(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self,
    const QColor *value) {
  self->fillColor = *value;
}

//  reads the data member QBrush
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData5brush(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self) {
  return &self->brush;
}

//  writes the data member QBrush
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::brush
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData5brush(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self,
    const QBrush *value) {
  self->brush = *value;
}

//  reads the data member Qt::FillRule
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillRule
extern "C" Q_DECL_EXPORT
Qt::FillRule ritual_get_27QQuickShapeSoftwareRenderer16ShapePathGuiData8fillRule(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self) {
  return self->fillRule;
}

//  writes the data member Qt::FillRule
//      QQuickShapeSoftwareRenderer::ShapePathGuiData::fillRule
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickShapeSoftwareRenderer16ShapePathGuiData8fillRule(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self,
    Qt::FillRule value) {
  self->fillRule = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickShapeSoftwareRenderer::ShapePathGuiData> *ritual_list_make_QQuickShapeSoftwareRenderer__ShapePathGuiData() {
  return new QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>();
}

//  void QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>::append(const
//      QQuickShapeSoftwareRenderer::ShapePathGuiData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickShapeSoftwareRenderer__ShapePathGuiData(
    QList<QQuickShapeSoftwareRenderer::ShapePathGuiData> *self,
    const QQuickShapeSoftwareRenderer::ShapePathGuiData *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickShapeSoftwareRenderer__ShapePathGuiData(
    const QList<QQuickShapeSoftwareRenderer::ShapePathGuiData> *self) {
  return self->size();
}

//  const QQuickShapeSoftwareRenderer::ShapePathGuiData
//      &QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQuickShapeSoftwareRenderer::ShapePathGuiData *ritual_list_at_QQuickShapeSoftwareRenderer__ShapePathGuiData(
    const QList<QQuickShapeSoftwareRenderer::ShapePathGuiData> *self,
    long long index) {
  return new QQuickShapeSoftwareRenderer::ShapePathGuiData(self->at(index));
}

//  QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickShapeSoftwareRenderer__ShapePathGuiData(
    QList<QQuickShapeSoftwareRenderer::ShapePathGuiData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickShapeSoftwareRenderer::ShapePathGuiData::~ShapePathGuiData()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickShapeSoftwareRenderer16ShapePathGuiDataD1Ev(
    QQuickShapeSoftwareRenderer::ShapePathGuiData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickShapeSoftwareRenderer::ShapePathGuiData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShapeSoftwareRenderer_ShapePathGuiData() {
  return new QMetaType(QMetaType::fromType<QQuickShapeSoftwareRenderer::ShapePathGuiData>());
}

//  the QMetaType of QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickShapeSoftwareRenderer__ShapePathGuiData() {
  return new QMetaType(QMetaType::fromType<QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>>());
}

//  the QMetaSequence of
//      QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickShapeSoftwareRenderer__ShapePathGuiData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickShapeSoftwareRenderer::ShapePathGuiData>>());
}
