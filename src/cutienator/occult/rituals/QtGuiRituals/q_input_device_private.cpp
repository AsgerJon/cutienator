//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qinputdevice_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/qinputdevice.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qinputdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>

//  QInputDevice *QInputDevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QInputDevice *ritual_ZN19QInputDevicePrivate6q_funcEv(
    QInputDevicePrivate *self) {
  return self->q_func();
}

//  const QInputDevice *QInputDevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QInputDevice *ritual_ZNK19QInputDevicePrivate6q_funcEv(
    const QInputDevicePrivate *self) {
  return self->q_func();
}

//  QInputDevicePrivate::QInputDevicePrivate(const QString &name, qint64
//      winSysId, QInputDevice::DeviceType type, QInputDevice::Capabilities
//      caps, const QString &seatName)
extern "C" Q_DECL_EXPORT
QInputDevicePrivate *ritual_ZN19QInputDevicePrivateC1ERK7QStringxN12QInputDevice10DeviceTypeE6QFlagsINS3_10CapabilityEES2_(
    const QString *name,
    qint64 winSysId,
    QInputDevice::DeviceType type,
    int caps,
    const QString *seatName) {
  return new QInputDevicePrivate(
      *name,
      winSysId,
      type,
      QFlags<QInputDevice::Capability>::fromInt(caps),
      *seatName);
}

//  QInputDevicePrivate::~QInputDevicePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QInputDevicePrivateD1Ev(QInputDevicePrivate *self) {
  delete self;
}

//  void QInputDevicePrivate::registerDevice(const QInputDevice *dev)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QInputDevicePrivate14registerDeviceEPK12QInputDevice(
    const QInputDevice *dev) {
  QInputDevicePrivate::registerDevice(dev);
}

//  void QInputDevicePrivate::unregisterDevice(const QInputDevice *dev)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QInputDevicePrivate16unregisterDeviceEPK12QInputDevice(
    const QInputDevice *dev) {
  QInputDevicePrivate::unregisterDevice(dev);
}

//  bool QInputDevicePrivate::isRegistered(const QInputDevice *dev)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QInputDevicePrivate12isRegisteredEPK12QInputDevice(
    const QInputDevice *dev) {
  return QInputDevicePrivate::isRegistered(dev);
}

//  const QInputDevice *QInputDevicePrivate::fromId(qint64 systemId)
extern "C" Q_DECL_EXPORT
const QInputDevice *ritual_ZN19QInputDevicePrivate6fromIdEx(
    qint64 systemId) {
  return QInputDevicePrivate::fromId(systemId);
}

//  void QInputDevicePrivate::setAvailableVirtualGeometry(QRect a)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QInputDevicePrivate27setAvailableVirtualGeometryE5QRect(
    QInputDevicePrivate *self,
    const QRect *a) {
  self->setAvailableVirtualGeometry(*a);
}

//  void QInputDevicePrivate::setCapabilities(QInputDevice::Capabilities c)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QInputDevicePrivate15setCapabilitiesE6QFlagsIN12QInputDevice10CapabilityEE(
    QInputDevicePrivate *self,
    int c) {
  self->setCapabilities(QFlags<QInputDevice::Capability>::fromInt(c));
}

//  QInputDevicePrivate *QInputDevicePrivate::get(QInputDevice *q)
extern "C" Q_DECL_EXPORT
QInputDevicePrivate *ritual_ZN19QInputDevicePrivate3getEP12QInputDevice(
    QInputDevice *q) {
  return QInputDevicePrivate::get(q);
}

//  const QInputDevicePrivate *QInputDevicePrivate::get(const QInputDevice
//      *q)
extern "C" Q_DECL_EXPORT
const QInputDevicePrivate *ritual_ZN19QInputDevicePrivate3getEPK12QInputDevice(
    const QInputDevice *q) {
  return QInputDevicePrivate::get(q);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QInputDevicePrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QInputDevicePrivate4name(QInputDevicePrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QInputDevicePrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_19QInputDevicePrivate4name(
    QInputDevicePrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QInputDevicePrivate::seatName
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QInputDevicePrivate8seatName(
    QInputDevicePrivate *self) {
  return new QString(self->seatName);
}

//  writes the data member QString QInputDevicePrivate::seatName
extern "C" Q_DECL_EXPORT
void ritual_set_19QInputDevicePrivate8seatName(
    QInputDevicePrivate *self,
    const QString *value) {
  self->seatName = *value;
}

//  reads the data member QString QInputDevicePrivate::busId
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QInputDevicePrivate5busId(QInputDevicePrivate *self) {
  return new QString(self->busId);
}

//  writes the data member QString QInputDevicePrivate::busId
extern "C" Q_DECL_EXPORT
void ritual_set_19QInputDevicePrivate5busId(
    QInputDevicePrivate *self,
    const QString *value) {
  self->busId = *value;
}

//  reads the data member QRect QInputDevicePrivate::availableVirtualGeometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_19QInputDevicePrivate24availableVirtualGeometry(
    QInputDevicePrivate *self) {
  return &self->availableVirtualGeometry;
}

//  writes the data member QRect
//      QInputDevicePrivate::availableVirtualGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_19QInputDevicePrivate24availableVirtualGeometry(
    QInputDevicePrivate *self,
    const QRect *value) {
  self->availableVirtualGeometry = *value;
}

//  reads the data member void * QInputDevicePrivate::qqExtra
extern "C" Q_DECL_EXPORT
void *ritual_get_19QInputDevicePrivate7qqExtra(QInputDevicePrivate *self) {
  return self->qqExtra;
}

//  writes the data member void * QInputDevicePrivate::qqExtra
extern "C" Q_DECL_EXPORT
void ritual_set_19QInputDevicePrivate7qqExtra(
    QInputDevicePrivate *self,
    void *value) {
  self->qqExtra = value;
}

//  reads the data member qint64 QInputDevicePrivate::systemId
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QInputDevicePrivate8systemId(QInputDevicePrivate *self) {
  return self->systemId;
}

//  writes the data member qint64 QInputDevicePrivate::systemId
extern "C" Q_DECL_EXPORT
void ritual_set_19QInputDevicePrivate8systemId(
    QInputDevicePrivate *self,
    qint64 value) {
  self->systemId = value;
}

//  reads the data member QInputDevice::Capabilities
//      QInputDevicePrivate::capabilities
extern "C" Q_DECL_EXPORT
int ritual_get_19QInputDevicePrivate12capabilities(
    QInputDevicePrivate *self) {
  return static_cast<int>(self->capabilities.toInt());
}

//  writes the data member QInputDevice::Capabilities
//      QInputDevicePrivate::capabilities
extern "C" Q_DECL_EXPORT
void ritual_set_19QInputDevicePrivate12capabilities(
    QInputDevicePrivate *self,
    int value) {
  self->capabilities = QFlags<QInputDevice::Capability>::fromInt(value);
}

//  reads the data member QInputDevice::DeviceType
//      QInputDevicePrivate::deviceType
extern "C" Q_DECL_EXPORT
QInputDevice::DeviceType ritual_get_19QInputDevicePrivate10deviceType(
    QInputDevicePrivate *self) {
  return self->deviceType;
}

//  writes the data member QInputDevice::DeviceType
//      QInputDevicePrivate::deviceType
extern "C" Q_DECL_EXPORT
void ritual_set_19QInputDevicePrivate10deviceType(
    QInputDevicePrivate *self,
    QInputDevice::DeviceType value) {
  self->deviceType = value;
}

//  reads the data member bool QInputDevicePrivate::pointingDeviceType
extern "C" Q_DECL_EXPORT
bool ritual_get_19QInputDevicePrivate18pointingDeviceType(
    QInputDevicePrivate *self) {
  return self->pointingDeviceType;
}

//  writes the data member bool QInputDevicePrivate::pointingDeviceType
extern "C" Q_DECL_EXPORT
void ritual_set_19QInputDevicePrivate18pointingDeviceType(
    QInputDevicePrivate *self,
    bool value) {
  self->pointingDeviceType = value;
}
