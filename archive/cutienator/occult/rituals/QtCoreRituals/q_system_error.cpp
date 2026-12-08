//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qsystemerror_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qsystemerror_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QSystemError::QSystemError(int error, ErrorScope scope)
extern "C" Q_DECL_EXPORT
QSystemError *ritual_ZN12QSystemErrorC1EiNS_10ErrorScopeE(
    int error,
    QSystemError::ErrorScope scope) {
  return new QSystemError(error, scope);
}

//  QSystemError::QSystemError()
extern "C" Q_DECL_EXPORT
QSystemError *ritual_ZN12QSystemErrorC1Ev() {
  return new QSystemError();
}

//  QString QSystemError::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QSystemError8toStringEv(const QSystemError *self) {
  return new QString(self->toString());
}

//  ErrorScope QSystemError::scope() const
extern "C" Q_DECL_EXPORT
QSystemError::ErrorScope ritual_ZNK12QSystemError5scopeEv(
    const QSystemError *self) {
  return self->scope();
}

//  int QSystemError::error() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QSystemError5errorEv(const QSystemError *self) {
  return self->error();
}

//  bool QSystemError::ok() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSystemError2okEv(const QSystemError *self) {
  return self->ok();
}

//  QSystemError QSystemError::stdError(int error)
extern "C" Q_DECL_EXPORT
QSystemError *ritual_ZN12QSystemError8stdErrorEi(int error) {
  return new QSystemError(QSystemError::stdError(error));
}

//  QString QSystemError::string(ErrorScope errorScope, int errorCode)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QSystemError6stringENS_10ErrorScopeEi(
    QSystemError::ErrorScope errorScope,
    int errorCode) {
  return new QString(QSystemError::string(errorScope, errorCode));
}

//  QString QSystemError::stdString(int errorCode)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QSystemError9stdStringEi(int errorCode) {
  return new QString(QSystemError::stdString(errorCode));
}

//  QSystemError::~QSystemError()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSystemErrorD1Ev(QSystemError *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSystemError::QSystemError(const QSystemError &other)
extern "C" Q_DECL_EXPORT
QSystemError *ritual_ZN12QSystemErrorC1ERKS_(const QSystemError *other) {
  return new QSystemError(*other);
}

//  reads the data member int QSystemError::errorCode
extern "C" Q_DECL_EXPORT
int ritual_get_12QSystemError9errorCode(QSystemError *self) {
  return self->errorCode;
}

//  writes the data member int QSystemError::errorCode
extern "C" Q_DECL_EXPORT
void ritual_set_12QSystemError9errorCode(QSystemError *self, int value) {
  self->errorCode = value;
}

//  reads the data member ErrorScope QSystemError::errorScope
extern "C" Q_DECL_EXPORT
QSystemError::ErrorScope ritual_get_12QSystemError10errorScope(
    QSystemError *self) {
  return self->errorScope;
}

//  writes the data member ErrorScope QSystemError::errorScope
extern "C" Q_DECL_EXPORT
void ritual_set_12QSystemError10errorScope(
    QSystemError *self,
    QSystemError::ErrorScope value) {
  self->errorScope = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSystemError, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSystemError() {
  return new QMetaType(QMetaType::fromType<QSystemError>());
}
