//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/barsrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/barsrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  BarsRenderer::BarSelectionRect::BarSelectionRect()
extern "C" Q_DECL_EXPORT
BarsRenderer::BarSelectionRect *ritual_ZN12BarsRenderer16BarSelectionRectC1Ev() {
  return new BarsRenderer::BarSelectionRect();
}

//  reads the data member QBarSeries * BarsRenderer::BarSelectionRect::series
extern "C" Q_DECL_EXPORT
QBarSeries *ritual_get_12BarsRenderer16BarSelectionRect6series(
    BarsRenderer::BarSelectionRect *self) {
  return self->series;
}

//  writes the data member QBarSeries *
//      BarsRenderer::BarSelectionRect::series
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer16BarSelectionRect6series(
    BarsRenderer::BarSelectionRect *self,
    QBarSeries *value) {
  self->series = value;
}

//  reads the data member QBarSet * BarsRenderer::BarSelectionRect::barSet
extern "C" Q_DECL_EXPORT
QBarSet *ritual_get_12BarsRenderer16BarSelectionRect6barSet(
    BarsRenderer::BarSelectionRect *self) {
  return self->barSet;
}

//  writes the data member QBarSet * BarsRenderer::BarSelectionRect::barSet
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer16BarSelectionRect6barSet(
    BarsRenderer::BarSelectionRect *self,
    QBarSet *value) {
  self->barSet = value;
}

//  reads the data member QList<QRectF> BarsRenderer::BarSelectionRect::rects
extern "C" Q_DECL_EXPORT
QList<QRectF> *ritual_get_12BarsRenderer16BarSelectionRect5rects(
    BarsRenderer::BarSelectionRect *self) {
  return &self->rects;
}

//  writes the data member QList<QRectF>
//      BarsRenderer::BarSelectionRect::rects
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer16BarSelectionRect5rects(
    BarsRenderer::BarSelectionRect *self,
    const QList<QRectF> *value) {
  self->rects = *value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))

//  BarsRenderer::BarSelectionRect::~BarSelectionRect()
extern "C" Q_DECL_EXPORT
void ritual_ZN12BarsRenderer16BarSelectionRectD1Ev(
    BarsRenderer::BarSelectionRect *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))

//  the QMetaType of BarsRenderer::BarSelectionRect, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_BarsRenderer_BarSelectionRect() {
  return new QMetaType(QMetaType::fromType<BarsRenderer::BarSelectionRect>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
