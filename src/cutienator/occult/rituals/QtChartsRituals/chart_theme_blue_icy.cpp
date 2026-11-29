//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartthemeblueicy_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/chartthemeblueicy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ChartThemeBlueIcy::ChartThemeBlueIcy()
extern "C" Q_DECL_EXPORT
ChartThemeBlueIcy *ritual_ZN17ChartThemeBlueIcyC1Ev() {
  return new ChartThemeBlueIcy();
}

//  ChartThemeBlueIcy::~ChartThemeBlueIcy()
extern "C" Q_DECL_EXPORT
void ritual_ZN17ChartThemeBlueIcyD1Ev(ChartThemeBlueIcy *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ChartThemeBlueIcy::ChartThemeBlueIcy(const ChartThemeBlueIcy &other)
extern "C" Q_DECL_EXPORT
ChartThemeBlueIcy *ritual_ZN17ChartThemeBlueIcyC1ERKS_(
    const ChartThemeBlueIcy *other) {
  return new ChartThemeBlueIcy(*other);
}
