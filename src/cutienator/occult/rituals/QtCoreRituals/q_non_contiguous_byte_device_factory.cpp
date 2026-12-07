//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qnoncontiguousbytedevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qnoncontiguousbytedevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <memory>
#include <QtCore/QByteArray>

//  QNonContiguousByteDevice
//      *QNonContiguousByteDeviceFactory::create(QIODevice *device)
extern "C" Q_DECL_EXPORT
QNonContiguousByteDevice *ritual_ZN31QNonContiguousByteDeviceFactory6createEP9QIODevice(
    QIODevice *device) {
  return QNonContiguousByteDeviceFactory::create(device);
}

//  std::shared_ptr<QNonContiguousByteDevice>
//      QNonContiguousByteDeviceFactory::createShared(QIODevice *device)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QNonContiguousByteDevice> *ritual_ZN31QNonContiguousByteDeviceFactory12createSharedEP9QIODevice(
    QIODevice *device) {
  return new std::shared_ptr<QNonContiguousByteDevice>(
      QNonContiguousByteDeviceFactory::createShared(
          device));
}

//  QNonContiguousByteDevice *QNonContiguousByteDeviceFactory::create(const
//      QByteArray &byteArray)
extern "C" Q_DECL_EXPORT
QNonContiguousByteDevice *ritual_ZN31QNonContiguousByteDeviceFactory6createERK10QByteArray(
    const QByteArray *byteArray) {
  return QNonContiguousByteDeviceFactory::create(*byteArray);
}

//  std::shared_ptr<QNonContiguousByteDevice>
//      QNonContiguousByteDeviceFactory::createShared(const QByteArray
//      &byteArray)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QNonContiguousByteDevice> *ritual_ZN31QNonContiguousByteDeviceFactory12createSharedERK10QByteArray(
    const QByteArray *byteArray) {
  return new std::shared_ptr<QNonContiguousByteDevice>(
      QNonContiguousByteDeviceFactory::createShared(
          *byteArray));
}

//  QNonContiguousByteDevice
//      *QNonContiguousByteDeviceFactory::create(std::shared_ptr<QRingBuffer>
//      ringBuffer)
extern "C" Q_DECL_EXPORT
QNonContiguousByteDevice *ritual_ZN31QNonContiguousByteDeviceFactory6createESt10shared_ptrI11QRingBufferE(
    const std::shared_ptr<QRingBuffer> *ringBuffer) {
  return QNonContiguousByteDeviceFactory::create(*ringBuffer);
}

//  std::shared_ptr<QNonContiguousByteDevice> QNonContiguousByteDeviceFactory
//      ::createShared(std::shared_ptr<QRingBuffer> ringBuffer)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QNonContiguousByteDevice> *ritual_ZN31QNonContiguousByteDeviceFactory12createSharedESt10shared_ptrI11QRingBufferE(
    const std::shared_ptr<QRingBuffer> *ringBuffer) {
  return new std::shared_ptr<QNonContiguousByteDevice>(
      QNonContiguousByteDeviceFactory::createShared(
          *ringBuffer));
}

//  QIODevice *QNonContiguousByteDeviceFactory::wrap(QNonContiguousByteDevice
//      *byteDevice)
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZN31QNonContiguousByteDeviceFactory4wrapEP24QNonContiguousByteDevice(
    QNonContiguousByteDevice *byteDevice) {
  return QNonContiguousByteDeviceFactory::wrap(byteDevice);
}

//  QNonContiguousByteDeviceFactory::~QNonContiguousByteDeviceFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QNonContiguousByteDeviceFactoryD1Ev(
    QNonContiguousByteDeviceFactory *self) {
  delete self;
}

//  a std::shared_ptr<QNonContiguousByteDevice> a ritual of
//      QNonContiguousByteDeviceFactory gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QNonContiguousByteDeviceFactory__std_shared_ptr_QNonContiguousByteDevice(
    std::shared_ptr<QNonContiguousByteDevice> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QNonContiguousByteDeviceFactory::QNonContiguousByteDeviceFactory()
extern "C" Q_DECL_EXPORT
QNonContiguousByteDeviceFactory *ritual_ZN31QNonContiguousByteDeviceFactoryC1Ev() {
  return new QNonContiguousByteDeviceFactory();
}

//  QNonContiguousByteDeviceFactory::QNonContiguousByteDeviceFactory(const
//      QNonContiguousByteDeviceFactory &other)
extern "C" Q_DECL_EXPORT
QNonContiguousByteDeviceFactory *ritual_ZN31QNonContiguousByteDeviceFactoryC1ERKS_(
    const QNonContiguousByteDeviceFactory *other) {
  return new QNonContiguousByteDeviceFactory(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/private/qringbuffer_p.h>

//  a std::shared_ptr<QNonContiguousByteDevice> Python holds (get)
extern "C" Q_DECL_EXPORT
QNonContiguousByteDevice *ritual_get_QNonContiguousByteDeviceFactory__ssp_QNonContiguousByteDevice(
    std::shared_ptr<QNonContiguousByteDevice> *self) {
  return self->get();
}

//  a std::shared_ptr<QNonContiguousByteDevice> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QNonContiguousByteDevice> *ritual_share_QNonContiguousByteDeviceFactory__ssp_QNonContiguousByteDevice(
    QNonContiguousByteDevice *self) {
  return new std::shared_ptr<QNonContiguousByteDevice>(self);
}

//  a std::shared_ptr<QNonContiguousByteDevice> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QNonContiguousByteDeviceFactory__ssp_QNonContiguousByteDevice(
    std::shared_ptr<QNonContiguousByteDevice> *self) {
  delete self;
}

//  a std::shared_ptr<QRingBuffer> Python holds (get)
extern "C" Q_DECL_EXPORT
QRingBuffer *ritual_get_QNonContiguousByteDeviceFactory__ssp_QRingBuffer(
    std::shared_ptr<QRingBuffer> *self) {
  return self->get();
}

//  a std::shared_ptr<QRingBuffer> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QRingBuffer> *ritual_share_QNonContiguousByteDeviceFactory__ssp_QRingBuffer(
    QRingBuffer *self) {
  return new std::shared_ptr<QRingBuffer>(self);
}

//  a std::shared_ptr<QRingBuffer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QNonContiguousByteDeviceFactory__ssp_QRingBuffer(
    std::shared_ptr<QRingBuffer> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QNonContiguousByteDeviceFactory, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNonContiguousByteDeviceFactory() {
  return new QMetaType(QMetaType::fromType<QNonContiguousByteDeviceFactory>());
}
