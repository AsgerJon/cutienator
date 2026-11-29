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

//  hci_command_hdr::~hci_command_hdr()
extern "C" Q_DECL_EXPORT
void ritual_ZN15hci_command_hdrD1Ev(hci_command_hdr *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  hci_command_hdr::hci_command_hdr()
extern "C" Q_DECL_EXPORT
hci_command_hdr *ritual_ZN15hci_command_hdrC1Ev() {
  return new hci_command_hdr();
}

//  hci_command_hdr::hci_command_hdr(const hci_command_hdr &other)
extern "C" Q_DECL_EXPORT
hci_command_hdr *ritual_ZN15hci_command_hdrC1ERKS_(
    const hci_command_hdr *other) {
  return new hci_command_hdr(*other);
}

//  reads the data member quint16 hci_command_hdr::opcode
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15hci_command_hdr6opcode(hci_command_hdr *self) {
  return self->opcode;
}

//  writes the data member quint16 hci_command_hdr::opcode
extern "C" Q_DECL_EXPORT
void ritual_set_15hci_command_hdr6opcode(
    hci_command_hdr *self,
    quint16 value) {
  self->opcode = value;
}

//  reads the data member quint8 hci_command_hdr::plen
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15hci_command_hdr4plen(hci_command_hdr *self) {
  return self->plen;
}

//  writes the data member quint8 hci_command_hdr::plen
extern "C" Q_DECL_EXPORT
void ritual_set_15hci_command_hdr4plen(hci_command_hdr *self, quint8 value) {
  self->plen = value;
}

#endif  // QT_CONFIG(bluez)
