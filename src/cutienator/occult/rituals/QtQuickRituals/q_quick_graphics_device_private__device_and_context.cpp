//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickgraphicsdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickgraphicsdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphicsDevicePrivate::DeviceAndContext::~DeviceAndContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickGraphicsDevicePrivate16DeviceAndContextD1Ev(
    QQuickGraphicsDevicePrivate::DeviceAndContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickGraphicsDevicePrivate::DeviceAndContext::DeviceAndContext()
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::DeviceAndContext *ritual_ZN27QQuickGraphicsDevicePrivate16DeviceAndContextC1Ev() {
  return new QQuickGraphicsDevicePrivate::DeviceAndContext();
}

//  QQuickGraphicsDevicePrivate::DeviceAndContext::DeviceAndContext(const
//      QQuickGraphicsDevicePrivate::DeviceAndContext &other)
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::DeviceAndContext *ritual_ZN27QQuickGraphicsDevicePrivate16DeviceAndContextC1ERKS0_(
    const QQuickGraphicsDevicePrivate::DeviceAndContext *other) {
  return new QQuickGraphicsDevicePrivate::DeviceAndContext(*other);
}

//  reads the data member void *
//      QQuickGraphicsDevicePrivate::DeviceAndContext::device
extern "C" Q_DECL_EXPORT
void *ritual_get_27QQuickGraphicsDevicePrivate16DeviceAndContext6device(
    QQuickGraphicsDevicePrivate::DeviceAndContext *self) {
  return self->device;
}

//  writes the data member void *
//      QQuickGraphicsDevicePrivate::DeviceAndContext::device
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate16DeviceAndContext6device(
    QQuickGraphicsDevicePrivate::DeviceAndContext *self,
    void *value) {
  self->device = value;
}

//  reads the data member void *
//      QQuickGraphicsDevicePrivate::DeviceAndContext::context
extern "C" Q_DECL_EXPORT
void *ritual_get_27QQuickGraphicsDevicePrivate16DeviceAndContext7context(
    QQuickGraphicsDevicePrivate::DeviceAndContext *self) {
  return self->context;
}

//  writes the data member void *
//      QQuickGraphicsDevicePrivate::DeviceAndContext::context
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate16DeviceAndContext7context(
    QQuickGraphicsDevicePrivate::DeviceAndContext *self,
    void *value) {
  self->context = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickGraphicsDevicePrivate::DeviceAndContext, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphicsDevicePrivate_DeviceAndContext() {
  return new QMetaType(QMetaType::fromType<QQuickGraphicsDevicePrivate::DeviceAndContext>());
}
