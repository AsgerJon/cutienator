//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::Instr::instr_CreateClass::~instr_CreateClass()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5Instr17instr_CreateClassD1Ev(
    QV4::Moth::Instr::instr_CreateClass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::instr_CreateClass::instr_CreateClass()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CreateClass *ritual_ZN3QV44Moth5Instr17instr_CreateClassC1Ev() {
  return new QV4::Moth::Instr::instr_CreateClass();
}

//  QV4::Moth::Instr::instr_CreateClass::instr_CreateClass(const
//      QV4::Moth::Instr::instr_CreateClass &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CreateClass *ritual_ZN3QV44Moth5Instr17instr_CreateClassC1ERKS2_(
    const QV4::Moth::Instr::instr_CreateClass *other) {
  return new QV4::Moth::Instr::instr_CreateClass(*other);
}

//  reads the data member int QV4::Moth::Instr::instr_CreateClass::classIndex
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr17instr_CreateClass10classIndex(
    QV4::Moth::Instr::instr_CreateClass *self) {
  return self->classIndex;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_CreateClass::classIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17instr_CreateClass10classIndex(
    QV4::Moth::Instr::instr_CreateClass *self,
    int value) {
  self->classIndex = value;
}

//  reads the data member int QV4::Moth::Instr::instr_CreateClass::heritage
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr17instr_CreateClass8heritage(
    QV4::Moth::Instr::instr_CreateClass *self) {
  return self->heritage;
}

//  writes the data member int QV4::Moth::Instr::instr_CreateClass::heritage
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17instr_CreateClass8heritage(
    QV4::Moth::Instr::instr_CreateClass *self,
    int value) {
  self->heritage = value;
}

//  reads the data member int
//      QV4::Moth::Instr::instr_CreateClass::computedNames
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth5Instr17instr_CreateClass13computedNames(
    QV4::Moth::Instr::instr_CreateClass *self) {
  return self->computedNames;
}

//  writes the data member int
//      QV4::Moth::Instr::instr_CreateClass::computedNames
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17instr_CreateClass13computedNames(
    QV4::Moth::Instr::instr_CreateClass *self,
    int value) {
  self->computedNames = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::Instr::instr_CreateClass, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_Instr_instr_CreateClass() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::Instr::instr_CreateClass>());
}
