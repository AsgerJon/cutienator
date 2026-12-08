//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiBufferDataPrivate::QRhiBufferDataPrivate()
extern "C" Q_DECL_EXPORT
QRhiBufferDataPrivate *ritual_ZN21QRhiBufferDataPrivateC1Ev() {
  return new QRhiBufferDataPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  reads the data member int QRhiBufferDataPrivate::ref
extern "C" Q_DECL_EXPORT
int ritual_get_21QRhiBufferDataPrivate3ref(QRhiBufferDataPrivate *self) {
  return self->ref;
}

//  writes the data member int QRhiBufferDataPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_21QRhiBufferDataPrivate3ref(
    QRhiBufferDataPrivate *self,
    int value) {
  self->ref = value;
}

//  reads the data member quint32 QRhiBufferDataPrivate::size
extern "C" Q_DECL_EXPORT
quint32 ritual_get_21QRhiBufferDataPrivate4size(
    QRhiBufferDataPrivate *self) {
  return self->size;
}

//  writes the data member quint32 QRhiBufferDataPrivate::size
extern "C" Q_DECL_EXPORT
void ritual_set_21QRhiBufferDataPrivate4size(
    QRhiBufferDataPrivate *self,
    quint32 value) {
  self->size = value;
}

//  reads the data member QByteArray QRhiBufferDataPrivate::largeData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_21QRhiBufferDataPrivate9largeData(
    QRhiBufferDataPrivate *self) {
  return &self->largeData;
}

//  writes the data member QByteArray QRhiBufferDataPrivate::largeData
extern "C" Q_DECL_EXPORT
void ritual_set_21QRhiBufferDataPrivate9largeData(
    QRhiBufferDataPrivate *self,
    const QByteArray *value) {
  self->largeData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiBufferDataPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiBufferDataPrivate() {
  return new QMetaType(QMetaType::fromType<QRhiBufferDataPrivate>());
}
