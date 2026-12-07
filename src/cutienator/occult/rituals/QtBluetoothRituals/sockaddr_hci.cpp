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

//  sockaddr_hci::~sockaddr_hci()
extern "C" Q_DECL_EXPORT
void ritual_ZN12sockaddr_hciD1Ev(sockaddr_hci *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  sockaddr_hci::sockaddr_hci()
extern "C" Q_DECL_EXPORT
sockaddr_hci *ritual_ZN12sockaddr_hciC1Ev() {
  return new sockaddr_hci();
}

//  sockaddr_hci::sockaddr_hci(const sockaddr_hci &other)
extern "C" Q_DECL_EXPORT
sockaddr_hci *ritual_ZN12sockaddr_hciC1ERKS_(const sockaddr_hci *other) {
  return new sockaddr_hci(*other);
}

//  reads the data member sa_family_t sockaddr_hci::hci_family
extern "C" Q_DECL_EXPORT
sa_family_t ritual_get_12sockaddr_hci10hci_family(sockaddr_hci *self) {
  return self->hci_family;
}

//  writes the data member sa_family_t sockaddr_hci::hci_family
extern "C" Q_DECL_EXPORT
void ritual_set_12sockaddr_hci10hci_family(
    sockaddr_hci *self,
    sa_family_t value) {
  self->hci_family = value;
}

//  reads the data member unsigned short sockaddr_hci::hci_dev
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_12sockaddr_hci7hci_dev(sockaddr_hci *self) {
  return self->hci_dev;
}

//  writes the data member unsigned short sockaddr_hci::hci_dev
extern "C" Q_DECL_EXPORT
void ritual_set_12sockaddr_hci7hci_dev(
    sockaddr_hci *self,
    unsigned short value) {
  self->hci_dev = value;
}

//  reads the data member unsigned short sockaddr_hci::hci_channel
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_12sockaddr_hci11hci_channel(sockaddr_hci *self) {
  return self->hci_channel;
}

//  writes the data member unsigned short sockaddr_hci::hci_channel
extern "C" Q_DECL_EXPORT
void ritual_set_12sockaddr_hci11hci_channel(
    sockaddr_hci *self,
    unsigned short value) {
  self->hci_channel = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of sockaddr_hci, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_sockaddr_hci() {
  return new QMetaType(QMetaType::fromType<sockaddr_hci>());
}

#endif  // QT_CONFIG(bluez)
