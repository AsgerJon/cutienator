//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_CheckException::~instr_CheckException()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr20instr_CheckExceptionD1Ev(
    QV4::Moth::Instr::instr_CheckException *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_CheckException::instr_CheckException()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CheckException *ritual_ZN3QV44Moth5Instr20instr_CheckExceptionC1Ev() {
  return new QV4::Moth::Instr::instr_CheckException();
}

//  QV4::Moth::Instr::instr_CheckException::instr_CheckException(const
//      QV4::Moth::Instr::instr_CheckException &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CheckException *ritual_ZN3QV44Moth5Instr20instr_CheckExceptionC1ERKS2_(
    const QV4::Moth::Instr::instr_CheckException *other) {
  return new QV4::Moth::Instr::instr_CheckException(*other);
}
