//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickgraphicsdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickgraphicsdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphicsDevicePrivate::DeviceObjects::~DeviceObjects()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickGraphicsDevicePrivate13DeviceObjectsD1Ev(
    QQuickGraphicsDevicePrivate::DeviceObjects *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickGraphicsDevicePrivate::DeviceObjects::DeviceObjects()
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::DeviceObjects *ritual_ZN27QQuickGraphicsDevicePrivate13DeviceObjectsC1Ev() {
  return new QQuickGraphicsDevicePrivate::DeviceObjects();
}

//  QQuickGraphicsDevicePrivate::DeviceObjects::DeviceObjects(const
//      QQuickGraphicsDevicePrivate::DeviceObjects &other)
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::DeviceObjects *ritual_ZN27QQuickGraphicsDevicePrivate13DeviceObjectsC1ERKS0_(
    const QQuickGraphicsDevicePrivate::DeviceObjects *other) {
  return new QQuickGraphicsDevicePrivate::DeviceObjects(*other);
}

//  reads the data member void *
//      QQuickGraphicsDevicePrivate::DeviceObjects::physicalDevice
extern "C" Q_DECL_EXPORT
void *ritual_get_27QQuickGraphicsDevicePrivate13DeviceObjects14physicalDevice(
    QQuickGraphicsDevicePrivate::DeviceObjects *self) {
  return self->physicalDevice;
}

//  writes the data member void *
//      QQuickGraphicsDevicePrivate::DeviceObjects::physicalDevice
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate13DeviceObjects14physicalDevice(
    QQuickGraphicsDevicePrivate::DeviceObjects *self,
    void *value) {
  self->physicalDevice = value;
}

//  reads the data member void *
//      QQuickGraphicsDevicePrivate::DeviceObjects::device
extern "C" Q_DECL_EXPORT
void *ritual_get_27QQuickGraphicsDevicePrivate13DeviceObjects6device(
    QQuickGraphicsDevicePrivate::DeviceObjects *self) {
  return self->device;
}

//  writes the data member void *
//      QQuickGraphicsDevicePrivate::DeviceObjects::device
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate13DeviceObjects6device(
    QQuickGraphicsDevicePrivate::DeviceObjects *self,
    void *value) {
  self->device = value;
}

//  reads the data member int
//      QQuickGraphicsDevicePrivate::DeviceObjects::queueFamilyIndex
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickGraphicsDevicePrivate13DeviceObjects16queueFamilyIndex(
    QQuickGraphicsDevicePrivate::DeviceObjects *self) {
  return self->queueFamilyIndex;
}

//  writes the data member int
//      QQuickGraphicsDevicePrivate::DeviceObjects::queueFamilyIndex
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate13DeviceObjects16queueFamilyIndex(
    QQuickGraphicsDevicePrivate::DeviceObjects *self,
    int value) {
  self->queueFamilyIndex = value;
}

//  reads the data member int
//      QQuickGraphicsDevicePrivate::DeviceObjects::queueIndex
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickGraphicsDevicePrivate13DeviceObjects10queueIndex(
    QQuickGraphicsDevicePrivate::DeviceObjects *self) {
  return self->queueIndex;
}

//  writes the data member int
//      QQuickGraphicsDevicePrivate::DeviceObjects::queueIndex
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate13DeviceObjects10queueIndex(
    QQuickGraphicsDevicePrivate::DeviceObjects *self,
    int value) {
  self->queueIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickGraphicsDevicePrivate::DeviceObjects, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphicsDevicePrivate_DeviceObjects() {
  return new QMetaType(QMetaType::fromType<QQuickGraphicsDevicePrivate::DeviceObjects>());
}
