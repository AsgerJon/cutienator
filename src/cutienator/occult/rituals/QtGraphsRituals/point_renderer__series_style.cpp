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
#include <QtGui/qcolor.h>

//  PointRenderer::SeriesStyle::SeriesStyle()
extern "C" Q_DECL_EXPORT
PointRenderer::SeriesStyle *ritual_ZN13PointRenderer11SeriesStyleC1Ev() {
  return new PointRenderer::SeriesStyle();
}

//  reads the data member QColor PointRenderer::SeriesStyle::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_13PointRenderer11SeriesStyle5color(
    PointRenderer::SeriesStyle *self) {
  return &self->color;
}

//  writes the data member QColor PointRenderer::SeriesStyle::color
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer11SeriesStyle5color(
    PointRenderer::SeriesStyle *self,
    const QColor *value) {
  self->color = *value;
}

//  reads the data member QColor PointRenderer::SeriesStyle::selectedColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_13PointRenderer11SeriesStyle13selectedColor(
    PointRenderer::SeriesStyle *self) {
  return &self->selectedColor;
}

//  writes the data member QColor PointRenderer::SeriesStyle::selectedColor
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer11SeriesStyle13selectedColor(
    PointRenderer::SeriesStyle *self,
    const QColor *value) {
  self->selectedColor = *value;
}

//  reads the data member QColor PointRenderer::SeriesStyle::borderColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_13PointRenderer11SeriesStyle11borderColor(
    PointRenderer::SeriesStyle *self) {
  return &self->borderColor;
}

//  writes the data member QColor PointRenderer::SeriesStyle::borderColor
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer11SeriesStyle11borderColor(
    PointRenderer::SeriesStyle *self,
    const QColor *value) {
  self->borderColor = *value;
}

//  reads the data member qreal PointRenderer::SeriesStyle::borderWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_13PointRenderer11SeriesStyle11borderWidth(
    PointRenderer::SeriesStyle *self) {
  return self->borderWidth;
}

//  writes the data member qreal PointRenderer::SeriesStyle::borderWidth
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer11SeriesStyle11borderWidth(
    PointRenderer::SeriesStyle *self,
    qreal value) {
  self->borderWidth = value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  PointRenderer::SeriesStyle::~SeriesStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PointRenderer11SeriesStyleD1Ev(
    PointRenderer::SeriesStyle *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  the QMetaType of PointRenderer::SeriesStyle, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_PointRenderer_SeriesStyle() {
  return new QMetaType(QMetaType::fromType<PointRenderer::SeriesStyle>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
