//  Written by dev_tooling.RitualGenerator from the records of
//  QtSql/6.12.0/QtSql/private/qsqlresult_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSql/private/qtsqlglobal_p.h>
#include <QtSql/QtSql>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSql/private/qsqlresult_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QHolder::QHolder(const QString &hldr, qsizetype index)
extern "C" Q_DECL_EXPORT
QHolder *ritual_ZN7QHolderC1ERK7QStringx(
    const QString *hldr,
    qsizetype index) {
  return new QHolder(*hldr, index);
}

//  bool QHolder::operator==(const QHolder &h) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QHoldereqERKS_(const QHolder *self, const QHolder *h) {
  return self->operator==(*h);
}

//  bool QHolder::operator!=(const QHolder &h) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QHolderneERKS_(const QHolder *self, const QHolder *h) {
  return self->operator!=(*h);
}

//  QHolder::~QHolder()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QHolderD1Ev(QHolder *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHolder::QHolder(const QHolder &other)
extern "C" Q_DECL_EXPORT
QHolder *ritual_ZN7QHolderC1ERKS_(const QHolder *other) {
  return new QHolder(*other);
}

//  reads the data member QString QHolder::holderName
extern "C" Q_DECL_EXPORT
QString *ritual_get_7QHolder10holderName(QHolder *self) {
  return new QString(self->holderName);
}

//  writes the data member QString QHolder::holderName
extern "C" Q_DECL_EXPORT
void ritual_set_7QHolder10holderName(QHolder *self, const QString *value) {
  self->holderName = *value;
}

//  reads the data member qsizetype QHolder::holderPos
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_7QHolder9holderPos(QHolder *self) {
  return self->holderPos;
}

//  writes the data member qsizetype QHolder::holderPos
extern "C" Q_DECL_EXPORT
void ritual_set_7QHolder9holderPos(QHolder *self, qsizetype value) {
  self->holderPos = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHolder, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHolder() {
  return new QMetaType(QMetaType::fromType<QHolder>());
}
