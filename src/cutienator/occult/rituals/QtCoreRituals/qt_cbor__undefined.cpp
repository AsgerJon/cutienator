//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qcborvalue_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qcborvalue_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtCbor::Undefined::~Undefined()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QtCbor9UndefinedD1Ev(QtCbor::Undefined *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtCbor::Undefined::Undefined()
extern "C" Q_DECL_EXPORT
QtCbor::Undefined *ritual_ZN6QtCbor9UndefinedC1Ev() {
  return new QtCbor::Undefined();
}

//  QtCbor::Undefined::Undefined(const QtCbor::Undefined &other)
extern "C" Q_DECL_EXPORT
QtCbor::Undefined *ritual_ZN6QtCbor9UndefinedC1ERKS0_(
    const QtCbor::Undefined *other) {
  return new QtCbor::Undefined(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtCbor::Undefined, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtCbor_Undefined() {
  return new QMetaType(QMetaType::fromType<QtCbor::Undefined>());
}
