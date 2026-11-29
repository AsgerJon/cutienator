//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcborcommon.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcborcommon.h>
#include <QtCore/qstring.h>

//  Code QCborError::operator QCborError::Code() const
extern "C" Q_DECL_EXPORT
QCborError::Code ritual_ZNK10QCborErrorcvNS_4CodeEEv(
    const QCborError *self) {
  return self->operator QCborError::Code();
}

//  QString QCborError::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QCborError8toStringEv(const QCborError *self) {
  return new QString(self->toString());
}

//  QCborError::~QCborError()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCborErrorD1Ev(QCborError *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCborError::QCborError()
extern "C" Q_DECL_EXPORT
QCborError *ritual_ZN10QCborErrorC1Ev() {
  return new QCborError();
}

//  QCborError::QCborError(const QCborError &other)
extern "C" Q_DECL_EXPORT
QCborError *ritual_ZN10QCborErrorC1ERKS_(const QCborError *other) {
  return new QCborError(*other);
}

//  reads the data member Code QCborError::c
extern "C" Q_DECL_EXPORT
QCborError::Code ritual_get_10QCborError1c(QCborError *self) {
  return self->c;
}

//  writes the data member Code QCborError::c
extern "C" Q_DECL_EXPORT
void ritual_set_10QCborError1c(QCborError *self, QCborError::Code value) {
  self->c = value;
}
