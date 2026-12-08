//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/arearenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/arearenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>

//  AreaRenderer::PointGroup::PointGroup()
extern "C" Q_DECL_EXPORT
AreaRenderer::PointGroup *ritual_ZN12AreaRenderer10PointGroupC1Ev() {
  return new AreaRenderer::PointGroup();
}

//  reads the data member QPainterPath AreaRenderer::PointGroup::painterPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_12AreaRenderer10PointGroup11painterPath(
    AreaRenderer::PointGroup *self) {
  return &self->painterPath;
}

//  writes the data member QPainterPath AreaRenderer::PointGroup::painterPath
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer10PointGroup11painterPath(
    AreaRenderer::PointGroup *self,
    const QPainterPath *value) {
  self->painterPath = *value;
}

//  reads the data member QAreaSeries * AreaRenderer::PointGroup::series
extern "C" Q_DECL_EXPORT
QAreaSeries *ritual_get_12AreaRenderer10PointGroup6series(
    AreaRenderer::PointGroup *self) {
  return self->series;
}

//  writes the data member QAreaSeries * AreaRenderer::PointGroup::series
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer10PointGroup6series(
    AreaRenderer::PointGroup *self,
    QAreaSeries *value) {
  self->series = value;
}

#if QT_CONFIG(graphs_2d_high_quality_backend)
//  reads the data member QQuickShapePath *
//      AreaRenderer::PointGroup::shapePath
extern "C" Q_DECL_EXPORT
QQuickShapePath *ritual_get_12AreaRenderer10PointGroup9shapePath(
    AreaRenderer::PointGroup *self) {
  return self->shapePath;
}
#endif  // QT_CONFIG(graphs_2d_high_quality_backend)

#if QT_CONFIG(graphs_2d_high_quality_backend)
//  writes the data member QQuickShapePath *
//      AreaRenderer::PointGroup::shapePath
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer10PointGroup9shapePath(
    AreaRenderer::PointGroup *self,
    QQuickShapePath *value) {
  self->shapePath = value;
}
#endif  // QT_CONFIG(graphs_2d_high_quality_backend)

//  reads the data member qsizetype AreaRenderer::PointGroup::colorIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_12AreaRenderer10PointGroup10colorIndex(
    AreaRenderer::PointGroup *self) {
  return self->colorIndex;
}

//  writes the data member qsizetype AreaRenderer::PointGroup::colorIndex
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer10PointGroup10colorIndex(
    AreaRenderer::PointGroup *self,
    qsizetype value) {
  self->colorIndex = value;
}

//  reads the data member qsizetype
//      AreaRenderer::PointGroup::borderColorIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_12AreaRenderer10PointGroup16borderColorIndex(
    AreaRenderer::PointGroup *self) {
  return self->borderColorIndex;
}

//  writes the data member qsizetype
//      AreaRenderer::PointGroup::borderColorIndex
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer10PointGroup16borderColorIndex(
    AreaRenderer::PointGroup *self,
    qsizetype value) {
  self->borderColorIndex = value;
}

//  reads the data member bool AreaRenderer::PointGroup::hover
extern "C" Q_DECL_EXPORT
bool ritual_get_12AreaRenderer10PointGroup5hover(
    AreaRenderer::PointGroup *self) {
  return self->hover;
}

//  writes the data member bool AreaRenderer::PointGroup::hover
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer10PointGroup5hover(
    AreaRenderer::PointGroup *self,
    bool value) {
  self->hover = value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  AreaRenderer::PointGroup::~PointGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN12AreaRenderer10PointGroupD1Ev(
    AreaRenderer::PointGroup *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  the QMetaType of AreaRenderer::PointGroup, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_AreaRenderer_PointGroup() {
  return new QMetaType(QMetaType::fromType<AreaRenderer::PointGroup>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))
