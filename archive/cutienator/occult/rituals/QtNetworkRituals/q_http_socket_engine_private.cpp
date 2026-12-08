//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhttpsocketengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttpsocketengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qabstractsocketengine_p.h>
#include <QtNetwork/private/qnativesocketengine_p.h>
#include <QtCore/qmutex.h>
#include <QtNetwork/qnetworkproxy.h>
#include <QtNetwork/private/qhttpsocketengine_p.h>
#include <QtNetwork/qtcpsocket.h>
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qurl.h>
#include <QtNetwork/private/qhttpnetworkreply_p.h>
#include <QtCore/private/qiodevice_p.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtNetwork/qnetworkinterface.h>
#if !defined(QT_NO_NETWORKPROXY)
#include <QtCore/qdebug.h>
#include <cstring>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/network/socket/qabstractsocketengine.cpp, line 40, as _ZN28QAbstractSocketEnginePrivateC2Ev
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

//  from src/network/socket/qhttpsocketengine.cpp, line 798, as _ZN24QHttpSocketEnginePrivateC1Ev
#if !defined(QT_NO_NETWORKPROXY)
inline QHttpSocketEnginePrivate::QHttpSocketEnginePrivate()
    : readNotificationEnabled(false)
    , writeNotificationEnabled(false)
    , exceptNotificationEnabled(false)
    , readNotificationPending(false)
    , writeNotificationPending(false)
    , connectionNotificationPending(false)
    , credentialsSent(false)
    , pendingResponseData(0)
{
    socket = nullptr;
    reply = nullptr;
    state = QHttpSocketEngine::None;
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  from src/network/socket/qhttpsocketengine.cpp, line 813, as _ZN24QHttpSocketEnginePrivateD1Ev
#if !defined(QT_NO_NETWORKPROXY)
inline QHttpSocketEnginePrivate::~QHttpSocketEnginePrivate()
{
}
#endif  // !defined(QT_NO_NETWORKPROXY)
//  -----------------------------------------------------------------------

//  A QHttpSocketEnginePrivate that Python can take functions over in. Every QHttpSocketEnginePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQHttpSocketEnginePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQHttpSocketEnginePrivate : public QHttpSocketEnginePrivate {
public:
  using QHttpSocketEnginePrivate::QHttpSocketEnginePrivate;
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
      CuteQHttpSocketEnginePrivateCall0 cuteCall = reinterpret_cast<CuteQHttpSocketEnginePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QHttpSocketEngine *QHttpSocketEnginePrivate::q_func()
extern "C" Q_DECL_EXPORT
QHttpSocketEngine *ritual_ZN24QHttpSocketEnginePrivate6q_funcEv(
    QHttpSocketEnginePrivate *self) {
  return self->q_func();
}

//  const QHttpSocketEngine *QHttpSocketEnginePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QHttpSocketEngine *ritual_ZNK24QHttpSocketEnginePrivate6q_funcEv(
    const QHttpSocketEnginePrivate *self) {
  return self->q_func();
}

//  QHttpSocketEnginePrivate::QHttpSocketEnginePrivate()
extern "C" Q_DECL_EXPORT
QHttpSocketEnginePrivate *ritual_ZN24QHttpSocketEnginePrivateC1Ev() {
  return new CuteQHttpSocketEnginePrivate();
}

//  QHttpSocketEnginePrivate::~QHttpSocketEnginePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QHttpSocketEnginePrivateD1Ev(
    QHttpSocketEnginePrivate *self) {
  delete self;
}

#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)
#include <QtCore/qstring.h>
#include <QtNetwork/qauthenticator.h>

//  reads the data member QNetworkProxy QHttpSocketEnginePrivate::proxy
extern "C" Q_DECL_EXPORT
QNetworkProxy *ritual_get_24QHttpSocketEnginePrivate5proxy(
    QHttpSocketEnginePrivate *self) {
  return &self->proxy;
}

//  writes the data member QNetworkProxy QHttpSocketEnginePrivate::proxy
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate5proxy(
    QHttpSocketEnginePrivate *self,
    const QNetworkProxy *value) {
  self->proxy = *value;
}

//  reads the data member QString QHttpSocketEnginePrivate::peerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QHttpSocketEnginePrivate8peerName(
    QHttpSocketEnginePrivate *self) {
  return new QString(self->peerName);
}

//  writes the data member QString QHttpSocketEnginePrivate::peerName
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate8peerName(
    QHttpSocketEnginePrivate *self,
    const QString *value) {
  self->peerName = *value;
}

//  reads the data member QTcpSocket * QHttpSocketEnginePrivate::socket
extern "C" Q_DECL_EXPORT
QTcpSocket *ritual_get_24QHttpSocketEnginePrivate6socket(
    QHttpSocketEnginePrivate *self) {
  return self->socket;
}

//  writes the data member QTcpSocket * QHttpSocketEnginePrivate::socket
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate6socket(
    QHttpSocketEnginePrivate *self,
    QTcpSocket *value) {
  self->socket = value;
}

//  reads the data member QHttpNetworkReply * QHttpSocketEnginePrivate::reply
extern "C" Q_DECL_EXPORT
QHttpNetworkReply *ritual_get_24QHttpSocketEnginePrivate5reply(
    QHttpSocketEnginePrivate *self) {
  return self->reply;
}

//  writes the data member QHttpNetworkReply *
//      QHttpSocketEnginePrivate::reply
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate5reply(
    QHttpSocketEnginePrivate *self,
    QHttpNetworkReply *value) {
  self->reply = value;
}

//  reads the data member QHttpSocketEngine::HttpState
//      QHttpSocketEnginePrivate::state
extern "C" Q_DECL_EXPORT
QHttpSocketEngine::HttpState ritual_get_24QHttpSocketEnginePrivate5state(
    QHttpSocketEnginePrivate *self) {
  return self->state;
}

//  writes the data member QHttpSocketEngine::HttpState
//      QHttpSocketEnginePrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate5state(
    QHttpSocketEnginePrivate *self,
    QHttpSocketEngine::HttpState value) {
  self->state = value;
}

//  reads the data member QAuthenticator
//      QHttpSocketEnginePrivate::authenticator
extern "C" Q_DECL_EXPORT
QAuthenticator *ritual_get_24QHttpSocketEnginePrivate13authenticator(
    QHttpSocketEnginePrivate *self) {
  return &self->authenticator;
}

//  writes the data member QAuthenticator
//      QHttpSocketEnginePrivate::authenticator
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate13authenticator(
    QHttpSocketEnginePrivate *self,
    const QAuthenticator *value) {
  self->authenticator = *value;
}

//  reads the data member bool
//      QHttpSocketEnginePrivate::readNotificationEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpSocketEnginePrivate23readNotificationEnabled(
    QHttpSocketEnginePrivate *self) {
  return self->readNotificationEnabled;
}

//  writes the data member bool
//      QHttpSocketEnginePrivate::readNotificationEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate23readNotificationEnabled(
    QHttpSocketEnginePrivate *self,
    bool value) {
  self->readNotificationEnabled = value;
}

//  reads the data member bool
//      QHttpSocketEnginePrivate::writeNotificationEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpSocketEnginePrivate24writeNotificationEnabled(
    QHttpSocketEnginePrivate *self) {
  return self->writeNotificationEnabled;
}

//  writes the data member bool
//      QHttpSocketEnginePrivate::writeNotificationEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate24writeNotificationEnabled(
    QHttpSocketEnginePrivate *self,
    bool value) {
  self->writeNotificationEnabled = value;
}

//  reads the data member bool
//      QHttpSocketEnginePrivate::exceptNotificationEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpSocketEnginePrivate25exceptNotificationEnabled(
    QHttpSocketEnginePrivate *self) {
  return self->exceptNotificationEnabled;
}

//  writes the data member bool
//      QHttpSocketEnginePrivate::exceptNotificationEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate25exceptNotificationEnabled(
    QHttpSocketEnginePrivate *self,
    bool value) {
  self->exceptNotificationEnabled = value;
}

//  reads the data member bool
//      QHttpSocketEnginePrivate::readNotificationPending
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpSocketEnginePrivate23readNotificationPending(
    QHttpSocketEnginePrivate *self) {
  return self->readNotificationPending;
}

//  writes the data member bool
//      QHttpSocketEnginePrivate::readNotificationPending
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate23readNotificationPending(
    QHttpSocketEnginePrivate *self,
    bool value) {
  self->readNotificationPending = value;
}

//  reads the data member bool
//      QHttpSocketEnginePrivate::writeNotificationPending
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpSocketEnginePrivate24writeNotificationPending(
    QHttpSocketEnginePrivate *self) {
  return self->writeNotificationPending;
}

//  writes the data member bool
//      QHttpSocketEnginePrivate::writeNotificationPending
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate24writeNotificationPending(
    QHttpSocketEnginePrivate *self,
    bool value) {
  self->writeNotificationPending = value;
}

//  reads the data member bool
//      QHttpSocketEnginePrivate::connectionNotificationPending
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpSocketEnginePrivate29connectionNotificationPending(
    QHttpSocketEnginePrivate *self) {
  return self->connectionNotificationPending;
}

//  writes the data member bool
//      QHttpSocketEnginePrivate::connectionNotificationPending
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate29connectionNotificationPending(
    QHttpSocketEnginePrivate *self,
    bool value) {
  self->connectionNotificationPending = value;
}

//  reads the data member bool QHttpSocketEnginePrivate::credentialsSent
extern "C" Q_DECL_EXPORT
bool ritual_get_24QHttpSocketEnginePrivate15credentialsSent(
    QHttpSocketEnginePrivate *self) {
  return self->credentialsSent;
}

//  writes the data member bool QHttpSocketEnginePrivate::credentialsSent
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate15credentialsSent(
    QHttpSocketEnginePrivate *self,
    bool value) {
  self->credentialsSent = value;
}

//  reads the data member uint QHttpSocketEnginePrivate::pendingResponseData
extern "C" Q_DECL_EXPORT
uint ritual_get_24QHttpSocketEnginePrivate19pendingResponseData(
    QHttpSocketEnginePrivate *self) {
  return self->pendingResponseData;
}

//  writes the data member uint QHttpSocketEnginePrivate::pendingResponseData
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpSocketEnginePrivate19pendingResponseData(
    QHttpSocketEnginePrivate *self,
    uint value) {
  self->pendingResponseData = value;
}

#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)
#if QT_CONFIG(http)
#if !defined(QT_NO_NETWORKPROXY)

//  a Python function taken by a CuteQHttpSocketEnginePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHttpSocketEnginePrivate(
    QHttpSocketEnginePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHttpSocketEnginePrivate *>(self)->take(key, call);
}

//  the QMetaType of QHttpSocketEnginePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpSocketEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QHttpSocketEnginePrivate>());
}

#endif  // !defined(QT_NO_NETWORKPROXY)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
