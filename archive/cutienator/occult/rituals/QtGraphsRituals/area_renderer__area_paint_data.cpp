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

//  AreaRenderer::AreaPaintData::~AreaPaintData()
extern "C" Q_DECL_EXPORT
void ritual_ZN12AreaRenderer13AreaPaintDataD1Ev(
    AreaRenderer::AreaPaintData *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))
#include <QtGui/qbrush.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qcolor.h>

//  AreaRenderer::AreaPaintData::AreaPaintData()
extern "C" Q_DECL_EXPORT
AreaRenderer::AreaPaintData *ritual_ZN12AreaRenderer13AreaPaintDataC1Ev() {
  return new AreaRenderer::AreaPaintData();
}

//  AreaRenderer::AreaPaintData::AreaPaintData(const
//      AreaRenderer::AreaPaintData &other)
extern "C" Q_DECL_EXPORT
AreaRenderer::AreaPaintData *ritual_ZN12AreaRenderer13AreaPaintDataC1ERKS0_(
    const AreaRenderer::AreaPaintData *other) {
  return new AreaRenderer::AreaPaintData(*other);
}

//  reads the data member QGradient AreaRenderer::AreaPaintData::gradient
extern "C" Q_DECL_EXPORT
QGradient *ritual_get_12AreaRenderer13AreaPaintData8gradient(
    AreaRenderer::AreaPaintData *self) {
  return &self->gradient;
}

//  writes the data member QGradient AreaRenderer::AreaPaintData::gradient
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer13AreaPaintData8gradient(
    AreaRenderer::AreaPaintData *self,
    const QGradient *value) {
  self->gradient = *value;
}

//  reads the data member QPainterPath
//      AreaRenderer::AreaPaintData::painterPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_12AreaRenderer13AreaPaintData11painterPath(
    AreaRenderer::AreaPaintData *self) {
  return &self->painterPath;
}

//  writes the data member QPainterPath
//      AreaRenderer::AreaPaintData::painterPath
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer13AreaPaintData11painterPath(
    AreaRenderer::AreaPaintData *self,
    const QPainterPath *value) {
  self->painterPath = *value;
}

//  reads the data member qreal
//      AreaRenderer::AreaPaintData::resolvedBorderWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_12AreaRenderer13AreaPaintData19resolvedBorderWidth(
    AreaRenderer::AreaPaintData *self) {
  return self->resolvedBorderWidth;
}

//  writes the data member qreal
//      AreaRenderer::AreaPaintData::resolvedBorderWidth
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer13AreaPaintData19resolvedBorderWidth(
    AreaRenderer::AreaPaintData *self,
    qreal value) {
  self->resolvedBorderWidth = value;
}

//  reads the data member QColor
//      AreaRenderer::AreaPaintData::resolvedBorderColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_12AreaRenderer13AreaPaintData19resolvedBorderColor(
    AreaRenderer::AreaPaintData *self) {
  return &self->resolvedBorderColor;
}

//  writes the data member QColor
//      AreaRenderer::AreaPaintData::resolvedBorderColor
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer13AreaPaintData19resolvedBorderColor(
    AreaRenderer::AreaPaintData *self,
    const QColor *value) {
  self->resolvedBorderColor = *value;
}

//  reads the data member QColor AreaRenderer::AreaPaintData::resolvedColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_12AreaRenderer13AreaPaintData13resolvedColor(
    AreaRenderer::AreaPaintData *self) {
  return &self->resolvedColor;
}

//  writes the data member QColor AreaRenderer::AreaPaintData::resolvedColor
extern "C" Q_DECL_EXPORT
void ritual_set_12AreaRenderer13AreaPaintData13resolvedColor(
    AreaRenderer::AreaPaintData *self,
    const QColor *value) {
  self->resolvedColor = *value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))

//  the QMetaType of AreaRenderer::AreaPaintData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_AreaRenderer_AreaPaintData() {
  return new QMetaType(QMetaType::fromType<AreaRenderer::AreaPaintData>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))
