//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickgraphicsdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickgraphicsdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphicsDevicePrivate::PhysicalDevice::~PhysicalDevice()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickGraphicsDevicePrivate14PhysicalDeviceD1Ev(
    QQuickGraphicsDevicePrivate::PhysicalDevice *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickGraphicsDevicePrivate::PhysicalDevice::PhysicalDevice()
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::PhysicalDevice *ritual_ZN27QQuickGraphicsDevicePrivate14PhysicalDeviceC1Ev() {
  return new QQuickGraphicsDevicePrivate::PhysicalDevice();
}

//  QQuickGraphicsDevicePrivate::PhysicalDevice::PhysicalDevice(const
//      QQuickGraphicsDevicePrivate::PhysicalDevice &other)
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::PhysicalDevice *ritual_ZN27QQuickGraphicsDevicePrivate14PhysicalDeviceC1ERKS0_(
    const QQuickGraphicsDevicePrivate::PhysicalDevice *other) {
  return new QQuickGraphicsDevicePrivate::PhysicalDevice(*other);
}

//  reads the data member void *
//      QQuickGraphicsDevicePrivate::PhysicalDevice::physicalDevice
extern "C" Q_DECL_EXPORT
void *ritual_get_27QQuickGraphicsDevicePrivate14PhysicalDevice14physicalDevice(
    QQuickGraphicsDevicePrivate::PhysicalDevice *self) {
  return self->physicalDevice;
}

//  writes the data member void *
//      QQuickGraphicsDevicePrivate::PhysicalDevice::physicalDevice
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate14PhysicalDevice14physicalDevice(
    QQuickGraphicsDevicePrivate::PhysicalDevice *self,
    void *value) {
  self->physicalDevice = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickGraphicsDevicePrivate::PhysicalDevice, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphicsDevicePrivate_PhysicalDevice() {
  return new QMetaType(QMetaType::fromType<QQuickGraphicsDevicePrivate::PhysicalDevice>());
}
