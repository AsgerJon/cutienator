//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcborvalue.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcborvalue.h>
#include <QtCore/qstring.h>

//  QString QCborParserError::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QCborParserError11errorStringEv(
    const QCborParserError *self) {
  return new QString(self->errorString());
}

//  QCborParserError::~QCborParserError()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QCborParserErrorD1Ev(QCborParserError *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qcborcommon.h>

//  QCborParserError::QCborParserError()
extern "C" Q_DECL_EXPORT
QCborParserError *ritual_ZN16QCborParserErrorC1Ev() {
  return new QCborParserError();
}

//  QCborParserError::QCborParserError(const QCborParserError &other)
extern "C" Q_DECL_EXPORT
QCborParserError *ritual_ZN16QCborParserErrorC1ERKS_(
    const QCborParserError *other) {
  return new QCborParserError(*other);
}

//  reads the data member qint64 QCborParserError::offset
extern "C" Q_DECL_EXPORT
qint64 ritual_get_16QCborParserError6offset(QCborParserError *self) {
  return self->offset;
}

//  writes the data member qint64 QCborParserError::offset
extern "C" Q_DECL_EXPORT
void ritual_set_16QCborParserError6offset(
    QCborParserError *self,
    qint64 value) {
  self->offset = value;
}

//  reads the data member QCborError QCborParserError::error
extern "C" Q_DECL_EXPORT
QCborError *ritual_get_16QCborParserError5error(QCborParserError *self) {
  return &self->error;
}

//  writes the data member QCborError QCborParserError::error
extern "C" Q_DECL_EXPORT
void ritual_set_16QCborParserError5error(
    QCborParserError *self,
    const QCborError *value) {
  self->error = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCborParserError, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCborParserError() {
  return new QMetaType(QMetaType::fromType<QCborParserError>());
}
