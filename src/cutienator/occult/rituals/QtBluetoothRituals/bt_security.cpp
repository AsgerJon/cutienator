//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtBluetooth/qtbluetoothglobal.h>
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#if QT_CONFIG(bluez)
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bt_security::~bt_security()
extern "C" Q_DECL_EXPORT
void ritual_ZN11bt_securityD1Ev(bt_security *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  bt_security::bt_security()
extern "C" Q_DECL_EXPORT
bt_security *ritual_ZN11bt_securityC1Ev() {
  return new bt_security();
}

//  bt_security::bt_security(const bt_security &other)
extern "C" Q_DECL_EXPORT
bt_security *ritual_ZN11bt_securityC1ERKS_(const bt_security *other) {
  return new bt_security(*other);
}

//  reads the data member quint8 bt_security::level
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11bt_security5level(bt_security *self) {
  return self->level;
}

//  writes the data member quint8 bt_security::level
extern "C" Q_DECL_EXPORT
void ritual_set_11bt_security5level(bt_security *self, quint8 value) {
  self->level = value;
}

//  reads the data member quint8 bt_security::key_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11bt_security8key_size(bt_security *self) {
  return self->key_size;
}

//  writes the data member quint8 bt_security::key_size
extern "C" Q_DECL_EXPORT
void ritual_set_11bt_security8key_size(bt_security *self, quint8 value) {
  self->key_size = value;
}

#endif  // QT_CONFIG(bluez)
