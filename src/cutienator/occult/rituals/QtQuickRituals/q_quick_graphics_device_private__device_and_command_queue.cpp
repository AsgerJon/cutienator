//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickgraphicsdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickgraphicsdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::~DeviceAndCommandQueu
//      e()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickGraphicsDevicePrivate21DeviceAndCommandQueueD1Ev(
    QQuickGraphicsDevicePrivate::DeviceAndCommandQueue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::DeviceAndCommandQueue
//      ()
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::DeviceAndCommandQueue *ritual_ZN27QQuickGraphicsDevicePrivate21DeviceAndCommandQueueC1Ev() {
  return new QQuickGraphicsDevicePrivate::DeviceAndCommandQueue();
}

//  QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::DeviceAndCommandQueue
//      (const QQuickGraphicsDevicePrivate::DeviceAndCommandQueue &other)
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::DeviceAndCommandQueue *ritual_ZN27QQuickGraphicsDevicePrivate21DeviceAndCommandQueueC1ERKS0_(
    const QQuickGraphicsDevicePrivate::DeviceAndCommandQueue *other) {
  return new QQuickGraphicsDevicePrivate::DeviceAndCommandQueue(*other);
}

//  reads the data member void *
//      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::device
extern "C" Q_DECL_EXPORT
void *ritual_get_27QQuickGraphicsDevicePrivate21DeviceAndCommandQueue6device(
    QQuickGraphicsDevicePrivate::DeviceAndCommandQueue *self) {
  return self->device;
}

//  writes the data member void *
//      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::device
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate21DeviceAndCommandQueue6device(
    QQuickGraphicsDevicePrivate::DeviceAndCommandQueue *self,
    void *value) {
  self->device = value;
}

//  reads the data member void *
//      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::cmdQueue
extern "C" Q_DECL_EXPORT
void *ritual_get_27QQuickGraphicsDevicePrivate21DeviceAndCommandQueue8cmdQueue(
    QQuickGraphicsDevicePrivate::DeviceAndCommandQueue *self) {
  return self->cmdQueue;
}

//  writes the data member void *
//      QQuickGraphicsDevicePrivate::DeviceAndCommandQueue::cmdQueue
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate21DeviceAndCommandQueue8cmdQueue(
    QQuickGraphicsDevicePrivate::DeviceAndCommandQueue *self,
    void *value) {
  self->cmdQueue = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickGraphicsDevicePrivate::DeviceAndCommandQueue, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphicsDevicePrivate_DeviceAndCommandQueue() {
  return new QMetaType(QMetaType::fromType<QQuickGraphicsDevicePrivate::DeviceAndCommandQueue>());
}
