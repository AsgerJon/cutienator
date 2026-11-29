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

//  void CppQCandlestickModelMapper::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26CppQCandlestickModelMapper20qt_qmlMarker_foreignEv(
    CppQCandlestickModelMapper *self) {
  self->qt_qmlMarker_foreign();
}

//  void CppQCandlestickModelMapper::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN26CppQCandlestickModelMapper24qt_qmlMarker_uncreatableEv(
    CppQCandlestickModelMapper *self) {
  self->qt_qmlMarker_uncreatable();
}

//  CppQCandlestickModelMapper::~CppQCandlestickModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN26CppQCandlestickModelMapperD1Ev(
    CppQCandlestickModelMapper *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)

//  CppQCandlestickModelMapper::CppQCandlestickModelMapper()
extern "C" Q_DECL_EXPORT
CppQCandlestickModelMapper *ritual_ZN26CppQCandlestickModelMapperC1Ev() {
  return new CppQCandlestickModelMapper();
}

//  CppQCandlestickModelMapper::CppQCandlestickModelMapper(const
//      CppQCandlestickModelMapper &other)
extern "C" Q_DECL_EXPORT
CppQCandlestickModelMapper *ritual_ZN26CppQCandlestickModelMapperC1ERKS_(
    const CppQCandlestickModelMapper *other) {
  return new CppQCandlestickModelMapper(*other);
}

#endif  // QT_CONFIG(charts_candlestick_chart)
