//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQLogValueAxis::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16CppQLogValueAxis20qt_qmlMarker_foreignEv(
    CppQLogValueAxis *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQLogValueAxis::~CppQLogValueAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN16CppQLogValueAxisD1Ev(CppQLogValueAxis *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CppQLogValueAxis::CppQLogValueAxis()
extern "C" Q_DECL_EXPORT
CppQLogValueAxis *ritual_ZN16CppQLogValueAxisC1Ev() {
  return new CppQLogValueAxis();
}

//  CppQLogValueAxis::CppQLogValueAxis(const CppQLogValueAxis &other)
extern "C" Q_DECL_EXPORT
CppQLogValueAxis *ritual_ZN16CppQLogValueAxisC1ERKS_(
    const CppQLogValueAxis *other) {
  return new CppQLogValueAxis(*other);
}
