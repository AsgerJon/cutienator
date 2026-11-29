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

//  hci_dev_list_req::~hci_dev_list_req()
extern "C" Q_DECL_EXPORT
void ritual_ZN16hci_dev_list_reqD1Ev(hci_dev_list_req *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  hci_dev_list_req::hci_dev_list_req()
extern "C" Q_DECL_EXPORT
hci_dev_list_req *ritual_ZN16hci_dev_list_reqC1Ev() {
  return new hci_dev_list_req();
}

//  hci_dev_list_req::hci_dev_list_req(const hci_dev_list_req &other)
extern "C" Q_DECL_EXPORT
hci_dev_list_req *ritual_ZN16hci_dev_list_reqC1ERKS_(
    const hci_dev_list_req *other) {
  return new hci_dev_list_req(*other);
}

//  reads the data member quint16 hci_dev_list_req::dev_num
extern "C" Q_DECL_EXPORT
quint16 ritual_get_16hci_dev_list_req7dev_num(hci_dev_list_req *self) {
  return self->dev_num;
}

//  writes the data member quint16 hci_dev_list_req::dev_num
extern "C" Q_DECL_EXPORT
void ritual_set_16hci_dev_list_req7dev_num(
    hci_dev_list_req *self,
    quint16 value) {
  self->dev_num = value;
}

#endif  // QT_CONFIG(bluez)
