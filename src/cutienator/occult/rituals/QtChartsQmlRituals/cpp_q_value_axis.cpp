//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQValueAxis::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN13CppQValueAxis20qt_qmlMarker_foreignEv(CppQValueAxis *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQValueAxis::~CppQValueAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN13CppQValueAxisD1Ev(CppQValueAxis *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CppQValueAxis::CppQValueAxis()
extern "C" Q_DECL_EXPORT
CppQValueAxis *ritual_ZN13CppQValueAxisC1Ev() {
  return new CppQValueAxis();
}

//  CppQValueAxis::CppQValueAxis(const CppQValueAxis &other)
extern "C" Q_DECL_EXPORT
CppQValueAxis *ritual_ZN13CppQValueAxisC1ERKS_(const CppQValueAxis *other) {
  return new CppQValueAxis(*other);
}
