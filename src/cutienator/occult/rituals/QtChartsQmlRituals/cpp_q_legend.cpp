//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQLegend::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN10CppQLegend20qt_qmlMarker_foreignEv(CppQLegend *self) {
  self->qt_qmlMarker_foreign();
}

//  void CppQLegend::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN10CppQLegend24qt_qmlMarker_uncreatableEv(CppQLegend *self) {
  self->qt_qmlMarker_uncreatable();
}

//  CppQLegend::~CppQLegend()
extern "C" Q_DECL_EXPORT
void ritual_ZN10CppQLegendD1Ev(CppQLegend *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CppQLegend::CppQLegend()
extern "C" Q_DECL_EXPORT
CppQLegend *ritual_ZN10CppQLegendC1Ev() {
  return new CppQLegend();
}

//  CppQLegend::CppQLegend(const CppQLegend &other)
extern "C" Q_DECL_EXPORT
CppQLegend *ritual_ZN10CppQLegendC1ERKS_(const CppQLegend *other) {
  return new CppQLegend(*other);
}
