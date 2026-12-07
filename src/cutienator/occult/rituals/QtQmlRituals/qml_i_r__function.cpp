//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const Parameter *QmlIR::Function::formalsBegin() const
extern "C" Q_DECL_EXPORT
const QmlIR::Parameter *ritual_ZNK5QmlIR8Function12formalsBeginEv(
    const QmlIR::Function *self) {
  return self->formalsBegin();
}

//  const Parameter *QmlIR::Function::formalsEnd() const
extern "C" Q_DECL_EXPORT
const QmlIR::Parameter *ritual_ZNK5QmlIR8Function10formalsEndEv(
    const QmlIR::Function *self) {
  return self->formalsEnd();
}

//  QmlIR::Function::~Function()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR8FunctionD1Ev(QmlIR::Function *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4compileddata_p.h>

//  QmlIR::Function::Function()
extern "C" Q_DECL_EXPORT
QmlIR::Function *ritual_ZN5QmlIR8FunctionC1Ev() {
  return new QmlIR::Function();
}

//  QmlIR::Function::Function(const QmlIR::Function &other)
extern "C" Q_DECL_EXPORT
QmlIR::Function *ritual_ZN5QmlIR8FunctionC1ERKS0_(
    const QmlIR::Function *other) {
  return new QmlIR::Function(*other);
}

//  reads the data member QV4::CompiledData::Location
//      QmlIR::Function::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_5QmlIR8Function8location(
    QmlIR::Function *self) {
  return &self->location;
}

//  writes the data member QV4::CompiledData::Location
//      QmlIR::Function::location
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Function8location(
    QmlIR::Function *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  reads the data member quint32 QmlIR::Function::nameIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5QmlIR8Function9nameIndex(QmlIR::Function *self) {
  return self->nameIndex;
}

//  writes the data member quint32 QmlIR::Function::nameIndex
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Function9nameIndex(
    QmlIR::Function *self,
    quint32 value) {
  self->nameIndex = value;
}

//  reads the data member quint32 QmlIR::Function::isQmlFunction
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5QmlIR8Function13isQmlFunction(QmlIR::Function *self) {
  return self->isQmlFunction;
}

//  writes the data member quint32 QmlIR::Function::isQmlFunction
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Function13isQmlFunction(
    QmlIR::Function *self,
    quint32 value) {
  self->isQmlFunction = value;
}

//  reads the data member quint32 QmlIR::Function::index
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5QmlIR8Function5index(QmlIR::Function *self) {
  return self->index;
}

//  writes the data member quint32 QmlIR::Function::index
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Function5index(QmlIR::Function *self, quint32 value) {
  self->index = value;
}

//  reads the data member QV4::CompiledData::ParameterType
//      QmlIR::Function::returnType
extern "C" Q_DECL_EXPORT
QV4::CompiledData::ParameterType *ritual_get_5QmlIR8Function10returnType(
    QmlIR::Function *self) {
  return &self->returnType;
}

//  writes the data member QV4::CompiledData::ParameterType
//      QmlIR::Function::returnType
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Function10returnType(
    QmlIR::Function *self,
    const QV4::CompiledData::ParameterType *value) {
  self->returnType = *value;
}

//  reads the data member Function * QmlIR::Function::next
extern "C" Q_DECL_EXPORT
QmlIR::Function *ritual_get_5QmlIR8Function4next(QmlIR::Function *self) {
  return self->next;
}

//  writes the data member Function * QmlIR::Function::next
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Function4next(
    QmlIR::Function *self,
    QmlIR::Function *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::Function, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_Function() {
  return new QMetaType(QMetaType::fromType<QmlIR::Function>());
}
