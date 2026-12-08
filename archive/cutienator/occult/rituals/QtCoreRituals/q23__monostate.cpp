//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qexpected_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qexpected_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of q23::monostate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_q23_monostate() {
  return new QMetaType(QMetaType::fromType<q23::monostate>());
}
