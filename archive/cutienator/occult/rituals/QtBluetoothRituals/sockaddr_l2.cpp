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

//  sockaddr_l2::~sockaddr_l2()
extern "C" Q_DECL_EXPORT
void ritual_ZN11sockaddr_l2D1Ev(sockaddr_l2 *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)

//  sockaddr_l2::sockaddr_l2()
extern "C" Q_DECL_EXPORT
sockaddr_l2 *ritual_ZN11sockaddr_l2C1Ev() {
  return new sockaddr_l2();
}

//  sockaddr_l2::sockaddr_l2(const sockaddr_l2 &other)
extern "C" Q_DECL_EXPORT
sockaddr_l2 *ritual_ZN11sockaddr_l2C1ERKS_(const sockaddr_l2 *other) {
  return new sockaddr_l2(*other);
}

//  reads the data member sa_family_t sockaddr_l2::l2_family
extern "C" Q_DECL_EXPORT
sa_family_t ritual_get_11sockaddr_l29l2_family(sockaddr_l2 *self) {
  return self->l2_family;
}

//  writes the data member sa_family_t sockaddr_l2::l2_family
extern "C" Q_DECL_EXPORT
void ritual_set_11sockaddr_l29l2_family(
    sockaddr_l2 *self,
    sa_family_t value) {
  self->l2_family = value;
}

//  reads the data member unsigned short sockaddr_l2::l2_psm
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_11sockaddr_l26l2_psm(sockaddr_l2 *self) {
  return self->l2_psm;
}

//  writes the data member unsigned short sockaddr_l2::l2_psm
extern "C" Q_DECL_EXPORT
void ritual_set_11sockaddr_l26l2_psm(
    sockaddr_l2 *self,
    unsigned short value) {
  self->l2_psm = value;
}

//  reads the data member unsigned short sockaddr_l2::l2_cid
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_11sockaddr_l26l2_cid(sockaddr_l2 *self) {
  return self->l2_cid;
}

//  writes the data member unsigned short sockaddr_l2::l2_cid
extern "C" Q_DECL_EXPORT
void ritual_set_11sockaddr_l26l2_cid(
    sockaddr_l2 *self,
    unsigned short value) {
  self->l2_cid = value;
}

#if !defined(QT_BLUEZ_NO_BTLE)
//  reads the data member quint8 sockaddr_l2::l2_bdaddr_type
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11sockaddr_l214l2_bdaddr_type(sockaddr_l2 *self) {
  return self->l2_bdaddr_type;
}
#endif  // !defined(QT_BLUEZ_NO_BTLE)

#if !defined(QT_BLUEZ_NO_BTLE)
//  writes the data member quint8 sockaddr_l2::l2_bdaddr_type
extern "C" Q_DECL_EXPORT
void ritual_set_11sockaddr_l214l2_bdaddr_type(
    sockaddr_l2 *self,
    quint8 value) {
  self->l2_bdaddr_type = value;
}
#endif  // !defined(QT_BLUEZ_NO_BTLE)

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(bluez)

//  the QMetaType of sockaddr_l2, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_sockaddr_l2() {
  return new QMetaType(QMetaType::fromType<sockaddr_l2>());
}

#endif  // QT_CONFIG(bluez)
