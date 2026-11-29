//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qlocalserver_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/qlocalserver.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qlocalserver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLocalServer *QLocalServerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QLocalServer *ritual_ZN19QLocalServerPrivate6q_funcEv(
    QLocalServerPrivate *self) {
  return self->q_func();
}

//  const QLocalServer *QLocalServerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QLocalServer *ritual_ZNK19QLocalServerPrivate6q_funcEv(
    const QLocalServerPrivate *self) {
  return self->q_func();
}

//  QLocalServerPrivate::QLocalServerPrivate()
extern "C" Q_DECL_EXPORT
QLocalServerPrivate *ritual_ZN19QLocalServerPrivateC1Ev() {
  return new QLocalServerPrivate();
}

//  size_t QLocalServerPrivate::_qt_property_socketOptions_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN19QLocalServerPrivate33_qt_property_socketOptions_offsetEv() {
  return QLocalServerPrivate::_qt_property_socketOptions_offset();
}

#endif  // QT_CONFIG(localserver)
#endif  // QT_CONFIG(localserver)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
#include <QtCore/qstring.h>

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  reads the data member int QLocalServerPrivate::listenSocket
extern "C" Q_DECL_EXPORT
int ritual_get_19QLocalServerPrivate12listenSocket(
    QLocalServerPrivate *self) {
  return self->listenSocket;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  writes the data member int QLocalServerPrivate::listenSocket
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalServerPrivate12listenSocket(
    QLocalServerPrivate *self,
    int value) {
  self->listenSocket = value;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  reads the data member QSocketNotifier *
//      QLocalServerPrivate::socketNotifier
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_19QLocalServerPrivate14socketNotifier(
    QLocalServerPrivate *self) {
  return self->socketNotifier;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

#if (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))
//  writes the data member QSocketNotifier *
//      QLocalServerPrivate::socketNotifier
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalServerPrivate14socketNotifier(
    QLocalServerPrivate *self,
    QSocketNotifier *value) {
  self->socketNotifier = value;
}
#endif  // (!(defined(QT_LOCALSOCKET_TCP))) && (!(defined(Q_OS_WIN)))

//  reads the data member QString QLocalServerPrivate::serverName
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QLocalServerPrivate10serverName(
    QLocalServerPrivate *self) {
  return new QString(self->serverName);
}

//  writes the data member QString QLocalServerPrivate::serverName
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalServerPrivate10serverName(
    QLocalServerPrivate *self,
    const QString *value) {
  self->serverName = *value;
}

//  reads the data member QString QLocalServerPrivate::fullServerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QLocalServerPrivate14fullServerName(
    QLocalServerPrivate *self) {
  return new QString(self->fullServerName);
}

//  writes the data member QString QLocalServerPrivate::fullServerName
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalServerPrivate14fullServerName(
    QLocalServerPrivate *self,
    const QString *value) {
  self->fullServerName = *value;
}

//  reads the data member int QLocalServerPrivate::maxPendingConnections
extern "C" Q_DECL_EXPORT
int ritual_get_19QLocalServerPrivate21maxPendingConnections(
    QLocalServerPrivate *self) {
  return self->maxPendingConnections;
}

//  writes the data member int QLocalServerPrivate::maxPendingConnections
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalServerPrivate21maxPendingConnections(
    QLocalServerPrivate *self,
    int value) {
  self->maxPendingConnections = value;
}

//  reads the data member QString QLocalServerPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QLocalServerPrivate11errorString(
    QLocalServerPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QLocalServerPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalServerPrivate11errorString(
    QLocalServerPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member QAbstractSocket::SocketError
//      QLocalServerPrivate::error
extern "C" Q_DECL_EXPORT
QAbstractSocket::SocketError ritual_get_19QLocalServerPrivate5error(
    QLocalServerPrivate *self) {
  return self->error;
}

//  writes the data member QAbstractSocket::SocketError
//      QLocalServerPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalServerPrivate5error(
    QLocalServerPrivate *self,
    QAbstractSocket::SocketError value) {
  self->error = value;
}

//  reads the data member int QLocalServerPrivate::listenBacklog
extern "C" Q_DECL_EXPORT
int ritual_get_19QLocalServerPrivate13listenBacklog(
    QLocalServerPrivate *self) {
  return self->listenBacklog;
}

//  writes the data member int QLocalServerPrivate::listenBacklog
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocalServerPrivate13listenBacklog(
    QLocalServerPrivate *self,
    int value) {
  self->listenBacklog = value;
}

#endif  // QT_CONFIG(localserver)
#endif  // QT_CONFIG(localserver)
