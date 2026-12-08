//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartthemedark_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/chartthemedark_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ChartThemeDark::ChartThemeDark()
extern "C" Q_DECL_EXPORT
ChartThemeDark *ritual_ZN14ChartThemeDarkC1Ev() {
  return new ChartThemeDark();
}

//  ChartThemeDark::~ChartThemeDark()
extern "C" Q_DECL_EXPORT
void ritual_ZN14ChartThemeDarkD1Ev(ChartThemeDark *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ChartThemeDark::ChartThemeDark(const ChartThemeDark &other)
extern "C" Q_DECL_EXPORT
ChartThemeDark *ritual_ZN14ChartThemeDarkC1ERKS_(
    const ChartThemeDark *other) {
  return new ChartThemeDark(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ChartThemeDark, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ChartThemeDark() {
  return new QMetaType(QMetaType::fromType<ChartThemeDark>());
}
