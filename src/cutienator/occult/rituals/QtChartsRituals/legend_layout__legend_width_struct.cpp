//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/legendlayout_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/legendlayout_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  LegendLayout::LegendWidthStruct::~LegendWidthStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN12LegendLayout17LegendWidthStructD1Ev(
    LegendLayout::LegendWidthStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of LegendLayout::LegendWidthStruct, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_LegendLayout_LegendWidthStruct() {
  return new QMetaType(QMetaType::fromType<LegendLayout::LegendWidthStruct>());
}
