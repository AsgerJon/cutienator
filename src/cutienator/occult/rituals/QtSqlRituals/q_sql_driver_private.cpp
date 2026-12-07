//  Written by dev_tooling.RitualGenerator from the records of
//  QtSql/6.12.0/QtSql/private/qsqldriver_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSql/private/qtsqlglobal_p.h>
#include <QtSql/qsqldriver.h>
#include <QtSql/QtSql>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSql/private/qsqldriver_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QSqlDriverPrivate that Python can take functions over in. Every QSqlDriverPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSqlDriverPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSqlDriverPrivate : public QSqlDriverPrivate {
public:
  using QSqlDriverPrivate::QSqlDriverPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSqlDriverPrivateCall0 cuteCall = reinterpret_cast<CuteQSqlDriverPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QSqlDriver *QSqlDriverPrivate::q_func()
extern "C" Q_DECL_EXPORT
QSqlDriver *ritual_ZN17QSqlDriverPrivate6q_funcEv(QSqlDriverPrivate *self) {
  return self->q_func();
}

//  const QSqlDriver *QSqlDriverPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSqlDriver *ritual_ZNK17QSqlDriverPrivate6q_funcEv(
    const QSqlDriverPrivate *self) {
  return self->q_func();
}

//  QSqlDriverPrivate::QSqlDriverPrivate(QSqlDriver::DbmsType type)
extern "C" Q_DECL_EXPORT
QSqlDriverPrivate *ritual_ZN17QSqlDriverPrivateC1EN10QSqlDriver8DbmsTypeE(
    QSqlDriver::DbmsType type) {
  return new CuteQSqlDriverPrivate(type);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtSql/qsqlerror.h>

//  reads the data member QString QSqlDriverPrivate::connectionName
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSqlDriverPrivate14connectionName(
    QSqlDriverPrivate *self) {
  return new QString(self->connectionName);
}

//  writes the data member QString QSqlDriverPrivate::connectionName
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlDriverPrivate14connectionName(
    QSqlDriverPrivate *self,
    const QString *value) {
  self->connectionName = *value;
}

//  reads the data member QSqlError QSqlDriverPrivate::error
extern "C" Q_DECL_EXPORT
QSqlError *ritual_get_17QSqlDriverPrivate5error(QSqlDriverPrivate *self) {
  return &self->error;
}

//  writes the data member QSqlError QSqlDriverPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlDriverPrivate5error(
    QSqlDriverPrivate *self,
    const QSqlError *value) {
  self->error = *value;
}

//  reads the data member QSql::NumericalPrecisionPolicy
//      QSqlDriverPrivate::precisionPolicy
extern "C" Q_DECL_EXPORT
QSql::NumericalPrecisionPolicy ritual_get_17QSqlDriverPrivate15precisionPolicy(
    QSqlDriverPrivate *self) {
  return self->precisionPolicy;
}

//  writes the data member QSql::NumericalPrecisionPolicy
//      QSqlDriverPrivate::precisionPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlDriverPrivate15precisionPolicy(
    QSqlDriverPrivate *self,
    QSql::NumericalPrecisionPolicy value) {
  self->precisionPolicy = value;
}

//  reads the data member QSqlDriver::DbmsType QSqlDriverPrivate::dbmsType
extern "C" Q_DECL_EXPORT
QSqlDriver::DbmsType ritual_get_17QSqlDriverPrivate8dbmsType(
    QSqlDriverPrivate *self) {
  return self->dbmsType;
}

//  writes the data member QSqlDriver::DbmsType QSqlDriverPrivate::dbmsType
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlDriverPrivate8dbmsType(
    QSqlDriverPrivate *self,
    QSqlDriver::DbmsType value) {
  self->dbmsType = value;
}

//  reads the data member bool QSqlDriverPrivate::isOpen
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSqlDriverPrivate6isOpen(QSqlDriverPrivate *self) {
  return self->isOpen;
}

//  writes the data member bool QSqlDriverPrivate::isOpen
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlDriverPrivate6isOpen(
    QSqlDriverPrivate *self,
    bool value) {
  self->isOpen = value;
}

//  reads the data member bool QSqlDriverPrivate::isOpenError
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSqlDriverPrivate11isOpenError(QSqlDriverPrivate *self) {
  return self->isOpenError;
}

//  writes the data member bool QSqlDriverPrivate::isOpenError
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlDriverPrivate11isOpenError(
    QSqlDriverPrivate *self,
    bool value) {
  self->isOpenError = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQSqlDriverPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSqlDriverPrivate(
    QSqlDriverPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSqlDriverPrivate *>(self)->take(key, call);
}

//  the QMetaType of QSqlDriverPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSqlDriverPrivate() {
  return new QMetaType(QMetaType::fromType<QSqlDriverPrivate>());
}
