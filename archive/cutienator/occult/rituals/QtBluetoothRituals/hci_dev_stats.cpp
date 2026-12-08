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

//  hci_dev_stats::~hci_dev_stats()
extern "C" Q_DECL_EXPORT
void ritual_ZN13hci_dev_statsD1Ev(hci_dev_stats *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  hci_dev_stats::hci_dev_stats()
extern "C" Q_DECL_EXPORT
hci_dev_stats *ritual_ZN13hci_dev_statsC1Ev() {
  return new hci_dev_stats();
}

//  hci_dev_stats::hci_dev_stats(const hci_dev_stats &other)
extern "C" Q_DECL_EXPORT
hci_dev_stats *ritual_ZN13hci_dev_statsC1ERKS_(const hci_dev_stats *other) {
  return new hci_dev_stats(*other);
}

//  reads the data member quint32 hci_dev_stats::err_rx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_dev_stats6err_rx(hci_dev_stats *self) {
  return self->err_rx;
}

//  writes the data member quint32 hci_dev_stats::err_rx
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_dev_stats6err_rx(hci_dev_stats *self, quint32 value) {
  self->err_rx = value;
}

//  reads the data member quint32 hci_dev_stats::err_tx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_dev_stats6err_tx(hci_dev_stats *self) {
  return self->err_tx;
}

//  writes the data member quint32 hci_dev_stats::err_tx
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_dev_stats6err_tx(hci_dev_stats *self, quint32 value) {
  self->err_tx = value;
}

//  reads the data member quint32 hci_dev_stats::cmd_tx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_dev_stats6cmd_tx(hci_dev_stats *self) {
  return self->cmd_tx;
}

//  writes the data member quint32 hci_dev_stats::cmd_tx
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_dev_stats6cmd_tx(hci_dev_stats *self, quint32 value) {
  self->cmd_tx = value;
}

//  reads the data member quint32 hci_dev_stats::evt_rx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_dev_stats6evt_rx(hci_dev_stats *self) {
  return self->evt_rx;
}

//  writes the data member quint32 hci_dev_stats::evt_rx
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_dev_stats6evt_rx(hci_dev_stats *self, quint32 value) {
  self->evt_rx = value;
}

//  reads the data member quint32 hci_dev_stats::acl_tx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_dev_stats6acl_tx(hci_dev_stats *self) {
  return self->acl_tx;
}

//  writes the data member quint32 hci_dev_stats::acl_tx
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_dev_stats6acl_tx(hci_dev_stats *self, quint32 value) {
  self->acl_tx = value;
}

//  reads the data member quint32 hci_dev_stats::acl_rx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_dev_stats6acl_rx(hci_dev_stats *self) {
  return self->acl_rx;
}

//  writes the data member quint32 hci_dev_stats::acl_rx
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_dev_stats6acl_rx(hci_dev_stats *self, quint32 value) {
  self->acl_rx = value;
}

//  reads the data member quint32 hci_dev_stats::sco_tx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_dev_stats6sco_tx(hci_dev_stats *self) {
  return self->sco_tx;
}

//  writes the data member quint32 hci_dev_stats::sco_tx
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_dev_stats6sco_tx(hci_dev_stats *self, quint32 value) {
  self->sco_tx = value;
}

//  reads the data member quint32 hci_dev_stats::sco_rx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_dev_stats6sco_rx(hci_dev_stats *self) {
  return self->sco_rx;
}

//  writes the data member quint32 hci_dev_stats::sco_rx
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_dev_stats6sco_rx(hci_dev_stats *self, quint32 value) {
  self->sco_rx = value;
}

//  reads the data member quint32 hci_dev_stats::byte_rx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_dev_stats7byte_rx(hci_dev_stats *self) {
  return self->byte_rx;
}

//  writes the data member quint32 hci_dev_stats::byte_rx
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_dev_stats7byte_rx(hci_dev_stats *self, quint32 value) {
  self->byte_rx = value;
}

//  reads the data member quint32 hci_dev_stats::byte_tx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13hci_dev_stats7byte_tx(hci_dev_stats *self) {
  return self->byte_tx;
}

//  writes the data member quint32 hci_dev_stats::byte_tx
extern "C" Q_DECL_EXPORT
void ritual_set_13hci_dev_stats7byte_tx(hci_dev_stats *self, quint32 value) {
  self->byte_tx = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of hci_dev_stats, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_hci_dev_stats() {
  return new QMetaType(QMetaType::fromType<hci_dev_stats>());
}

#endif  // QT_CONFIG(bluez)
