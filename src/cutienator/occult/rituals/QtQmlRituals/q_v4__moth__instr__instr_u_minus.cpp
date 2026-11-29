//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_UMinus::~instr_UMinus()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr12instr_UMinusD1Ev(
    QV4::Moth::Instr::instr_UMinus *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_UMinus::instr_UMinus()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UMinus *ritual_ZN3QV44Moth5Instr12instr_UMinusC1Ev() {
  return new QV4::Moth::Instr::instr_UMinus();
}

//  QV4::Moth::Instr::instr_UMinus::instr_UMinus(const
//      QV4::Moth::Instr::instr_UMinus &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UMinus *ritual_ZN3QV44Moth5Instr12instr_UMinusC1ERKS2_(
    const QV4::Moth::Instr::instr_UMinus *other) {
  return new QV4::Moth::Instr::instr_UMinus(*other);
}
