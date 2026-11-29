//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void CppQGraphicsLayout::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQGraphicsLayout20qt_qmlMarker_foreignEv(
    CppQGraphicsLayout *self) {
  self->qt_qmlMarker_foreign();
}

//  CppQGraphicsLayout::~CppQGraphicsLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CppQGraphicsLayoutD1Ev(CppQGraphicsLayout *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CppQGraphicsLayout::CppQGraphicsLayout()
extern "C" Q_DECL_EXPORT
CppQGraphicsLayout *ritual_ZN18CppQGraphicsLayoutC1Ev() {
  return new CppQGraphicsLayout();
}

//  CppQGraphicsLayout::CppQGraphicsLayout(const CppQGraphicsLayout &other)
extern "C" Q_DECL_EXPORT
CppQGraphicsLayout *ritual_ZN18CppQGraphicsLayoutC1ERKS_(
    const CppQGraphicsLayout *other) {
  return new CppQGraphicsLayout(*other);
}
