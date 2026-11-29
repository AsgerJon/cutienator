//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQAbstractSeries::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQAbstractSeries20qt_qmlMarker_foreignEv(
    CppQAbstractSeries *self) {
  self->qt_qmlMarker_foreign();
}

//  void CppQAbstractSeries::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQAbstractSeries24qt_qmlMarker_uncreatableEv(
    CppQAbstractSeries *self) {
  self->qt_qmlMarker_uncreatable();
}

//  CppQAbstractSeries::~CppQAbstractSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQAbstractSeriesD1Ev(CppQAbstractSeries *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CppQAbstractSeries::CppQAbstractSeries()
extern "C" Q_DECL_EXPORT
CppQAbstractSeries *ritual_ZN18CppQAbstractSeriesC1Ev() {
  return new CppQAbstractSeries();
}

//  CppQAbstractSeries::CppQAbstractSeries(const CppQAbstractSeries &other)
extern "C" Q_DECL_EXPORT
CppQAbstractSeries *ritual_ZN18CppQAbstractSeriesC1ERKS_(
    const CppQAbstractSeries *other) {
  return new CppQAbstractSeries(*other);
}
