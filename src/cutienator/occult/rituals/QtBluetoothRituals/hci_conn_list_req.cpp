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

//  hci_conn_list_req::~hci_conn_list_req()
extern "C" Q_DECL_EXPORT
void ritual_ZN17hci_conn_list_reqD1Ev(hci_conn_list_req *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  hci_conn_list_req::hci_conn_list_req()
extern "C" Q_DECL_EXPORT
hci_conn_list_req *ritual_ZN17hci_conn_list_reqC1Ev() {
  return new hci_conn_list_req();
}

//  hci_conn_list_req::hci_conn_list_req(const hci_conn_list_req &other)
extern "C" Q_DECL_EXPORT
hci_conn_list_req *ritual_ZN17hci_conn_list_reqC1ERKS_(
    const hci_conn_list_req *other) {
  return new hci_conn_list_req(*other);
}

//  reads the data member quint16 hci_conn_list_req::dev_id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_17hci_conn_list_req6dev_id(hci_conn_list_req *self) {
  return self->dev_id;
}

//  writes the data member quint16 hci_conn_list_req::dev_id
extern "C" Q_DECL_EXPORT
void ritual_set_17hci_conn_list_req6dev_id(
    hci_conn_list_req *self,
    quint16 value) {
  self->dev_id = value;
}

//  reads the data member quint16 hci_conn_list_req::conn_num
extern "C" Q_DECL_EXPORT
quint16 ritual_get_17hci_conn_list_req8conn_num(hci_conn_list_req *self) {
  return self->conn_num;
}

//  writes the data member quint16 hci_conn_list_req::conn_num
extern "C" Q_DECL_EXPORT
void ritual_set_17hci_conn_list_req8conn_num(
    hci_conn_list_req *self,
    quint16 value) {
  self->conn_num = value;
}

#endif  // QT_CONFIG(bluez)
