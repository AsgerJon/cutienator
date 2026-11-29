//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompiler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSAotFunction::~QQmlJSAotFunction()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSAotFunctionD1Ev(QQmlJSAotFunction *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlJSAotFunction::QQmlJSAotFunction()
extern "C" Q_DECL_EXPORT
QQmlJSAotFunction *ritual_ZN17QQmlJSAotFunctionC1Ev() {
  return new QQmlJSAotFunction();
}

//  QQmlJSAotFunction::QQmlJSAotFunction(const QQmlJSAotFunction &other)
extern "C" Q_DECL_EXPORT
QQmlJSAotFunction *ritual_ZN17QQmlJSAotFunctionC1ERKS_(
    const QQmlJSAotFunction *other) {
  return new QQmlJSAotFunction(*other);
}

//  reads the data member QStringList QQmlJSAotFunction::includes
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_17QQmlJSAotFunction8includes(
    QQmlJSAotFunction *self) {
  return &self->includes;
}

//  writes the data member QStringList QQmlJSAotFunction::includes
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotFunction8includes(
    QQmlJSAotFunction *self,
    const QList<QString> *value) {
  self->includes = *value;
}

//  reads the data member QString QQmlJSAotFunction::code
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQmlJSAotFunction4code(QQmlJSAotFunction *self) {
  return new QString(self->code);
}

//  writes the data member QString QQmlJSAotFunction::code
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotFunction4code(
    QQmlJSAotFunction *self,
    const QString *value) {
  self->code = *value;
}

//  reads the data member QString QQmlJSAotFunction::signature
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQmlJSAotFunction9signature(QQmlJSAotFunction *self) {
  return new QString(self->signature);
}

//  writes the data member QString QQmlJSAotFunction::signature
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotFunction9signature(
    QQmlJSAotFunction *self,
    const QString *value) {
  self->signature = *value;
}

//  reads the data member int QQmlJSAotFunction::numArguments
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSAotFunction12numArguments(QQmlJSAotFunction *self) {
  return self->numArguments;
}

//  writes the data member int QQmlJSAotFunction::numArguments
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSAotFunction12numArguments(
    QQmlJSAotFunction *self,
    int value) {
  self->numArguments = value;
}
