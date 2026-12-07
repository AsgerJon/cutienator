//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qabstractsocketengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qabstractsocketengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qabstractsocketengine_p.h>
#include <QtNetwork/private/qnativesocketengine_p.h>
#include <QtCore/qmutex.h>
#include <QtNetwork/qnetworkproxy.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/network/socket/qabstractsocketengine.cpp, line 40, as _ZN28QAbstractSocketEnginePrivateC1Ev
inline QAbstractSocketEnginePrivate::QAbstractSocketEnginePrivate()
    : socketError(QAbstractSocket::UnknownSocketError)
    , hasSetSocketError(false)
    , socketErrorString(QLatin1StringView(QT_TRANSLATE_NOOP(QSocketLayer, "Unknown error")))
    , socketState(QAbstractSocket::UnconnectedState)
    , socketType(QAbstractSocket::UnknownSocketType)
    , socketProtocol(QAbstractSocket::UnknownNetworkLayerProtocol)
    , localPort(0)
    , peerPort(0)
    , inboundStreamCount(0)
    , outboundStreamCount(0)
    , receiver(nullptr)
{
}
//  -----------------------------------------------------------------------

//  A QAbstractSocketEnginePrivate that Python can take functions over in. Every QAbstractSocketEnginePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAbstractSocketEnginePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAbstractSocketEnginePrivate : public QAbstractSocketEnginePrivate {
public:
  using QAbstractSocketEnginePrivate::QAbstractSocketEnginePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractSocketEnginePrivateCall0 cuteCall = reinterpret_cast<CuteQAbstractSocketEnginePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAbstractSocketEngine *QAbstractSocketEnginePrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstractSocketEngine *ritual_ZN28QAbstractSocketEnginePrivate6q_funcEv(
    QAbstractSocketEnginePrivate *self) {
  return self->q_func();
}

//  const QAbstractSocketEngine *QAbstractSocketEnginePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAbstractSocketEngine *ritual_ZNK28QAbstractSocketEnginePrivate6q_funcEv(
    const QAbstractSocketEnginePrivate *self) {
  return self->q_func();
}

//  QAbstractSocketEnginePrivate::QAbstractSocketEnginePrivate()
extern "C" Q_DECL_EXPORT
QAbstractSocketEnginePrivate *ritual_ZN28QAbstractSocketEnginePrivateC1Ev() {
  return new CuteQAbstractSocketEnginePrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtNetwork/qhostaddress.h>

//  reads the data member QAbstractSocket::SocketError
//      QAbstractSocketEnginePrivate::socketError
extern "C" Q_DECL_EXPORT
QAbstractSocket::SocketError ritual_get_28QAbstractSocketEnginePrivate11socketError(
    QAbstractSocketEnginePrivate *self) {
  return self->socketError;
}

//  writes the data member QAbstractSocket::SocketError
//      QAbstractSocketEnginePrivate::socketError
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate11socketError(
    QAbstractSocketEnginePrivate *self,
    QAbstractSocket::SocketError value) {
  self->socketError = value;
}

//  reads the data member bool
//      QAbstractSocketEnginePrivate::hasSetSocketError
extern "C" Q_DECL_EXPORT
bool ritual_get_28QAbstractSocketEnginePrivate17hasSetSocketError(
    QAbstractSocketEnginePrivate *self) {
  return self->hasSetSocketError;
}

//  writes the data member bool
//      QAbstractSocketEnginePrivate::hasSetSocketError
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate17hasSetSocketError(
    QAbstractSocketEnginePrivate *self,
    bool value) {
  self->hasSetSocketError = value;
}

//  reads the data member QString
//      QAbstractSocketEnginePrivate::socketErrorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QAbstractSocketEnginePrivate17socketErrorString(
    QAbstractSocketEnginePrivate *self) {
  return new QString(self->socketErrorString);
}

//  writes the data member QString
//      QAbstractSocketEnginePrivate::socketErrorString
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate17socketErrorString(
    QAbstractSocketEnginePrivate *self,
    const QString *value) {
  self->socketErrorString = *value;
}

//  reads the data member QAbstractSocket::SocketState
//      QAbstractSocketEnginePrivate::socketState
extern "C" Q_DECL_EXPORT
QAbstractSocket::SocketState ritual_get_28QAbstractSocketEnginePrivate11socketState(
    QAbstractSocketEnginePrivate *self) {
  return self->socketState;
}

//  writes the data member QAbstractSocket::SocketState
//      QAbstractSocketEnginePrivate::socketState
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate11socketState(
    QAbstractSocketEnginePrivate *self,
    QAbstractSocket::SocketState value) {
  self->socketState = value;
}

//  reads the data member QAbstractSocket::SocketType
//      QAbstractSocketEnginePrivate::socketType
extern "C" Q_DECL_EXPORT
QAbstractSocket::SocketType ritual_get_28QAbstractSocketEnginePrivate10socketType(
    QAbstractSocketEnginePrivate *self) {
  return self->socketType;
}

//  writes the data member QAbstractSocket::SocketType
//      QAbstractSocketEnginePrivate::socketType
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate10socketType(
    QAbstractSocketEnginePrivate *self,
    QAbstractSocket::SocketType value) {
  self->socketType = value;
}

//  reads the data member QAbstractSocket::NetworkLayerProtocol
//      QAbstractSocketEnginePrivate::socketProtocol
extern "C" Q_DECL_EXPORT
QAbstractSocket::NetworkLayerProtocol ritual_get_28QAbstractSocketEnginePrivate14socketProtocol(
    QAbstractSocketEnginePrivate *self) {
  return self->socketProtocol;
}

//  writes the data member QAbstractSocket::NetworkLayerProtocol
//      QAbstractSocketEnginePrivate::socketProtocol
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate14socketProtocol(
    QAbstractSocketEnginePrivate *self,
    QAbstractSocket::NetworkLayerProtocol value) {
  self->socketProtocol = value;
}

//  reads the data member QHostAddress
//      QAbstractSocketEnginePrivate::localAddress
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_28QAbstractSocketEnginePrivate12localAddress(
    QAbstractSocketEnginePrivate *self) {
  return &self->localAddress;
}

//  writes the data member QHostAddress
//      QAbstractSocketEnginePrivate::localAddress
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate12localAddress(
    QAbstractSocketEnginePrivate *self,
    const QHostAddress *value) {
  self->localAddress = *value;
}

//  reads the data member quint16 QAbstractSocketEnginePrivate::localPort
extern "C" Q_DECL_EXPORT
quint16 ritual_get_28QAbstractSocketEnginePrivate9localPort(
    QAbstractSocketEnginePrivate *self) {
  return self->localPort;
}

//  writes the data member quint16 QAbstractSocketEnginePrivate::localPort
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate9localPort(
    QAbstractSocketEnginePrivate *self,
    quint16 value) {
  self->localPort = value;
}

//  reads the data member QHostAddress
//      QAbstractSocketEnginePrivate::peerAddress
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_28QAbstractSocketEnginePrivate11peerAddress(
    QAbstractSocketEnginePrivate *self) {
  return &self->peerAddress;
}

//  writes the data member QHostAddress
//      QAbstractSocketEnginePrivate::peerAddress
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate11peerAddress(
    QAbstractSocketEnginePrivate *self,
    const QHostAddress *value) {
  self->peerAddress = *value;
}

//  reads the data member quint16 QAbstractSocketEnginePrivate::peerPort
extern "C" Q_DECL_EXPORT
quint16 ritual_get_28QAbstractSocketEnginePrivate8peerPort(
    QAbstractSocketEnginePrivate *self) {
  return self->peerPort;
}

//  writes the data member quint16 QAbstractSocketEnginePrivate::peerPort
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate8peerPort(
    QAbstractSocketEnginePrivate *self,
    quint16 value) {
  self->peerPort = value;
}

//  reads the data member int
//      QAbstractSocketEnginePrivate::inboundStreamCount
extern "C" Q_DECL_EXPORT
int ritual_get_28QAbstractSocketEnginePrivate18inboundStreamCount(
    QAbstractSocketEnginePrivate *self) {
  return self->inboundStreamCount;
}

//  writes the data member int
//      QAbstractSocketEnginePrivate::inboundStreamCount
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate18inboundStreamCount(
    QAbstractSocketEnginePrivate *self,
    int value) {
  self->inboundStreamCount = value;
}

//  reads the data member int
//      QAbstractSocketEnginePrivate::outboundStreamCount
extern "C" Q_DECL_EXPORT
int ritual_get_28QAbstractSocketEnginePrivate19outboundStreamCount(
    QAbstractSocketEnginePrivate *self) {
  return self->outboundStreamCount;
}

//  writes the data member int
//      QAbstractSocketEnginePrivate::outboundStreamCount
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate19outboundStreamCount(
    QAbstractSocketEnginePrivate *self,
    int value) {
  self->outboundStreamCount = value;
}

//  reads the data member QAbstractSocketEngineReceiver *
//      QAbstractSocketEnginePrivate::receiver
extern "C" Q_DECL_EXPORT
QAbstractSocketEngineReceiver *ritual_get_28QAbstractSocketEnginePrivate8receiver(
    QAbstractSocketEnginePrivate *self) {
  return self->receiver;
}

//  writes the data member QAbstractSocketEngineReceiver *
//      QAbstractSocketEnginePrivate::receiver
extern "C" Q_DECL_EXPORT
void ritual_set_28QAbstractSocketEnginePrivate8receiver(
    QAbstractSocketEnginePrivate *self,
    QAbstractSocketEngineReceiver *value) {
  self->receiver = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQAbstractSocketEnginePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractSocketEnginePrivate(
    QAbstractSocketEnginePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractSocketEnginePrivate *>(self)->take(key, call);
}

//  the QMetaType of QAbstractSocketEnginePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractSocketEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QAbstractSocketEnginePrivate>());
}
