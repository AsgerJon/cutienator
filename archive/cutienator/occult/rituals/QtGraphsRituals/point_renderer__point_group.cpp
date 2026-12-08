//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/pointrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/pointrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdraghandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  PointRenderer::PointGroup::PointGroup()
extern "C" Q_DECL_EXPORT
PointRenderer::PointGroup *ritual_ZN13PointRenderer10PointGroupC1Ev() {
  return new PointRenderer::PointGroup();
}

//  reads the data member QXYSeries * PointRenderer::PointGroup::series
extern "C" Q_DECL_EXPORT
QXYSeries *ritual_get_13PointRenderer10PointGroup6series(
    PointRenderer::PointGroup *self) {
  return self->series;
}

//  writes the data member QXYSeries * PointRenderer::PointGroup::series
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer10PointGroup6series(
    PointRenderer::PointGroup *self,
    QXYSeries *value) {
  self->series = value;
}

//  reads the data member QPainterPath PointRenderer::PointGroup::painterPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_13PointRenderer10PointGroup11painterPath(
    PointRenderer::PointGroup *self) {
  return &self->painterPath;
}

//  writes the data member QPainterPath
//      PointRenderer::PointGroup::painterPath
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer10PointGroup11painterPath(
    PointRenderer::PointGroup *self,
    const QPainterPath *value) {
  self->painterPath = *value;
}

//  reads the data member QList<QQuickItem *>
//      PointRenderer::PointGroup::markers
extern "C" Q_DECL_EXPORT
QList<QQuickItem *> *ritual_get_13PointRenderer10PointGroup7markers(
    PointRenderer::PointGroup *self) {
  return &self->markers;
}

//  writes the data member QList<QQuickItem *>
//      PointRenderer::PointGroup::markers
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer10PointGroup7markers(
    PointRenderer::PointGroup *self,
    const QList<QQuickItem *> *value) {
  self->markers = *value;
}

//  reads the data member QList<QQuickDragHandler *>
//      PointRenderer::PointGroup::dragHandlers
extern "C" Q_DECL_EXPORT
QList<QQuickDragHandler *> *ritual_get_13PointRenderer10PointGroup12dragHandlers(
    PointRenderer::PointGroup *self) {
  return &self->dragHandlers;
}

//  writes the data member QList<QQuickDragHandler *>
//      PointRenderer::PointGroup::dragHandlers
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer10PointGroup12dragHandlers(
    PointRenderer::PointGroup *self,
    const QList<QQuickDragHandler *> *value) {
  self->dragHandlers = *value;
}

//  reads the data member QQmlComponent *
//      PointRenderer::PointGroup::currentMarker
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_13PointRenderer10PointGroup13currentMarker(
    PointRenderer::PointGroup *self) {
  return self->currentMarker;
}

//  writes the data member QQmlComponent *
//      PointRenderer::PointGroup::currentMarker
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer10PointGroup13currentMarker(
    PointRenderer::PointGroup *self,
    QQmlComponent *value) {
  self->currentMarker = value;
}

//  reads the data member QQmlComponent *
//      PointRenderer::PointGroup::previousMarker
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_13PointRenderer10PointGroup14previousMarker(
    PointRenderer::PointGroup *self) {
  return self->previousMarker;
}

//  writes the data member QQmlComponent *
//      PointRenderer::PointGroup::previousMarker
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer10PointGroup14previousMarker(
    PointRenderer::PointGroup *self,
    QQmlComponent *value) {
  self->previousMarker = value;
}

//  reads the data member QList<QRectF> PointRenderer::PointGroup::rects
extern "C" Q_DECL_EXPORT
QList<QRectF> *ritual_get_13PointRenderer10PointGroup5rects(
    PointRenderer::PointGroup *self) {
  return &self->rects;
}

//  writes the data member QList<QRectF> PointRenderer::PointGroup::rects
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer10PointGroup5rects(
    PointRenderer::PointGroup *self,
    const QList<QRectF> *value) {
  self->rects = *value;
}

//  reads the data member qsizetype PointRenderer::PointGroup::colorIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13PointRenderer10PointGroup10colorIndex(
    PointRenderer::PointGroup *self) {
  return self->colorIndex;
}

//  writes the data member qsizetype PointRenderer::PointGroup::colorIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer10PointGroup10colorIndex(
    PointRenderer::PointGroup *self,
    qsizetype value) {
  self->colorIndex = value;
}

//  reads the data member bool PointRenderer::PointGroup::hover
extern "C" Q_DECL_EXPORT
bool ritual_get_13PointRenderer10PointGroup5hover(
    PointRenderer::PointGroup *self) {
  return self->hover;
}

//  writes the data member bool PointRenderer::PointGroup::hover
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer10PointGroup5hover(
    PointRenderer::PointGroup *self,
    bool value) {
  self->hover = value;
}

#if QT_CONFIG(graphs_2d_high_quality_backend)
//  reads the data member QQuickShapePath *
//      PointRenderer::PointGroup::shapePath
extern "C" Q_DECL_EXPORT
QQuickShapePath *ritual_get_13PointRenderer10PointGroup9shapePath(
    PointRenderer::PointGroup *self) {
  return self->shapePath;
}
#endif  // QT_CONFIG(graphs_2d_high_quality_backend)

#if QT_CONFIG(graphs_2d_high_quality_backend)
//  writes the data member QQuickShapePath *
//      PointRenderer::PointGroup::shapePath
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer10PointGroup9shapePath(
    PointRenderer::PointGroup *self,
    QQuickShapePath *value) {
  self->shapePath = value;
}
#endif  // QT_CONFIG(graphs_2d_high_quality_backend)

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  PointRenderer::PointGroup::~PointGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PointRenderer10PointGroupD1Ev(
    PointRenderer::PointGroup *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  the QMetaType of PointRenderer::PointGroup, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_PointRenderer_PointGroup() {
  return new QMetaType(QMetaType::fromType<PointRenderer::PointGroup>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
