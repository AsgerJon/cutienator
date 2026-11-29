//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_MoveConst::~instr_MoveConst()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr15instr_MoveConstD1Ev(
    QV4::Moth::Instr::instr_MoveConst *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_MoveConst::instr_MoveConst()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_MoveConst *ritual_ZN3QV44Moth5Instr15instr_MoveConstC1Ev() {
  return new QV4::Moth::Instr::instr_MoveConst();
}

//  QV4::Moth::Instr::instr_MoveConst::instr_MoveConst(const
//      QV4::Moth::Instr::instr_MoveConst &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_MoveConst *ritual_ZN3QV44Moth5Instr15instr_MoveConstC1ERKS2_(
    const QV4::Moth::Instr::instr_MoveConst *other) {
  return new QV4::Moth::Instr::instr_MoveConst(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_MoveConst::constIndex
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr15instr_MoveConst10constIndex(
    QV4::Moth::Instr::instr_MoveConst *self) {
  return self->constIndex;
}

//  writes the data member int QV4::Moth::Instr::instr_MoveConst::constIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr15instr_MoveConst10constIndex(
    QV4::Moth::Instr::instr_MoveConst *self,
    int value) {
  self->constIndex = value;
}

//  reads the data member int QV4::Moth::Instr::instr_MoveConst::destTemp
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr15instr_MoveConst8destTemp(
    QV4::Moth::Instr::instr_MoveConst *self) {
  return self->destTemp;
}

//  writes the data member int QV4::Moth::Instr::instr_MoveConst::destTemp
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr15instr_MoveConst8destTemp(
    QV4::Moth::Instr::instr_MoveConst *self,
    int value) {
  self->destTemp = value;
}
