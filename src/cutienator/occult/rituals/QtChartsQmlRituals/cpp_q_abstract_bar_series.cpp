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

//  void CppQAbstractBarSeries::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21CppQAbstractBarSeries20qt_qmlMarker_foreignEv(
    CppQAbstractBarSeries *self) {
  self->qt_qmlMarker_foreign();
}

//  void CppQAbstractBarSeries::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN21CppQAbstractBarSeries24qt_qmlMarker_uncreatableEv(
    CppQAbstractBarSeries *self) {
  self->qt_qmlMarker_uncreatable();
}

//  CppQAbstractBarSeries::~CppQAbstractBarSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN21CppQAbstractBarSeriesD1Ev(CppQAbstractBarSeries *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_bar_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_bar_chart)

//  CppQAbstractBarSeries::CppQAbstractBarSeries()
extern "C" Q_DECL_EXPORT
CppQAbstractBarSeries *ritual_ZN21CppQAbstractBarSeriesC1Ev() {
  return new CppQAbstractBarSeries();
}

//  CppQAbstractBarSeries::CppQAbstractBarSeries(const CppQAbstractBarSeries
//      &other)
extern "C" Q_DECL_EXPORT
CppQAbstractBarSeries *ritual_ZN21CppQAbstractBarSeriesC1ERKS_(
    const CppQAbstractBarSeries *other) {
  return new CppQAbstractBarSeries(*other);
}

#endif  // QT_CONFIG(charts_bar_chart)
