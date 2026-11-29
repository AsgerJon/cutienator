//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartthemehighcontrast_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/chartthemehighcontrast_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ChartThemeHighContrast::ChartThemeHighContrast()
extern "C" Q_DECL_EXPORT
ChartThemeHighContrast *ritual_ZN22ChartThemeHighContrastC1Ev() {
  return new ChartThemeHighContrast();
}

//  ChartThemeHighContrast::~ChartThemeHighContrast()
extern "C" Q_DECL_EXPORT
void ritual_ZN22ChartThemeHighContrastD1Ev(ChartThemeHighContrast *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ChartThemeHighContrast::ChartThemeHighContrast(const
//      ChartThemeHighContrast &other)
extern "C" Q_DECL_EXPORT
ChartThemeHighContrast *ritual_ZN22ChartThemeHighContrastC1ERKS_(
    const ChartThemeHighContrast *other) {
  return new ChartThemeHighContrast(*other);
}
