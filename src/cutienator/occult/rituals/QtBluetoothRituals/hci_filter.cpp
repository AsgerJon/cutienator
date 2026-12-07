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

//  hci_filter::~hci_filter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10hci_filterD1Ev(hci_filter *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  hci_filter::hci_filter()
extern "C" Q_DECL_EXPORT
hci_filter *ritual_ZN10hci_filterC1Ev() {
  return new hci_filter();
}

//  hci_filter::hci_filter(const hci_filter &other)
extern "C" Q_DECL_EXPORT
hci_filter *ritual_ZN10hci_filterC1ERKS_(const hci_filter *other) {
  return new hci_filter(*other);
}

//  reads the data member quint32 hci_filter::type_mask
extern "C" Q_DECL_EXPORT
quint32 ritual_get_10hci_filter9type_mask(hci_filter *self) {
  return self->type_mask;
}

//  writes the data member quint32 hci_filter::type_mask
extern "C" Q_DECL_EXPORT
void ritual_set_10hci_filter9type_mask(hci_filter *self, quint32 value) {
  self->type_mask = value;
}

//  reads the data member quint16 hci_filter::opcode
extern "C" Q_DECL_EXPORT
quint16 ritual_get_10hci_filter6opcode(hci_filter *self) {
  return self->opcode;
}

//  writes the data member quint16 hci_filter::opcode
extern "C" Q_DECL_EXPORT
void ritual_set_10hci_filter6opcode(hci_filter *self, quint16 value) {
  self->opcode = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of hci_filter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_hci_filter() {
  return new QMetaType(QMetaType::fromType<hci_filter>());
}

#endif  // QT_CONFIG(bluez)
