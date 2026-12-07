//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartthemebluecerulean_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/chartthemebluecerulean_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ChartThemeBlueCerulean::ChartThemeBlueCerulean()
extern "C" Q_DECL_EXPORT
ChartThemeBlueCerulean *ritual_ZN22ChartThemeBlueCeruleanC1Ev() {
  return new ChartThemeBlueCerulean();
}

//  ChartThemeBlueCerulean::~ChartThemeBlueCerulean()
extern "C" Q_DECL_EXPORT
void ritual_ZN22ChartThemeBlueCeruleanD1Ev(ChartThemeBlueCerulean *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ChartThemeBlueCerulean::ChartThemeBlueCerulean(const
//      ChartThemeBlueCerulean &other)
extern "C" Q_DECL_EXPORT
ChartThemeBlueCerulean *ritual_ZN22ChartThemeBlueCeruleanC1ERKS_(
    const ChartThemeBlueCerulean *other) {
  return new ChartThemeBlueCerulean(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ChartThemeBlueCerulean, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ChartThemeBlueCerulean() {
  return new QMetaType(QMetaType::fromType<ChartThemeBlueCerulean>());
}
