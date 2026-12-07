//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtBluetooth/qtbluetoothglobal.h>
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#if QT_CONFIG(bluez)
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/bluez_data_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  sockaddr_rc::~sockaddr_rc()
extern "C" Q_DECL_EXPORT
void ritual_ZN11sockaddr_rcD1Ev(sockaddr_rc *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  sockaddr_rc::sockaddr_rc()
extern "C" Q_DECL_EXPORT
sockaddr_rc *ritual_ZN11sockaddr_rcC1Ev() {
  return new sockaddr_rc();
}

//  sockaddr_rc::sockaddr_rc(const sockaddr_rc &other)
extern "C" Q_DECL_EXPORT
sockaddr_rc *ritual_ZN11sockaddr_rcC1ERKS_(const sockaddr_rc *other) {
  return new sockaddr_rc(*other);
}

//  reads the data member sa_family_t sockaddr_rc::rc_family
extern "C" Q_DECL_EXPORT
sa_family_t ritual_get_11sockaddr_rc9rc_family(sockaddr_rc *self) {
  return self->rc_family;
}

//  writes the data member sa_family_t sockaddr_rc::rc_family
extern "C" Q_DECL_EXPORT
void ritual_set_11sockaddr_rc9rc_family(
    sockaddr_rc *self,
    sa_family_t value) {
  self->rc_family = value;
}

//  reads the data member quint8 sockaddr_rc::rc_channel
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11sockaddr_rc10rc_channel(sockaddr_rc *self) {
  return self->rc_channel;
}

//  writes the data member quint8 sockaddr_rc::rc_channel
extern "C" Q_DECL_EXPORT
void ritual_set_11sockaddr_rc10rc_channel(sockaddr_rc *self, quint8 value) {
  self->rc_channel = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of sockaddr_rc, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_sockaddr_rc() {
  return new QMetaType(QMetaType::fromType<sockaddr_rc>());
}

#endif  // QT_CONFIG(bluez)
