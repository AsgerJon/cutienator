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

//  hci_dev_req::~hci_dev_req()
extern "C" Q_DECL_EXPORT
void ritual_ZN11hci_dev_reqD1Ev(hci_dev_req *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  hci_dev_req::hci_dev_req()
extern "C" Q_DECL_EXPORT
hci_dev_req *ritual_ZN11hci_dev_reqC1Ev() {
  return new hci_dev_req();
}

//  hci_dev_req::hci_dev_req(const hci_dev_req &other)
extern "C" Q_DECL_EXPORT
hci_dev_req *ritual_ZN11hci_dev_reqC1ERKS_(const hci_dev_req *other) {
  return new hci_dev_req(*other);
}

//  reads the data member quint16 hci_dev_req::dev_id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11hci_dev_req6dev_id(hci_dev_req *self) {
  return self->dev_id;
}

//  writes the data member quint16 hci_dev_req::dev_id
extern "C" Q_DECL_EXPORT
void ritual_set_11hci_dev_req6dev_id(hci_dev_req *self, quint16 value) {
  self->dev_id = value;
}

//  reads the data member quint32 hci_dev_req::dev_opt
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11hci_dev_req7dev_opt(hci_dev_req *self) {
  return self->dev_opt;
}

//  writes the data member quint32 hci_dev_req::dev_opt
extern "C" Q_DECL_EXPORT
void ritual_set_11hci_dev_req7dev_opt(hci_dev_req *self, quint32 value) {
  self->dev_opt = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of hci_dev_req, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_hci_dev_req() {
  return new QMetaType(QMetaType::fromType<hci_dev_req>());
}

#endif  // QT_CONFIG(bluez)
