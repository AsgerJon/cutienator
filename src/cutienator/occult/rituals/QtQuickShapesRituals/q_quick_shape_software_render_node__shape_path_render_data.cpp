//  Written by dev_tooling.RitualGenerator from the records of QtQuickShapes/
//  6.12.0/QtQuickShapes/private/qquickshapesoftwarerenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapesoftwarerenderer_p.h>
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
