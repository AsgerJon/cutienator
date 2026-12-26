//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiDriverInfo, a struct: which graphics card a QRhi draws with. Qt
//  declares it in 'rhi/qrhi.h' and gives its objects in 'QRhi::driverInfo'.
//  It has data members alone, each read and written by rituals of its own.
//  The dev tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QRhiDriverInfo::QRhiDriverInfo(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_cute_rhi_driver_info_new() {
  return new QRhiDriverInfo();
}

//  QRhiDriverInfo::QRhiDriverInfo(const QRhiDriverInfo &other), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_cute_rhi_driver_info_copy(
    const QRhiDriverInfo *other) {
  return new QRhiDriverInfo(*other);
}

//  QRhiDriverInfo::~QRhiDriverInfo(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_driver_info_drop(QRhiDriverInfo *self) {
  delete self;
}

//  gives where the data member QByteArray QRhiDriverInfo::deviceName is
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_rhi_driver_info_device_name(QRhiDriverInfo *self) {
  return &self->deviceName;
}

//  writes the data member QByteArray QRhiDriverInfo::deviceName
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_driver_info_set_device_name(
    QRhiDriverInfo *self,
    const QByteArray *value) {
  self->deviceName = *value;
}

//  reads the data member quint64 QRhiDriverInfo::deviceId
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_rhi_driver_info_device_id(const QRhiDriverInfo *self) {
  return self->deviceId;
}

//  writes the data member quint64 QRhiDriverInfo::deviceId
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_driver_info_set_device_id(
    QRhiDriverInfo *self,
    quint64 value) {
  self->deviceId = value;
}

//  reads the data member quint64 QRhiDriverInfo::vendorId
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_rhi_driver_info_vendor_id(const QRhiDriverInfo *self) {
  return self->vendorId;
}

//  writes the data member quint64 QRhiDriverInfo::vendorId
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_driver_info_set_vendor_id(
    QRhiDriverInfo *self,
    quint64 value) {
  self->vendorId = value;
}

//  reads the data member QRhiDriverInfo::DeviceType
//      QRhiDriverInfo::deviceType
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_driver_info_device_type(const QRhiDriverInfo *self) {
  return static_cast<int>(self->deviceType);
}

//  writes the data member QRhiDriverInfo::DeviceType
//      QRhiDriverInfo::deviceType
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_driver_info_set_device_type(
    QRhiDriverInfo *self,
    int value) {
  self->deviceType = static_cast<QRhiDriverInfo::DeviceType>(value);
}

//  the QMetaType of QRhiDriverInfo,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiDriverInfo() {
  return new QMetaType(QMetaType::fromType<QRhiDriverInfo>());
}

