//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_MoveReg::~instr_MoveReg()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr13instr_MoveRegD1Ev(
    QV4::Moth::Instr::instr_MoveReg *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_MoveReg::instr_MoveReg()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_MoveReg *ritual_ZN3QV44Moth5Instr13instr_MoveRegC1Ev() {
  return new QV4::Moth::Instr::instr_MoveReg();
}

//  QV4::Moth::Instr::instr_MoveReg::instr_MoveReg(const
//      QV4::Moth::Instr::instr_MoveReg &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_MoveReg *ritual_ZN3QV44Moth5Instr13instr_MoveRegC1ERKS2_(
    const QV4::Moth::Instr::instr_MoveReg *other) {
  return new QV4::Moth::Instr::instr_MoveReg(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_MoveReg::srcReg
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr13instr_MoveReg6srcReg(
    QV4::Moth::Instr::instr_MoveReg *self) {
  return self->srcReg;
}

//  writes the data member int QV4::Moth::Instr::instr_MoveReg::srcReg
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr13instr_MoveReg6srcReg(
    QV4::Moth::Instr::instr_MoveReg *self,
    int value) {
  self->srcReg = value;
}

//  reads the data member int QV4::Moth::Instr::instr_MoveReg::destReg
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr13instr_MoveReg7destReg(
    QV4::Moth::Instr::instr_MoveReg *self) {
  return self->destReg;
}

//  writes the data member int QV4::Moth::Instr::instr_MoveReg::destReg
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr13instr_MoveReg7destReg(
    QV4::Moth::Instr::instr_MoveReg *self,
    int value) {
  self->destReg = value;
}
