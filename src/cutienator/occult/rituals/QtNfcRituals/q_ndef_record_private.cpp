//  Written by dev_tooling.RitualGenerator from the records of
//  QtNfc/6.12.0/QtNfc/private/qndefrecord_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtNfc/private/qtnfcglobal_p.h>
#include <QtNfc/QtNfc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNfc/private/qndefrecord_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QNdefRecordPrivate::QNdefRecordPrivate()
extern "C" Q_DECL_EXPORT
QNdefRecordPrivate *ritual_ZN18QNdefRecordPrivateC1Ev() {
  return new QNdefRecordPrivate();
}

//  QNdefRecordPrivate::~QNdefRecordPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QNdefRecordPrivateD1Ev(QNdefRecordPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QNdefRecordPrivate::QNdefRecordPrivate(const QNdefRecordPrivate &other)
extern "C" Q_DECL_EXPORT
QNdefRecordPrivate *ritual_ZN18QNdefRecordPrivateC1ERKS_(
    const QNdefRecordPrivate *other) {
  return new QNdefRecordPrivate(*other);
}

//  reads the data member unsigned int QNdefRecordPrivate::typeNameFormat
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_18QNdefRecordPrivate14typeNameFormat(
    QNdefRecordPrivate *self) {
  return self->typeNameFormat;
}

//  writes the data member unsigned int QNdefRecordPrivate::typeNameFormat
extern "C" Q_DECL_EXPORT
void ritual_set_18QNdefRecordPrivate14typeNameFormat(
    QNdefRecordPrivate *self,
    unsigned int value) {
  self->typeNameFormat = value;
}

//  reads the data member QByteArray QNdefRecordPrivate::type
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QNdefRecordPrivate4type(QNdefRecordPrivate *self) {
  return &self->type;
}

//  writes the data member QByteArray QNdefRecordPrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_18QNdefRecordPrivate4type(
    QNdefRecordPrivate *self,
    const QByteArray *value) {
  self->type = *value;
}

//  reads the data member QByteArray QNdefRecordPrivate::id
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QNdefRecordPrivate2id(QNdefRecordPrivate *self) {
  return &self->id;
}

//  writes the data member QByteArray QNdefRecordPrivate::id
extern "C" Q_DECL_EXPORT
void ritual_set_18QNdefRecordPrivate2id(
    QNdefRecordPrivate *self,
    const QByteArray *value) {
  self->id = *value;
}

//  reads the data member QByteArray QNdefRecordPrivate::payload
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QNdefRecordPrivate7payload(
    QNdefRecordPrivate *self) {
  return &self->payload;
}

//  writes the data member QByteArray QNdefRecordPrivate::payload
extern "C" Q_DECL_EXPORT
void ritual_set_18QNdefRecordPrivate7payload(
    QNdefRecordPrivate *self,
    const QByteArray *value) {
  self->payload = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QNdefRecordPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNdefRecordPrivate() {
  return new QMetaType(QMetaType::fromType<QNdefRecordPrivate>());
}
