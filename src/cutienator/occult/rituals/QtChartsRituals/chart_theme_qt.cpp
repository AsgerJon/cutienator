//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartthemeqt_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/chartthemeqt_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ChartThemeQt::ChartThemeQt()
extern "C" Q_DECL_EXPORT
ChartThemeQt *ritual_ZN12ChartThemeQtC1Ev() {
  return new ChartThemeQt();
}

//  ChartThemeQt::~ChartThemeQt()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartThemeQtD1Ev(ChartThemeQt *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ChartThemeQt::ChartThemeQt(const ChartThemeQt &other)
extern "C" Q_DECL_EXPORT
ChartThemeQt *ritual_ZN12ChartThemeQtC1ERKS_(const ChartThemeQt *other) {
  return new ChartThemeQt(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ChartThemeQt, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ChartThemeQt() {
  return new QMetaType(QMetaType::fromType<ChartThemeQt>());
}
