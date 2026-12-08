//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectnode_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRemoteObjectNodePrivate::SourceInfo::~SourceInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRemoteObjectNodePrivate10SourceInfoD1Ev(
    QRemoteObjectNodePrivate::SourceInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  QRemoteObjectNodePrivate::SourceInfo::SourceInfo()
extern "C" Q_DECL_EXPORT
QRemoteObjectNodePrivate::SourceInfo *ritual_ZN24QRemoteObjectNodePrivate10SourceInfoC1Ev() {
  return new QRemoteObjectNodePrivate::SourceInfo();
}

//  QRemoteObjectNodePrivate::SourceInfo::SourceInfo(const
//      QRemoteObjectNodePrivate::SourceInfo &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectNodePrivate::SourceInfo *ritual_ZN24QRemoteObjectNodePrivate10SourceInfoC1ERKS0_(
    const QRemoteObjectNodePrivate::SourceInfo *other) {
  return new QRemoteObjectNodePrivate::SourceInfo(*other);
}

//  reads the data member QtROIoDeviceBase *
//      QRemoteObjectNodePrivate::SourceInfo::device
extern "C" Q_DECL_EXPORT
QtROIoDeviceBase *ritual_get_24QRemoteObjectNodePrivate10SourceInfo6device(
    QRemoteObjectNodePrivate::SourceInfo *self) {
  return self->device;
}

//  writes the data member QtROIoDeviceBase *
//      QRemoteObjectNodePrivate::SourceInfo::device
extern "C" Q_DECL_EXPORT
void ritual_set_24QRemoteObjectNodePrivate10SourceInfo6device(
    QRemoteObjectNodePrivate::SourceInfo *self,
    QtROIoDeviceBase *value) {
  self->device = value;
}

//  reads the data member QString
//      QRemoteObjectNodePrivate::SourceInfo::typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QRemoteObjectNodePrivate10SourceInfo8typeName(
    QRemoteObjectNodePrivate::SourceInfo *self) {
  return new QString(self->typeName);
}

//  writes the data member QString
//      QRemoteObjectNodePrivate::SourceInfo::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_24QRemoteObjectNodePrivate10SourceInfo8typeName(
    QRemoteObjectNodePrivate::SourceInfo *self,
    const QString *value) {
  self->typeName = *value;
}

//  reads the data member QByteArray
//      QRemoteObjectNodePrivate::SourceInfo::objectSignature
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QRemoteObjectNodePrivate10SourceInfo15objectSignature(
    QRemoteObjectNodePrivate::SourceInfo *self) {
  return &self->objectSignature;
}

//  writes the data member QByteArray
//      QRemoteObjectNodePrivate::SourceInfo::objectSignature
extern "C" Q_DECL_EXPORT
void ritual_set_24QRemoteObjectNodePrivate10SourceInfo15objectSignature(
    QRemoteObjectNodePrivate::SourceInfo *self,
    const QByteArray *value) {
  self->objectSignature = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectNodePrivate::SourceInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectNodePrivate_SourceInfo() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectNodePrivate::SourceInfo>());
}
