//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_CallProperty::~instr_CallProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr18instr_CallPropertyD1Ev(
    QV4::Moth::Instr::instr_CallProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_CallProperty::instr_CallProperty()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallProperty *ritual_ZN3QV44Moth5Instr18instr_CallPropertyC1Ev() {
  return new QV4::Moth::Instr::instr_CallProperty();
}

//  QV4::Moth::Instr::instr_CallProperty::instr_CallProperty(const
//      QV4::Moth::Instr::instr_CallProperty &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallProperty *ritual_ZN3QV44Moth5Instr18instr_CallPropertyC1ERKS2_(
    const QV4::Moth::Instr::instr_CallProperty *other) {
  return new QV4::Moth::Instr::instr_CallProperty(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_CallProperty::name
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr18instr_CallProperty4name(
    QV4::Moth::Instr::instr_CallProperty *self) {
  return self->name;
}

//  writes the data member int QV4::Moth::Instr::instr_CallProperty::name
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr18instr_CallProperty4name(
    QV4::Moth::Instr::instr_CallProperty *self,
    int value) {
  self->name = value;
}

//  reads the data member int QV4::Moth::Instr::instr_CallProperty::base
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr18instr_CallProperty4base(
    QV4::Moth::Instr::instr_CallProperty *self) {
  return self->base;
}

//  writes the data member int QV4::Moth::Instr::instr_CallProperty::base
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr18instr_CallProperty4base(
    QV4::Moth::Instr::instr_CallProperty *self,
    int value) {
  self->base = value;
}

//  reads the data member int QV4::Moth::Instr::instr_CallProperty::argc
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr18instr_CallProperty4argc(
    QV4::Moth::Instr::instr_CallProperty *self) {
  return self->argc;
}

//  writes the data member int QV4::Moth::Instr::instr_CallProperty::argc
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr18instr_CallProperty4argc(
    QV4::Moth::Instr::instr_CallProperty *self,
    int value) {
  self->argc = value;
}

//  reads the data member int QV4::Moth::Instr::instr_CallProperty::argv
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr18instr_CallProperty4argv(
    QV4::Moth::Instr::instr_CallProperty *self) {
  return self->argv;
}

//  writes the data member int QV4::Moth::Instr::instr_CallProperty::argv
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr18instr_CallProperty4argv(
    QV4::Moth::Instr::instr_CallProperty *self,
    int value) {
  self->argv = value;
}
