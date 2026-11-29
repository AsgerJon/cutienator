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

//  void CppQVCandlestickModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN27CppQVCandlestickModelMapper20qt_qmlMarker_foreignEv(
    CppQVCandlestickModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQVCandlestickModelMapper::~CppQVCandlestickModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN27CppQVCandlestickModelMapperD1Ev(
    CppQVCandlestickModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)

//  CppQVCandlestickModelMapper::CppQVCandlestickModelMapper()
extern "C" Q_DECL_EXPORT
CppQVCandlestickModelMapper *ritual_ZN27CppQVCandlestickModelMapperC1Ev() {
  return new CppQVCandlestickModelMapper();
}

//  CppQVCandlestickModelMapper::CppQVCandlestickModelMapper(const
//      CppQVCandlestickModelMapper &other)
extern "C" Q_DECL_EXPORT
CppQVCandlestickModelMapper *ritual_ZN27CppQVCandlestickModelMapperC1ERKS_(
    const CppQVCandlestickModelMapper *other) {
  return new CppQVCandlestickModelMapper(*other);
}

#endif  // QT_CONFIG(charts_candlestick_chart)
