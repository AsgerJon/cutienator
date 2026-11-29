//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_TypeofValue::~instr_TypeofValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr17instr_TypeofValueD1Ev(
    QV4::Moth::Instr::instr_TypeofValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_TypeofValue::instr_TypeofValue()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_TypeofValue *ritual_ZN3QV44Moth5Instr17instr_TypeofValueC1Ev() {
  return new QV4::Moth::Instr::instr_TypeofValue();
}

//  QV4::Moth::Instr::instr_TypeofValue::instr_TypeofValue(const
//      QV4::Moth::Instr::instr_TypeofValue &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_TypeofValue *ritual_ZN3QV44Moth5Instr17instr_TypeofValueC1ERKS2_(
    const QV4::Moth::Instr::instr_TypeofValue *other) {
  return new QV4::Moth::Instr::instr_TypeofValue(*other);
}
