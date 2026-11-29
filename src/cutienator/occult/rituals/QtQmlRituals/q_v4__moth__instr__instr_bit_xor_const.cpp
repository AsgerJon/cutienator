//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_BitXorConst::~instr_BitXorConst()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr17instr_BitXorConstD1Ev(
    QV4::Moth::Instr::instr_BitXorConst *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_BitXorConst::instr_BitXorConst()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_BitXorConst *ritual_ZN3QV44Moth5Instr17instr_BitXorConstC1Ev() {
  return new QV4::Moth::Instr::instr_BitXorConst();
}

//  QV4::Moth::Instr::instr_BitXorConst::instr_BitXorConst(const
//      QV4::Moth::Instr::instr_BitXorConst &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_BitXorConst *ritual_ZN3QV44Moth5Instr17instr_BitXorConstC1ERKS2_(
    const QV4::Moth::Instr::instr_BitXorConst *other) {
  return new QV4::Moth::Instr::instr_BitXorConst(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_BitXorConst::rhs
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr17instr_BitXorConst3rhs(
    QV4::Moth::Instr::instr_BitXorConst *self) {
  return self->rhs;
}

//  writes the data member int QV4::Moth::Instr::instr_BitXorConst::rhs
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17instr_BitXorConst3rhs(
    QV4::Moth::Instr::instr_BitXorConst *self,
    int value) {
  self->rhs = value;
}
