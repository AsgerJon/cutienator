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

//  BarsRenderer::BarSeriesData::~BarSeriesData()
extern "C" Q_DECL_EXPORT
void ritual_ZN12BarsRenderer13BarSeriesDataD1Ev(
    BarsRenderer::BarSeriesData *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
#include <QtCore/qrect.h>
#include <QtGui/qcolor.h>
#include <QtCore/qstring.h>

//  BarsRenderer::BarSeriesData::BarSeriesData()
extern "C" Q_DECL_EXPORT
BarsRenderer::BarSeriesData *ritual_ZN12BarsRenderer13BarSeriesDataC1Ev() {
  return new BarsRenderer::BarSeriesData();
}

//  BarsRenderer::BarSeriesData::BarSeriesData(const
//      BarsRenderer::BarSeriesData &other)
extern "C" Q_DECL_EXPORT
BarsRenderer::BarSeriesData *ritual_ZN12BarsRenderer13BarSeriesDataC1ERKS0_(
    const BarsRenderer::BarSeriesData *other) {
  return new BarsRenderer::BarSeriesData(*other);
}

//  reads the data member QRectF BarsRenderer::BarSeriesData::rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_12BarsRenderer13BarSeriesData4rect(
    BarsRenderer::BarSeriesData *self) {
  return &self->rect;
}

//  writes the data member QRectF BarsRenderer::BarSeriesData::rect
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer13BarSeriesData4rect(
    BarsRenderer::BarSeriesData *self,
    const QRectF *value) {
  self->rect = *value;
}

//  reads the data member QColor BarsRenderer::BarSeriesData::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_12BarsRenderer13BarSeriesData5color(
    BarsRenderer::BarSeriesData *self) {
  return &self->color;
}

//  writes the data member QColor BarsRenderer::BarSeriesData::color
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer13BarSeriesData5color(
    BarsRenderer::BarSeriesData *self,
    const QColor *value) {
  self->color = *value;
}

//  reads the data member QColor BarsRenderer::BarSeriesData::borderColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_12BarsRenderer13BarSeriesData11borderColor(
    BarsRenderer::BarSeriesData *self) {
  return &self->borderColor;
}

//  writes the data member QColor BarsRenderer::BarSeriesData::borderColor
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer13BarSeriesData11borderColor(
    BarsRenderer::BarSeriesData *self,
    const QColor *value) {
  self->borderColor = *value;
}

//  reads the data member QString BarsRenderer::BarSeriesData::label
extern "C" Q_DECL_EXPORT
QString *ritual_get_12BarsRenderer13BarSeriesData5label(
    BarsRenderer::BarSeriesData *self) {
  return new QString(self->label);
}

//  writes the data member QString BarsRenderer::BarSeriesData::label
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer13BarSeriesData5label(
    BarsRenderer::BarSeriesData *self,
    const QString *value) {
  self->label = *value;
}

//  reads the data member QColor BarsRenderer::BarSeriesData::labelColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_12BarsRenderer13BarSeriesData10labelColor(
    BarsRenderer::BarSeriesData *self) {
  return &self->labelColor;
}

//  writes the data member QColor BarsRenderer::BarSeriesData::labelColor
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer13BarSeriesData10labelColor(
    BarsRenderer::BarSeriesData *self,
    const QColor *value) {
  self->labelColor = *value;
}

//  reads the data member float BarsRenderer::BarSeriesData::value
extern "C" Q_DECL_EXPORT
float ritual_get_12BarsRenderer13BarSeriesData5value(
    BarsRenderer::BarSeriesData *self) {
  return self->value;
}

//  writes the data member float BarsRenderer::BarSeriesData::value
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer13BarSeriesData5value(
    BarsRenderer::BarSeriesData *self,
    float value) {
  self->value = value;
}

//  reads the data member float BarsRenderer::BarSeriesData::borderWidth
extern "C" Q_DECL_EXPORT
float ritual_get_12BarsRenderer13BarSeriesData11borderWidth(
    BarsRenderer::BarSeriesData *self) {
  return self->borderWidth;
}

//  writes the data member float BarsRenderer::BarSeriesData::borderWidth
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer13BarSeriesData11borderWidth(
    BarsRenderer::BarSeriesData *self,
    float value) {
  self->borderWidth = value;
}

//  reads the data member bool BarsRenderer::BarSeriesData::isSelected
extern "C" Q_DECL_EXPORT
bool ritual_get_12BarsRenderer13BarSeriesData10isSelected(
    BarsRenderer::BarSeriesData *self) {
  return self->isSelected;
}

//  writes the data member bool BarsRenderer::BarSeriesData::isSelected
extern "C" Q_DECL_EXPORT
void ritual_set_12BarsRenderer13BarSeriesData10isSelected(
    BarsRenderer::BarSeriesData *self,
    bool value) {
  self->isSelected = value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))

//  the QMetaType of BarsRenderer::BarSeriesData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_BarsRenderer_BarSeriesData() {
  return new QMetaType(QMetaType::fromType<BarsRenderer::BarSeriesData>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
