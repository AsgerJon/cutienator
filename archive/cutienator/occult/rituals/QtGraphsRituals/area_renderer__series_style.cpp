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
#include <QtGui/qcolor.h>

//  AreaRenderer::SeriesStyle::SeriesStyle()
extern "C" Q_DECL_EXPORT
AreaRenderer::SeriesStyle *ritual_ZN12AreaRenderer11SeriesStyleC1Ev() {
  return new AreaRenderer::SeriesStyle();
}

//  reads the data member QColor AreaRenderer::SeriesStyle::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_12AreaRenderer11SeriesStyle5color(
    AreaRenderer::SeriesStyle *self) {
  return &self->color;
}

//  writes the data member QColor AreaRenderer::SeriesStyle::color
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer11SeriesStyle5color(
    AreaRenderer::SeriesStyle *self,
    const QColor *value) {
  self->color = *value;
}

//  reads the data member QQuickShapeGradient *
//      AreaRenderer::SeriesStyle::gradient
extern "C" Q_DECL_EXPORT
QQuickShapeGradient *ritual_get_12AreaRenderer11SeriesStyle8gradient(
    AreaRenderer::SeriesStyle *self) {
  return self->gradient;
}

//  writes the data member QQuickShapeGradient *
//      AreaRenderer::SeriesStyle::gradient
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer11SeriesStyle8gradient(
    AreaRenderer::SeriesStyle *self,
    QQuickShapeGradient *value) {
  self->gradient = value;
}

//  reads the data member QColor AreaRenderer::SeriesStyle::borderColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_12AreaRenderer11SeriesStyle11borderColor(
    AreaRenderer::SeriesStyle *self) {
  return &self->borderColor;
}

//  writes the data member QColor AreaRenderer::SeriesStyle::borderColor
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer11SeriesStyle11borderColor(
    AreaRenderer::SeriesStyle *self,
    const QColor *value) {
  self->borderColor = *value;
}

//  reads the data member qreal AreaRenderer::SeriesStyle::borderWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_12AreaRenderer11SeriesStyle11borderWidth(
    AreaRenderer::SeriesStyle *self) {
  return self->borderWidth;
}

//  writes the data member qreal AreaRenderer::SeriesStyle::borderWidth
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer11SeriesStyle11borderWidth(
    AreaRenderer::SeriesStyle *self,
    qreal value) {
  self->borderWidth = value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  AreaRenderer::SeriesStyle::~SeriesStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN12AreaRenderer11SeriesStyleD1Ev(
    AreaRenderer::SeriesStyle *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  the QMetaType of AreaRenderer::SeriesStyle, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_AreaRenderer_SeriesStyle() {
  return new QMetaType(QMetaType::fromType<AreaRenderer::SeriesStyle>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))
