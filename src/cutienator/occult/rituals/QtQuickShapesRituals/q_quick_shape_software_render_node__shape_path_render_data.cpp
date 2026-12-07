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
#include <QtGui/qbrush.h>

//  QQuickShapeSoftwareRenderNode::ShapePathRenderData::ShapePathRenderData()
extern "C" Q_DECL_EXPORT
QQuickShapeSoftwareRenderNode::ShapePathRenderData *ritual_ZN29QQuickShapeSoftwareRenderNode19ShapePathRenderDataC1Ev() {
  return new QQuickShapeSoftwareRenderNode::ShapePathRenderData();
}

//  reads the data member QPainterPath
//      QQuickShapeSoftwareRenderNode::ShapePathRenderData::path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_29QQuickShapeSoftwareRenderNode19ShapePathRenderData4path(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self) {
  return &self->path;
}

//  writes the data member QPainterPath
//      QQuickShapeSoftwareRenderNode::ShapePathRenderData::path
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickShapeSoftwareRenderNode19ShapePathRenderData4path(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self,
    const QPainterPath *value) {
  self->path = *value;
}

//  reads the data member QPen
//      QQuickShapeSoftwareRenderNode::ShapePathRenderData::pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_29QQuickShapeSoftwareRenderNode19ShapePathRenderData3pen(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self) {
  return &self->pen;
}

//  writes the data member QPen
//      QQuickShapeSoftwareRenderNode::ShapePathRenderData::pen
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickShapeSoftwareRenderNode19ShapePathRenderData3pen(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self,
    const QPen *value) {
  self->pen = *value;
}

//  reads the data member float
//      QQuickShapeSoftwareRenderNode::ShapePathRenderData::strokeWidth
extern "C" Q_DECL_EXPORT
float ritual_get_29QQuickShapeSoftwareRenderNode19ShapePathRenderData11strokeWidth(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self) {
  return self->strokeWidth;
}

//  writes the data member float
//      QQuickShapeSoftwareRenderNode::ShapePathRenderData::strokeWidth
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickShapeSoftwareRenderNode19ShapePathRenderData11strokeWidth(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self,
    float value) {
  self->strokeWidth = value;
}

//  reads the data member float
//      QQuickShapeSoftwareRenderNode::ShapePathRenderData::triangulationScal
//      e
extern "C" Q_DECL_EXPORT
float ritual_get_29QQuickShapeSoftwareRenderNode19ShapePathRenderData18triangulationScale(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self) {
  return self->triangulationScale;
}

//  writes the data member float
//      QQuickShapeSoftwareRenderNode::ShapePathRenderData::triangulationScal
//      e
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickShapeSoftwareRenderNode19ShapePathRenderData18triangulationScale(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self,
    float value) {
  self->triangulationScale = value;
}

//  reads the data member QBrush
//      QQuickShapeSoftwareRenderNode::ShapePathRenderData::brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_29QQuickShapeSoftwareRenderNode19ShapePathRenderData5brush(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self) {
  return &self->brush;
}

//  writes the data member QBrush
//      QQuickShapeSoftwareRenderNode::ShapePathRenderData::brush
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickShapeSoftwareRenderNode19ShapePathRenderData5brush(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self,
    const QBrush *value) {
  self->brush = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData> *ritual_list_make_QQuickShapeSoftwareRenderNode__ShapePathRenderData() {
  return new QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>();
}

//  void
//      QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>::append(con
//      st QQuickShapeSoftwareRenderNode::ShapePathRenderData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickShapeSoftwareRenderNode__ShapePathRenderData(
    QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData> *self,
    const QQuickShapeSoftwareRenderNode::ShapePathRenderData *element) {
  self->append(*element);
}

//  qsizetype
//      QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickShapeSoftwareRenderNode__ShapePathRenderData(
    const QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData> *self) {
  return self->size();
}

//  const QQuickShapeSoftwareRenderNode::ShapePathRenderData
//      &QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>::at(qsizet
//      ype i) const
extern "C" Q_DECL_EXPORT
QQuickShapeSoftwareRenderNode::ShapePathRenderData *ritual_list_at_QQuickShapeSoftwareRenderNode__ShapePathRenderData(
    const QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData> *self,
    long long index) {
  return new QQuickShapeSoftwareRenderNode::ShapePathRenderData(self->at(index));
}

//  QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickShapeSoftwareRenderNode__ShapePathRenderData(
    QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickShapeSoftwareRenderNode::ShapePathRenderData::~ShapePathRenderData(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickShapeSoftwareRenderNode19ShapePathRenderDataD1Ev(
    QQuickShapeSoftwareRenderNode::ShapePathRenderData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickShapeSoftwareRenderNode::ShapePathRenderData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShapeSoftwareRenderNode_ShapePathRenderData() {
  return new QMetaType(QMetaType::fromType<QQuickShapeSoftwareRenderNode::ShapePathRenderData>());
}

//  the QMetaType of
//      QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickShapeSoftwareRenderNode__ShapePathRenderData() {
  return new QMetaType(QMetaType::fromType<QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>>());
}

//  the QMetaSequence of
//      QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickShapeSoftwareRenderNode__ShapePathRenderData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickShapeSoftwareRenderNode::ShapePathRenderData>>());
}
