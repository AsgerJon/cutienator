//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_ConvertThisToObject::~instr_ConvertThisToObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr25instr_ConvertThisToObjectD1Ev(
    QV4::Moth::Instr::instr_ConvertThisToObject *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_ConvertThisToObject::instr_ConvertThisToObject()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ConvertThisToObject *ritual_ZN3QV44Moth5Instr25instr_ConvertThisToObjectC1Ev() {
  return new QV4::Moth::Instr::instr_ConvertThisToObject();
}

//  QV4::Moth::Instr::instr_ConvertThisToObject::instr_ConvertThisToObject(co
//      nst QV4::Moth::Instr::instr_ConvertThisToObject &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ConvertThisToObject *ritual_ZN3QV44Moth5Instr25instr_ConvertThisToObjectC1ERKS2_(
    const QV4::Moth::Instr::instr_ConvertThisToObject *other) {
  return new QV4::Moth::Instr::instr_ConvertThisToObject(*other);
}
