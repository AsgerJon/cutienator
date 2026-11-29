//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_Resume::~instr_Resume()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr12instr_ResumeD1Ev(
    QV4::Moth::Instr::instr_Resume *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_Resume::instr_Resume()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Resume *ritual_ZN3QV44Moth5Instr12instr_ResumeC1Ev() {
  return new QV4::Moth::Instr::instr_Resume();
}

//  QV4::Moth::Instr::instr_Resume::instr_Resume(const
//      QV4::Moth::Instr::instr_Resume &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Resume *ritual_ZN3QV44Moth5Instr12instr_ResumeC1ERKS2_(
    const QV4::Moth::Instr::instr_Resume *other) {
  return new QV4::Moth::Instr::instr_Resume(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_Resume::offset
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr12instr_Resume6offset(
    QV4::Moth::Instr::instr_Resume *self) {
  return self->offset;
}

//  writes the data member int QV4::Moth::Instr::instr_Resume::offset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr12instr_Resume6offset(
    QV4::Moth::Instr::instr_Resume *self,
    int value) {
  self->offset = value;
}
