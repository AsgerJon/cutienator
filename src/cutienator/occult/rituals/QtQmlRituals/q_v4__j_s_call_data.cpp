//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4jscall_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4jscall_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::JSCallData::JSCallData(const Value *thisObject, const Value *argv,
//      int argc)
extern "C" Q_DECL_EXPORT
QV4::JSCallData *ritual_ZN3QV410JSCallDataC1EPKNS_5ValueES3_i(
    const QV4::Value *thisObject,
    const QV4::Value *argv,
    int argc) {
  return new QV4::JSCallData(thisObject, argv, argc);
}

//  QV4::JSCallData::JSCallData(const JSCallArguments &args)
extern "C" Q_DECL_EXPORT
QV4::JSCallData *ritual_ZN3QV410JSCallDataC1ERKNS_15JSCallArgumentsE(
    const QV4::JSCallArguments *args) {
  return new QV4::JSCallData(*args);
}

//  CallData *QV4::JSCallData::callData(const Scope &scope, const
//      FunctionObject *f) const
extern "C" Q_DECL_EXPORT
QV4::CallData *ritual_ZNK3QV410JSCallData8callDataERKNS_5ScopeEPKNS_14FunctionObjectE(
    const QV4::JSCallData *self,
    const QV4::Scope *scope,
    const QV4::FunctionObject *f) {
  return self->callData(*scope, f);
}

//  QV4::JSCallData::~JSCallData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410JSCallDataD1Ev(QV4::JSCallData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::JSCallData::JSCallData(const QV4::JSCallData &other)
extern "C" Q_DECL_EXPORT
QV4::JSCallData *ritual_ZN3QV410JSCallDataC1ERKS0_(
    const QV4::JSCallData *other) {
  return new QV4::JSCallData(*other);
}

//  reads the data member const Value * QV4::JSCallData::thisObject
extern "C" Q_DECL_EXPORT
const QV4::Value *ritual_get_3QV410JSCallData10thisObject(
    QV4::JSCallData *self) {
  return self->thisObject;
}

//  writes the data member const Value * QV4::JSCallData::thisObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410JSCallData10thisObject(
    QV4::JSCallData *self,
    const QV4::Value *value) {
  self->thisObject = value;
}

//  reads the data member const Value * QV4::JSCallData::args
extern "C" Q_DECL_EXPORT
const QV4::Value *ritual_get_3QV410JSCallData4args(QV4::JSCallData *self) {
  return self->args;
}

//  writes the data member const Value * QV4::JSCallData::args
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410JSCallData4args(
    QV4::JSCallData *self,
    const QV4::Value *value) {
  self->args = value;
}

//  reads the data member const int QV4::JSCallData::argc
extern "C" Q_DECL_EXPORT
int ritual_get_3QV410JSCallData4argc(QV4::JSCallData *self) {
  return self->argc;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::JSCallData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_JSCallData() {
  return new QMetaType(QMetaType::fromType<QV4::JSCallData>());
}
