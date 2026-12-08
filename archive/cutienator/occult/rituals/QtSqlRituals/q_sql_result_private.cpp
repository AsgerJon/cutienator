//  Written by dev_tooling.RitualGenerator from the records of
//  QtSql/6.12.0/QtSql/private/qsqlresult_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSql/private/qtsqlglobal_p.h>
#include <QtSql/qsqlresult.h>
#include <QtSql/QtSql>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSql/private/qsqlresult_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  A QSqlResultPrivate that Python can take functions over in. Every QSqlResultPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef QString * (*CuteQSqlResultPrivateCall0)(const void *, qsizetype, int *);
class CuteQSqlResultPrivate : public QSqlResultPrivate {
public:
  using QSqlResultPrivate::QSqlResultPrivate;
  CuteQSqlResultPrivate(const QSqlResultPrivate & other) : QSqlResultPrivate(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK17QSqlResultPrivate11fieldSerialEx")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QString QSqlResultPrivate::fieldSerial(qsizetype a0) const
  QString fieldSerial(qsizetype a0) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSqlResultPrivateCall0 call = reinterpret_cast<CuteQSqlResultPrivateCall0>(taken[0]);
      QString * given = call(this, a0, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QSqlResultPrivate::fieldSerial(a0);
  }
};

//  QSqlResult *QSqlResultPrivate::q_func()
extern "C" Q_DECL_EXPORT
QSqlResult *ritual_ZN17QSqlResultPrivate6q_funcEv(QSqlResultPrivate *self) {
  return self->q_func();
}

//  const QSqlResult *QSqlResultPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSqlResult *ritual_ZNK17QSqlResultPrivate6q_funcEv(
    const QSqlResultPrivate *self) {
  return self->q_func();
}

//  QSqlResultPrivate::QSqlResultPrivate(QSqlResult *q, const QSqlDriver
//      *drv)
extern "C" Q_DECL_EXPORT
QSqlResultPrivate *ritual_ZN17QSqlResultPrivateC1EP10QSqlResultPK10QSqlDriver(
    QSqlResult *q,
    const QSqlDriver *drv) {
  return new CuteQSqlResultPrivate(q, drv);
}

//  QSqlResultPrivate::~QSqlResultPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSqlResultPrivateD1Ev(QSqlResultPrivate *self) {
  delete self;
}

//  void QSqlResultPrivate::clearValues()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSqlResultPrivate11clearValuesEv(QSqlResultPrivate *self) {
  self->clearValues();
}

//  void QSqlResultPrivate::resetBindCount()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSqlResultPrivate14resetBindCountEv(
    QSqlResultPrivate *self) {
  self->resetBindCount();
}

//  void QSqlResultPrivate::clearIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSqlResultPrivate10clearIndexEv(QSqlResultPrivate *self) {
  self->clearIndex();
}

//  void QSqlResultPrivate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSqlResultPrivate5clearEv(QSqlResultPrivate *self) {
  self->clear();
}

//  QString QSqlResultPrivate::fieldSerial(qsizetype a0) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QSqlResultPrivate11fieldSerialEx(
    const QSqlResultPrivate *self,
    qsizetype a0) {
  return new QString(self->fieldSerial(a0));
}

//  QString QSqlResultPrivate::positionalToNamedBinding(const QString &query)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QSqlResultPrivate24positionalToNamedBindingERK7QString(
    const QSqlResultPrivate *self,
    const QString *query) {
  return new QString(self->positionalToNamedBinding(*query));
}

//  QString QSqlResultPrivate::namedToPositionalBinding(const QString &query)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QSqlResultPrivate24namedToPositionalBindingERK7QString(
    QSqlResultPrivate *self,
    const QString *query) {
  return new QString(self->namedToPositionalBinding(*query));
}

//  QString QSqlResultPrivate::holderAt(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QSqlResultPrivate8holderAtEi(
    const QSqlResultPrivate *self,
    int index) {
  return new QString(self->holderAt(index));
}

//  bool QSqlResultPrivate::isVariantNull(const QVariant &variant)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QSqlResultPrivate13isVariantNullERK8QVariant(
    const QVariant *variant) {
  return QSqlResultPrivate::isVariantNull(*variant);
}

//  a Python function taken by a CuteQSqlResultPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSqlResultPrivate(
    QSqlResultPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSqlResultPrivate *>(self)->take(key, call);
}

//  QString QSqlResultPrivate::fieldSerial(qsizetype a0) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK17QSqlResultPrivate11fieldSerialEx(
    const QSqlResultPrivate *self,
    qsizetype a0) {
  return new QString(self->QSqlResultPrivate::fieldSerial(a0));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtSql/qsqlerror.h>
#include <QtCore/qlist.h>

//  QSqlResultPrivate::QSqlResultPrivate(const QSqlResultPrivate &other)
extern "C" Q_DECL_EXPORT
QSqlResultPrivate *ritual_ZN17QSqlResultPrivateC1ERKS_(
    const QSqlResultPrivate *other) {
  return new CuteQSqlResultPrivate(*other);
}

//  reads the data member QSqlResult * QSqlResultPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QSqlResult *ritual_get_17QSqlResultPrivate5q_ptr(QSqlResultPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QSqlResult * QSqlResultPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate5q_ptr(
    QSqlResultPrivate *self,
    QSqlResult *value) {
  self->q_ptr = value;
}

//  reads the data member QString QSqlResultPrivate::sql
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSqlResultPrivate3sql(QSqlResultPrivate *self) {
  return new QString(self->sql);
}

//  writes the data member QString QSqlResultPrivate::sql
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate3sql(
    QSqlResultPrivate *self,
    const QString *value) {
  self->sql = *value;
}

//  reads the data member QSqlError QSqlResultPrivate::error
extern "C" Q_DECL_EXPORT
QSqlError *ritual_get_17QSqlResultPrivate5error(QSqlResultPrivate *self) {
  return &self->error;
}

//  writes the data member QSqlError QSqlResultPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate5error(
    QSqlResultPrivate *self,
    const QSqlError *value) {
  self->error = *value;
}

//  reads the data member QString QSqlResultPrivate::executedQuery
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSqlResultPrivate13executedQuery(
    QSqlResultPrivate *self) {
  return new QString(self->executedQuery);
}

//  writes the data member QString QSqlResultPrivate::executedQuery
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate13executedQuery(
    QSqlResultPrivate *self,
    const QString *value) {
  self->executedQuery = *value;
}

//  reads the data member QList<QVariant> QSqlResultPrivate::values
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_get_17QSqlResultPrivate6values(
    QSqlResultPrivate *self) {
  return &self->values;
}

//  writes the data member QList<QVariant> QSqlResultPrivate::values
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate6values(
    QSqlResultPrivate *self,
    const QList<QVariant> *value) {
  self->values = *value;
}

//  reads the data member QHolderVector QSqlResultPrivate::holders
extern "C" Q_DECL_EXPORT
QList<QHolder> *ritual_get_17QSqlResultPrivate7holders(
    QSqlResultPrivate *self) {
  return &self->holders;
}

//  writes the data member QHolderVector QSqlResultPrivate::holders
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate7holders(
    QSqlResultPrivate *self,
    const QList<QHolder> *value) {
  self->holders = *value;
}

//  reads the data member QSqlResult::BindingSyntax QSqlResultPrivate::binds
extern "C" Q_DECL_EXPORT
QSqlResult::BindingSyntax ritual_get_17QSqlResultPrivate5binds(
    QSqlResultPrivate *self) {
  return self->binds;
}

//  writes the data member QSqlResult::BindingSyntax QSqlResultPrivate::binds
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate5binds(
    QSqlResultPrivate *self,
    QSqlResult::BindingSyntax value) {
  self->binds = value;
}

//  reads the data member QSql::NumericalPrecisionPolicy
//      QSqlResultPrivate::precisionPolicy
extern "C" Q_DECL_EXPORT
QSql::NumericalPrecisionPolicy ritual_get_17QSqlResultPrivate15precisionPolicy(
    QSqlResultPrivate *self) {
  return self->precisionPolicy;
}

//  writes the data member QSql::NumericalPrecisionPolicy
//      QSqlResultPrivate::precisionPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate15precisionPolicy(
    QSqlResultPrivate *self,
    QSql::NumericalPrecisionPolicy value) {
  self->precisionPolicy = value;
}

//  reads the data member int QSqlResultPrivate::idx
extern "C" Q_DECL_EXPORT
int ritual_get_17QSqlResultPrivate3idx(QSqlResultPrivate *self) {
  return self->idx;
}

//  writes the data member int QSqlResultPrivate::idx
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate3idx(QSqlResultPrivate *self, int value) {
  self->idx = value;
}

//  reads the data member int QSqlResultPrivate::bindCount
extern "C" Q_DECL_EXPORT
int ritual_get_17QSqlResultPrivate9bindCount(QSqlResultPrivate *self) {
  return self->bindCount;
}

//  writes the data member int QSqlResultPrivate::bindCount
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate9bindCount(
    QSqlResultPrivate *self,
    int value) {
  self->bindCount = value;
}

//  reads the data member bool QSqlResultPrivate::active
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSqlResultPrivate6active(QSqlResultPrivate *self) {
  return self->active;
}

//  writes the data member bool QSqlResultPrivate::active
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate6active(
    QSqlResultPrivate *self,
    bool value) {
  self->active = value;
}

//  reads the data member bool QSqlResultPrivate::isSel
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSqlResultPrivate5isSel(QSqlResultPrivate *self) {
  return self->isSel;
}

//  writes the data member bool QSqlResultPrivate::isSel
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate5isSel(
    QSqlResultPrivate *self,
    bool value) {
  self->isSel = value;
}

//  reads the data member bool QSqlResultPrivate::forwardOnly
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSqlResultPrivate11forwardOnly(QSqlResultPrivate *self) {
  return self->forwardOnly;
}

//  writes the data member bool QSqlResultPrivate::forwardOnly
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate11forwardOnly(
    QSqlResultPrivate *self,
    bool value) {
  self->forwardOnly = value;
}

//  reads the data member bool QSqlResultPrivate::positionalBindingEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSqlResultPrivate24positionalBindingEnabled(
    QSqlResultPrivate *self) {
  return self->positionalBindingEnabled;
}

//  writes the data member bool QSqlResultPrivate::positionalBindingEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate24positionalBindingEnabled(
    QSqlResultPrivate *self,
    bool value) {
  self->positionalBindingEnabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtSql/qsqldriver.h>

//  reads the data member QPointer<QSqlDriver> QSqlResultPrivate::sqldriver
extern "C" Q_DECL_EXPORT
QSqlDriver *ritual_get_17QSqlResultPrivate9sqldriver(
    QSqlResultPrivate *self) {
  return (self->sqldriver).data();
}

//  writes the data member QPointer<QSqlDriver> QSqlResultPrivate::sqldriver
extern "C" Q_DECL_EXPORT
void ritual_set_17QSqlResultPrivate9sqldriver(
    QSqlResultPrivate *self,
    QSqlDriver *value) {
  self->sqldriver = QPointer<QSqlDriver>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSqlResultPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSqlResultPrivate() {
  return new QMetaType(QMetaType::fromType<QSqlResultPrivate>());
}
