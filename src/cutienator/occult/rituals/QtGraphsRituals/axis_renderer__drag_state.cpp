//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/axisrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/axisrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  AxisRenderer::DragState::DragState()
extern "C" Q_DECL_EXPORT
AxisRenderer::DragState *ritual_ZN12AxisRenderer9DragStateC1Ev() {
  return new AxisRenderer::DragState();
}

//  reads the data member bool AxisRenderer::DragState::dragging
extern "C" Q_DECL_EXPORT
bool ritual_get_12AxisRenderer9DragState8dragging(
    AxisRenderer::DragState *self) {
  return self->dragging;
}

//  writes the data member bool AxisRenderer::DragState::dragging
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer9DragState8dragging(
    AxisRenderer::DragState *self,
    bool value) {
  self->dragging = value;
}

//  reads the data member QVector2D
//      AxisRenderer::DragState::touchPositionAtPress
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_12AxisRenderer9DragState20touchPositionAtPress(
    AxisRenderer::DragState *self) {
  return &self->touchPositionAtPress;
}

//  writes the data member QVector2D
//      AxisRenderer::DragState::touchPositionAtPress
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer9DragState20touchPositionAtPress(
    AxisRenderer::DragState *self,
    const QVector2D *value) {
  self->touchPositionAtPress = *value;
}

//  reads the data member QVector2D AxisRenderer::DragState::panAtPress
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_12AxisRenderer9DragState10panAtPress(
    AxisRenderer::DragState *self) {
  return &self->panAtPress;
}

//  writes the data member QVector2D AxisRenderer::DragState::panAtPress
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer9DragState10panAtPress(
    AxisRenderer::DragState *self,
    const QVector2D *value) {
  self->panAtPress = *value;
}

//  reads the data member QVector2D AxisRenderer::DragState::delta
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_12AxisRenderer9DragState5delta(
    AxisRenderer::DragState *self) {
  return &self->delta;
}

//  writes the data member QVector2D AxisRenderer::DragState::delta
extern "C" Q_DECL_EXPORT
void ritual_set_12AxisRenderer9DragState5delta(
    AxisRenderer::DragState *self,
    const QVector2D *value) {
  self->delta = *value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  AxisRenderer::DragState::~DragState()
extern "C" Q_DECL_EXPORT
void ritual_ZN12AxisRenderer9DragStateD1Ev(AxisRenderer::DragState *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  the QMetaType of AxisRenderer::DragState, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_AxisRenderer_DragState() {
  return new QMetaType(QMetaType::fromType<AxisRenderer::DragState>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
