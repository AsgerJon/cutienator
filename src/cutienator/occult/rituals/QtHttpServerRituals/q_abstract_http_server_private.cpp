//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/6.12.0/QtHttpServer/private/qabstracthttpserver_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtHttpServer/qabstracthttpserver.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/6.12.0/QtHttpServer/private/qabstracthttpserver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/qabstracthttpserver.h>
#include <QtHttpServer/qhttpserverrequest.h>
#include <QtHttpServer/qhttpserverresponder.h>
#include <QtHttpServer/private/qabstracthttpserver_p.h>
#include <QtHttpServer/private/qhttpserverhttp1protocolhandler_p.h>
#include <QtHttpServer/private/qhttpserverrequest_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtNetwork/qtcpserver.h>
#include <QtNetwork/qtcpsocket.h>
#if QT_CONFIG(ssl) && QT_CONFIG(http)
#include <QtNetwork/private/qhttp2connection_p.h>
#endif
#if QT_CONFIG(localserver)
#include <QtNetwork/qlocalserver.h>
#include <QtNetwork/qlocalsocket.h>
#endif
#if QT_CONFIG(ssl)
#include <QtNetwork/qsslserver.h>
#endif
#if QT_CONFIG(http) && QT_CONFIG(ssl)
#include <QtHttpServer/private/qhttpserverhttp2protocolhandler_p.h>
#endif
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qthttpserver/src/httpserver/qabstracthttpserver.cpp, line 65, as _ZN26QAbstractHttpServerPrivateC1Ev
inline QAbstractHttpServerPrivate::QAbstractHttpServerPrivate()
{
    restartHeartbeatTimer();
}

//  from ../qthttpserver/src/httpserver/qabstracthttpserver.cpp, line 220, as _ZN26QAbstractHttpServerPrivate21restartHeartbeatTimerEv
inline void QAbstractHttpServerPrivate::restartHeartbeatTimer()
{
    if (heartbeatTimer.isActive())
        heartbeatTimer.stop();

    const auto timerInterval = qMax(configuration.keepAliveTimeout() / 2,
                                    std::chrono::seconds(5));
    heartbeatTimer.start(timerInterval);
}

//  from ../qthttpserver/src/httpserver/qabstracthttpserver.cpp, line 40, as _ZNK15LessHostAddressclERK12QHostAddressS2_
inline bool LessHostAddress::operator()(const QHostAddress &lhs, const QHostAddress &rhs) const
{
    bool lhsIsIPv4 = false;
    bool rhsIsIPv4 = false;
    quint32 lhsIpAddressV4 = lhs.toIPv4Address(&lhsIsIPv4);
    quint32 rhsIpAddressV4 = rhs.toIPv4Address(&rhsIsIPv4);
    if (lhsIsIPv4 != rhsIsIPv4)
        return lhsIsIPv4;
    if (lhsIsIPv4)
        return lhsIpAddressV4 < rhsIpAddressV4;

    Q_IPV6ADDR lhsIpAddressV6 = lhs.toIPv6Address();
    Q_IPV6ADDR rhsIpAddressV6 = rhs.toIPv6Address();
    for (int i = 0; i < 16; ++i) {
        if (lhsIpAddressV6[i] != rhsIpAddressV6[i])
            return lhsIpAddressV6[i] < rhsIpAddressV6[i];
    }

    return false;
}

//  from ../qthttpserver/src/httpserver/qabstracthttpserver.cpp, line 180, as _ZN26QAbstractHttpServerPrivate19updateSocketCounterEP9QIODevice
inline void QAbstractHttpServerPrivate::updateSocketCounter(QIODevice *socket)
{
    // If there are no limits on connections per host or in total, there's no point in tracking
    // the amount of connections, so we skip doing so.
    if (configuration.maximumConnectionsPerHost() == 0 && configuration.maximumConnections() == 0)
        return;

    if (auto tcpSocket = qobject_cast<QTcpSocket *>(socket)) {
        auto [it, _] = connectionsPerHost.try_emplace(tcpSocket->peerAddress(), 0);
        ++(it->second);
        ++totalConnections;
        QObjectPrivate::connect(tcpSocket, &QAbstractSocket::disconnected, this,
                                &QAbstractHttpServerPrivate::socketDisconnected);
    }
}

//  from ../qthttpserver/src/httpserver/qabstracthttpserver.cpp, line 196, as _ZN26QAbstractHttpServerPrivate18socketDisconnectedEv
inline void QAbstractHttpServerPrivate::socketDisconnected()
{

    Q_Q(QAbstractHttpServer);
    if (auto tcpSocket = qobject_cast<QTcpSocket *>(q->sender())) {
        --totalConnections;
        auto foundNumberOfConnections = connectionsPerHost.find(tcpSocket->peerAddress());
        if (foundNumberOfConnections != connectionsPerHost.end()) {
            if (foundNumberOfConnections->second == 1)
                connectionsPerHost.erase(foundNumberOfConnections);
            else
                --(foundNumberOfConnections->second);
        }
    }
}
//  -----------------------------------------------------------------------

//  QAbstractHttpServer *QAbstractHttpServerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstractHttpServer *ritual_ZN26QAbstractHttpServerPrivate6q_funcEv(
    QAbstractHttpServerPrivate *self) {
  return self->q_func();
}

//  const QAbstractHttpServer *QAbstractHttpServerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAbstractHttpServer *ritual_ZNK26QAbstractHttpServerPrivate6q_funcEv(
    const QAbstractHttpServerPrivate *self) {
  return self->q_func();
}

//  QAbstractHttpServerPrivate::QAbstractHttpServerPrivate()
extern "C" Q_DECL_EXPORT
QAbstractHttpServerPrivate *ritual_ZN26QAbstractHttpServerPrivateC1Ev() {
  return new QAbstractHttpServerPrivate();
}

//  void QAbstractHttpServerPrivate::restartHeartbeatTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractHttpServerPrivate21restartHeartbeatTimerEv(
    QAbstractHttpServerPrivate *self) {
  self->restartHeartbeatTimer();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/qhttp2configuration.h>
#include <QtHttpServer/qhttpserverconfiguration.h>
#include <QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverrequestfilter_p.h>

#if QT_CONFIG(ssl)
//  reads the data member QHttp2Configuration
//      QAbstractHttpServerPrivate::h2Configuration
extern "C" Q_DECL_EXPORT
QHttp2Configuration *ritual_get_26QAbstractHttpServerPrivate15h2Configuration(
    QAbstractHttpServerPrivate *self) {
  return &self->h2Configuration;
}
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
//  writes the data member QHttp2Configuration
//      QAbstractHttpServerPrivate::h2Configuration
extern "C" Q_DECL_EXPORT
void ritual_set_26QAbstractHttpServerPrivate15h2Configuration(
    QAbstractHttpServerPrivate *self,
    const QHttp2Configuration *value) {
  self->h2Configuration = *value;
}
#endif  // QT_CONFIG(ssl)

//  reads the data member QHttpServerConfiguration
//      QAbstractHttpServerPrivate::configuration
extern "C" Q_DECL_EXPORT
QHttpServerConfiguration *ritual_get_26QAbstractHttpServerPrivate13configuration(
    QAbstractHttpServerPrivate *self) {
  return &self->configuration;
}

//  writes the data member QHttpServerConfiguration
//      QAbstractHttpServerPrivate::configuration
extern "C" Q_DECL_EXPORT
void ritual_set_26QAbstractHttpServerPrivate13configuration(
    QAbstractHttpServerPrivate *self,
    const QHttpServerConfiguration *value) {
  self->configuration = *value;
}

//  reads the data member QHttpServerRequestFilter
//      QAbstractHttpServerPrivate::requestFilter
extern "C" Q_DECL_EXPORT
QHttpServerRequestFilter *ritual_get_26QAbstractHttpServerPrivate13requestFilter(
    QAbstractHttpServerPrivate *self) {
  return &self->requestFilter;
}

//  writes the data member QHttpServerRequestFilter
//      QAbstractHttpServerPrivate::requestFilter
extern "C" Q_DECL_EXPORT
void ritual_set_26QAbstractHttpServerPrivate13requestFilter(
    QAbstractHttpServerPrivate *self,
    const QHttpServerRequestFilter *value) {
  self->requestFilter = *value;
}

//  reads the data member quint32
//      QAbstractHttpServerPrivate::totalConnections
extern "C" Q_DECL_EXPORT
quint32 ritual_get_26QAbstractHttpServerPrivate16totalConnections(
    QAbstractHttpServerPrivate *self) {
  return self->totalConnections;
}

//  writes the data member quint32
//      QAbstractHttpServerPrivate::totalConnections
extern "C" Q_DECL_EXPORT
void ritual_set_26QAbstractHttpServerPrivate16totalConnections(
    QAbstractHttpServerPrivate *self,
    quint32 value) {
  self->totalConnections = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QAbstractHttpServerPrivate::updateSocketCounter(QIODevice *socket)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractHttpServerPrivate19updateSocketCounterEP9QIODevice(
    QAbstractHttpServerPrivate *self,
    QIODevice *socket) {
  self->updateSocketCounter(socket);
}

//  void QAbstractHttpServerPrivate::socketDisconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractHttpServerPrivate18socketDisconnectedEv(
    QAbstractHttpServerPrivate *self) {
  self->socketDisconnected();
}
