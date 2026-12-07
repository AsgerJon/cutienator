//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapclient_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCoap/qcoapclient.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapclient_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapreply_p.h>
#include <QtCoap/private/qcoapinternalreply_p.h>
#include <QtCoap/private/qcoapnamespace_p.h>
#include <QtCore/qmath.h>
#include <QtCore/qloggingcategory.h>
#include <QtCoap/private/qcoapconnection_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtCoap/private/qcoapclient_p.h>
#include <QtCoap/private/qcoapprotocol_p.h>
#include <QtCoap/qcoapreply.h>
#include <QtCoap/qcoapresourcediscoveryreply.h>
#include <QtCoap/qcoapnamespace.h>
#include <QtCoap/qcoapsecurityconfiguration.h>
#include <QtCoap/private/qcoapqudpconnection_p.h>
#include <QtCoap/private/qcoaprequest_p.h>
#include <QtCoap/private/qcoapreply_p.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qurl.h>
#include <QtCore/qloggingcategory.h>
#include <QtNetwork/qudpsocket.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcoap/src/coap/qcoapreply.cpp, line 399, as _ZN17QCoapReplyPrivate15createCoapReplyERK12QCoapRequestP7QObject
inline QCoapReply *QCoapReplyPrivate::createCoapReply(const QCoapRequest &request, QObject *parent)
{
    return new QCoapReply(*new QCoapReplyPrivate(request), parent);
}

//  from ../qtcoap/src/coap/qcoapconnection.cpp, line 270, as _ZN15QCoapConnection10disconnectEv
inline void QCoapConnection::disconnect()
{
    Q_D(QCoapConnection);

    close();

    d->framesToSend.clear();
    d->state = ConnectionState::Unconnected;
}

//  from ../qtcoap/src/coap/qcoapreply.cpp, line 19, as _ZN17QCoapReplyPrivateC1ERK12QCoapRequest
inline QCoapReplyPrivate::QCoapReplyPrivate(const QCoapRequest &req) :
    request(req)
{
}

//  from ../qtcoap/src/coap/qcoapclient.cpp, line 24, as _ZN18QCoapClientPrivateC1EP13QCoapProtocolP15QCoapConnection
inline QCoapClientPrivate::QCoapClientPrivate(QCoapProtocol *protocol, QCoapConnection *connection)
    : protocol(protocol)
    , connection(connection)
    , workerThread(new QThread)
{
    protocol->moveToThread(workerThread);
    connection->moveToThread(workerThread);
    workerThread->start();
}

//  from ../qtcoap/src/coap/qcoapclient.cpp, line 34, as _ZN18QCoapClientPrivateD1Ev
inline QCoapClientPrivate::~QCoapClientPrivate()
{
    // protocol and connection (and their children, such as the retransmission
    // timers and the UDP socket) live in workerThread. They must be destroyed in
    // that thread, not here.
    protocol->deleteLater();
    connection->deleteLater();
    workerThread->quit();
    workerThread->wait();
    delete workerThread;
}
//  -----------------------------------------------------------------------

//  A QCoapClientPrivate that Python can take functions over in. Every QCoapClientPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQCoapClientPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQCoapClientPrivate : public QCoapClientPrivate {
public:
  using QCoapClientPrivate::QCoapClientPrivate;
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
      CuteQCoapClientPrivateCall0 cuteCall = reinterpret_cast<CuteQCoapClientPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QCoapClientPrivate::QCoapClientPrivate(QCoapProtocol *protocol,
//      QCoapConnection *connection)
extern "C" Q_DECL_EXPORT
QCoapClientPrivate *ritual_ZN18QCoapClientPrivateC1EP13QCoapProtocolP15QCoapConnection(
    QCoapProtocol *protocol,
    QCoapConnection *connection) {
  return new CuteQCoapClientPrivate(protocol, connection);
}

//  QCoapClientPrivate::~QCoapClientPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCoapClientPrivateD1Ev(QCoapClientPrivate *self) {
  delete self;
}

//  QCoapClient *QCoapClientPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCoapClient *ritual_ZN18QCoapClientPrivate6q_funcEv(
    QCoapClientPrivate *self) {
  return self->q_func();
}

//  const QCoapClient *QCoapClientPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCoapClient *ritual_ZNK18QCoapClientPrivate6q_funcEv(
    const QCoapClientPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/qnetworkinterface.h>

//  reads the data member QCoapProtocol * QCoapClientPrivate::protocol
extern "C" Q_DECL_EXPORT
QCoapProtocol *ritual_get_18QCoapClientPrivate8protocol(
    QCoapClientPrivate *self) {
  return self->protocol;
}

//  writes the data member QCoapProtocol * QCoapClientPrivate::protocol
extern "C" Q_DECL_EXPORT
void ritual_set_18QCoapClientPrivate8protocol(
    QCoapClientPrivate *self,
    QCoapProtocol *value) {
  self->protocol = value;
}

//  reads the data member QCoapConnection * QCoapClientPrivate::connection
extern "C" Q_DECL_EXPORT
QCoapConnection *ritual_get_18QCoapClientPrivate10connection(
    QCoapClientPrivate *self) {
  return self->connection;
}

//  writes the data member QCoapConnection * QCoapClientPrivate::connection
extern "C" Q_DECL_EXPORT
void ritual_set_18QCoapClientPrivate10connection(
    QCoapClientPrivate *self,
    QCoapConnection *value) {
  self->connection = value;
}

//  reads the data member QThread * QCoapClientPrivate::workerThread
extern "C" Q_DECL_EXPORT
QThread *ritual_get_18QCoapClientPrivate12workerThread(
    QCoapClientPrivate *self) {
  return self->workerThread;
}

//  writes the data member QThread * QCoapClientPrivate::workerThread
extern "C" Q_DECL_EXPORT
void ritual_set_18QCoapClientPrivate12workerThread(
    QCoapClientPrivate *self,
    QThread *value) {
  self->workerThread = value;
}

#if QT_CONFIG(networkinterface)
//  reads the data member QNetworkInterface QCoapClientPrivate::interface
extern "C" Q_DECL_EXPORT
QNetworkInterface *ritual_get_18QCoapClientPrivate9interface(
    QCoapClientPrivate *self) {
  return &self->interface;
}
#endif  // QT_CONFIG(networkinterface)

#if QT_CONFIG(networkinterface)
//  writes the data member QNetworkInterface QCoapClientPrivate::interface
extern "C" Q_DECL_EXPORT
void ritual_set_18QCoapClientPrivate9interface(
    QCoapClientPrivate *self,
    const QNetworkInterface *value) {
  self->interface = *value;
}
#endif  // QT_CONFIG(networkinterface)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQCoapClientPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCoapClientPrivate(
    QCoapClientPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCoapClientPrivate *>(self)->take(key, call);
}

//  the QMetaType of QCoapClientPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCoapClientPrivate() {
  return new QMetaType(QMetaType::fromType<QCoapClientPrivate>());
}
