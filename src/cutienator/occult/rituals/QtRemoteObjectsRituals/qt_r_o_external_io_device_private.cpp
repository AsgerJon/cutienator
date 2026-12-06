//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnectionfactories_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnectionfactories_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtROExternalIoDevice *QtROExternalIoDevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QtROExternalIoDevice *ritual_ZN27QtROExternalIoDevicePrivate6q_funcEv(
    QtROExternalIoDevicePrivate *self) {
  return self->q_func();
}

//  const QtROExternalIoDevice *QtROExternalIoDevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QtROExternalIoDevice *ritual_ZNK27QtROExternalIoDevicePrivate6q_funcEv(
    const QtROExternalIoDevicePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qiodevice.h>

//  reads the data member QPointer<QIODevice>
//      QtROExternalIoDevicePrivate::m_device
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_27QtROExternalIoDevicePrivate8m_device(
    QtROExternalIoDevicePrivate *self) {
  return (self->m_device).data();
}

//  writes the data member QPointer<QIODevice>
//      QtROExternalIoDevicePrivate::m_device
extern "C" Q_DECL_EXPORT
void ritual_set_27QtROExternalIoDevicePrivate8m_device(
    QtROExternalIoDevicePrivate *self,
    QIODevice *value) {
  self->m_device = QPointer<QIODevice>(value);
}
