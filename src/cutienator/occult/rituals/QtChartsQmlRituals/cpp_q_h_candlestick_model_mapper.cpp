//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQHCandlestickModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN27CppQHCandlestickModelMapper20qt_qmlMarker_foreignEv(
    CppQHCandlestickModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQHCandlestickModelMapper::~CppQHCandlestickModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN27CppQHCandlestickModelMapperD1Ev(
    CppQHCandlestickModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)

//  CppQHCandlestickModelMapper::CppQHCandlestickModelMapper()
extern "C" Q_DECL_EXPORT
CppQHCandlestickModelMapper *ritual_ZN27CppQHCandlestickModelMapperC1Ev() {
  return new CppQHCandlestickModelMapper();
}

//  CppQHCandlestickModelMapper::CppQHCandlestickModelMapper(const
//      CppQHCandlestickModelMapper &other)
extern "C" Q_DECL_EXPORT
CppQHCandlestickModelMapper *ritual_ZN27CppQHCandlestickModelMapperC1ERKS_(
    const CppQHCandlestickModelMapper *other) {
  return new CppQHCandlestickModelMapper(*other);
}

#endif  // QT_CONFIG(charts_candlestick_chart)
