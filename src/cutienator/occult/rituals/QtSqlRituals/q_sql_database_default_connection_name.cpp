//  Written by dev_tooling.RitualGenerator from the records of
//  QtSql/qsqldatabase.h, Qt 6.12.0. Changes made here are lost.
#include <QtSql/qsqldatabase.h>
#include <QtCore/qstring.h>

//  QString QSqlDatabaseDefaultConnectionName::defaultConnectionName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN33QSqlDatabaseDefaultConnectionName21defaultConnectionNameEv() {
  return new QString(
      QSqlDatabaseDefaultConnectionName::defaultConnectionName());
}

//  QSqlDatabaseDefaultConnectionName::~QSqlDatabaseDefaultConnectionName()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QSqlDatabaseDefaultConnectionNameD1Ev(
    QSqlDatabaseDefaultConnectionName *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSqlDatabaseDefaultConnectionName::QSqlDatabaseDefaultConnectionName()
extern "C" Q_DECL_EXPORT
QSqlDatabaseDefaultConnectionName *ritual_ZN33QSqlDatabaseDefaultConnectionNameC1Ev() {
  return new QSqlDatabaseDefaultConnectionName();
}

//  QSqlDatabaseDefaultConnectionName::QSqlDatabaseDefaultConnectionName(cons
//      t QSqlDatabaseDefaultConnectionName &other)
extern "C" Q_DECL_EXPORT
QSqlDatabaseDefaultConnectionName *ritual_ZN33QSqlDatabaseDefaultConnectionNameC1ERKS_(
    const QSqlDatabaseDefaultConnectionName *other) {
  return new QSqlDatabaseDefaultConnectionName(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSqlDatabaseDefaultConnectionName, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSqlDatabaseDefaultConnectionName() {
  return new QMetaType(QMetaType::fromType<QSqlDatabaseDefaultConnectionName>());
}
