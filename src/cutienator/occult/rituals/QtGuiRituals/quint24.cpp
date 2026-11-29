//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  quint24::quint24()
extern "C" Q_DECL_EXPORT
quint24 *ritual_ZN7quint24C1Ev() {
  return new quint24();
}

//  quint24::quint24(uint value)
extern "C" Q_DECL_EXPORT
quint24 *ritual_ZN7quint24C1Ej(uint value) {
  return new quint24(value);
}

//  uint quint24::operator unsigned int() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK7quint24cvjEv(const quint24 *self) {
  return self->operator uint();
}

//  quint24::~quint24()
extern "C" Q_DECL_EXPORT
void ritual_ZN7quint24D1Ev(quint24 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  quint24::quint24(const quint24 &other)
extern "C" Q_DECL_EXPORT
quint24 *ritual_ZN7quint24C1ERKS_(const quint24 *other) {
  return new quint24(*other);
}
