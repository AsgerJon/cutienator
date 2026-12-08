//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/customrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_custom))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/customrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#include <QtCore/qlist.h>

//  CustomRenderer::DataGroup::DataGroup()
extern "C" Q_DECL_EXPORT
CustomRenderer::DataGroup *ritual_ZN14CustomRenderer9DataGroupC1Ev() {
  return new CustomRenderer::DataGroup();
}

//  reads the data member QCustomSeries * CustomRenderer::DataGroup::series
extern "C" Q_DECL_EXPORT
QCustomSeries *ritual_get_14CustomRenderer9DataGroup6series(
    CustomRenderer::DataGroup *self) {
  return self->series;
}

//  writes the data member QCustomSeries * CustomRenderer::DataGroup::series
extern "C" Q_DECL_EXPORT
void ritual_set_14CustomRenderer9DataGroup6series(
    CustomRenderer::DataGroup *self,
    QCustomSeries *value) {
  self->series = value;
}

//  reads the data member QList<QQuickItem *>
//      CustomRenderer::DataGroup::dataItems
extern "C" Q_DECL_EXPORT
QList<QQuickItem *> *ritual_get_14CustomRenderer9DataGroup9dataItems(
    CustomRenderer::DataGroup *self) {
  return &self->dataItems;
}

//  writes the data member QList<QQuickItem *>
//      CustomRenderer::DataGroup::dataItems
extern "C" Q_DECL_EXPORT
void ritual_set_14CustomRenderer9DataGroup9dataItems(
    CustomRenderer::DataGroup *self,
    const QList<QQuickItem *> *value) {
  self->dataItems = *value;
}

//  reads the data member QQmlComponent *
//      CustomRenderer::DataGroup::currentDataItem
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_14CustomRenderer9DataGroup15currentDataItem(
    CustomRenderer::DataGroup *self) {
  return self->currentDataItem;
}

//  writes the data member QQmlComponent *
//      CustomRenderer::DataGroup::currentDataItem
extern "C" Q_DECL_EXPORT
void ritual_set_14CustomRenderer9DataGroup15currentDataItem(
    CustomRenderer::DataGroup *self,
    QQmlComponent *value) {
  self->currentDataItem = value;
}

//  reads the data member QQmlComponent *
//      CustomRenderer::DataGroup::previousDataItem
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_14CustomRenderer9DataGroup16previousDataItem(
    CustomRenderer::DataGroup *self) {
  return self->previousDataItem;
}

//  writes the data member QQmlComponent *
//      CustomRenderer::DataGroup::previousDataItem
extern "C" Q_DECL_EXPORT
void ritual_set_14CustomRenderer9DataGroup16previousDataItem(
    CustomRenderer::DataGroup *self,
    QQmlComponent *value) {
  self->previousDataItem = value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_custom))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_custom))

//  CustomRenderer::DataGroup::~DataGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CustomRenderer9DataGroupD1Ev(
    CustomRenderer::DataGroup *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_custom))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_custom))

//  the QMetaType of CustomRenderer::DataGroup, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CustomRenderer_DataGroup() {
  return new QMetaType(QMetaType::fromType<CustomRenderer::DataGroup>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_custom))
