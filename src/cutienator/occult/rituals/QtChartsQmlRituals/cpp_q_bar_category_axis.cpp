//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_bar_chart)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQBarCategoryAxis::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19CppQBarCategoryAxis20qt_qmlMarker_foreignEv(
    CppQBarCategoryAxis *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQBarCategoryAxis::~CppQBarCategoryAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN19CppQBarCategoryAxisD1Ev(CppQBarCategoryAxis *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_bar_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_bar_chart)

//  CppQBarCategoryAxis::CppQBarCategoryAxis()
extern "C" Q_DECL_EXPORT
CppQBarCategoryAxis *ritual_ZN19CppQBarCategoryAxisC1Ev() {
  return new CppQBarCategoryAxis();
}

//  CppQBarCategoryAxis::CppQBarCategoryAxis(const CppQBarCategoryAxis
//      &other)
extern "C" Q_DECL_EXPORT
CppQBarCategoryAxis *ritual_ZN19CppQBarCategoryAxisC1ERKS_(
    const CppQBarCategoryAxis *other) {
  return new CppQBarCategoryAxis(*other);
}

#endif  // QT_CONFIG(charts_bar_chart)
