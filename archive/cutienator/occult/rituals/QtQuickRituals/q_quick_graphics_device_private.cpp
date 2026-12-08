//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickgraphicsdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickgraphicsdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphicsDevicePrivate
//      *QQuickGraphicsDevicePrivate::get(QQuickGraphicsDevice *p)
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate *ritual_ZN27QQuickGraphicsDevicePrivate3getEP20QQuickGraphicsDevice(
    QQuickGraphicsDevice *p) {
  return QQuickGraphicsDevicePrivate::get(p);
}

//  const QQuickGraphicsDevicePrivate *QQuickGraphicsDevicePrivate::get(const
//      QQuickGraphicsDevice *p)
extern "C" Q_DECL_EXPORT
const QQuickGraphicsDevicePrivate *ritual_ZN27QQuickGraphicsDevicePrivate3getEPK20QQuickGraphicsDevice(
    const QQuickGraphicsDevice *p) {
  return QQuickGraphicsDevicePrivate::get(p);
}

//  QQuickGraphicsDevicePrivate::QQuickGraphicsDevicePrivate()
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate *ritual_ZN27QQuickGraphicsDevicePrivateC1Ev() {
  return new QQuickGraphicsDevicePrivate();
}

//  QQuickGraphicsDevicePrivate::QQuickGraphicsDevicePrivate(const
//      QQuickGraphicsDevicePrivate &other)
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate *ritual_ZN27QQuickGraphicsDevicePrivateC1ERKS_(
    const QQuickGraphicsDevicePrivate *other) {
  return new QQuickGraphicsDevicePrivate(*other);
}

//  QQuickGraphicsDevicePrivate::~QQuickGraphicsDevicePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickGraphicsDevicePrivateD1Ev(
    QQuickGraphicsDevicePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt QQuickGraphicsDevicePrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_27QQuickGraphicsDevicePrivate3ref(
    QQuickGraphicsDevicePrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QQuickGraphicsDevicePrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate3ref(
    QQuickGraphicsDevicePrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member Type QQuickGraphicsDevicePrivate::type
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevicePrivate::Type ritual_get_27QQuickGraphicsDevicePrivate4type(
    QQuickGraphicsDevicePrivate *self) {
  return self->type;
}

//  writes the data member Type QQuickGraphicsDevicePrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickGraphicsDevicePrivate4type(
    QQuickGraphicsDevicePrivate *self,
    QQuickGraphicsDevicePrivate::Type value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickGraphicsDevicePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphicsDevicePrivate() {
  return new QMetaType(QMetaType::fromType<QQuickGraphicsDevicePrivate>());
}
