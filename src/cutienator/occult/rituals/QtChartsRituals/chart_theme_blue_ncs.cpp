//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartthemebluencs_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/chartthemebluencs_p.h>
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
