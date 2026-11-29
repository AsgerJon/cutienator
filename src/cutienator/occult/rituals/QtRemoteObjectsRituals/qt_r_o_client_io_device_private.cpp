//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnectionfactories_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/qconnectionfactories.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnectionfactories_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtROClientIoDevice *QtROClientIoDevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QtROClientIoDevice *ritual_ZN25QtROClientIoDevicePrivate6q_funcEv(
    QtROClientIoDevicePrivate *self) {
  return self->q_func();
}

//  const QtROClientIoDevice *QtROClientIoDevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QtROClientIoDevice *ritual_ZNK25QtROClientIoDevicePrivate6q_funcEv(
    const QtROClientIoDevicePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>

//  reads the data member QUrl QtROClientIoDevicePrivate::m_url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_25QtROClientIoDevicePrivate5m_url(
    QtROClientIoDevicePrivate *self) {
  return &self->m_url;
}

//  writes the data member QUrl QtROClientIoDevicePrivate::m_url
extern "C" Q_DECL_EXPORT
void ritual_set_25QtROClientIoDevicePrivate5m_url(
    QtROClientIoDevicePrivate *self,
    const QUrl *value) {
  self->m_url = *value;
}
