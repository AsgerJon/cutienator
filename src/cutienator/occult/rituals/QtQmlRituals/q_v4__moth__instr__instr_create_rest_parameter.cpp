//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_CreateRestParameter::~instr_CreateRestParameter()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr25instr_CreateRestParameterD1Ev(
    QV4::Moth::Instr::instr_CreateRestParameter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_CreateRestParameter::instr_CreateRestParameter()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CreateRestParameter *ritual_ZN3QV44Moth5Instr25instr_CreateRestParameterC1Ev() {
  return new QV4::Moth::Instr::instr_CreateRestParameter();
}

//  QV4::Moth::Instr::instr_CreateRestParameter::instr_CreateRestParameter(co
//      nst QV4::Moth::Instr::instr_CreateRestParameter &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CreateRestParameter *ritual_ZN3QV44Moth5Instr25instr_CreateRestParameterC1ERKS2_(
    const QV4::Moth::Instr::instr_CreateRestParameter *other) {
  return new QV4::Moth::Instr::instr_CreateRestParameter(*other);
}

//  reads the data member int
//      QV4::Moth::Instr::instr_CreateRestParameter::argIndex
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr25instr_CreateRestParameter8argIndex(
    QV4::Moth::Instr::instr_CreateRestParameter *self) {
  return self->argIndex;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_CreateRestParameter::argIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr25instr_CreateRestParameter8argIndex(
    QV4::Moth::Instr::instr_CreateRestParameter *self,
    int value) {
  self->argIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::Instr::instr_CreateRestParameter, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_Instr_instr_CreateRestParameter() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::Instr::instr_CreateRestParameter>());
}
