//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectPackets::QAS_::QAS_()
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::QAS_ *ritual_ZN20QRemoteObjectPackets4QAS_C1Ev() {
  return new QRemoteObjectPackets::QAS_();
}

//  QRemoteObjectPackets::QAS_::~QAS_()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets4QAS_D1Ev(
    QRemoteObjectPackets::QAS_ *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QRemoteObjectPackets::QAS_::QAS_(const QRemoteObjectPackets::QAS_ &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::QAS_ *ritual_ZN20QRemoteObjectPackets4QAS_C1ERKS0_(
    const QRemoteObjectPackets::QAS_ *other) {
  return new QRemoteObjectPackets::QAS_(*other);
}

//  reads the data member QByteArray QRemoteObjectPackets::QAS_::typeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QRemoteObjectPackets4QAS_8typeName(
    QRemoteObjectPackets::QAS_ *self) {
  return &self->typeName;
}

//  writes the data member QByteArray QRemoteObjectPackets::QAS_::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets4QAS_8typeName(
    QRemoteObjectPackets::QAS_ *self,
    const QByteArray *value) {
  self->typeName = *value;
}

//  reads the data member QByteArray QRemoteObjectPackets::QAS_::keyTypeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QRemoteObjectPackets4QAS_11keyTypeName(
    QRemoteObjectPackets::QAS_ *self) {
  return &self->keyTypeName;
}

//  writes the data member QByteArray QRemoteObjectPackets::QAS_::keyTypeName
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets4QAS_11keyTypeName(
    QRemoteObjectPackets::QAS_ *self,
    const QByteArray *value) {
  self->keyTypeName = *value;
}

//  reads the data member QByteArray
//      QRemoteObjectPackets::QAS_::valueTypeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QRemoteObjectPackets4QAS_13valueTypeName(
    QRemoteObjectPackets::QAS_ *self) {
  return &self->valueTypeName;
}

//  writes the data member QByteArray
//      QRemoteObjectPackets::QAS_::valueTypeName
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets4QAS_13valueTypeName(
    QRemoteObjectPackets::QAS_ *self,
    const QByteArray *value) {
  self->valueTypeName = *value;
}

//  reads the data member QByteArray QRemoteObjectPackets::QAS_::values
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QRemoteObjectPackets4QAS_6values(
    QRemoteObjectPackets::QAS_ *self) {
  return &self->values;
}

//  writes the data member QByteArray QRemoteObjectPackets::QAS_::values
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets4QAS_6values(
    QRemoteObjectPackets::QAS_ *self,
    const QByteArray *value) {
  self->values = *value;
}
