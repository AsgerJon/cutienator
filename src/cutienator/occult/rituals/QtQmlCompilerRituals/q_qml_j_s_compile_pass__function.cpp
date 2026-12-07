//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompilepass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompilepass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSCompilePass::Function::~Function()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass8FunctionD1Ev(
    QQmlJSCompilePass::Function *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQmlCompiler/private/qqmljsscopesbyid_p.h>
#include <QtQmlCompiler/private/qqmljsregistercontent_p.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QQmlJSCompilePass::Function::Function()
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::Function *ritual_ZN17QQmlJSCompilePass8FunctionC1Ev() {
  return new QQmlJSCompilePass::Function();
}

//  QQmlJSCompilePass::Function::Function(const QQmlJSCompilePass::Function
//      &other)
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::Function *ritual_ZN17QQmlJSCompilePass8FunctionC1ERKS0_(
    const QQmlJSCompilePass::Function *other) {
  return new QQmlJSCompilePass::Function(*other);
}

//  reads the data member QQmlJSScopesById
//      QQmlJSCompilePass::Function::addressableScopes
extern "C" Q_DECL_EXPORT
QQmlJSScopesById *ritual_get_17QQmlJSCompilePass8Function17addressableScopes(
    QQmlJSCompilePass::Function *self) {
  return &self->addressableScopes;
}

//  writes the data member QQmlJSScopesById
//      QQmlJSCompilePass::Function::addressableScopes
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function17addressableScopes(
    QQmlJSCompilePass::Function *self,
    const QQmlJSScopesById *value) {
  self->addressableScopes = *value;
}

//  reads the data member QList<QQmlJSRegisterContent>
//      QQmlJSCompilePass::Function::argumentTypes
extern "C" Q_DECL_EXPORT
QList<QQmlJSRegisterContent> *ritual_get_17QQmlJSCompilePass8Function13argumentTypes(
    QQmlJSCompilePass::Function *self) {
  return &self->argumentTypes;
}

//  writes the data member QList<QQmlJSRegisterContent>
//      QQmlJSCompilePass::Function::argumentTypes
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function13argumentTypes(
    QQmlJSCompilePass::Function *self,
    const QList<QQmlJSRegisterContent> *value) {
  self->argumentTypes = *value;
}

//  reads the data member QList<QQmlJSRegisterContent>
//      QQmlJSCompilePass::Function::registerTypes
extern "C" Q_DECL_EXPORT
QList<QQmlJSRegisterContent> *ritual_get_17QQmlJSCompilePass8Function13registerTypes(
    QQmlJSCompilePass::Function *self) {
  return &self->registerTypes;
}

//  writes the data member QList<QQmlJSRegisterContent>
//      QQmlJSCompilePass::Function::registerTypes
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function13registerTypes(
    QQmlJSCompilePass::Function *self,
    const QList<QQmlJSRegisterContent> *value) {
  self->registerTypes = *value;
}

//  reads the data member QQmlJSRegisterContent
//      QQmlJSCompilePass::Function::returnType
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_get_17QQmlJSCompilePass8Function10returnType(
    QQmlJSCompilePass::Function *self) {
  return &self->returnType;
}

//  writes the data member QQmlJSRegisterContent
//      QQmlJSCompilePass::Function::returnType
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function10returnType(
    QQmlJSCompilePass::Function *self,
    const QQmlJSRegisterContent *value) {
  self->returnType = *value;
}

//  reads the data member QQmlJSRegisterContent
//      QQmlJSCompilePass::Function::qmlScope
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_get_17QQmlJSCompilePass8Function8qmlScope(
    QQmlJSCompilePass::Function *self) {
  return &self->qmlScope;
}

//  writes the data member QQmlJSRegisterContent
//      QQmlJSCompilePass::Function::qmlScope
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function8qmlScope(
    QQmlJSCompilePass::Function *self,
    const QQmlJSRegisterContent *value) {
  self->qmlScope = *value;
}

//  reads the data member QByteArray QQmlJSCompilePass::Function::code
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_17QQmlJSCompilePass8Function4code(
    QQmlJSCompilePass::Function *self) {
  return &self->code;
}

//  writes the data member QByteArray QQmlJSCompilePass::Function::code
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function4code(
    QQmlJSCompilePass::Function *self,
    const QByteArray *value) {
  self->code = *value;
}

//  reads the data member const SourceLocationTable *
//      QQmlJSCompilePass::Function::sourceLocations
extern "C" Q_DECL_EXPORT
const QQmlJSCompilePass::SourceLocationTable *ritual_get_17QQmlJSCompilePass8Function15sourceLocations(
    QQmlJSCompilePass::Function *self) {
  return self->sourceLocations;
}

//  writes the data member const SourceLocationTable *
//      QQmlJSCompilePass::Function::sourceLocations
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function15sourceLocations(
    QQmlJSCompilePass::Function *self,
    const QQmlJSCompilePass::SourceLocationTable *value) {
  self->sourceLocations = value;
}

//  reads the data member bool QQmlJSCompilePass::Function::isSignalHandler
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass8Function15isSignalHandler(
    QQmlJSCompilePass::Function *self) {
  return self->isSignalHandler;
}

//  writes the data member bool QQmlJSCompilePass::Function::isSignalHandler
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function15isSignalHandler(
    QQmlJSCompilePass::Function *self,
    bool value) {
  self->isSignalHandler = value;
}

//  reads the data member bool
//      QQmlJSCompilePass::Function::isQPropertyBinding
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass8Function18isQPropertyBinding(
    QQmlJSCompilePass::Function *self) {
  return self->isQPropertyBinding;
}

//  writes the data member bool
//      QQmlJSCompilePass::Function::isQPropertyBinding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function18isQPropertyBinding(
    QQmlJSCompilePass::Function *self,
    bool value) {
  self->isQPropertyBinding = value;
}

//  reads the data member bool QQmlJSCompilePass::Function::isProperty
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass8Function10isProperty(
    QQmlJSCompilePass::Function *self) {
  return self->isProperty;
}

//  writes the data member bool QQmlJSCompilePass::Function::isProperty
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function10isProperty(
    QQmlJSCompilePass::Function *self,
    bool value) {
  self->isProperty = value;
}

//  reads the data member bool QQmlJSCompilePass::Function::isFullyTyped
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass8Function12isFullyTyped(
    QQmlJSCompilePass::Function *self) {
  return self->isFullyTyped;
}

//  writes the data member bool QQmlJSCompilePass::Function::isFullyTyped
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass8Function12isFullyTyped(
    QQmlJSCompilePass::Function *self,
    bool value) {
  self->isFullyTyped = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSCompilePass::Function, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSCompilePass_Function() {
  return new QMetaType(QMetaType::fromType<QQmlJSCompilePass::Function>());
}
