//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_ConstructWithSpread::~instr_ConstructWithSpread()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr25instr_ConstructWithSpreadD1Ev(
    QV4::Moth::Instr::instr_ConstructWithSpread *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_ConstructWithSpread::instr_ConstructWithSpread()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ConstructWithSpread *ritual_ZN3QV44Moth5Instr25instr_ConstructWithSpreadC1Ev() {
  return new QV4::Moth::Instr::instr_ConstructWithSpread();
}

//  QV4::Moth::Instr::instr_ConstructWithSpread::instr_ConstructWithSpread(co
//      nst QV4::Moth::Instr::instr_ConstructWithSpread &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ConstructWithSpread *ritual_ZN3QV44Moth5Instr25instr_ConstructWithSpreadC1ERKS2_(
    const QV4::Moth::Instr::instr_ConstructWithSpread *other) {
  return new QV4::Moth::Instr::instr_ConstructWithSpread(*other);
}

//  reads the data member int
//      QV4::Moth::Instr::instr_ConstructWithSpread::func
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr25instr_ConstructWithSpread4func(
    QV4::Moth::Instr::instr_ConstructWithSpread *self) {
  return self->func;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_ConstructWithSpread::func
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr25instr_ConstructWithSpread4func(
    QV4::Moth::Instr::instr_ConstructWithSpread *self,
    int value) {
  self->func = value;
}

//  reads the data member int
//      QV4::Moth::Instr::instr_ConstructWithSpread::argc
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr25instr_ConstructWithSpread4argc(
    QV4::Moth::Instr::instr_ConstructWithSpread *self) {
  return self->argc;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_ConstructWithSpread::argc
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr25instr_ConstructWithSpread4argc(
    QV4::Moth::Instr::instr_ConstructWithSpread *self,
    int value) {
  self->argc = value;
}

//  reads the data member int
//      QV4::Moth::Instr::instr_ConstructWithSpread::argv
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr25instr_ConstructWithSpread4argv(
    QV4::Moth::Instr::instr_ConstructWithSpread *self) {
  return self->argv;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_ConstructWithSpread::argv
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr25instr_ConstructWithSpread4argv(
    QV4::Moth::Instr::instr_ConstructWithSpread *self,
    int value) {
  self->argv = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::Instr::instr_ConstructWithSpread, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_Instr_instr_ConstructWithSpread() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::Instr::instr_ConstructWithSpread>());
}
