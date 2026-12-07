//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartthemesystem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/chartthemesystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ChartThemeSystem::ChartThemeSystem()
extern "C" Q_DECL_EXPORT
ChartThemeSystem *ritual_ZN16ChartThemeSystemC1Ev() {
  return new ChartThemeSystem();
}

//  ChartThemeSystem::~ChartThemeSystem()
extern "C" Q_DECL_EXPORT
void ritual_ZN16ChartThemeSystemD1Ev(ChartThemeSystem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ChartThemeSystem::ChartThemeSystem(const ChartThemeSystem &other)
extern "C" Q_DECL_EXPORT
ChartThemeSystem *ritual_ZN16ChartThemeSystemC1ERKS_(
    const ChartThemeSystem *other) {
  return new ChartThemeSystem(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ChartThemeSystem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ChartThemeSystem() {
  return new QMetaType(QMetaType::fromType<ChartThemeSystem>());
}
