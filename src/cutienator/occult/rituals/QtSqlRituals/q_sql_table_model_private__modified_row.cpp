//  Written by dev_tooling.RitualGenerator from the records of
//  QtSql/6.12.0/QtSql/private/qsqltablemodel_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtSql/qtsqlglobal.h>
#include <QtSql/private/qtsqlglobal_p.h>
#if QT_CONFIG(sqlmodel)
#if QT_CONFIG(sqlmodel)
#include <QtSql/private/qtsqlglobal_p.h>
#include <QtSql/QtSql>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSql/private/qsqltablemodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSql/qsqlrecord.h>
#include <QtCore/qvariant.h>

//  QSqlTableModelPrivate::ModifiedRow::ModifiedRow(Op o, const QSqlRecord
//      &r)
extern "C" Q_DECL_EXPORT
QSqlTableModelPrivate::ModifiedRow *ritual_ZN21QSqlTableModelPrivate11ModifiedRowC1ENS_2OpERK10QSqlRecord(
    QSqlTableModelPrivate::Op o,
    const QSqlRecord *r) {
  return new QSqlTableModelPrivate::ModifiedRow(o, *r);
}

//  Op QSqlTableModelPrivate::ModifiedRow::op() const
extern "C" Q_DECL_EXPORT
QSqlTableModelPrivate::Op ritual_ZNK21QSqlTableModelPrivate11ModifiedRow2opEv(
    const QSqlTableModelPrivate::ModifiedRow *self) {
  return self->op();
}

//  void QSqlTableModelPrivate::ModifiedRow::setOp(Op o)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSqlTableModelPrivate11ModifiedRow5setOpENS_2OpE(
    QSqlTableModelPrivate::ModifiedRow *self,
    QSqlTableModelPrivate::Op o) {
  self->setOp(o);
}

//  const QSqlRecord &QSqlTableModelPrivate::ModifiedRow::rec() const
extern "C" Q_DECL_EXPORT
QSqlRecord *ritual_ZNK21QSqlTableModelPrivate11ModifiedRow3recEv(
    const QSqlTableModelPrivate::ModifiedRow *self) {
  return new QSqlRecord(self->rec());
}

//  QSqlRecord &QSqlTableModelPrivate::ModifiedRow::recRef()
extern "C" Q_DECL_EXPORT
QSqlRecord *ritual_ZN21QSqlTableModelPrivate11ModifiedRow6recRefEv(
    QSqlTableModelPrivate::ModifiedRow *self) {
  return &(self->recRef());
}

//  void QSqlTableModelPrivate::ModifiedRow::setValue(int c, const QVariant
//      &v)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSqlTableModelPrivate11ModifiedRow8setValueEiRK8QVariant(
    QSqlTableModelPrivate::ModifiedRow *self,
    int c,
    const QVariant *v) {
  self->setValue(c, *v);
}

//  bool QSqlTableModelPrivate::ModifiedRow::submitted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QSqlTableModelPrivate11ModifiedRow9submittedEv(
    const QSqlTableModelPrivate::ModifiedRow *self) {
  return self->submitted();
}

//  void QSqlTableModelPrivate::ModifiedRow::setSubmitted()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSqlTableModelPrivate11ModifiedRow12setSubmittedEv(
    QSqlTableModelPrivate::ModifiedRow *self) {
  self->setSubmitted();
}

//  void QSqlTableModelPrivate::ModifiedRow::refresh(bool exists, const
//      QSqlRecord &newvals)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSqlTableModelPrivate11ModifiedRow7refreshEbRK10QSqlRecord(
    QSqlTableModelPrivate::ModifiedRow *self,
    bool exists,
    const QSqlRecord *newvals) {
  self->refresh(exists, *newvals);
}

//  bool QSqlTableModelPrivate::ModifiedRow::insert() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QSqlTableModelPrivate11ModifiedRow6insertEv(
    const QSqlTableModelPrivate::ModifiedRow *self) {
  return self->insert();
}

//  void QSqlTableModelPrivate::ModifiedRow::revert()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSqlTableModelPrivate11ModifiedRow6revertEv(
    QSqlTableModelPrivate::ModifiedRow *self) {
  self->revert();
}

//  QSqlRecord QSqlTableModelPrivate::ModifiedRow::primaryValues(const
//      QSqlRecord &pi) const
extern "C" Q_DECL_EXPORT
QSqlRecord *ritual_ZNK21QSqlTableModelPrivate11ModifiedRow13primaryValuesERK10QSqlRecord(
    const QSqlTableModelPrivate::ModifiedRow *self,
    const QSqlRecord *pi) {
  return new QSqlRecord(self->primaryValues(*pi));
}

//  void QSqlTableModelPrivate::ModifiedRow::setGenerated(QSqlRecord &r, bool
//      g)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSqlTableModelPrivate11ModifiedRow12setGeneratedER10QSqlRecordb(
    QSqlRecord *r,
    bool g) {
  QSqlTableModelPrivate::ModifiedRow::setGenerated(*r, g);
}

//  QSqlTableModelPrivate::ModifiedRow::~ModifiedRow()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSqlTableModelPrivate11ModifiedRowD1Ev(
    QSqlTableModelPrivate::ModifiedRow *self) {
  delete self;
}

#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(sqlmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(sqlmodel)
#if QT_CONFIG(sqlmodel)

//  QSqlTableModelPrivate::ModifiedRow::ModifiedRow(const
//      QSqlTableModelPrivate::ModifiedRow &other)
extern "C" Q_DECL_EXPORT
QSqlTableModelPrivate::ModifiedRow *ritual_ZN21QSqlTableModelPrivate11ModifiedRowC1ERKS0_(
    const QSqlTableModelPrivate::ModifiedRow *other) {
  return new QSqlTableModelPrivate::ModifiedRow(*other);
}

//  reads the data member Op QSqlTableModelPrivate::ModifiedRow::m_op
extern "C" Q_DECL_EXPORT
QSqlTableModelPrivate::Op ritual_get_21QSqlTableModelPrivate11ModifiedRow4m_op(
    QSqlTableModelPrivate::ModifiedRow *self) {
  return self->m_op;
}

//  writes the data member Op QSqlTableModelPrivate::ModifiedRow::m_op
extern "C" Q_DECL_EXPORT
void ritual_set_21QSqlTableModelPrivate11ModifiedRow4m_op(
    QSqlTableModelPrivate::ModifiedRow *self,
    QSqlTableModelPrivate::Op value) {
  self->m_op = value;
}

//  reads the data member QSqlRecord
//      QSqlTableModelPrivate::ModifiedRow::m_rec
extern "C" Q_DECL_EXPORT
QSqlRecord *ritual_get_21QSqlTableModelPrivate11ModifiedRow5m_rec(
    QSqlTableModelPrivate::ModifiedRow *self) {
  return &self->m_rec;
}

//  writes the data member QSqlRecord
//      QSqlTableModelPrivate::ModifiedRow::m_rec
extern "C" Q_DECL_EXPORT
void ritual_set_21QSqlTableModelPrivate11ModifiedRow5m_rec(
    QSqlTableModelPrivate::ModifiedRow *self,
    const QSqlRecord *value) {
  self->m_rec = *value;
}

//  reads the data member QSqlRecord
//      QSqlTableModelPrivate::ModifiedRow::m_db_values
extern "C" Q_DECL_EXPORT
QSqlRecord *ritual_get_21QSqlTableModelPrivate11ModifiedRow11m_db_values(
    QSqlTableModelPrivate::ModifiedRow *self) {
  return &self->m_db_values;
}

//  writes the data member QSqlRecord
//      QSqlTableModelPrivate::ModifiedRow::m_db_values
extern "C" Q_DECL_EXPORT
void ritual_set_21QSqlTableModelPrivate11ModifiedRow11m_db_values(
    QSqlTableModelPrivate::ModifiedRow *self,
    const QSqlRecord *value) {
  self->m_db_values = *value;
}

//  reads the data member bool
//      QSqlTableModelPrivate::ModifiedRow::m_submitted
extern "C" Q_DECL_EXPORT
bool ritual_get_21QSqlTableModelPrivate11ModifiedRow11m_submitted(
    QSqlTableModelPrivate::ModifiedRow *self) {
  return self->m_submitted;
}

//  writes the data member bool
//      QSqlTableModelPrivate::ModifiedRow::m_submitted
extern "C" Q_DECL_EXPORT
void ritual_set_21QSqlTableModelPrivate11ModifiedRow11m_submitted(
    QSqlTableModelPrivate::ModifiedRow *self,
    bool value) {
  self->m_submitted = value;
}

//  reads the data member bool QSqlTableModelPrivate::ModifiedRow::m_insert
extern "C" Q_DECL_EXPORT
bool ritual_get_21QSqlTableModelPrivate11ModifiedRow8m_insert(
    QSqlTableModelPrivate::ModifiedRow *self) {
  return self->m_insert;
}

//  writes the data member bool QSqlTableModelPrivate::ModifiedRow::m_insert
extern "C" Q_DECL_EXPORT
void ritual_set_21QSqlTableModelPrivate11ModifiedRow8m_insert(
    QSqlTableModelPrivate::ModifiedRow *self,
    bool value) {
  self->m_insert = value;
}

#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(sqlmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(sqlmodel)
#if QT_CONFIG(sqlmodel)

//  the QMetaType of QSqlTableModelPrivate::ModifiedRow, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSqlTableModelPrivate_ModifiedRow() {
  return new QMetaType(QMetaType::fromType<QSqlTableModelPrivate::ModifiedRow>());
}

#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(sqlmodel)
