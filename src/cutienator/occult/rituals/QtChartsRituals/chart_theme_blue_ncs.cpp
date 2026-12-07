//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartthemebluencs_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/chartthemebluencs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ChartThemeBlueNcs::ChartThemeBlueNcs()
extern "C" Q_DECL_EXPORT
ChartThemeBlueNcs *ritual_ZN17ChartThemeBlueNcsC1Ev() {
  return new ChartThemeBlueNcs();
}

//  ChartThemeBlueNcs::~ChartThemeBlueNcs()
extern "C" Q_DECL_EXPORT
void ritual_ZN17ChartThemeBlueNcsD1Ev(ChartThemeBlueNcs *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ChartThemeBlueNcs::ChartThemeBlueNcs(const ChartThemeBlueNcs &other)
extern "C" Q_DECL_EXPORT
ChartThemeBlueNcs *ritual_ZN17ChartThemeBlueNcsC1ERKS_(
    const ChartThemeBlueNcs *other) {
  return new ChartThemeBlueNcs(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ChartThemeBlueNcs, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ChartThemeBlueNcs() {
  return new QMetaType(QMetaType::fromType<ChartThemeBlueNcs>());
}
