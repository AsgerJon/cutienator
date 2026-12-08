//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4codegen_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4codegen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::Codegen::Arguments::~Arguments()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen9ArgumentsD1Ev(
    QV4::Compiler::Codegen::Arguments *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Compiler::Codegen::Arguments::Arguments()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Arguments *ritual_ZN3QV48Compiler7Codegen9ArgumentsC1Ev() {
  return new QV4::Compiler::Codegen::Arguments();
}

//  QV4::Compiler::Codegen::Arguments::Arguments(const
//      QV4::Compiler::Codegen::Arguments &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Arguments *ritual_ZN3QV48Compiler7Codegen9ArgumentsC1ERKS2_(
    const QV4::Compiler::Codegen::Arguments *other) {
  return new QV4::Compiler::Codegen::Arguments(*other);
}

//  reads the data member int QV4::Compiler::Codegen::Arguments::argc
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Codegen9Arguments4argc(
    QV4::Compiler::Codegen::Arguments *self) {
  return self->argc;
}

//  writes the data member int QV4::Compiler::Codegen::Arguments::argc
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen9Arguments4argc(
    QV4::Compiler::Codegen::Arguments *self,
    int value) {
  self->argc = value;
}

//  reads the data member int QV4::Compiler::Codegen::Arguments::argv
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Codegen9Arguments4argv(
    QV4::Compiler::Codegen::Arguments *self) {
  return self->argv;
}

//  writes the data member int QV4::Compiler::Codegen::Arguments::argv
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen9Arguments4argv(
    QV4::Compiler::Codegen::Arguments *self,
    int value) {
  self->argv = value;
}

//  reads the data member bool QV4::Compiler::Codegen::Arguments::hasSpread
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Codegen9Arguments9hasSpread(
    QV4::Compiler::Codegen::Arguments *self) {
  return self->hasSpread;
}

//  writes the data member bool QV4::Compiler::Codegen::Arguments::hasSpread
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen9Arguments9hasSpread(
    QV4::Compiler::Codegen::Arguments *self,
    bool value) {
  self->hasSpread = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Codegen::Arguments, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Codegen_Arguments() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Codegen::Arguments>());
}
