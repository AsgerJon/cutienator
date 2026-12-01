//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/legendlayout_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/legendlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  LegendLayout::LegendWidthStruct::LegendWidthStruct()
extern "C" Q_DECL_EXPORT
LegendLayout::LegendWidthStruct *ritual_ZN12LegendLayout17LegendWidthStructC1Ev() {
  return new LegendLayout::LegendWidthStruct();
}

//  reads the data member LegendMarkerItem *
//      LegendLayout::LegendWidthStruct::item
extern "C" Q_DECL_EXPORT
LegendMarkerItem *ritual_get_12LegendLayout17LegendWidthStruct4item(
    LegendLayout::LegendWidthStruct *self) {
  return self->item;
}

//  writes the data member LegendMarkerItem *
//      LegendLayout::LegendWidthStruct::item
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout17LegendWidthStruct4item(
    LegendLayout::LegendWidthStruct *self,
    LegendMarkerItem *value) {
  self->item = value;
}

//  reads the data member qreal LegendLayout::LegendWidthStruct::width
extern "C" Q_DECL_EXPORT
qreal ritual_get_12LegendLayout17LegendWidthStruct5width(
    LegendLayout::LegendWidthStruct *self) {
  return self->width;
}

//  writes the data member qreal LegendLayout::LegendWidthStruct::width
extern "C" Q_DECL_EXPORT
void ritual_set_12LegendLayout17LegendWidthStruct5width(
    LegendLayout::LegendWidthStruct *self,
    qreal value) {
  self->width = value;
}
