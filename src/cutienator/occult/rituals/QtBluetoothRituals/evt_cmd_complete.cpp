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

//  evt_cmd_complete::~evt_cmd_complete()
extern "C" Q_DECL_EXPORT
void ritual_ZN16evt_cmd_completeD1Ev(evt_cmd_complete *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  evt_cmd_complete::evt_cmd_complete()
extern "C" Q_DECL_EXPORT
evt_cmd_complete *ritual_ZN16evt_cmd_completeC1Ev() {
  return new evt_cmd_complete();
}

//  evt_cmd_complete::evt_cmd_complete(const evt_cmd_complete &other)
extern "C" Q_DECL_EXPORT
evt_cmd_complete *ritual_ZN16evt_cmd_completeC1ERKS_(
    const evt_cmd_complete *other) {
  return new evt_cmd_complete(*other);
}

//  reads the data member quint8 evt_cmd_complete::ncmd
extern "C" Q_DECL_EXPORT
quint8 ritual_get_16evt_cmd_complete4ncmd(evt_cmd_complete *self) {
  return self->ncmd;
}

//  writes the data member quint8 evt_cmd_complete::ncmd
extern "C" Q_DECL_EXPORT
void ritual_set_16evt_cmd_complete4ncmd(
    evt_cmd_complete *self,
    quint8 value) {
  self->ncmd = value;
}

//  reads the data member quint16 evt_cmd_complete::opcode
extern "C" Q_DECL_EXPORT
quint16 ritual_get_16evt_cmd_complete6opcode(evt_cmd_complete *self) {
  return self->opcode;
}

//  writes the data member quint16 evt_cmd_complete::opcode
extern "C" Q_DECL_EXPORT
void ritual_set_16evt_cmd_complete6opcode(
    evt_cmd_complete *self,
    quint16 value) {
  self->opcode = value;
}

#endif  // QT_CONFIG(bluez)
