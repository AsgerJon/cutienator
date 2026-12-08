//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothhostinfo_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtBluetooth/private/qtbluetoothglobal_p.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/qbluetoothhostinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QBluetoothHostInfoPrivate::QBluetoothHostInfoPrivate()
extern "C" Q_DECL_EXPORT
QBluetoothHostInfoPrivate *ritual_ZN25QBluetoothHostInfoPrivateC1Ev() {
  return new QBluetoothHostInfoPrivate();
}

//  QBluetoothHostInfoPrivate::~QBluetoothHostInfoPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QBluetoothHostInfoPrivateD1Ev(
    QBluetoothHostInfoPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtBluetooth/qbluetoothaddress.h>
#include <QtCore/qstring.h>

//  QBluetoothHostInfoPrivate::QBluetoothHostInfoPrivate(const
//      QBluetoothHostInfoPrivate &other)
extern "C" Q_DECL_EXPORT
QBluetoothHostInfoPrivate *ritual_ZN25QBluetoothHostInfoPrivateC1ERKS_(
    const QBluetoothHostInfoPrivate *other) {
  return new QBluetoothHostInfoPrivate(*other);
}

//  reads the data member QBluetoothAddress
//      QBluetoothHostInfoPrivate::m_address
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_get_25QBluetoothHostInfoPrivate9m_address(
    QBluetoothHostInfoPrivate *self) {
  return &self->m_address;
}

//  writes the data member QBluetoothAddress
//      QBluetoothHostInfoPrivate::m_address
extern "C" Q_DECL_EXPORT
void ritual_set_25QBluetoothHostInfoPrivate9m_address(
    QBluetoothHostInfoPrivate *self,
    const QBluetoothAddress *value) {
  self->m_address = *value;
}

//  reads the data member QString QBluetoothHostInfoPrivate::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QBluetoothHostInfoPrivate6m_name(
    QBluetoothHostInfoPrivate *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QBluetoothHostInfoPrivate::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_25QBluetoothHostInfoPrivate6m_name(
    QBluetoothHostInfoPrivate *self,
    const QString *value) {
  self->m_name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBluetoothHostInfoPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBluetoothHostInfoPrivate() {
  return new QMetaType(QMetaType::fromType<QBluetoothHostInfoPrivate>());
}
