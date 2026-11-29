//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_CmpIn::~instr_CmpIn()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr11instr_CmpInD1Ev(
    QV4::Moth::Instr::instr_CmpIn *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_CmpIn::instr_CmpIn()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpIn *ritual_ZN3QV44Moth5Instr11instr_CmpInC1Ev() {
  return new QV4::Moth::Instr::instr_CmpIn();
}

//  QV4::Moth::Instr::instr_CmpIn::instr_CmpIn(const
//      QV4::Moth::Instr::instr_CmpIn &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpIn *ritual_ZN3QV44Moth5Instr11instr_CmpInC1ERKS2_(
    const QV4::Moth::Instr::instr_CmpIn *other) {
  return new QV4::Moth::Instr::instr_CmpIn(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_CmpIn::lhs
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr11instr_CmpIn3lhs(
    QV4::Moth::Instr::instr_CmpIn *self) {
  return self->lhs;
}

//  writes the data member int QV4::Moth::Instr::instr_CmpIn::lhs
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr11instr_CmpIn3lhs(
    QV4::Moth::Instr::instr_CmpIn *self,
    int value) {
  self->lhs = value;
}
