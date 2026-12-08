//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiDriverInfo::~QRhiDriverInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QRhiDriverInfoD1Ev(QRhiDriverInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QRhiDriverInfo::QRhiDriverInfo()
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_ZN14QRhiDriverInfoC1Ev() {
  return new QRhiDriverInfo();
}

//  QRhiDriverInfo::QRhiDriverInfo(const QRhiDriverInfo &other)
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_ZN14QRhiDriverInfoC1ERKS_(
    const QRhiDriverInfo *other) {
  return new QRhiDriverInfo(*other);
}

//  reads the data member QByteArray QRhiDriverInfo::deviceName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QRhiDriverInfo10deviceName(QRhiDriverInfo *self) {
  return &self->deviceName;
}

//  writes the data member QByteArray QRhiDriverInfo::deviceName
extern "C" Q_DECL_EXPORT
void ritual_set_14QRhiDriverInfo10deviceName(
    QRhiDriverInfo *self,
    const QByteArray *value) {
  self->deviceName = *value;
}

//  reads the data member quint64 QRhiDriverInfo::deviceId
extern "C" Q_DECL_EXPORT
quint64 ritual_get_14QRhiDriverInfo8deviceId(QRhiDriverInfo *self) {
  return self->deviceId;
}

//  writes the data member quint64 QRhiDriverInfo::deviceId
extern "C" Q_DECL_EXPORT
void ritual_set_14QRhiDriverInfo8deviceId(
    QRhiDriverInfo *self,
    quint64 value) {
  self->deviceId = value;
}

//  reads the data member quint64 QRhiDriverInfo::vendorId
extern "C" Q_DECL_EXPORT
quint64 ritual_get_14QRhiDriverInfo8vendorId(QRhiDriverInfo *self) {
  return self->vendorId;
}

//  writes the data member quint64 QRhiDriverInfo::vendorId
extern "C" Q_DECL_EXPORT
void ritual_set_14QRhiDriverInfo8vendorId(
    QRhiDriverInfo *self,
    quint64 value) {
  self->vendorId = value;
}

//  reads the data member DeviceType QRhiDriverInfo::deviceType
extern "C" Q_DECL_EXPORT
QRhiDriverInfo::DeviceType ritual_get_14QRhiDriverInfo10deviceType(
    QRhiDriverInfo *self) {
  return self->deviceType;
}

//  writes the data member DeviceType QRhiDriverInfo::deviceType
extern "C" Q_DECL_EXPORT
void ritual_set_14QRhiDriverInfo10deviceType(
    QRhiDriverInfo *self,
    QRhiDriverInfo::DeviceType value) {
  self->deviceType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiDriverInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiDriverInfo() {
  return new QMetaType(QMetaType::fromType<QRhiDriverInfo>());
}
