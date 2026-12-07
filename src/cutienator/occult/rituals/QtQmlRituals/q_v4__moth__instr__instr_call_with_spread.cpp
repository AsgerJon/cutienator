//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_CallWithSpread::~instr_CallWithSpread()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr20instr_CallWithSpreadD1Ev(
    QV4::Moth::Instr::instr_CallWithSpread *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_CallWithSpread::instr_CallWithSpread()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallWithSpread *ritual_ZN3QV44Moth5Instr20instr_CallWithSpreadC1Ev() {
  return new QV4::Moth::Instr::instr_CallWithSpread();
}

//  QV4::Moth::Instr::instr_CallWithSpread::instr_CallWithSpread(const
//      QV4::Moth::Instr::instr_CallWithSpread &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallWithSpread *ritual_ZN3QV44Moth5Instr20instr_CallWithSpreadC1ERKS2_(
    const QV4::Moth::Instr::instr_CallWithSpread *other) {
  return new QV4::Moth::Instr::instr_CallWithSpread(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_CallWithSpread::func
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr20instr_CallWithSpread4func(
    QV4::Moth::Instr::instr_CallWithSpread *self) {
  return self->func;
}

//  writes the data member int QV4::Moth::Instr::instr_CallWithSpread::func
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr20instr_CallWithSpread4func(
    QV4::Moth::Instr::instr_CallWithSpread *self,
    int value) {
  self->func = value;
}

//  reads the data member int
//      QV4::Moth::Instr::instr_CallWithSpread::thisObject
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr20instr_CallWithSpread10thisObject(
    QV4::Moth::Instr::instr_CallWithSpread *self) {
  return self->thisObject;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_CallWithSpread::thisObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr20instr_CallWithSpread10thisObject(
    QV4::Moth::Instr::instr_CallWithSpread *self,
    int value) {
  self->thisObject = value;
}

//  reads the data member int QV4::Moth::Instr::instr_CallWithSpread::argc
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr20instr_CallWithSpread4argc(
    QV4::Moth::Instr::instr_CallWithSpread *self) {
  return self->argc;
}

//  writes the data member int QV4::Moth::Instr::instr_CallWithSpread::argc
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr20instr_CallWithSpread4argc(
    QV4::Moth::Instr::instr_CallWithSpread *self,
    int value) {
  self->argc = value;
}

//  reads the data member int QV4::Moth::Instr::instr_CallWithSpread::argv
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr20instr_CallWithSpread4argv(
    QV4::Moth::Instr::instr_CallWithSpread *self) {
  return self->argv;
}

//  writes the data member int QV4::Moth::Instr::instr_CallWithSpread::argv
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr20instr_CallWithSpread4argv(
    QV4::Moth::Instr::instr_CallWithSpread *self,
    int value) {
  self->argv = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::Instr::instr_CallWithSpread, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_Instr_instr_CallWithSpread() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::Instr::instr_CallWithSpread>());
}
