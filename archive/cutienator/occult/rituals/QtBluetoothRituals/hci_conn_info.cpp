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

//  hci_conn_info::~hci_conn_info()
extern "C" Q_DECL_EXPORT
void ritual_ZN13hci_conn_infoD1Ev(hci_conn_info *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  hci_conn_info::hci_conn_info()
extern "C" Q_DECL_EXPORT
hci_conn_info *ritual_ZN13hci_conn_infoC1Ev() {
  return new hci_conn_info();
}

//  hci_conn_info::hci_conn_info(const hci_conn_info &other)
extern "C" Q_DECL_EXPORT
hci_conn_info *ritual_ZN13hci_conn_infoC1ERKS_(const hci_conn_info *other) {
  return new hci_conn_info(*other);
}

//  reads the data member quint16 hci_conn_info::handle
extern "C" Q_DECL_EXPORT
quint16 ritual_get_13hci_conn_info6handle(hci_conn_info *self) {
  return self->handle;
}

//  writes the data member quint16 hci_conn_info::handle
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_conn_info6handle(hci_conn_info *self, quint16 value) {
  self->handle = value;
}

//  reads the data member quint8 hci_conn_info::type
extern "C" Q_DECL_EXPORT
quint8 ritual_get_13hci_conn_info4type(hci_conn_info *self) {
  return self->type;
}

//  writes the data member quint8 hci_conn_info::type
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_conn_info4type(hci_conn_info *self, quint8 value) {
  self->type = value;
}

//  reads the data member quint8 hci_conn_info::out
extern "C" Q_DECL_EXPORT
quint8 ritual_get_13hci_conn_info3out(hci_conn_info *self) {
  return self->out;
}

//  writes the data member quint8 hci_conn_info::out
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_conn_info3out(hci_conn_info *self, quint8 value) {
  self->out = value;
}

//  reads the data member quint16 hci_conn_info::state
extern "C" Q_DECL_EXPORT
quint16 ritual_get_13hci_conn_info5state(hci_conn_info *self) {
  return self->state;
}

//  writes the data member quint16 hci_conn_info::state
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_conn_info5state(hci_conn_info *self, quint16 value) {
  self->state = value;
}

//  reads the data member quint32 hci_conn_info::link_mode
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_conn_info9link_mode(hci_conn_info *self) {
  return self->link_mode;
}

//  writes the data member quint32 hci_conn_info::link_mode
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_conn_info9link_mode(
    hci_conn_info *self,
    quint32 value) {
  self->link_mode = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of hci_conn_info, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_hci_conn_info() {
  return new QMetaType(QMetaType::fromType<hci_conn_info>());
}

#endif  // QT_CONFIG(bluez)
