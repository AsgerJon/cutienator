//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_TailCall::~instr_TailCall()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr14instr_TailCallD1Ev(
    QV4::Moth::Instr::instr_TailCall *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_TailCall::instr_TailCall()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_TailCall *ritual_ZN3QV44Moth5Instr14instr_TailCallC1Ev() {
  return new QV4::Moth::Instr::instr_TailCall();
}

//  QV4::Moth::Instr::instr_TailCall::instr_TailCall(const
//      QV4::Moth::Instr::instr_TailCall &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_TailCall *ritual_ZN3QV44Moth5Instr14instr_TailCallC1ERKS2_(
    const QV4::Moth::Instr::instr_TailCall *other) {
  return new QV4::Moth::Instr::instr_TailCall(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_TailCall::func
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr14instr_TailCall4func(
    QV4::Moth::Instr::instr_TailCall *self) {
  return self->func;
}

//  writes the data member int QV4::Moth::Instr::instr_TailCall::func
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr14instr_TailCall4func(
    QV4::Moth::Instr::instr_TailCall *self,
    int value) {
  self->func = value;
}

//  reads the data member int QV4::Moth::Instr::instr_TailCall::thisObject
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr14instr_TailCall10thisObject(
    QV4::Moth::Instr::instr_TailCall *self) {
  return self->thisObject;
}

//  writes the data member int QV4::Moth::Instr::instr_TailCall::thisObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr14instr_TailCall10thisObject(
    QV4::Moth::Instr::instr_TailCall *self,
    int value) {
  self->thisObject = value;
}

//  reads the data member int QV4::Moth::Instr::instr_TailCall::argc
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr14instr_TailCall4argc(
    QV4::Moth::Instr::instr_TailCall *self) {
  return self->argc;
}

//  writes the data member int QV4::Moth::Instr::instr_TailCall::argc
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr14instr_TailCall4argc(
    QV4::Moth::Instr::instr_TailCall *self,
    int value) {
  self->argc = value;
}

//  reads the data member int QV4::Moth::Instr::instr_TailCall::argv
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr14instr_TailCall4argv(
    QV4::Moth::Instr::instr_TailCall *self) {
  return self->argv;
}

//  writes the data member int QV4::Moth::Instr::instr_TailCall::argv
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr14instr_TailCall4argv(
    QV4::Moth::Instr::instr_TailCall *self,
    int value) {
  self->argv = value;
}
