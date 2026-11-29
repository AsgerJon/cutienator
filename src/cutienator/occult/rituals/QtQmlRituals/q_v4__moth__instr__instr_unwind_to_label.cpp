//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_UnwindToLabel::~instr_UnwindToLabel()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr19instr_UnwindToLabelD1Ev(
    QV4::Moth::Instr::instr_UnwindToLabel *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_UnwindToLabel::instr_UnwindToLabel()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UnwindToLabel *ritual_ZN3QV44Moth5Instr19instr_UnwindToLabelC1Ev() {
  return new QV4::Moth::Instr::instr_UnwindToLabel();
}

//  QV4::Moth::Instr::instr_UnwindToLabel::instr_UnwindToLabel(const
//      QV4::Moth::Instr::instr_UnwindToLabel &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UnwindToLabel *ritual_ZN3QV44Moth5Instr19instr_UnwindToLabelC1ERKS2_(
    const QV4::Moth::Instr::instr_UnwindToLabel *other) {
  return new QV4::Moth::Instr::instr_UnwindToLabel(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_UnwindToLabel::level
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr19instr_UnwindToLabel5level(
    QV4::Moth::Instr::instr_UnwindToLabel *self) {
  return self->level;
}

//  writes the data member int QV4::Moth::Instr::instr_UnwindToLabel::level
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr19instr_UnwindToLabel5level(
    QV4::Moth::Instr::instr_UnwindToLabel *self,
    int value) {
  self->level = value;
}

//  reads the data member int QV4::Moth::Instr::instr_UnwindToLabel::offset
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr19instr_UnwindToLabel6offset(
    QV4::Moth::Instr::instr_UnwindToLabel *self) {
  return self->offset;
}

//  writes the data member int QV4::Moth::Instr::instr_UnwindToLabel::offset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr19instr_UnwindToLabel6offset(
    QV4::Moth::Instr::instr_UnwindToLabel *self,
    int value) {
  self->offset = value;
}
