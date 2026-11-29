//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQXYSeries::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN12CppQXYSeries20qt_qmlMarker_foreignEv(CppQXYSeries *self) {
  self->qt_qmlMarker_foreign();
}

//  void CppQXYSeries::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN12CppQXYSeries24qt_qmlMarker_uncreatableEv(
    CppQXYSeries *self) {
  self->qt_qmlMarker_uncreatable();
}

//  CppQXYSeries::~CppQXYSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN12CppQXYSeriesD1Ev(CppQXYSeries *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CppQXYSeries::CppQXYSeries()
extern "C" Q_DECL_EXPORT
CppQXYSeries *ritual_ZN12CppQXYSeriesC1Ev() {
  return new CppQXYSeries();
}

//  CppQXYSeries::CppQXYSeries(const CppQXYSeries &other)
extern "C" Q_DECL_EXPORT
CppQXYSeries *ritual_ZN12CppQXYSeriesC1ERKS_(const CppQXYSeries *other) {
  return new CppQXYSeries(*other);
}
