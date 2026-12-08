//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4jscall_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4jscall_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::JSCallArguments::JSCallArguments(const Scope &scope, int argc)
extern "C" Q_DECL_EXPORT
QV4::JSCallArguments *ritual_ZN3QV415JSCallArgumentsC1ERKNS_5ScopeEi(
    const QV4::Scope *scope,
    int argc) {
  return new QV4::JSCallArguments(*scope, argc);
}

//  CallData *QV4::JSCallArguments::callData(const Scope &scope, const
//      FunctionObject *f) const
extern "C" Q_DECL_EXPORT
QV4::CallData *ritual_ZNK3QV415JSCallArguments8callDataERKNS_5ScopeEPKNS_14FunctionObjectE(
    const QV4::JSCallArguments *self,
    const QV4::Scope *scope,
    const QV4::FunctionObject *f) {
  return self->callData(*scope, f);
}

//  QV4::JSCallArguments::~JSCallArguments()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV415JSCallArgumentsD1Ev(QV4::JSCallArguments *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::JSCallArguments::JSCallArguments(const QV4::JSCallArguments &other)
extern "C" Q_DECL_EXPORT
QV4::JSCallArguments *ritual_ZN3QV415JSCallArgumentsC1ERKS0_(
    const QV4::JSCallArguments *other) {
  return new QV4::JSCallArguments(*other);
}

//  reads the data member Value * QV4::JSCallArguments::thisObject
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_get_3QV415JSCallArguments10thisObject(
    QV4::JSCallArguments *self) {
  return self->thisObject;
}

//  writes the data member Value * QV4::JSCallArguments::thisObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415JSCallArguments10thisObject(
    QV4::JSCallArguments *self,
    QV4::Value *value) {
  self->thisObject = value;
}

//  reads the data member Value * QV4::JSCallArguments::args
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_get_3QV415JSCallArguments4args(
    QV4::JSCallArguments *self) {
  return self->args;
}

//  writes the data member Value * QV4::JSCallArguments::args
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415JSCallArguments4args(
    QV4::JSCallArguments *self,
    QV4::Value *value) {
  self->args = value;
}

//  reads the data member const int QV4::JSCallArguments::argc
extern "C" Q_DECL_EXPORT
int ritual_get_3QV415JSCallArguments4argc(QV4::JSCallArguments *self) {
  return self->argc;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::JSCallArguments, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_JSCallArguments() {
  return new QMetaType(QMetaType::fromType<QV4::JSCallArguments>());
}
