//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectPackets::QSQ_::QSQ_()
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::QSQ_ *ritual_ZN20QRemoteObjectPackets4QSQ_C1Ev() {
  return new QRemoteObjectPackets::QSQ_();
}

//  QRemoteObjectPackets::QSQ_::~QSQ_()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets4QSQ_D1Ev(
    QRemoteObjectPackets::QSQ_ *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QRemoteObjectPackets::QSQ_::QSQ_(const QRemoteObjectPackets::QSQ_ &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::QSQ_ *ritual_ZN20QRemoteObjectPackets4QSQ_C1ERKS0_(
    const QRemoteObjectPackets::QSQ_ *other) {
  return new QRemoteObjectPackets::QSQ_(*other);
}

//  reads the data member QByteArray QRemoteObjectPackets::QSQ_::typeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QRemoteObjectPackets4QSQ_8typeName(
    QRemoteObjectPackets::QSQ_ *self) {
  return &self->typeName;
}

//  writes the data member QByteArray QRemoteObjectPackets::QSQ_::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets4QSQ_8typeName(
    QRemoteObjectPackets::QSQ_ *self,
    const QByteArray *value) {
  self->typeName = *value;
}

//  reads the data member QByteArray
//      QRemoteObjectPackets::QSQ_::valueTypeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QRemoteObjectPackets4QSQ_13valueTypeName(
    QRemoteObjectPackets::QSQ_ *self) {
  return &self->valueTypeName;
}

//  writes the data member QByteArray
//      QRemoteObjectPackets::QSQ_::valueTypeName
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets4QSQ_13valueTypeName(
    QRemoteObjectPackets::QSQ_ *self,
    const QByteArray *value) {
  self->valueTypeName = *value;
}

//  reads the data member QByteArray QRemoteObjectPackets::QSQ_::values
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QRemoteObjectPackets4QSQ_6values(
    QRemoteObjectPackets::QSQ_ *self) {
  return &self->values;
}

//  writes the data member QByteArray QRemoteObjectPackets::QSQ_::values
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets4QSQ_6values(
    QRemoteObjectPackets::QSQ_ *self,
    const QByteArray *value) {
  self->values = *value;
}
