//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartthemehighcontrast_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/chartthemehighcontrast_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ChartThemeHighContrast, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ChartThemeHighContrast() {
  return new QMetaType(QMetaType::fromType<ChartThemeHighContrast>());
}
