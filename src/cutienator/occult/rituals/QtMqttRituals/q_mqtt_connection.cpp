//  Written by dev_tooling.RitualGenerator from the records of
//  QtMqtt/6.12.0/QtMqtt/private/qmqttconnection_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtMqtt/6.12.0/QtMqtt/private/qmqttglobal_p.h>
#include <QtMqtt/QtMqtt>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMqtt/6.12.0/QtMqtt/private/qmqttconnection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtMqtt/qmqtttopicfilter.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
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
#include <QtMqtt/private/qmqttcontrolpacket_p.h>
#include <QtCore/QtEndian>
#include <QtCore/QLoggingCategory>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 92, as _ZN15QMqttConnection10timerEventEP11QTimerEvent
inline void QMqttConnection::timerEvent(QTimerEvent *event)
{
    if (Q_LIKELY(event->timerId() == m_pingTimer.timerId())) {
        sendControlPingRequest();
        return;
    }

    QObject::timerEvent(event);
}

//  from ../qtmqtt/src/mqtt/qmqttclient.cpp, line 1103, as _ZN18QMqttClientPrivate16setStateAndErrorEN11QMqttClient11ClientStateENS0_11ClientErrorE
inline void QMqttClientPrivate::setStateAndError(QMqttClient::ClientState s, QMqttClient::ClientError e)
{
    Q_Q(QMqttClient);

    if (e != QMqttClient::NoError)
        q->setError(e);
    q->setState(s);
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 24, as _Z16lcMqttConnectionv
inline const QLoggingCategory &lcMqttConnection()
{
    static const QLoggingCategory category("qt.mqtt.connection");
    return category;
}

//  from ../qtmqtt/src/mqtt/qmqttcontrolpacket.cpp, line 17, as _ZN18QMqttControlPacketC1Eh
inline QMqttControlPacket::QMqttControlPacket(quint8 header)
    : m_header(header)
{

}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 200, as _ZNK15QMqttConnection9transportEv
inline QIODevice *QMqttConnection::transport() const
{
    return m_transport.get();
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 744, as _ZN15QMqttConnection16setClientPrivateEP18QMqttClientPrivate
inline void QMqttConnection::setClientPrivate(QMqttClientPrivate *clientPrivate)
{
    m_clientPrivate = clientPrivate;
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 749, as _ZNK15QMqttConnection22unusedPacketIdentifierEv
inline quint16 QMqttConnection::unusedPacketIdentifier() const
{
    // MQTT-2.3.1-1 Control Packets MUST contain a non-zero 16-bit Packet Identifier
    static quint16 packetIdentifierCounter = 1;
    const std::uint16_t u16max = std::numeric_limits<std::uint16_t>::max();

    // MQTT-2.3.1-2 ...it MUST assign it a currently unused Packet Identifier
    const quint16 lastIdentifier = packetIdentifierCounter;
    do {
        if (packetIdentifierCounter == u16max)
            packetIdentifierCounter = 1;
        else
            packetIdentifierCounter++;

        if (lastIdentifier == packetIdentifierCounter) {
            qCDebug(lcMqttConnection) << "Could not generate unique packet identifier.";
            break;
        }
    } while (m_pendingSubscriptionAck.contains(packetIdentifierCounter)
             || m_pendingUnsubscriptions.contains(packetIdentifierCounter)
             || m_pendingMessages.contains(packetIdentifierCounter)
             || m_pendingReleaseMessages.contains(packetIdentifierCounter));
    return packetIdentifierCounter;
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 774, as _ZN15QMqttConnection18cleanSubscriptionsEv
inline void QMqttConnection::cleanSubscriptions()
{
    for (auto item : std::as_const(m_pendingSubscriptionAck))
        item->setState(QMqttSubscription::Unsubscribed);
    m_pendingSubscriptionAck.clear();

    for (auto item : std::as_const(m_pendingUnsubscriptions))
        item->setState(QMqttSubscription::Unsubscribed);
    m_pendingUnsubscriptions.clear();

    for (auto item : std::as_const(m_activeSubscriptions))
        item->setState(QMqttSubscription::Unsubscribed);
    m_activeSubscriptions.clear();
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 803, as _ZN15QMqttConnection25transportConnectionClosedEv
inline void QMqttConnection::transportConnectionClosed()
{
    m_readBuffer.clear();
    m_readPosition = 0;
    m_pingTimer.stop();
    m_pingTimeout = 0;
    if (m_internalState == ClientDestruction)
        return;
    if (m_internalState == BrokerDisconnected) // We manually disconnected
        m_clientPrivate->setStateAndError(QMqttClient::Disconnected, QMqttClient::NoError);
    else
        m_clientPrivate->setStateAndError(QMqttClient::Disconnected, QMqttClient::TransportInvalid);
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 824, as _ZN15QMqttConnection14transportErrorEN15QAbstractSocket11SocketErrorE
inline void QMqttConnection::transportError(QAbstractSocket::SocketError e)
{
    qCDebug(lcMqttConnection) << Q_FUNC_INFO << e;
    closeConnection(QMqttClient::TransportInvalid);
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 830, as _ZN15QMqttConnection10readBufferEPcy
inline bool QMqttConnection::readBuffer(char *data, quint64 size)
{
    if (Q_UNLIKELY(quint64(m_readBuffer.size() - m_readPosition) < size)) {
        qCDebug(lcMqttConnection) << "Reaching out of buffer, protocol violation";
        closeConnection(QMqttClient::ProtocolViolation);
        return false;
    }
    memcpy(data, m_readBuffer.constData() + m_readPosition, size);
    m_readPosition += size;
    return true;
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 862, as _ZN15QMqttConnection15closeConnectionEN11QMqttClient11ClientErrorE
inline void QMqttConnection::closeConnection(QMqttClient::ClientError error)
{
    m_readBuffer.clear();
    m_readPosition = 0;
    m_pingTimer.stop();
    m_pingTimeout = 0;
    m_activeSubscriptions.clear();
    m_internalState = BrokerDisconnected;
    m_transport->disconnect();
    m_transport->close();
    m_clientPrivate->setStateAndError(QMqttClient::Disconnected, error);
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 875, as _ZN15QMqttConnection10readBufferEy
inline QByteArray QMqttConnection::readBuffer(quint64 size)
{
    if (Q_UNLIKELY(quint64(m_readBuffer.size() - m_readPosition) < size)) {
        qCDebug(lcMqttConnection) << "Reaching out of buffer, protocol violation";
        closeConnection(QMqttClient::ProtocolViolation);
        return QByteArray();
    }
    QByteArray res(m_readBuffer.constData() + m_readPosition, int(size));
    m_readPosition += size;
    return res;
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 62, as _ZNK15QMqttConnection20isPendingUnsubscribeEP17QMqttSubscription
inline bool QMqttConnection::isPendingUnsubscribe(QMqttSubscription *sub) const
{
    for (const auto [key, value] : m_pendingUnsubscriptions.asKeyValueRange()) {
        if (value == sub)
            return true;
    }
    return false;
}

//  from ../qtmqtt/src/mqtt/qmqttconnection.cpp, line 71, as _ZNK15QMqttConnection22findActiveSubscriptionERK16QMqttTopicFilter
inline QMqttSubscription *QMqttConnection::findActiveSubscription(const QMqttTopicFilter &topic) const
{
    const auto range = m_activeSubscriptions.equal_range(topic);
    for (auto it = range.first; it != range.second; ++it) {
        if (!isPendingUnsubscribe(it.value()))
            return it.value();
    }
    return nullptr;
}
//  -----------------------------------------------------------------------

//  A QMqttConnection that Python can take functions over in. Every QMqttConnection
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMqttConnectionCall0)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMqttConnectionCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMqttConnectionCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMqttConnectionCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMqttConnectionCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMqttConnectionCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMqttConnectionCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQMqttConnection : public QMqttConnection {
public:
  using QMqttConnection::QMqttConnection;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  void QMqttConnection::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQMqttConnectionCall0 call = reinterpret_cast<CuteQMqttConnectionCall0>(taken[0]);
      call(this, event, &handled);
      if (handled) return;
    }
    QMqttConnection::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQMqttConnectionCall1 call = reinterpret_cast<CuteQMqttConnectionCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQMqttConnectionCall2 call = reinterpret_cast<CuteQMqttConnectionCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQMqttConnectionCall3 call = reinterpret_cast<CuteQMqttConnectionCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQMqttConnectionCall4 call = reinterpret_cast<CuteQMqttConnectionCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQMqttConnectionCall5 call = reinterpret_cast<CuteQMqttConnectionCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQMqttConnectionCall6 call = reinterpret_cast<CuteQMqttConnectionCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QMqttConnection::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QMqttConnection::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QMqttConnection::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QMqttConnection10metaObjectEv(
    const QMqttConnection *self) {
  return self->metaObject();
}

//  void *QMqttConnection::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QMqttConnection11qt_metacastEPKc(
    QMqttConnection *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QMqttConnection::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QMqttConnection11qt_metacallEN11QMetaObject4CallEiPPv(
    QMqttConnection *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QMqttConnection::~QMqttConnection()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMqttConnectionD1Ev(QMqttConnection *self) {
  delete self;
}

//  QIODevice *QMqttConnection::transport() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK15QMqttConnection9transportEv(
    const QMqttConnection *self) {
  return self->transport();
}

//  void QMqttConnection::setClientPrivate(QMqttClientPrivate *clientPrivate)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMqttConnection16setClientPrivateEP18QMqttClientPrivate(
    QMqttConnection *self,
    QMqttClientPrivate *clientPrivate) {
  self->setClientPrivate(clientPrivate);
}

//  quint16 QMqttConnection::unusedPacketIdentifier() const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK15QMqttConnection22unusedPacketIdentifierEv(
    const QMqttConnection *self) {
  return self->unusedPacketIdentifier();
}

//  InternalConnectionState QMqttConnection::internalState() const
extern "C" Q_DECL_EXPORT
QMqttConnection::InternalConnectionState ritual_ZNK15QMqttConnection13internalStateEv(
    const QMqttConnection *self) {
  return self->internalState();
}

//  void QMqttConnection::setClientDestruction()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMqttConnection20setClientDestructionEv(
    QMqttConnection *self) {
  self->setClientDestruction();
}

//  void QMqttConnection::cleanSubscriptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMqttConnection18cleanSubscriptionsEv(
    QMqttConnection *self) {
  self->cleanSubscriptions();
}

//  void QMqttConnection::transportConnectionClosed()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMqttConnection25transportConnectionClosedEv(
    QMqttConnection *self) {
  self->transportConnectionClosed();
}

//  void QMqttConnection::transportError(QAbstractSocket::SocketError e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMqttConnection14transportErrorEN15QAbstractSocket11SocketErrorE(
    QMqttConnection *self,
    QAbstractSocket::SocketError e) {
  self->transportError(e);
}

//  void QMqttConnection::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMqttConnection10timerEventEP11QTimerEvent(
    QMqttConnection *self,
    QTimerEvent *event) {
  self->timerEvent(event);
}

//  bool QMqttConnection::readBuffer(char *data, quint64 size)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QMqttConnection10readBufferEPcy(
    QMqttConnection *self,
    char *data,
    quint64 size) {
  return self->readBuffer(data, size);
}

//  void QMqttConnection::closeConnection(QMqttClient::ClientError error)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMqttConnection15closeConnectionEN11QMqttClient11ClientErrorE(
    QMqttConnection *self,
    QMqttClient::ClientError error) {
  self->closeConnection(error);
}

//  QByteArray QMqttConnection::readBuffer(quint64 size)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN15QMqttConnection10readBufferEy(
    QMqttConnection *self,
    quint64 size) {
  return new QByteArray(self->readBuffer(size));
}

//  bool QMqttConnection::isPendingUnsubscribe(QMqttSubscription *a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QMqttConnection20isPendingUnsubscribeEP17QMqttSubscription(
    const QMqttConnection *self,
    QMqttSubscription *a0) {
  return self->isPendingUnsubscribe(a0);
}

//  QMqttSubscription *QMqttConnection::findActiveSubscription(const
//      QMqttTopicFilter &topic) const
extern "C" Q_DECL_EXPORT
QMqttSubscription *ritual_ZNK15QMqttConnection22findActiveSubscriptionERK16QMqttTopicFilter(
    const QMqttConnection *self,
    const QMqttTopicFilter *topic) {
  return self->findActiveSubscription(*topic);
}

//  a Python function taken by a CuteQMqttConnection, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMqttConnection(
    QMqttConnection *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMqttConnection *>(self)->take(key, call);
}

//  the method list moc wrote for QMqttConnection, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMqttConnection() {
  return &QMqttConnection::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/qsslconfiguration.h>
#include <QtMqtt/qmqtttopicname.h>
#include <QtCore/qlist.h>

//  reads the data member QMqttClient::TransportType
//      QMqttConnection::m_transportType
extern "C" Q_DECL_EXPORT
QMqttClient::TransportType ritual_get_15QMqttConnection15m_transportType(
    QMqttConnection *self) {
  return self->m_transportType;
}

//  writes the data member QMqttClient::TransportType
//      QMqttConnection::m_transportType
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection15m_transportType(
    QMqttConnection *self,
    QMqttClient::TransportType value) {
  self->m_transportType = value;
}

//  reads the data member bool QMqttConnection::m_transportIsSet
extern "C" Q_DECL_EXPORT
bool ritual_get_15QMqttConnection16m_transportIsSet(QMqttConnection *self) {
  return self->m_transportIsSet;
}

//  writes the data member bool QMqttConnection::m_transportIsSet
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection16m_transportIsSet(
    QMqttConnection *self,
    bool value) {
  self->m_transportIsSet = value;
}

//  reads the data member bool QMqttConnection::m_connectedTransport
extern "C" Q_DECL_EXPORT
bool ritual_get_15QMqttConnection20m_connectedTransport(
    QMqttConnection *self) {
  return self->m_connectedTransport;
}

//  writes the data member bool QMqttConnection::m_connectedTransport
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection20m_connectedTransport(
    QMqttConnection *self,
    bool value) {
  self->m_connectedTransport = value;
}

//  reads the data member QMqttClientPrivate *
//      QMqttConnection::m_clientPrivate
extern "C" Q_DECL_EXPORT
QMqttClientPrivate *ritual_get_15QMqttConnection15m_clientPrivate(
    QMqttConnection *self) {
  return self->m_clientPrivate;
}

//  writes the data member QMqttClientPrivate *
//      QMqttConnection::m_clientPrivate
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection15m_clientPrivate(
    QMqttConnection *self,
    QMqttClientPrivate *value) {
  self->m_clientPrivate = value;
}

#if !defined(QT_NO_SSL)
//  reads the data member QSslConfiguration
//      QMqttConnection::m_sslConfiguration
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_get_15QMqttConnection18m_sslConfiguration(
    QMqttConnection *self) {
  return &self->m_sslConfiguration;
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  writes the data member QSslConfiguration
//      QMqttConnection::m_sslConfiguration
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection18m_sslConfiguration(
    QMqttConnection *self,
    const QSslConfiguration *value) {
  self->m_sslConfiguration = *value;
}
#endif  // !defined(QT_NO_SSL)

//  reads the data member QByteArray QMqttConnection::m_readBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_15QMqttConnection12m_readBuffer(
    QMqttConnection *self) {
  return &self->m_readBuffer;
}

//  writes the data member QByteArray QMqttConnection::m_readBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection12m_readBuffer(
    QMqttConnection *self,
    const QByteArray *value) {
  self->m_readBuffer = *value;
}

//  reads the data member int QMqttConnection::m_readPosition
extern "C" Q_DECL_EXPORT
int ritual_get_15QMqttConnection14m_readPosition(QMqttConnection *self) {
  return self->m_readPosition;
}

//  writes the data member int QMqttConnection::m_readPosition
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection14m_readPosition(
    QMqttConnection *self,
    int value) {
  self->m_readPosition = value;
}

//  reads the data member qint64 QMqttConnection::m_missingData
extern "C" Q_DECL_EXPORT
qint64 ritual_get_15QMqttConnection13m_missingData(QMqttConnection *self) {
  return self->m_missingData;
}

//  writes the data member qint64 QMqttConnection::m_missingData
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection13m_missingData(
    QMqttConnection *self,
    qint64 value) {
  self->m_missingData = value;
}

//  reads the data member QMqttControlPacket::PacketType
//      QMqttConnection::m_currentPacket
extern "C" Q_DECL_EXPORT
QMqttControlPacket::PacketType ritual_get_15QMqttConnection15m_currentPacket(
    QMqttConnection *self) {
  return self->m_currentPacket;
}

//  writes the data member QMqttControlPacket::PacketType
//      QMqttConnection::m_currentPacket
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection15m_currentPacket(
    QMqttConnection *self,
    QMqttControlPacket::PacketType value) {
  self->m_currentPacket = value;
}

//  reads the data member InternalConnectionState
//      QMqttConnection::m_internalState
extern "C" Q_DECL_EXPORT
QMqttConnection::InternalConnectionState ritual_get_15QMqttConnection15m_internalState(
    QMqttConnection *self) {
  return self->m_internalState;
}

//  writes the data member InternalConnectionState
//      QMqttConnection::m_internalState
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection15m_internalState(
    QMqttConnection *self,
    QMqttConnection::InternalConnectionState value) {
  self->m_internalState = value;
}

//  reads the data member int QMqttConnection::m_pingTimeout
extern "C" Q_DECL_EXPORT
int ritual_get_15QMqttConnection13m_pingTimeout(QMqttConnection *self) {
  return self->m_pingTimeout;
}

//  writes the data member int QMqttConnection::m_pingTimeout
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection13m_pingTimeout(
    QMqttConnection *self,
    int value) {
  self->m_pingTimeout = value;
}

//  reads the data member QList<QMqttTopicName>
//      QMqttConnection::m_receiveAliases
extern "C" Q_DECL_EXPORT
QList<QMqttTopicName> *ritual_get_15QMqttConnection16m_receiveAliases(
    QMqttConnection *self) {
  return &self->m_receiveAliases;
}

//  writes the data member QList<QMqttTopicName>
//      QMqttConnection::m_receiveAliases
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection16m_receiveAliases(
    QMqttConnection *self,
    const QList<QMqttTopicName> *value) {
  self->m_receiveAliases = *value;
}

//  reads the data member QList<QMqttTopicName>
//      QMqttConnection::m_publishAliases
extern "C" Q_DECL_EXPORT
QList<QMqttTopicName> *ritual_get_15QMqttConnection16m_publishAliases(
    QMqttConnection *self) {
  return &self->m_publishAliases;
}

//  writes the data member QList<QMqttTopicName>
//      QMqttConnection::m_publishAliases
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection16m_publishAliases(
    QMqttConnection *self,
    const QList<QMqttTopicName> *value) {
  self->m_publishAliases = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtMqtt/qmqttsubscription.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member PublishData QMqttConnection::m_currentPublish
extern "C" Q_DECL_EXPORT
QMqttConnection::PublishData *ritual_get_15QMqttConnection16m_currentPublish(
    QMqttConnection *self) {
  return &self->m_currentPublish;
}

//  writes the data member PublishData QMqttConnection::m_currentPublish
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection16m_currentPublish(
    QMqttConnection *self,
    const QMqttConnection::PublishData *value) {
  self->m_currentPublish = *value;
}

//  reads the data member QHash<quint16, QMqttSubscription *>
//      QMqttConnection::m_pendingSubscriptionAck
extern "C" Q_DECL_EXPORT
QHash<unsigned short, QMqttSubscription *> *ritual_get_15QMqttConnection24m_pendingSubscriptionAck(
    QMqttConnection *self) {
  return &self->m_pendingSubscriptionAck;
}

//  writes the data member QHash<quint16, QMqttSubscription *>
//      QMqttConnection::m_pendingSubscriptionAck
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection24m_pendingSubscriptionAck(
    QMqttConnection *self,
    const QHash<unsigned short, QMqttSubscription *> *value) {
  self->m_pendingSubscriptionAck = *value;
}

//  reads the data member QHash<quint16, QMqttSubscription *>
//      QMqttConnection::m_pendingUnsubscriptions
extern "C" Q_DECL_EXPORT
QHash<unsigned short, QMqttSubscription *> *ritual_get_15QMqttConnection24m_pendingUnsubscriptions(
    QMqttConnection *self) {
  return &self->m_pendingUnsubscriptions;
}

//  writes the data member QHash<quint16, QMqttSubscription *>
//      QMqttConnection::m_pendingUnsubscriptions
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection24m_pendingUnsubscriptions(
    QMqttConnection *self,
    const QHash<unsigned short, QMqttSubscription *> *value) {
  self->m_pendingUnsubscriptions = *value;
}

//  reads the data member QMultiHash<QMqttTopicFilter, QMqttSubscription *>
//      QMqttConnection::m_activeSubscriptions
extern "C" Q_DECL_EXPORT
QMultiHash<QMqttTopicFilter, QMqttSubscription *> *ritual_get_15QMqttConnection21m_activeSubscriptions(
    QMqttConnection *self) {
  return &self->m_activeSubscriptions;
}

//  writes the data member QMultiHash<QMqttTopicFilter, QMqttSubscription *>
//      QMqttConnection::m_activeSubscriptions
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection21m_activeSubscriptions(
    QMqttConnection *self,
    const QMultiHash<QMqttTopicFilter, QMqttSubscription *> *value) {
  self->m_activeSubscriptions = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qiodevice.h>

//  reads the data member std::shared_ptr<QIODevice>
//      QMqttConnection::m_transport
extern "C" Q_DECL_EXPORT
std::shared_ptr<QIODevice> *ritual_get_15QMqttConnection11m_transport(
    QMqttConnection *self) {
  return new std::shared_ptr<QIODevice>(self->m_transport);
}

//  writes the data member std::shared_ptr<QIODevice>
//      QMqttConnection::m_transport
extern "C" Q_DECL_EXPORT
void ritual_set_15QMqttConnection11m_transport(
    QMqttConnection *self,
    const std::shared_ptr<QIODevice> *value) {
  self->m_transport = value ? *value : std::shared_ptr<QIODevice>();
}

//  a std::shared_ptr<QIODevice> Python holds (get)
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_QMqttConnection__ssp_QIODevice(
    std::shared_ptr<QIODevice> *self) {
  return self->get();
}

//  a std::shared_ptr<QIODevice> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QIODevice> *ritual_share_QMqttConnection__ssp_QIODevice(
    QIODevice *self) {
  return new std::shared_ptr<QIODevice>(self);
}

//  a std::shared_ptr<QIODevice> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QMqttConnection__ssp_QIODevice(
    std::shared_ptr<QIODevice> *self) {
  delete self;
}
