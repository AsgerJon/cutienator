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

//  L2CapHeader::~L2CapHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN11L2CapHeaderD1Ev(L2CapHeader *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  L2CapHeader::L2CapHeader()
extern "C" Q_DECL_EXPORT
L2CapHeader *ritual_ZN11L2CapHeaderC1Ev() {
  return new L2CapHeader();
}

//  L2CapHeader::L2CapHeader(const L2CapHeader &other)
extern "C" Q_DECL_EXPORT
L2CapHeader *ritual_ZN11L2CapHeaderC1ERKS_(const L2CapHeader *other) {
  return new L2CapHeader(*other);
}

//  reads the data member quint16 L2CapHeader::length
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11L2CapHeader6length(L2CapHeader *self) {
  return self->length;
}

//  writes the data member quint16 L2CapHeader::length
extern "C" Q_DECL_EXPORT
void ritual_set_11L2CapHeader6length(L2CapHeader *self, quint16 value) {
  self->length = value;
}

//  reads the data member quint16 L2CapHeader::channelId
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11L2CapHeader9channelId(L2CapHeader *self) {
  return self->channelId;
}

//  writes the data member quint16 L2CapHeader::channelId
extern "C" Q_DECL_EXPORT
void ritual_set_11L2CapHeader9channelId(L2CapHeader *self, quint16 value) {
  self->channelId = value;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of L2CapHeader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_L2CapHeader() {
  return new QMetaType(QMetaType::fromType<L2CapHeader>());
}

#endif  // QT_CONFIG(bluez)
