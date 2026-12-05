//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4engine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4engine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  int QQmlV4Function::length() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQmlV4Function6lengthEv(const QQmlV4Function *self) {
  return self->length();
}

//  QV4::ReturnedValue QQmlV4Function::operator[](int idx) const
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZNK14QQmlV4FunctionixEi(
    const QQmlV4Function *self,
    int idx) {
  return self->operator[](idx);
}

//  void QQmlV4Function::setReturnValue(QV4::ReturnedValue rv)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlV4Function14setReturnValueEy(
    QQmlV4Function *self,
    QV4::ReturnedValue rv) {
  self->setReturnValue(rv);
}

//  QV4::ExecutionEngine *QQmlV4Function::v4engine() const
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_ZNK14QQmlV4Function8v4engineEv(
    const QQmlV4Function *self) {
  return self->v4engine();
}

//  QQmlV4Function::QQmlV4Function(QV4::CallData *callData, QV4::Value
//      *retVal, QV4::ExecutionEngine *e)
extern "C" Q_DECL_EXPORT
QQmlV4Function *ritual_ZN14QQmlV4FunctionC1EPN3QV48CallDataEPNS0_5ValueEPNS0_15ExecutionEngineE(
    QV4::CallData *callData,
    QV4::Value *retVal,
    QV4::ExecutionEngine *e) {
  return new QQmlV4Function(callData, retVal, e);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QV4::CallData * QQmlV4Function::callData
extern "C" Q_DECL_EXPORT
QV4::CallData *ritual_get_14QQmlV4Function8callData(QQmlV4Function *self) {
  return self->callData;
}

//  writes the data member QV4::CallData * QQmlV4Function::callData
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlV4Function8callData(
    QQmlV4Function *self,
    QV4::CallData *value) {
  self->callData = value;
}

//  reads the data member QV4::Value * QQmlV4Function::retVal
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_get_14QQmlV4Function6retVal(QQmlV4Function *self) {
  return self->retVal;
}

//  writes the data member QV4::Value * QQmlV4Function::retVal
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlV4Function6retVal(
    QQmlV4Function *self,
    QV4::Value *value) {
  self->retVal = value;
}

//  reads the data member QV4::ExecutionEngine * QQmlV4Function::e
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_14QQmlV4Function1e(QQmlV4Function *self) {
  return self->e;
}

//  writes the data member QV4::ExecutionEngine * QQmlV4Function::e
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlV4Function1e(
    QQmlV4Function *self,
    QV4::ExecutionEngine *value) {
  self->e = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlV4Function::~QQmlV4Function()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlV4FunctionD1Ev(QQmlV4Function *self) {
  delete self;
}
