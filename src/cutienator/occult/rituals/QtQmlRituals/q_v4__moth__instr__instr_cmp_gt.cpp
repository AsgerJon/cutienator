//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_CmpGt::~instr_CmpGt()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr11instr_CmpGtD1Ev(
    QV4::Moth::Instr::instr_CmpGt *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_CmpGt::instr_CmpGt()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpGt *ritual_ZN3QV44Moth5Instr11instr_CmpGtC1Ev() {
  return new QV4::Moth::Instr::instr_CmpGt();
}

//  QV4::Moth::Instr::instr_CmpGt::instr_CmpGt(const
//      QV4::Moth::Instr::instr_CmpGt &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpGt *ritual_ZN3QV44Moth5Instr11instr_CmpGtC1ERKS2_(
    const QV4::Moth::Instr::instr_CmpGt *other) {
  return new QV4::Moth::Instr::instr_CmpGt(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_CmpGt::lhs
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr11instr_CmpGt3lhs(
    QV4::Moth::Instr::instr_CmpGt *self) {
  return self->lhs;
}

//  writes the data member int QV4::Moth::Instr::instr_CmpGt::lhs
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr11instr_CmpGt3lhs(
    QV4::Moth::Instr::instr_CmpGt *self,
    int value) {
  self->lhs = value;
}
