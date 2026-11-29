//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartthemebrownsand_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/chartthemebrownsand_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ChartThemeBrownSand::ChartThemeBrownSand()
extern "C" Q_DECL_EXPORT
ChartThemeBrownSand *ritual_ZN19ChartThemeBrownSandC1Ev() {
  return new ChartThemeBrownSand();
}

//  ChartThemeBrownSand::~ChartThemeBrownSand()
extern "C" Q_DECL_EXPORT
void ritual_ZN19ChartThemeBrownSandD1Ev(ChartThemeBrownSand *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ChartThemeBrownSand::ChartThemeBrownSand(const ChartThemeBrownSand
//      &other)
extern "C" Q_DECL_EXPORT
ChartThemeBrownSand *ritual_ZN19ChartThemeBrownSandC1ERKS_(
    const ChartThemeBrownSand *other) {
  return new ChartThemeBrownSand(*other);
}
