//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopengl_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qopengl_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qversionnumber.h>
#include <QtCore/qbytearray.h>

//  QOpenGLConfig::Gpu::Gpu()
extern "C" Q_DECL_EXPORT
QOpenGLConfig::Gpu *ritual_ZN13QOpenGLConfig3GpuC1Ev() {
  return new QOpenGLConfig::Gpu();
}

//  bool QOpenGLConfig::Gpu::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QOpenGLConfig3Gpu7isValidEv(
    const QOpenGLConfig::Gpu *self) {
  return self->isValid();
}

//  bool QOpenGLConfig::Gpu::equals(const Gpu &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QOpenGLConfig3Gpu6equalsERKS0_(
    const QOpenGLConfig::Gpu *self,
    const QOpenGLConfig::Gpu *other) {
  return self->equals(*other);
}

//  Gpu QOpenGLConfig::Gpu::fromDevice(uint vendorId, uint deviceId,
//      QVersionNumber driverVersion, const QByteArray &driverDescription)
extern "C" Q_DECL_EXPORT
QOpenGLConfig::Gpu *ritual_ZN13QOpenGLConfig3Gpu10fromDeviceEjj14QVersionNumberRK10QByteArray(
    uint vendorId,
    uint deviceId,
    const QVersionNumber *driverVersion,
    const QByteArray *driverDescription) {
  return new QOpenGLConfig::Gpu(
      QOpenGLConfig::Gpu::fromDevice(
          vendorId,
          deviceId,
          *driverVersion,
          *driverDescription));
}

//  Gpu QOpenGLConfig::Gpu::fromGLVendor(const QByteArray &glVendor)
extern "C" Q_DECL_EXPORT
QOpenGLConfig::Gpu *ritual_ZN13QOpenGLConfig3Gpu12fromGLVendorERK10QByteArray(
    const QByteArray *glVendor) {
  return new QOpenGLConfig::Gpu(QOpenGLConfig::Gpu::fromGLVendor(*glVendor));
}

//  Gpu QOpenGLConfig::Gpu::fromContext()
extern "C" Q_DECL_EXPORT
QOpenGLConfig::Gpu *ritual_ZN13QOpenGLConfig3Gpu11fromContextEv() {
  return new QOpenGLConfig::Gpu(QOpenGLConfig::Gpu::fromContext());
}

//  QOpenGLConfig::Gpu::~Gpu()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QOpenGLConfig3GpuD1Ev(QOpenGLConfig::Gpu *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QOpenGLConfig::Gpu::Gpu(const QOpenGLConfig::Gpu &other)
extern "C" Q_DECL_EXPORT
QOpenGLConfig::Gpu *ritual_ZN13QOpenGLConfig3GpuC1ERKS0_(
    const QOpenGLConfig::Gpu *other) {
  return new QOpenGLConfig::Gpu(*other);
}

//  reads the data member uint QOpenGLConfig::Gpu::vendorId
extern "C" Q_DECL_EXPORT
uint ritual_get_13QOpenGLConfig3Gpu8vendorId(QOpenGLConfig::Gpu *self) {
  return self->vendorId;
}

//  writes the data member uint QOpenGLConfig::Gpu::vendorId
extern "C" Q_DECL_EXPORT
void ritual_set_13QOpenGLConfig3Gpu8vendorId(
    QOpenGLConfig::Gpu *self,
    uint value) {
  self->vendorId = value;
}

//  reads the data member uint QOpenGLConfig::Gpu::deviceId
extern "C" Q_DECL_EXPORT
uint ritual_get_13QOpenGLConfig3Gpu8deviceId(QOpenGLConfig::Gpu *self) {
  return self->deviceId;
}

//  writes the data member uint QOpenGLConfig::Gpu::deviceId
extern "C" Q_DECL_EXPORT
void ritual_set_13QOpenGLConfig3Gpu8deviceId(
    QOpenGLConfig::Gpu *self,
    uint value) {
  self->deviceId = value;
}

//  reads the data member QVersionNumber QOpenGLConfig::Gpu::driverVersion
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_get_13QOpenGLConfig3Gpu13driverVersion(
    QOpenGLConfig::Gpu *self) {
  return &self->driverVersion;
}

//  writes the data member QVersionNumber QOpenGLConfig::Gpu::driverVersion
extern "C" Q_DECL_EXPORT
void ritual_set_13QOpenGLConfig3Gpu13driverVersion(
    QOpenGLConfig::Gpu *self,
    const QVersionNumber *value) {
  self->driverVersion = *value;
}

//  reads the data member QByteArray QOpenGLConfig::Gpu::driverDescription
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13QOpenGLConfig3Gpu17driverDescription(
    QOpenGLConfig::Gpu *self) {
  return &self->driverDescription;
}

//  writes the data member QByteArray QOpenGLConfig::Gpu::driverDescription
extern "C" Q_DECL_EXPORT
void ritual_set_13QOpenGLConfig3Gpu17driverDescription(
    QOpenGLConfig::Gpu *self,
    const QByteArray *value) {
  self->driverDescription = *value;
}

//  reads the data member QByteArray QOpenGLConfig::Gpu::glVendor
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13QOpenGLConfig3Gpu8glVendor(
    QOpenGLConfig::Gpu *self) {
  return &self->glVendor;
}

//  writes the data member QByteArray QOpenGLConfig::Gpu::glVendor
extern "C" Q_DECL_EXPORT
void ritual_set_13QOpenGLConfig3Gpu8glVendor(
    QOpenGLConfig::Gpu *self,
    const QByteArray *value) {
  self->glVendor = *value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QOpenGLConfig::Gpu, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLConfig_Gpu() {
  return new QMetaType(QMetaType::fromType<QOpenGLConfig::Gpu>());
}

#endif  // QT_CONFIG(opengl)
