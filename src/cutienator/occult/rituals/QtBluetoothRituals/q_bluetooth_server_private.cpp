//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothserver_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands under
//  'QT_CONFIG(bluez)', the condition Qt builds 'qbluetoothserver_bluez.cpp'
//  and 'qbluetoothsocket_bluez.cpp' under, whose code and BlueZ headers it
//  takes. The rituals of the class on macOS and Windows, from Qt's
//  'qbluetoothserver_macos.mm' and 'qbluetoothserver_winrt.cpp', are still
//  to write. Kept as it is when the generator runs again.
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#if QT_CONFIG(bluez)
#include <QtBluetooth/qbluetoothserver.h>
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothserver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/qbluetoothsocket.h>
#include <QtBluetooth/private/qbluetoothsocket_bluez_p.h>
#include <QtBluetooth/qbluetoothdeviceinfo.h>
#include <QtBluetooth/QBluetoothLocalDevice>
#include <qplatformdefs.h>
#include <QtCore/private/qcore_unix_p.h>
#include <QtCore/QLoggingCategory>
#include <errno.h>
#include <unistd.h>
#include <string.h>
#include <QtCore/QSocketNotifier>
#include <QtBluetooth/private/qbluetoothsocketbase_p.h>
#include <QtBluetooth/qbluetoothserver.h>
#include <QtBluetooth/private/qbluetoothserver_p.h>
#include <QtBluetooth/qbluetoothsocket.h>
#include <QtBluetooth/private/qbluetoothsocket_bluez_p.h>
#include <QtBluetooth/qbluetoothlocaldevice.h>
#include <QtCore/QLoggingCategory>
#include <QtCore/QSocketNotifier>
#include <errno.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtconnectivity/src/bluetooth/qbluetoothsocket_bluez.cpp, line 29, as _ZN28QBluetoothSocketPrivateBluezC1Ev
inline QBluetoothSocketPrivateBluez::QBluetoothSocketPrivateBluez()
    : QBluetoothSocketBasePrivate()
{
    secFlags = QBluetooth::Security::Authorization;
}

//  from ../qtconnectivity/src/bluetooth/qbluetoothsocketbase.cpp, line 8, as _ZN27QBluetoothSocketBasePrivateC2EP7QObject
inline QBluetoothSocketBasePrivate::QBluetoothSocketBasePrivate(QObject *parent) : QObject(parent)
{

}

//  from ../qtconnectivity/src/bluetooth/qbluetoothserver_bluez.cpp, line 52, as _ZN23QBluetoothServerPrivate16_q_newConnectionEv
inline void QBluetoothServerPrivate::_q_newConnection()
{
    // disable socket notifier until application calls nextPendingConnection().
    socketNotifier->setEnabled(false);

    emit q_ptr->newConnection();
}
//  -----------------------------------------------------------------------

//  QBluetoothServer *QBluetoothServerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QBluetoothServer *ritual_ZN23QBluetoothServerPrivate6q_funcEv(
    QBluetoothServerPrivate *self) {
  return self->q_func();
}

//  const QBluetoothServer *QBluetoothServerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QBluetoothServer *ritual_ZNK23QBluetoothServerPrivate6q_funcEv(
    const QBluetoothServerPrivate *self) {
  return self->q_func();
}

#if QT_CONFIG(bluez)
//  void QBluetoothServerPrivate::_q_newConnection()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBluetoothServerPrivate16_q_newConnectionEv(
    QBluetoothServerPrivate *self) {
  self->_q_newConnection();
}
#endif  // QT_CONFIG(bluez)

#endif  // QT_CONFIG(bluez)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez)
//  QBluetoothServerPrivate::QBluetoothServerPrivate(const
//      QBluetoothServerPrivate &other)
extern "C" Q_DECL_EXPORT
QBluetoothServerPrivate *ritual_ZN23QBluetoothServerPrivateC1ERKS_(
    const QBluetoothServerPrivate *other) {
  return new QBluetoothServerPrivate(*other);
}

//  reads the data member QBluetoothSocket * QBluetoothServerPrivate::socket
extern "C" Q_DECL_EXPORT
QBluetoothSocket *ritual_get_23QBluetoothServerPrivate6socket(
    QBluetoothServerPrivate *self) {
  return self->socket;
}

//  writes the data member QBluetoothSocket * QBluetoothServerPrivate::socket
extern "C" Q_DECL_EXPORT
void ritual_set_23QBluetoothServerPrivate6socket(
    QBluetoothServerPrivate *self,
    QBluetoothSocket *value) {
  self->socket = value;
}

//  reads the data member int QBluetoothServerPrivate::maxPendingConnections
extern "C" Q_DECL_EXPORT
int ritual_get_23QBluetoothServerPrivate21maxPendingConnections(
    QBluetoothServerPrivate *self) {
  return self->maxPendingConnections;
}

//  writes the data member int QBluetoothServerPrivate::maxPendingConnections
extern "C" Q_DECL_EXPORT
void ritual_set_23QBluetoothServerPrivate21maxPendingConnections(
    QBluetoothServerPrivate *self,
    int value) {
  self->maxPendingConnections = value;
}

//  reads the data member QBluetooth::SecurityFlags
//      QBluetoothServerPrivate::securityFlags
extern "C" Q_DECL_EXPORT
int ritual_get_23QBluetoothServerPrivate13securityFlags(
    QBluetoothServerPrivate *self) {
  return static_cast<int>(self->securityFlags.toInt());
}

//  writes the data member QBluetooth::SecurityFlags
//      QBluetoothServerPrivate::securityFlags
extern "C" Q_DECL_EXPORT
void ritual_set_23QBluetoothServerPrivate13securityFlags(
    QBluetoothServerPrivate *self,
    int value) {
  self->securityFlags = QFlags<QBluetooth::Security>::fromInt(value);
}

//  reads the data member QBluetoothServiceInfo::Protocol
//      QBluetoothServerPrivate::serverType
extern "C" Q_DECL_EXPORT
QBluetoothServiceInfo::Protocol ritual_get_23QBluetoothServerPrivate10serverType(
    QBluetoothServerPrivate *self) {
  return self->serverType;
}

//  writes the data member QBluetoothServiceInfo::Protocol
//      QBluetoothServerPrivate::serverType
extern "C" Q_DECL_EXPORT
void ritual_set_23QBluetoothServerPrivate10serverType(
    QBluetoothServerPrivate *self,
    QBluetoothServiceInfo::Protocol value) {
  self->serverType = value;
}

//  reads the data member QBluetoothServer * QBluetoothServerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QBluetoothServer *ritual_get_23QBluetoothServerPrivate5q_ptr(
    QBluetoothServerPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QBluetoothServer * QBluetoothServerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_23QBluetoothServerPrivate5q_ptr(
    QBluetoothServerPrivate *self,
    QBluetoothServer *value) {
  self->q_ptr = value;
}

//  reads the data member QBluetoothServer::Error
//      QBluetoothServerPrivate::m_lastError
extern "C" Q_DECL_EXPORT
QBluetoothServer::Error ritual_get_23QBluetoothServerPrivate11m_lastError(
    QBluetoothServerPrivate *self) {
  return self->m_lastError;
}

//  writes the data member QBluetoothServer::Error
//      QBluetoothServerPrivate::m_lastError
extern "C" Q_DECL_EXPORT
void ritual_set_23QBluetoothServerPrivate11m_lastError(
    QBluetoothServerPrivate *self,
    QBluetoothServer::Error value) {
  self->m_lastError = value;
}

#if QT_CONFIG(bluez)
//  reads the data member QSocketNotifier *
//      QBluetoothServerPrivate::socketNotifier
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_23QBluetoothServerPrivate14socketNotifier(
    QBluetoothServerPrivate *self) {
  return self->socketNotifier;
}
#endif  // QT_CONFIG(bluez)

#if QT_CONFIG(bluez)
//  writes the data member QSocketNotifier *
//      QBluetoothServerPrivate::socketNotifier
extern "C" Q_DECL_EXPORT
void ritual_set_23QBluetoothServerPrivate14socketNotifier(
    QBluetoothServerPrivate *self,
    QSocketNotifier *value) {
  self->socketNotifier = value;
}
#endif  // QT_CONFIG(bluez)

#endif  // QT_CONFIG(bluez)
