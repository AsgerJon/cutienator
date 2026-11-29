//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_Sub::~instr_Sub()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr9instr_SubD1Ev(
    QV4::Moth::Instr::instr_Sub *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_Sub::instr_Sub()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Sub *ritual_ZN3QV44Moth5Instr9instr_SubC1Ev() {
  return new QV4::Moth::Instr::instr_Sub();
}

//  QV4::Moth::Instr::instr_Sub::instr_Sub(const QV4::Moth::Instr::instr_Sub
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Sub *ritual_ZN3QV44Moth5Instr9instr_SubC1ERKS2_(
    const QV4::Moth::Instr::instr_Sub *other) {
  return new QV4::Moth::Instr::instr_Sub(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_Sub::lhs
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr9instr_Sub3lhs(
    QV4::Moth::Instr::instr_Sub *self) {
  return self->lhs;
}

//  writes the data member int QV4::Moth::Instr::instr_Sub::lhs
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9instr_Sub3lhs(
    QV4::Moth::Instr::instr_Sub *self,
    int value) {
  self->lhs = value;
}
