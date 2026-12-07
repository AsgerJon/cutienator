//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qsocks5socketengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(socks5)
#if QT_CONFIG(socks5)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qsocks5socketengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qabstractsocketengine_p.h>
#include <QtNetwork/private/qnativesocketengine_p.h>
#include <QtCore/qmutex.h>
#include <QtNetwork/qnetworkproxy.h>
#include <QtNetwork/private/qsocks5socketengine_p.h>
#include <QtNetwork/qtcpsocket.h>
#include <QtNetwork/qudpsocket.h>
#include <QtNetwork/qtcpserver.h>
#include <QtCore/qdebug.h>
#include <QtCore/qhash.h>
#include <QtCore/qqueue.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qmutex.h>
#include <QtCore/qthread.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qurl.h>
#include <QtNetwork/qauthenticator.h>
#include <QtCore/private/qiodevice_p.h>
#include <QtCore/private/qringbuffer_p.h>
#include <QtCore/qendian.h>
#include <QtNetwork/qnetworkinterface.h>
#include <QtCore/qbasictimer.h>
#include <QtCore/qpointer.h>
#include <memory>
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

using namespace Qt::StringLiterals;

//  from src/network/socket/qsocks5socketengine.cpp, line 47, as local:qsocks5socketengine.cpp:S5_VERSION_5
#define S5_VERSION_5 0x05

//  from src/network/socket/qsocks5socketengine.cpp, line 48, as local:qsocks5socketengine.cpp:S5_CONNECT
#define S5_CONNECT 0x01

//  from src/network/socket/qsocks5socketengine.cpp, line 49, as local:qsocks5socketengine.cpp:S5_BIND
#define S5_BIND 0x02

//  from src/network/socket/qsocks5socketengine.cpp, line 50, as local:qsocks5socketengine.cpp:S5_UDP_ASSOCIATE
#define S5_UDP_ASSOCIATE 0x03

//  from src/network/socket/qsocks5socketengine.cpp, line 72, as local:qsocks5socketengine.cpp:QSOCKS5_D_DEBUG
#if defined(QSOCKS5SOCKETLAYER_DEBUG)
#  define QSOCKS5_D_DEBUG qDebug() << q_ptr
#endif  // defined(QSOCKS5SOCKETLAYER_DEBUG)

//  from src/network/socket/qsocks5socketengine.cpp, line 73, as local:qsocks5socketengine.cpp:QSOCKS5_DEBUG
#if defined(QSOCKS5SOCKETLAYER_DEBUG)
#  define QSOCKS5_DEBUG qDebug() << "[QSocks5]"
#endif  // defined(QSOCKS5SOCKETLAYER_DEBUG)

//  from src/network/socket/qsocks5socketengine.cpp, line 261, as local:qsocks5socketengine.cpp:QSocks5Data
struct QSocks5Data
{
    QTcpSocket *controlSocket;
    QSocks5Authenticator *authenticator;
};

//  from src/network/socket/qsocks5socketengine.cpp, line 267, as local:qsocks5socketengine.cpp:QSocks5ConnectData
struct QSocks5ConnectData : public QSocks5Data
{
    QRingBuffer readBuffer;
};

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

//  from src/network/socket/qsocks5socketengine.cpp, line 486, as _ZN26QSocks5SocketEnginePrivateC1Ev
inline QSocks5SocketEnginePrivate::QSocks5SocketEnginePrivate()
    : socks5State(Uninitialized)
    , readNotificationEnabled(false)
    , writeNotificationEnabled(false)
    , exceptNotificationEnabled(false)
    , socketDescriptor(-1)
    , data(nullptr)
    , connectData(nullptr)
#ifndef QT_NO_UDPSOCKET
    , udpData(nullptr)
#endif
    , bindData(nullptr)
    , readNotificationActivated(false)
    , writeNotificationActivated(false)
    , readNotificationPending(false)
    , writeNotificationPending(false)
    , connectionNotificationPending(false)
{
    mode = NoMode;
}

//  from src/network/socket/qsocks5socketengine.cpp, line 507, as _ZN26QSocks5SocketEnginePrivateD1Ev
inline QSocks5SocketEnginePrivate::~QSocks5SocketEnginePrivate()
{
}

//  from src/network/socket/qsocks5socketengine.cpp, line 281, as local:qsocks5socketengine.cpp:QSocks5RevivedDatagram
struct QSocks5RevivedDatagram
{
    QByteArray data;
    QHostAddress address;
    quint16 port = 0;
};

//  from src/network/socket/qsocks5socketengine.cpp, line 289, as local:qsocks5socketengine.cpp:QSocks5UdpAssociateData
#if !defined(QT_NO_UDPSOCKET)
struct QSocks5UdpAssociateData : public QSocks5Data
{
    QUdpSocket *udpSocket = nullptr;
    QHostAddress associateAddress;
    quint16 associatePort = 0;
    QQueue<QSocks5RevivedDatagram> pendingDatagrams;
};
#endif  // !defined(QT_NO_UDPSOCKET)
//  -----------------------------------------------------------------------

//  A QSocks5SocketEnginePrivate that Python can take functions over in. Every QSocks5SocketEnginePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSocks5SocketEnginePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSocks5SocketEnginePrivate : public QSocks5SocketEnginePrivate {
public:
  using QSocks5SocketEnginePrivate::QSocks5SocketEnginePrivate;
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
      CuteQSocks5SocketEnginePrivateCall0 cuteCall = reinterpret_cast<CuteQSocks5SocketEnginePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QSocks5SocketEngine *QSocks5SocketEnginePrivate::q_func()
extern "C" Q_DECL_EXPORT
QSocks5SocketEngine *ritual_ZN26QSocks5SocketEnginePrivate6q_funcEv(
    QSocks5SocketEnginePrivate *self) {
  return self->q_func();
}

//  const QSocks5SocketEngine *QSocks5SocketEnginePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSocks5SocketEngine *ritual_ZNK26QSocks5SocketEnginePrivate6q_funcEv(
    const QSocks5SocketEnginePrivate *self) {
  return self->q_func();
}

//  QSocks5SocketEnginePrivate::QSocks5SocketEnginePrivate()
extern "C" Q_DECL_EXPORT
QSocks5SocketEnginePrivate *ritual_ZN26QSocks5SocketEnginePrivateC1Ev() {
  return new CuteQSocks5SocketEnginePrivate();
}

//  QSocks5SocketEnginePrivate::~QSocks5SocketEnginePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSocks5SocketEnginePrivateD1Ev(
    QSocks5SocketEnginePrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(socks5)
#endif  // QT_CONFIG(socks5)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(socks5)
#if QT_CONFIG(socks5)
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  reads the data member Socks5State QSocks5SocketEnginePrivate::socks5State
extern "C" Q_DECL_EXPORT
QSocks5SocketEnginePrivate::Socks5State ritual_get_26QSocks5SocketEnginePrivate11socks5State(
    QSocks5SocketEnginePrivate *self) {
  return self->socks5State;
}

//  writes the data member Socks5State
//      QSocks5SocketEnginePrivate::socks5State
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate11socks5State(
    QSocks5SocketEnginePrivate *self,
    QSocks5SocketEnginePrivate::Socks5State value) {
  self->socks5State = value;
}

//  reads the data member Socks5Mode QSocks5SocketEnginePrivate::mode
extern "C" Q_DECL_EXPORT
QSocks5SocketEnginePrivate::Socks5Mode ritual_get_26QSocks5SocketEnginePrivate4mode(
    QSocks5SocketEnginePrivate *self) {
  return self->mode;
}

//  writes the data member Socks5Mode QSocks5SocketEnginePrivate::mode
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate4mode(
    QSocks5SocketEnginePrivate *self,
    QSocks5SocketEnginePrivate::Socks5Mode value) {
  self->mode = value;
}

//  reads the data member QNetworkProxy QSocks5SocketEnginePrivate::proxyInfo
extern "C" Q_DECL_EXPORT
QNetworkProxy *ritual_get_26QSocks5SocketEnginePrivate9proxyInfo(
    QSocks5SocketEnginePrivate *self) {
  return &self->proxyInfo;
}

//  writes the data member QNetworkProxy
//      QSocks5SocketEnginePrivate::proxyInfo
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate9proxyInfo(
    QSocks5SocketEnginePrivate *self,
    const QNetworkProxy *value) {
  self->proxyInfo = *value;
}

//  reads the data member bool
//      QSocks5SocketEnginePrivate::readNotificationEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSocks5SocketEnginePrivate23readNotificationEnabled(
    QSocks5SocketEnginePrivate *self) {
  return self->readNotificationEnabled;
}

//  writes the data member bool
//      QSocks5SocketEnginePrivate::readNotificationEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate23readNotificationEnabled(
    QSocks5SocketEnginePrivate *self,
    bool value) {
  self->readNotificationEnabled = value;
}

//  reads the data member bool
//      QSocks5SocketEnginePrivate::writeNotificationEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSocks5SocketEnginePrivate24writeNotificationEnabled(
    QSocks5SocketEnginePrivate *self) {
  return self->writeNotificationEnabled;
}

//  writes the data member bool
//      QSocks5SocketEnginePrivate::writeNotificationEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate24writeNotificationEnabled(
    QSocks5SocketEnginePrivate *self,
    bool value) {
  self->writeNotificationEnabled = value;
}

//  reads the data member bool
//      QSocks5SocketEnginePrivate::exceptNotificationEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSocks5SocketEnginePrivate25exceptNotificationEnabled(
    QSocks5SocketEnginePrivate *self) {
  return self->exceptNotificationEnabled;
}

//  writes the data member bool
//      QSocks5SocketEnginePrivate::exceptNotificationEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate25exceptNotificationEnabled(
    QSocks5SocketEnginePrivate *self,
    bool value) {
  self->exceptNotificationEnabled = value;
}

//  reads the data member qintptr
//      QSocks5SocketEnginePrivate::socketDescriptor
extern "C" Q_DECL_EXPORT
qintptr ritual_get_26QSocks5SocketEnginePrivate16socketDescriptor(
    QSocks5SocketEnginePrivate *self) {
  return self->socketDescriptor;
}

//  writes the data member qintptr
//      QSocks5SocketEnginePrivate::socketDescriptor
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate16socketDescriptor(
    QSocks5SocketEnginePrivate *self,
    qintptr value) {
  self->socketDescriptor = value;
}

//  reads the data member QSocks5Data * QSocks5SocketEnginePrivate::data
extern "C" Q_DECL_EXPORT
QSocks5Data *ritual_get_26QSocks5SocketEnginePrivate4data(
    QSocks5SocketEnginePrivate *self) {
  return self->data;
}

//  writes the data member QSocks5Data * QSocks5SocketEnginePrivate::data
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate4data(
    QSocks5SocketEnginePrivate *self,
    QSocks5Data *value) {
  self->data = value;
}

//  reads the data member QSocks5ConnectData *
//      QSocks5SocketEnginePrivate::connectData
extern "C" Q_DECL_EXPORT
QSocks5ConnectData *ritual_get_26QSocks5SocketEnginePrivate11connectData(
    QSocks5SocketEnginePrivate *self) {
  return self->connectData;
}

//  writes the data member QSocks5ConnectData *
//      QSocks5SocketEnginePrivate::connectData
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate11connectData(
    QSocks5SocketEnginePrivate *self,
    QSocks5ConnectData *value) {
  self->connectData = value;
}

#if !defined(QT_NO_UDPSOCKET)
//  reads the data member QSocks5UdpAssociateData *
//      QSocks5SocketEnginePrivate::udpData
extern "C" Q_DECL_EXPORT
QSocks5UdpAssociateData *ritual_get_26QSocks5SocketEnginePrivate7udpData(
    QSocks5SocketEnginePrivate *self) {
  return self->udpData;
}
#endif  // !defined(QT_NO_UDPSOCKET)

#if !defined(QT_NO_UDPSOCKET)
//  writes the data member QSocks5UdpAssociateData *
//      QSocks5SocketEnginePrivate::udpData
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate7udpData(
    QSocks5SocketEnginePrivate *self,
    QSocks5UdpAssociateData *value) {
  self->udpData = value;
}
#endif  // !defined(QT_NO_UDPSOCKET)

//  reads the data member QSocks5BindData *
//      QSocks5SocketEnginePrivate::bindData
extern "C" Q_DECL_EXPORT
QSocks5BindData *ritual_get_26QSocks5SocketEnginePrivate8bindData(
    QSocks5SocketEnginePrivate *self) {
  return self->bindData;
}

//  writes the data member QSocks5BindData *
//      QSocks5SocketEnginePrivate::bindData
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate8bindData(
    QSocks5SocketEnginePrivate *self,
    QSocks5BindData *value) {
  self->bindData = value;
}

//  reads the data member QString QSocks5SocketEnginePrivate::peerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QSocks5SocketEnginePrivate8peerName(
    QSocks5SocketEnginePrivate *self) {
  return new QString(self->peerName);
}

//  writes the data member QString QSocks5SocketEnginePrivate::peerName
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate8peerName(
    QSocks5SocketEnginePrivate *self,
    const QString *value) {
  self->peerName = *value;
}

//  reads the data member QByteArray
//      QSocks5SocketEnginePrivate::receivedHeaderFragment
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QSocks5SocketEnginePrivate22receivedHeaderFragment(
    QSocks5SocketEnginePrivate *self) {
  return &self->receivedHeaderFragment;
}

//  writes the data member QByteArray
//      QSocks5SocketEnginePrivate::receivedHeaderFragment
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate22receivedHeaderFragment(
    QSocks5SocketEnginePrivate *self,
    const QByteArray *value) {
  self->receivedHeaderFragment = *value;
}

//  reads the data member bool
//      QSocks5SocketEnginePrivate::readNotificationActivated
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSocks5SocketEnginePrivate25readNotificationActivated(
    QSocks5SocketEnginePrivate *self) {
  return self->readNotificationActivated;
}

//  writes the data member bool
//      QSocks5SocketEnginePrivate::readNotificationActivated
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate25readNotificationActivated(
    QSocks5SocketEnginePrivate *self,
    bool value) {
  self->readNotificationActivated = value;
}

//  reads the data member bool
//      QSocks5SocketEnginePrivate::writeNotificationActivated
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSocks5SocketEnginePrivate26writeNotificationActivated(
    QSocks5SocketEnginePrivate *self) {
  return self->writeNotificationActivated;
}

//  writes the data member bool
//      QSocks5SocketEnginePrivate::writeNotificationActivated
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate26writeNotificationActivated(
    QSocks5SocketEnginePrivate *self,
    bool value) {
  self->writeNotificationActivated = value;
}

//  reads the data member bool
//      QSocks5SocketEnginePrivate::readNotificationPending
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSocks5SocketEnginePrivate23readNotificationPending(
    QSocks5SocketEnginePrivate *self) {
  return self->readNotificationPending;
}

//  writes the data member bool
//      QSocks5SocketEnginePrivate::readNotificationPending
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate23readNotificationPending(
    QSocks5SocketEnginePrivate *self,
    bool value) {
  self->readNotificationPending = value;
}

//  reads the data member bool
//      QSocks5SocketEnginePrivate::writeNotificationPending
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSocks5SocketEnginePrivate24writeNotificationPending(
    QSocks5SocketEnginePrivate *self) {
  return self->writeNotificationPending;
}

//  writes the data member bool
//      QSocks5SocketEnginePrivate::writeNotificationPending
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate24writeNotificationPending(
    QSocks5SocketEnginePrivate *self,
    bool value) {
  self->writeNotificationPending = value;
}

//  reads the data member bool
//      QSocks5SocketEnginePrivate::connectionNotificationPending
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSocks5SocketEnginePrivate29connectionNotificationPending(
    QSocks5SocketEnginePrivate *self) {
  return self->connectionNotificationPending;
}

//  writes the data member bool
//      QSocks5SocketEnginePrivate::connectionNotificationPending
extern "C" Q_DECL_EXPORT
void ritual_set_26QSocks5SocketEnginePrivate29connectionNotificationPending(
    QSocks5SocketEnginePrivate *self,
    bool value) {
  self->connectionNotificationPending = value;
}

#endif  // QT_CONFIG(socks5)
#endif  // QT_CONFIG(socks5)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(socks5)
#if QT_CONFIG(socks5)

//  a Python function taken by a CuteQSocks5SocketEnginePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSocks5SocketEnginePrivate(
    QSocks5SocketEnginePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSocks5SocketEnginePrivate *>(self)->take(key, call);
}

//  the QMetaType of QSocks5SocketEnginePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSocks5SocketEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QSocks5SocketEnginePrivate>());
}

#endif  // QT_CONFIG(socks5)
#endif  // QT_CONFIG(socks5)
