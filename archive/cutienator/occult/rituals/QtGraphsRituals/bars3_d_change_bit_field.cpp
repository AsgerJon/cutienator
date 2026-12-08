//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsbars_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qquickgraphsbars_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Bars3DChangeBitField::Bars3DChangeBitField()
extern "C" Q_DECL_EXPORT
Bars3DChangeBitField *ritual_ZN20Bars3DChangeBitFieldC1Ev() {
  return new Bars3DChangeBitField();
}

//  Bars3DChangeBitField::~Bars3DChangeBitField()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Bars3DChangeBitFieldD1Ev(Bars3DChangeBitField *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Bars3DChangeBitField::Bars3DChangeBitField(const Bars3DChangeBitField
//      &other)
extern "C" Q_DECL_EXPORT
Bars3DChangeBitField *ritual_ZN20Bars3DChangeBitFieldC1ERKS_(
    const Bars3DChangeBitField *other) {
  return new Bars3DChangeBitField(*other);
}

//  reads the data member bool
//      Bars3DChangeBitField::multiSeriesScalingChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_20Bars3DChangeBitField25multiSeriesScalingChanged(
    Bars3DChangeBitField *self) {
  return self->multiSeriesScalingChanged;
}

//  writes the data member bool
//      Bars3DChangeBitField::multiSeriesScalingChanged
extern "C" Q_DECL_EXPORT
void ritual_set_20Bars3DChangeBitField25multiSeriesScalingChanged(
    Bars3DChangeBitField *self,
    bool value) {
  self->multiSeriesScalingChanged = value;
}

//  reads the data member bool Bars3DChangeBitField::barSpecsChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_20Bars3DChangeBitField15barSpecsChanged(
    Bars3DChangeBitField *self) {
  return self->barSpecsChanged;
}

//  writes the data member bool Bars3DChangeBitField::barSpecsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_20Bars3DChangeBitField15barSpecsChanged(
    Bars3DChangeBitField *self,
    bool value) {
  self->barSpecsChanged = value;
}

//  reads the data member bool Bars3DChangeBitField::selectedBarChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_20Bars3DChangeBitField18selectedBarChanged(
    Bars3DChangeBitField *self) {
  return self->selectedBarChanged;
}

//  writes the data member bool Bars3DChangeBitField::selectedBarChanged
extern "C" Q_DECL_EXPORT
void ritual_set_20Bars3DChangeBitField18selectedBarChanged(
    Bars3DChangeBitField *self,
    bool value) {
  self->selectedBarChanged = value;
}

//  reads the data member bool Bars3DChangeBitField::rowsChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_20Bars3DChangeBitField11rowsChanged(
    Bars3DChangeBitField *self) {
  return self->rowsChanged;
}

//  writes the data member bool Bars3DChangeBitField::rowsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_20Bars3DChangeBitField11rowsChanged(
    Bars3DChangeBitField *self,
    bool value) {
  self->rowsChanged = value;
}

//  reads the data member bool Bars3DChangeBitField::itemChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_20Bars3DChangeBitField11itemChanged(
    Bars3DChangeBitField *self) {
  return self->itemChanged;
}

//  writes the data member bool Bars3DChangeBitField::itemChanged
extern "C" Q_DECL_EXPORT
void ritual_set_20Bars3DChangeBitField11itemChanged(
    Bars3DChangeBitField *self,
    bool value) {
  self->itemChanged = value;
}

//  reads the data member bool Bars3DChangeBitField::floorLevelChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_20Bars3DChangeBitField17floorLevelChanged(
    Bars3DChangeBitField *self) {
  return self->floorLevelChanged;
}

//  writes the data member bool Bars3DChangeBitField::floorLevelChanged
extern "C" Q_DECL_EXPORT
void ritual_set_20Bars3DChangeBitField17floorLevelChanged(
    Bars3DChangeBitField *self,
    bool value) {
  self->floorLevelChanged = value;
}

//  reads the data member bool Bars3DChangeBitField::barSeriesMarginChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_20Bars3DChangeBitField22barSeriesMarginChanged(
    Bars3DChangeBitField *self) {
  return self->barSeriesMarginChanged;
}

//  writes the data member bool Bars3DChangeBitField::barSeriesMarginChanged
extern "C" Q_DECL_EXPORT
void ritual_set_20Bars3DChangeBitField22barSeriesMarginChanged(
    Bars3DChangeBitField *self,
    bool value) {
  self->barSeriesMarginChanged = value;
}

//  reads the data member bool Bars3DChangeBitField::axisRangeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_20Bars3DChangeBitField16axisRangeChanged(
    Bars3DChangeBitField *self) {
  return self->axisRangeChanged;
}

//  writes the data member bool Bars3DChangeBitField::axisRangeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_20Bars3DChangeBitField16axisRangeChanged(
    Bars3DChangeBitField *self,
    bool value) {
  self->axisRangeChanged = value;
}

//  reads the data member bool Bars3DChangeBitField::floorChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_20Bars3DChangeBitField12floorChanged(
    Bars3DChangeBitField *self) {
  return self->floorChanged;
}

//  writes the data member bool Bars3DChangeBitField::floorChanged
extern "C" Q_DECL_EXPORT
void ritual_set_20Bars3DChangeBitField12floorChanged(
    Bars3DChangeBitField *self,
    bool value) {
  self->floorChanged = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  the QMetaType of Bars3DChangeBitField, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Bars3DChangeBitField() {
  return new QMetaType(QMetaType::fromType<Bars3DChangeBitField>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
