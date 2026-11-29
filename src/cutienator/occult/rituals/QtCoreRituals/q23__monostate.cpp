//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qexpected_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qexpected_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  q23::monostate::~monostate()
extern "C" Q_DECL_EXPORT
void ritual_ZN3q239monostateD1Ev(q23::monostate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  q23::monostate::monostate()
extern "C" Q_DECL_EXPORT
q23::monostate *ritual_ZN3q239monostateC1Ev() {
  return new q23::monostate();
}

//  q23::monostate::monostate(const q23::monostate &other)
extern "C" Q_DECL_EXPORT
q23::monostate *ritual_ZN3q239monostateC1ERKS0_(
    const q23::monostate *other) {
  return new q23::monostate(*other);
}
