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

//  hci_dev_info::~hci_dev_info()
extern "C" Q_DECL_EXPORT
void ritual_ZN12hci_dev_infoD1Ev(hci_dev_info *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  hci_dev_info::hci_dev_info()
extern "C" Q_DECL_EXPORT
hci_dev_info *ritual_ZN12hci_dev_infoC1Ev() {
  return new hci_dev_info();
}

//  hci_dev_info::hci_dev_info(const hci_dev_info &other)
extern "C" Q_DECL_EXPORT
hci_dev_info *ritual_ZN12hci_dev_infoC1ERKS_(const hci_dev_info *other) {
  return new hci_dev_info(*other);
}

//  reads the data member quint16 hci_dev_info::dev_id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_12hci_dev_info6dev_id(hci_dev_info *self) {
  return self->dev_id;
}

//  writes the data member quint16 hci_dev_info::dev_id
extern "C" Q_DECL_EXPORT
void ritual_set_12hci_dev_info6dev_id(hci_dev_info *self, quint16 value) {
  self->dev_id = value;
}

//  reads the data member quint32 hci_dev_info::flags
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12hci_dev_info5flags(hci_dev_info *self) {
  return self->flags;
}

//  writes the data member quint32 hci_dev_info::flags
extern "C" Q_DECL_EXPORT
void ritual_set_12hci_dev_info5flags(hci_dev_info *self, quint32 value) {
  self->flags = value;
}

//  reads the data member quint8 hci_dev_info::type
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12hci_dev_info4type(hci_dev_info *self) {
  return self->type;
}

//  writes the data member quint8 hci_dev_info::type
extern "C" Q_DECL_EXPORT
void ritual_set_12hci_dev_info4type(hci_dev_info *self, quint8 value) {
  self->type = value;
}

//  reads the data member quint32 hci_dev_info::pkt_type
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12hci_dev_info8pkt_type(hci_dev_info *self) {
  return self->pkt_type;
}

//  writes the data member quint32 hci_dev_info::pkt_type
extern "C" Q_DECL_EXPORT
void ritual_set_12hci_dev_info8pkt_type(hci_dev_info *self, quint32 value) {
  self->pkt_type = value;
}

//  reads the data member quint32 hci_dev_info::link_policy
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12hci_dev_info11link_policy(hci_dev_info *self) {
  return self->link_policy;
}

//  writes the data member quint32 hci_dev_info::link_policy
extern "C" Q_DECL_EXPORT
void ritual_set_12hci_dev_info11link_policy(
    hci_dev_info *self,
    quint32 value) {
  self->link_policy = value;
}

//  reads the data member quint32 hci_dev_info::link_mode
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12hci_dev_info9link_mode(hci_dev_info *self) {
  return self->link_mode;
}

//  writes the data member quint32 hci_dev_info::link_mode
extern "C" Q_DECL_EXPORT
void ritual_set_12hci_dev_info9link_mode(hci_dev_info *self, quint32 value) {
  self->link_mode = value;
}

//  reads the data member quint16 hci_dev_info::acl_mtu
extern "C" Q_DECL_EXPORT
quint16 ritual_get_12hci_dev_info7acl_mtu(hci_dev_info *self) {
  return self->acl_mtu;
}

//  writes the data member quint16 hci_dev_info::acl_mtu
extern "C" Q_DECL_EXPORT
void ritual_set_12hci_dev_info7acl_mtu(hci_dev_info *self, quint16 value) {
  self->acl_mtu = value;
}

//  reads the data member quint16 hci_dev_info::acl_pkts
extern "C" Q_DECL_EXPORT
quint16 ritual_get_12hci_dev_info8acl_pkts(hci_dev_info *self) {
  return self->acl_pkts;
}

//  writes the data member quint16 hci_dev_info::acl_pkts
extern "C" Q_DECL_EXPORT
void ritual_set_12hci_dev_info8acl_pkts(hci_dev_info *self, quint16 value) {
  self->acl_pkts = value;
}

//  reads the data member quint16 hci_dev_info::sco_mtu
extern "C" Q_DECL_EXPORT
quint16 ritual_get_12hci_dev_info7sco_mtu(hci_dev_info *self) {
  return self->sco_mtu;
}

//  writes the data member quint16 hci_dev_info::sco_mtu
extern "C" Q_DECL_EXPORT
void ritual_set_12hci_dev_info7sco_mtu(hci_dev_info *self, quint16 value) {
  self->sco_mtu = value;
}

//  reads the data member quint16 hci_dev_info::sco_pkts
extern "C" Q_DECL_EXPORT
quint16 ritual_get_12hci_dev_info8sco_pkts(hci_dev_info *self) {
  return self->sco_pkts;
}

//  writes the data member quint16 hci_dev_info::sco_pkts
extern "C" Q_DECL_EXPORT
void ritual_set_12hci_dev_info8sco_pkts(hci_dev_info *self, quint16 value) {
  self->sco_pkts = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of hci_dev_info, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_hci_dev_info() {
  return new QMetaType(QMetaType::fromType<hci_dev_info>());
}

#endif  // QT_CONFIG(bluez)
