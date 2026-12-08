//  Written by dev_tooling.RitualGenerator from the records of
//  QtSql/qsqldatabase.h, Qt 6.12.0. Changes made here are lost.
#include <QtSql/qsqldatabase.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>

//  QString QSqlDatabaseDefaultConnectionName::defaultConnectionName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN33QSqlDatabaseDefaultConnectionName21defaultConnectionNameEv() {
  return new QString(
      QSqlDatabaseDefaultConnectionName::defaultConnectionName());
}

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

//  QSqlDatabaseDefaultConnectionName::~QSqlDatabaseDefaultConnectionName()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QSqlDatabaseDefaultConnectionNameD1Ev(
    QSqlDatabaseDefaultConnectionName *self) {
  delete self;
}

//  the QMetaType of QSqlDatabaseDefaultConnectionName, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSqlDatabaseDefaultConnectionName() {
  return new QMetaType(QMetaType::fromType<QSqlDatabaseDefaultConnectionName>());
}
