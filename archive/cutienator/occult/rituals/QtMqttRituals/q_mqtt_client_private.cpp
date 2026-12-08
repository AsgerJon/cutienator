//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttclient_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/qmqttclient.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/private/qmqttclient_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/private/qmqttconnection_p.h>
#include <QtMqtt/private/qmqttconnectionproperties_p.h>
#include <QtMqtt/private/qmqttcontrolpacket_p.h>
#include <QtMqtt/private/qmqttmessage_p.h>
#include <QtMqtt/private/qmqttpublishproperties_p.h>
#include <QtMqtt/private/qmqttsubscription_p.h>
#include <QtMqtt/private/qmqttclient_p.h>
#include <QtCore/QLoggingCategory>
#include <QtNetwork/QSslSocket>
#include <QtNetwork/QTcpSocket>
#include <limits>
#include <cstdint>
#include <QtMqtt/qmqttclient.h>
#include <QtMqtt/private/qmqttclient_p.h>
#ifdef QT_MQTT_WITH_WEBSOCKETS
#endif
#include <QtCore/QLoggingCategory>
#include <QtCore/QUuid>
#include <QtCore/QtEndian>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 81, as _ZN15QMqttConnectionC1EP7QObject
inline QMqttConnection::QMqttConnection(QObject *parent) : QObject(parent)
{
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 85, as _ZN15QMqttConnectionD1Ev
inline QMqttConnection::~QMqttConnection()
{
    if (m_internalState == BrokerConnected)
        sendControlDisconnect();
    m_transport = nullptr;
}

//  from ../qtmqtt/src/mqtt/qmqttclient.cpp, line 1099, as _ZN18QMqttClientPrivateD1Ev
inline QMqttClientPrivate::~QMqttClientPrivate()
{
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 716, as _ZN15QMqttConnection21sendControlDisconnectEv
inline bool QMqttConnection::sendControlDisconnect()
{
    qCDebug(lcMqttConnection) << Q_FUNC_INFO;

    m_pingTimer.stop();
    m_pingTimeout = 0;

    m_activeSubscriptions.clear();

    m_receiveAliases.clear();
    m_publishAliases.clear();

    const QMqttControlPacket packet(QMqttControlPacket::DISCONNECT);
    if (!writePacketToTransport(packet)) {
        qCDebug(lcMqttConnection) << "Failed to write DISCONNECT to transport.";
        return false;
    }
    if (m_internalState != ClientDestruction)
        m_internalState = BrokerDisconnected;

    if (m_transport->waitForBytesWritten(30000)) {
        // MQTT-3.14.4-1 must disconnect
        m_transport->close();
        return true;
    }
    return false;
}

//  from ../qtmqtt/src/mqtt/qmqttclient.cpp, line 1103, as _ZN18QMqttClientPrivate16setStateAndErrorEN11QMqttClient11ClientStateENS0_11ClientErrorE
inline void QMqttClientPrivate::setStateAndError(QMqttClient::ClientState s, QMqttClient::ClientError e)
{
    Q_Q(QMqttClient);

    if (e != QMqttClient::NoError)
        q->setError(e);
    q->setState(s);
}

//  from ../qtmqtt/src/mqtt/qmqttclient.cpp, line 1112, as _ZN18QMqttClientPrivate11setClientIdERK7QString
inline void QMqttClientPrivate::setClientId(const QString &id)
{
    Q_Q(QMqttClient);

    if (m_clientId == id)
        return;

    m_clientId = id;
    emit q->clientIdChanged(id);
}
//  -----------------------------------------------------------------------

//  A QMqttClientPrivate that Python can take functions over in. Every QMqttClientPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQMqttClientPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQMqttClientPrivate : public QMqttClientPrivate {
public:
  using QMqttClientPrivate::QMqttClientPrivate;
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
      CuteQMqttClientPrivateCall0 cuteCall = reinterpret_cast<CuteQMqttClientPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QMqttClient *QMqttClientPrivate::q_func()
extern "C" Q_DECL_EXPORT
QMqttClient *ritual_ZN18QMqttClientPrivate6q_funcEv(
    QMqttClientPrivate *self) {
  return self->q_func();
}

//  const QMqttClient *QMqttClientPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QMqttClient *ritual_ZNK18QMqttClientPrivate6q_funcEv(
    const QMqttClientPrivate *self) {
  return self->q_func();
}

//  QMqttClientPrivate::~QMqttClientPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QMqttClientPrivateD1Ev(QMqttClientPrivate *self) {
  delete self;
}

//  void QMqttClientPrivate::setStateAndError(QMqttClient::ClientState s,
//      QMqttClient::ClientError e)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QMqttClientPrivate16setStateAndErrorEN11QMqttClient11ClientStateENS0_11ClientErrorE(
    QMqttClientPrivate *self,
    QMqttClient::ClientState s,
    QMqttClient::ClientError e) {
  self->setStateAndError(s, e);
}

//  void QMqttClientPrivate::setClientId(const QString &id)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QMqttClientPrivate11setClientIdERK7QString(
    QMqttClientPrivate *self,
    const QString *id) {
  self->setClientId(*id);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtMqtt/qmqttconnectionproperties.h>

//  reads the data member QMqttClient * QMqttClientPrivate::m_client
extern "C" Q_DECL_EXPORT
QMqttClient *ritual_get_18QMqttClientPrivate8m_client(
    QMqttClientPrivate *self) {
  return self->m_client;
}

//  writes the data member QMqttClient * QMqttClientPrivate::m_client
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate8m_client(
    QMqttClientPrivate *self,
    QMqttClient *value) {
  self->m_client = value;
}

//  reads the data member QString QMqttClientPrivate::m_hostname
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QMqttClientPrivate10m_hostname(
    QMqttClientPrivate *self) {
  return new QString(self->m_hostname);
}

//  writes the data member QString QMqttClientPrivate::m_hostname
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate10m_hostname(
    QMqttClientPrivate *self,
    const QString *value) {
  self->m_hostname = *value;
}

//  reads the data member quint16 QMqttClientPrivate::m_port
extern "C" Q_DECL_EXPORT
quint16 ritual_get_18QMqttClientPrivate6m_port(QMqttClientPrivate *self) {
  return self->m_port;
}

//  writes the data member quint16 QMqttClientPrivate::m_port
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate6m_port(
    QMqttClientPrivate *self,
    quint16 value) {
  self->m_port = value;
}

//  reads the data member QString QMqttClientPrivate::m_clientId
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QMqttClientPrivate10m_clientId(
    QMqttClientPrivate *self) {
  return new QString(self->m_clientId);
}

//  writes the data member QString QMqttClientPrivate::m_clientId
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate10m_clientId(
    QMqttClientPrivate *self,
    const QString *value) {
  self->m_clientId = *value;
}

//  reads the data member quint16 QMqttClientPrivate::m_keepAlive
extern "C" Q_DECL_EXPORT
quint16 ritual_get_18QMqttClientPrivate11m_keepAlive(
    QMqttClientPrivate *self) {
  return self->m_keepAlive;
}

//  writes the data member quint16 QMqttClientPrivate::m_keepAlive
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate11m_keepAlive(
    QMqttClientPrivate *self,
    quint16 value) {
  self->m_keepAlive = value;
}

//  reads the data member QMqttClient::ProtocolVersion
//      QMqttClientPrivate::m_protocolVersion
extern "C" Q_DECL_EXPORT
QMqttClient::ProtocolVersion ritual_get_18QMqttClientPrivate17m_protocolVersion(
    QMqttClientPrivate *self) {
  return self->m_protocolVersion;
}

//  writes the data member QMqttClient::ProtocolVersion
//      QMqttClientPrivate::m_protocolVersion
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate17m_protocolVersion(
    QMqttClientPrivate *self,
    QMqttClient::ProtocolVersion value) {
  self->m_protocolVersion = value;
}

//  reads the data member QMqttClient::ClientState
//      QMqttClientPrivate::m_state
extern "C" Q_DECL_EXPORT
QMqttClient::ClientState ritual_get_18QMqttClientPrivate7m_state(
    QMqttClientPrivate *self) {
  return self->m_state;
}

//  writes the data member QMqttClient::ClientState
//      QMqttClientPrivate::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate7m_state(
    QMqttClientPrivate *self,
    QMqttClient::ClientState value) {
  self->m_state = value;
}

//  reads the data member QMqttClient::ClientError
//      QMqttClientPrivate::m_error
extern "C" Q_DECL_EXPORT
QMqttClient::ClientError ritual_get_18QMqttClientPrivate7m_error(
    QMqttClientPrivate *self) {
  return self->m_error;
}

//  writes the data member QMqttClient::ClientError
//      QMqttClientPrivate::m_error
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate7m_error(
    QMqttClientPrivate *self,
    QMqttClient::ClientError value) {
  self->m_error = value;
}

//  reads the data member QString QMqttClientPrivate::m_willTopic
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QMqttClientPrivate11m_willTopic(
    QMqttClientPrivate *self) {
  return new QString(self->m_willTopic);
}

//  writes the data member QString QMqttClientPrivate::m_willTopic
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate11m_willTopic(
    QMqttClientPrivate *self,
    const QString *value) {
  self->m_willTopic = *value;
}

//  reads the data member QByteArray QMqttClientPrivate::m_willMessage
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QMqttClientPrivate13m_willMessage(
    QMqttClientPrivate *self) {
  return &self->m_willMessage;
}

//  writes the data member QByteArray QMqttClientPrivate::m_willMessage
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate13m_willMessage(
    QMqttClientPrivate *self,
    const QByteArray *value) {
  self->m_willMessage = *value;
}

//  reads the data member quint8 QMqttClientPrivate::m_willQoS
extern "C" Q_DECL_EXPORT
quint8 ritual_get_18QMqttClientPrivate9m_willQoS(QMqttClientPrivate *self) {
  return self->m_willQoS;
}

//  writes the data member quint8 QMqttClientPrivate::m_willQoS
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate9m_willQoS(
    QMqttClientPrivate *self,
    quint8 value) {
  self->m_willQoS = value;
}

//  reads the data member bool QMqttClientPrivate::m_willRetain
extern "C" Q_DECL_EXPORT
bool ritual_get_18QMqttClientPrivate12m_willRetain(
    QMqttClientPrivate *self) {
  return self->m_willRetain;
}

//  writes the data member bool QMqttClientPrivate::m_willRetain
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate12m_willRetain(
    QMqttClientPrivate *self,
    bool value) {
  self->m_willRetain = value;
}

//  reads the data member bool QMqttClientPrivate::m_autoKeepAlive
extern "C" Q_DECL_EXPORT
bool ritual_get_18QMqttClientPrivate15m_autoKeepAlive(
    QMqttClientPrivate *self) {
  return self->m_autoKeepAlive;
}

//  writes the data member bool QMqttClientPrivate::m_autoKeepAlive
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate15m_autoKeepAlive(
    QMqttClientPrivate *self,
    bool value) {
  self->m_autoKeepAlive = value;
}

//  reads the data member QString QMqttClientPrivate::m_username
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QMqttClientPrivate10m_username(
    QMqttClientPrivate *self) {
  return new QString(self->m_username);
}

//  writes the data member QString QMqttClientPrivate::m_username
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate10m_username(
    QMqttClientPrivate *self,
    const QString *value) {
  self->m_username = *value;
}

//  reads the data member QString QMqttClientPrivate::m_password
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QMqttClientPrivate10m_password(
    QMqttClientPrivate *self) {
  return new QString(self->m_password);
}

//  writes the data member QString QMqttClientPrivate::m_password
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate10m_password(
    QMqttClientPrivate *self,
    const QString *value) {
  self->m_password = *value;
}

//  reads the data member bool QMqttClientPrivate::m_cleanSession
extern "C" Q_DECL_EXPORT
bool ritual_get_18QMqttClientPrivate14m_cleanSession(
    QMqttClientPrivate *self) {
  return self->m_cleanSession;
}

//  writes the data member bool QMqttClientPrivate::m_cleanSession
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate14m_cleanSession(
    QMqttClientPrivate *self,
    bool value) {
  self->m_cleanSession = value;
}

//  reads the data member QMqttConnectionProperties
//      QMqttClientPrivate::m_connectionProperties
extern "C" Q_DECL_EXPORT
QMqttConnectionProperties *ritual_get_18QMqttClientPrivate22m_connectionProperties(
    QMqttClientPrivate *self) {
  return &self->m_connectionProperties;
}

//  writes the data member QMqttConnectionProperties
//      QMqttClientPrivate::m_connectionProperties
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate22m_connectionProperties(
    QMqttClientPrivate *self,
    const QMqttConnectionProperties *value) {
  self->m_connectionProperties = *value;
}

//  reads the data member QMqttLastWillProperties
//      QMqttClientPrivate::m_lastWillProperties
extern "C" Q_DECL_EXPORT
QMqttLastWillProperties *ritual_get_18QMqttClientPrivate20m_lastWillProperties(
    QMqttClientPrivate *self) {
  return &self->m_lastWillProperties;
}

//  writes the data member QMqttLastWillProperties
//      QMqttClientPrivate::m_lastWillProperties
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate20m_lastWillProperties(
    QMqttClientPrivate *self,
    const QMqttLastWillProperties *value) {
  self->m_lastWillProperties = *value;
}

//  reads the data member QMqttServerConnectionProperties
//      QMqttClientPrivate::m_serverConnectionProperties
extern "C" Q_DECL_EXPORT
QMqttServerConnectionProperties *ritual_get_18QMqttClientPrivate28m_serverConnectionProperties(
    QMqttClientPrivate *self) {
  return &self->m_serverConnectionProperties;
}

//  writes the data member QMqttServerConnectionProperties
//      QMqttClientPrivate::m_serverConnectionProperties
extern "C" Q_DECL_EXPORT
void ritual_set_18QMqttClientPrivate28m_serverConnectionProperties(
    QMqttClientPrivate *self,
    const QMqttServerConnectionProperties *value) {
  self->m_serverConnectionProperties = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQMqttClientPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMqttClientPrivate(
    QMqttClientPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMqttClientPrivate *>(self)->take(key, call);
}

//  the QMetaType of QMqttClientPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMqttClientPrivate() {
  return new QMetaType(QMetaType::fromType<QMqttClientPrivate>());
}
