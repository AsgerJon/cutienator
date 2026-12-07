//  Written by dev_tooling.RitualGenerator from the records of
//  QtSql/qsqlrelationaltablemodel.h, Qt 6.12.0. Changes made here are lost.
#include <QtSql/qtsqlglobal.h>
#if QT_CONFIG(sqlmodel)
#if QT_CONFIG(sqlmodel)
#include <QtSql/qsqlrelationaltablemodel.h>
#include <QtCore/qstring.h>

//  QSqlRelation::QSqlRelation()
extern "C" Q_DECL_EXPORT
QSqlRelation *ritual_ZN12QSqlRelationC1Ev() {
  return new QSqlRelation();
}

//  QSqlRelation::QSqlRelation(const QString &aTableName, const QString
//      &indexCol, const QString &displayCol)
extern "C" Q_DECL_EXPORT
QSqlRelation *ritual_ZN12QSqlRelationC1ERK7QStringS2_S2_(
    const QString *aTableName,
    const QString *indexCol,
    const QString *displayCol) {
  return new QSqlRelation(*aTableName, *indexCol, *displayCol);
}

//  void QSqlRelation::swap(QSqlRelation &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSqlRelation4swapERS_(
    QSqlRelation *self,
    QSqlRelation *other) {
  self->swap(*other);
}

//  QString QSqlRelation::tableName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QSqlRelation9tableNameEv(const QSqlRelation *self) {
  return new QString(self->tableName());
}

//  QString QSqlRelation::indexColumn() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QSqlRelation11indexColumnEv(const QSqlRelation *self) {
  return new QString(self->indexColumn());
}

//  QString QSqlRelation::displayColumn() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QSqlRelation13displayColumnEv(
    const QSqlRelation *self) {
  return new QString(self->displayColumn());
}

//  bool QSqlRelation::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSqlRelation7isValidEv(const QSqlRelation *self) {
  return self->isValid();
}

//  QSqlRelation::~QSqlRelation()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSqlRelationD1Ev(QSqlRelation *self) {
  delete self;
}

#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(sqlmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(sqlmodel)
#if QT_CONFIG(sqlmodel)

//  QSqlRelation::QSqlRelation(const QSqlRelation &other)
extern "C" Q_DECL_EXPORT
QSqlRelation *ritual_ZN12QSqlRelationC1ERKS_(const QSqlRelation *other) {
  return new QSqlRelation(*other);
}

//  reads the data member QString QSqlRelation::tName
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QSqlRelation5tName(QSqlRelation *self) {
  return new QString(self->tName);
}

//  writes the data member QString QSqlRelation::tName
extern "C" Q_DECL_EXPORT
void ritual_set_12QSqlRelation5tName(
    QSqlRelation *self,
    const QString *value) {
  self->tName = *value;
}

//  reads the data member QString QSqlRelation::iColumn
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QSqlRelation7iColumn(QSqlRelation *self) {
  return new QString(self->iColumn);
}

//  writes the data member QString QSqlRelation::iColumn
extern "C" Q_DECL_EXPORT
void ritual_set_12QSqlRelation7iColumn(
    QSqlRelation *self,
    const QString *value) {
  self->iColumn = *value;
}

//  reads the data member QString QSqlRelation::dColumn
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QSqlRelation7dColumn(QSqlRelation *self) {
  return new QString(self->dColumn);
}

//  writes the data member QString QSqlRelation::dColumn
extern "C" Q_DECL_EXPORT
void ritual_set_12QSqlRelation7dColumn(
    QSqlRelation *self,
    const QString *value) {
  self->dColumn = *value;
}

#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(sqlmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(sqlmodel)
#if QT_CONFIG(sqlmodel)

//  the QMetaType of QSqlRelation, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSqlRelation() {
  return new QMetaType(QMetaType::fromType<QSqlRelation>());
}

#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(sqlmodel)
