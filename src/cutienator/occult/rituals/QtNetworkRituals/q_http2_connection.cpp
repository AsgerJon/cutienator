//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhttp2connection_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qhttp2connection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(http)
#include <QtNetwork/qhttp2configuration.h>
#endif
#include <QtCore/qurl.h>
#include <QtCore/qbytearrayview.h>
#if QT_CONFIG(http)
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/http2frames_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <optional>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttp2connection_p.h>
#include <QtNetwork/private/qhttp2configuration_p.h>
#include <QtNetwork/private/bitstreams_p.h>
#include <QtCore/private/qnumeric_p.h>
#include <QtCore/private/qiodevice_p.h>
#include <QtCore/private/qnoncontiguousbytedevice_p.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/QRandomGenerator>
#include <QtCore/qloggingcategory.h>
#include <algorithm>
#include <memory>
#include <chrono>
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

//  from src/network/access/qhttp2connection.cpp, line 1417, as _ZNK16QHttp2Connection15streamIsIgnoredEj
inline bool QHttp2Connection::streamIsIgnored(quint32 streamID) const noexcept
{
    const bool streamIsRemote = (streamID & 1) == (m_connectionType == Type::Client ? 0 : 1);
    return Q_UNLIKELY(streamIsRemote && m_lastStreamToProcess < streamID);
}
//  -----------------------------------------------------------------------

//  A QHttp2Connection that Python can take functions over in. Every QHttp2Connection
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHttp2ConnectionCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHttp2ConnectionCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttp2ConnectionCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttp2ConnectionCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttp2ConnectionCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttp2ConnectionCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttp2ConnectionCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQHttp2Connection : public QHttp2Connection {
public:
  using QHttp2Connection::QHttp2Connection;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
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
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQHttp2ConnectionCall0 call = reinterpret_cast<CuteQHttp2ConnectionCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQHttp2ConnectionCall1 call = reinterpret_cast<CuteQHttp2ConnectionCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQHttp2ConnectionCall2 call = reinterpret_cast<CuteQHttp2ConnectionCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQHttp2ConnectionCall3 call = reinterpret_cast<CuteQHttp2ConnectionCall3>(taken[3]);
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
      CuteQHttp2ConnectionCall4 call = reinterpret_cast<CuteQHttp2ConnectionCall4>(taken[4]);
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
      CuteQHttp2ConnectionCall5 call = reinterpret_cast<CuteQHttp2ConnectionCall5>(taken[5]);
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
      CuteQHttp2ConnectionCall6 call = reinterpret_cast<CuteQHttp2ConnectionCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QHttp2Connection::metaObject();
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
    return QHttp2Connection::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QHttp2Connection::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QHttp2Connection10metaObjectEv(
    const QHttp2Connection *self) {
  return self->metaObject();
}

//  void *QHttp2Connection::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QHttp2Connection11qt_metacastEPKc(
    QHttp2Connection *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHttp2Connection::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QHttp2Connection11qt_metacallEN11QMetaObject4CallEiPPv(
    QHttp2Connection *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QHttp2Connection::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QHttp2Connection2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHttp2Connection::tr(s, c, n));
}

//  QHttp2Connection *QHttp2Connection::createUpgradedConnection(QIODevice
//      *socket, const QHttp2Configuration &config)
extern "C" Q_DECL_EXPORT
QHttp2Connection *ritual_ZN16QHttp2Connection24createUpgradedConnectionEP9QIODeviceRK19QHttp2Configuration(
    QIODevice *socket,
    const QHttp2Configuration *config) {
  return QHttp2Connection::createUpgradedConnection(socket, *config);
}

//  QHttp2Connection *QHttp2Connection::createDirectConnection(QIODevice
//      *socket, const QHttp2Configuration &config)
extern "C" Q_DECL_EXPORT
QHttp2Connection *ritual_ZN16QHttp2Connection22createDirectConnectionEP9QIODeviceRK19QHttp2Configuration(
    QIODevice *socket,
    const QHttp2Configuration *config) {
  return QHttp2Connection::createDirectConnection(socket, *config);
}

//  QHttp2Connection
//      *QHttp2Connection::createDirectServerConnection(QIODevice *socket,
//      const QHttp2Configuration &config)
extern "C" Q_DECL_EXPORT
QHttp2Connection *ritual_ZN16QHttp2Connection28createDirectServerConnectionEP9QIODeviceRK19QHttp2Configuration(
    QIODevice *socket,
    const QHttp2Configuration *config) {
  return QHttp2Connection::createDirectServerConnection(socket, *config);
}

//  QHttp2Connection::~QHttp2Connection()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2ConnectionD1Ev(QHttp2Connection *self) {
  delete self;
}

//  QH2Expected<QHttp2Stream *, CreateStreamError>
//      QHttp2Connection::createStream()
extern "C" Q_DECL_EXPORT
QH2Expected<QHttp2Stream *, QHttp2Connection::CreateStreamError> *ritual_ZN16QHttp2Connection12createStreamEv(
    QHttp2Connection *self) {
  return new QH2Expected<QHttp2Stream *, QHttp2Connection::CreateStreamError>(
      self->createStream());
}

//  QH2Expected<QHttp2Stream *, CreateStreamError>
//      QHttp2Connection::createStream(QHttp2Stream::Configuration config)
extern "C" Q_DECL_EXPORT
QH2Expected<QHttp2Stream *, QHttp2Connection::CreateStreamError> *ritual_ZN16QHttp2Connection12createStreamEN12QHttp2Stream13ConfigurationE(
    QHttp2Connection *self,
    const QHttp2Stream::Configuration *config) {
  return new QH2Expected<QHttp2Stream *, QHttp2Connection::CreateStreamError>(
      self->createStream(
          *config));
}

//  QHttp2Stream *QHttp2Connection::getStream(quint32 streamId) const
extern "C" Q_DECL_EXPORT
QHttp2Stream *ritual_ZNK16QHttp2Connection9getStreamEj(
    const QHttp2Connection *self,
    quint32 streamId) {
  return self->getStream(streamId);
}

//  QHttp2Stream *QHttp2Connection::promisedStream(const QUrl &streamKey)
//      const
extern "C" Q_DECL_EXPORT
QHttp2Stream *ritual_ZNK16QHttp2Connection14promisedStreamERK4QUrl(
    const QHttp2Connection *self,
    const QUrl *streamKey) {
  return self->promisedStream(*streamKey);
}

//  void QHttp2Connection::close(Http2::Http2Error errorCode)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection5closeEN5Http210Http2ErrorE(
    QHttp2Connection *self,
    Http2::Http2Error errorCode) {
  self->close(errorCode);
}

//  bool QHttp2Connection::isGoingAway() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QHttp2Connection11isGoingAwayEv(
    const QHttp2Connection *self) {
  return self->isGoingAway();
}

//  std::optional<quint32> QHttp2Connection::lastGoAwayStreamID() const
extern "C" Q_DECL_EXPORT
unsigned long long *ritual_ZNK16QHttp2Connection18lastGoAwayStreamIDEv(
    const QHttp2Connection *self) {
  static thread_local unsigned long long held;
  return [](const std::optional<quint32> &given) -> unsigned long long * {
    if (!given) return nullptr;
    held = static_cast<unsigned long long>(*given);
    return &held;
  }(
      self->lastGoAwayStreamID());
}

//  quint32 QHttp2Connection::maxConcurrentStreams() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK16QHttp2Connection20maxConcurrentStreamsEv(
    const QHttp2Connection *self) {
  return self->maxConcurrentStreams();
}

//  quint32 QHttp2Connection::peerMaxConcurrentStreams() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK16QHttp2Connection24peerMaxConcurrentStreamsEv(
    const QHttp2Connection *self) {
  return self->peerMaxConcurrentStreams();
}

//  quint32 QHttp2Connection::maxHeaderListSize() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK16QHttp2Connection17maxHeaderListSizeEv(
    const QHttp2Connection *self) {
  return self->maxHeaderListSize();
}

//  bool QHttp2Connection::isUpgradedConnection() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QHttp2Connection20isUpgradedConnectionEv(
    const QHttp2Connection *self) {
  return self->isUpgradedConnection();
}

//  void QHttp2Connection::newIncomingStream(QHttp2Stream *stream)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection17newIncomingStreamEP12QHttp2Stream(
    QHttp2Connection *self,
    QHttp2Stream *stream) {
  self->newIncomingStream(stream);
}

//  void QHttp2Connection::newPromisedStream(QHttp2Stream *stream)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection17newPromisedStreamEP12QHttp2Stream(
    QHttp2Connection *self,
    QHttp2Stream *stream) {
  self->newPromisedStream(stream);
}

//  void QHttp2Connection::errorReceived()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection13errorReceivedEv(QHttp2Connection *self) {
  self->errorReceived();
}

//  void QHttp2Connection::connectionClosed()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection16connectionClosedEv(
    QHttp2Connection *self) {
  self->connectionClosed();
}

//  void QHttp2Connection::settingsFrameReceived()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection21settingsFrameReceivedEv(
    QHttp2Connection *self) {
  self->settingsFrameReceived();
}

//  void QHttp2Connection::pingFrameReceived(QHttp2Connection::PingState
//      state)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection17pingFrameReceivedENS_9PingStateE(
    QHttp2Connection *self,
    QHttp2Connection::PingState state) {
  self->pingFrameReceived(state);
}

//  void QHttp2Connection::errorOccurred(Http2::Http2Error errorCode, const
//      QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection13errorOccurredEN5Http210Http2ErrorERK7QString(
    QHttp2Connection *self,
    Http2::Http2Error errorCode,
    const QString *errorString) {
  self->errorOccurred(errorCode, *errorString);
}

//  void QHttp2Connection::receivedGOAWAY(Http2::Http2Error errorCode,
//      quint32 lastStreamID)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection14receivedGOAWAYEN5Http210Http2ErrorEj(
    QHttp2Connection *self,
    Http2::Http2Error errorCode,
    quint32 lastStreamID) {
  self->receivedGOAWAY(errorCode, lastStreamID);
}

//  void QHttp2Connection::receivedEND_STREAM(quint32 streamID)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection18receivedEND_STREAMEj(
    QHttp2Connection *self,
    quint32 streamID) {
  self->receivedEND_STREAM(streamID);
}

//  void QHttp2Connection::incomingStreamErrorOccured(CreateStreamError
//      error)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection26incomingStreamErrorOccuredENS_17CreateStreamErrorE(
    QHttp2Connection *self,
    QHttp2Connection::CreateStreamError error) {
  self->incomingStreamErrorOccured(error);
}

//  bool QHttp2Connection::sendPing()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection8sendPingEv(QHttp2Connection *self) {
  return self->sendPing();
}

//  bool QHttp2Connection::sendPing(QByteArrayView data)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection8sendPingE14QByteArrayView(
    QHttp2Connection *self,
    const QByteArrayView *data) {
  return self->sendPing(*data);
}

//  void QHttp2Connection::handleReadyRead()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection15handleReadyReadEv(QHttp2Connection *self) {
  self->handleReadyRead();
}

//  void QHttp2Connection::handleConnectionClosure()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection23handleConnectionClosureEv(
    QHttp2Connection *self) {
  self->handleConnectionClosure();
}

//  QIODevice *QHttp2Connection::getSocket() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK16QHttp2Connection9getSocketEv(
    const QHttp2Connection *self) {
  return self->getSocket();
}

//  QH2Expected<QHttp2Stream *, QHttp2Connection::CreateStreamError>
//      QHttp2Connection::createLocalStreamInternal(QHttp2Stream::Configurati
//      on a0)
extern "C" Q_DECL_EXPORT
QH2Expected<QHttp2Stream *, QHttp2Connection::CreateStreamError> *ritual_ZN16QHttp2Connection25createLocalStreamInternalEN12QHttp2Stream13ConfigurationE(
    QHttp2Connection *self,
    const QHttp2Stream::Configuration *a0) {
  return new QH2Expected<QHttp2Stream *, QHttp2Connection::CreateStreamError>(
      self->createLocalStreamInternal(
          *a0));
}

//  QHttp2Stream *QHttp2Connection::createStreamInternal_impl(quint32
//      streamID, QHttp2Stream::Configuration a1)
extern "C" Q_DECL_EXPORT
QHttp2Stream *ritual_ZN16QHttp2Connection25createStreamInternal_implEjN12QHttp2Stream13ConfigurationE(
    QHttp2Connection *self,
    quint32 streamID,
    const QHttp2Stream::Configuration *a1) {
  return self->createStreamInternal_impl(streamID, *a1);
}

//  bool QHttp2Connection::isInvalidStream(quint32 streamID)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection15isInvalidStreamEj(
    QHttp2Connection *self,
    quint32 streamID) {
  return self->isInvalidStream(streamID);
}

//  bool QHttp2Connection::streamWasResetLocally(quint32 streamID)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection21streamWasResetLocallyEj(
    QHttp2Connection *self,
    quint32 streamID) {
  return self->streamWasResetLocally(streamID);
}

//  bool QHttp2Connection::streamIsIgnored(quint32 streamID) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QHttp2Connection15streamIsIgnoredEj(
    const QHttp2Connection *self,
    quint32 streamID) {
  return self->streamIsIgnored(streamID);
}

//  void QHttp2Connection::connectionError(Http2::Http2Error errorCode, const
//      QString &message, bool logAsError)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection15connectionErrorEN5Http210Http2ErrorERK7QStringb(
    QHttp2Connection *self,
    Http2::Http2Error errorCode,
    const QString *message,
    bool logAsError) {
  self->connectionError(errorCode, *message, logAsError);
}

//  void QHttp2Connection::setH2Configuration(QHttp2Configuration config)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection18setH2ConfigurationE19QHttp2Configuration(
    QHttp2Connection *self,
    const QHttp2Configuration *config) {
  self->setH2Configuration(*config);
}

//  void QHttp2Connection::closeSession()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection12closeSessionEv(QHttp2Connection *self) {
  self->closeSession();
}

//  void QHttp2Connection::registerStreamAsResetLocally(quint32 streamID)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection28registerStreamAsResetLocallyEj(
    QHttp2Connection *self,
    quint32 streamID) {
  self->registerStreamAsResetLocally(streamID);
}

//  qsizetype QHttp2Connection::numActiveStreamsImpl(quint32 mask) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK16QHttp2Connection20numActiveStreamsImplEj(
    const QHttp2Connection *self,
    quint32 mask) {
  return self->numActiveStreamsImpl(mask);
}

//  qsizetype QHttp2Connection::numActiveRemoteStreams() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK16QHttp2Connection22numActiveRemoteStreamsEv(
    const QHttp2Connection *self) {
  return self->numActiveRemoteStreams();
}

//  qsizetype QHttp2Connection::numActiveLocalStreams() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK16QHttp2Connection21numActiveLocalStreamsEv(
    const QHttp2Connection *self) {
  return self->numActiveLocalStreams();
}

//  bool QHttp2Connection::sendClientPreface()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection17sendClientPrefaceEv(
    QHttp2Connection *self) {
  return self->sendClientPreface();
}

//  bool QHttp2Connection::sendSETTINGS()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection12sendSETTINGSEv(QHttp2Connection *self) {
  return self->sendSETTINGS();
}

//  bool QHttp2Connection::sendServerPreface()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection17sendServerPrefaceEv(
    QHttp2Connection *self) {
  return self->sendServerPreface();
}

//  bool QHttp2Connection::serverCheckClientPreface()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection24serverCheckClientPrefaceEv(
    QHttp2Connection *self) {
  return self->serverCheckClientPreface();
}

//  bool QHttp2Connection::sendWINDOW_UPDATE(quint32 streamID, quint32 delta)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection17sendWINDOW_UPDATEEjj(
    QHttp2Connection *self,
    quint32 streamID,
    quint32 delta) {
  return self->sendWINDOW_UPDATE(streamID, delta);
}

//  void QHttp2Connection::sendClientGracefulShutdownGoaway()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection32sendClientGracefulShutdownGoawayEv(
    QHttp2Connection *self) {
  self->sendClientGracefulShutdownGoaway();
}

//  void QHttp2Connection::sendInitialServerGracefulShutdownGoaway()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection39sendInitialServerGracefulShutdownGoawayEv(
    QHttp2Connection *self) {
  self->sendInitialServerGracefulShutdownGoaway();
}

//  void QHttp2Connection::sendFinalServerGracefulShutdownGoaway()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection37sendFinalServerGracefulShutdownGoawayEv(
    QHttp2Connection *self) {
  self->sendFinalServerGracefulShutdownGoaway();
}

//  bool QHttp2Connection::sendGOAWAYFrame(Http2::Http2Error errorCode,
//      quint32 lastSreamID)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection15sendGOAWAYFrameEN5Http210Http2ErrorEj(
    QHttp2Connection *self,
    Http2::Http2Error errorCode,
    quint32 lastSreamID) {
  return self->sendGOAWAYFrame(errorCode, lastSreamID);
}

//  void QHttp2Connection::maybeCloseOnGoingAway()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection21maybeCloseOnGoingAwayEv(
    QHttp2Connection *self) {
  self->maybeCloseOnGoingAway();
}

//  bool QHttp2Connection::sendSETTINGS_ACK()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection16sendSETTINGS_ACKEv(
    QHttp2Connection *self) {
  return self->sendSETTINGS_ACK();
}

//  void QHttp2Connection::handleDATA()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection10handleDATAEv(QHttp2Connection *self) {
  self->handleDATA();
}

//  void QHttp2Connection::handleHEADERS()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection13handleHEADERSEv(QHttp2Connection *self) {
  self->handleHEADERS();
}

//  void QHttp2Connection::handlePRIORITY()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection14handlePRIORITYEv(QHttp2Connection *self) {
  self->handlePRIORITY();
}

//  void QHttp2Connection::handleRST_STREAM()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection16handleRST_STREAMEv(
    QHttp2Connection *self) {
  self->handleRST_STREAM();
}

//  void QHttp2Connection::handleSETTINGS()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection14handleSETTINGSEv(QHttp2Connection *self) {
  self->handleSETTINGS();
}

//  void QHttp2Connection::handlePUSH_PROMISE()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection18handlePUSH_PROMISEEv(
    QHttp2Connection *self) {
  self->handlePUSH_PROMISE();
}

//  void QHttp2Connection::handlePING()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection10handlePINGEv(QHttp2Connection *self) {
  self->handlePING();
}

//  void QHttp2Connection::handleGOAWAY()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection12handleGOAWAYEv(QHttp2Connection *self) {
  self->handleGOAWAY();
}

//  void QHttp2Connection::handleWINDOW_UPDATE()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection19handleWINDOW_UPDATEEv(
    QHttp2Connection *self) {
  self->handleWINDOW_UPDATE();
}

//  void QHttp2Connection::handleCONTINUATION()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection18handleCONTINUATIONEv(
    QHttp2Connection *self) {
  self->handleCONTINUATION();
}

//  void QHttp2Connection::handleContinuedHEADERS()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHttp2Connection22handleContinuedHEADERSEv(
    QHttp2Connection *self) {
  self->handleContinuedHEADERS();
}

//  bool QHttp2Connection::validateHeaderListSize(const Http2::Frame &frame)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection22validateHeaderListSizeERKN5Http25FrameE(
    QHttp2Connection *self,
    const Http2::Frame *frame) {
  return self->validateHeaderListSize(*frame);
}

//  bool QHttp2Connection::acceptSetting(Http2::Settings identifier, quint32
//      newValue)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection13acceptSettingEN5Http28SettingsEj(
    QHttp2Connection *self,
    Http2::Settings identifier,
    quint32 newValue) {
  return self->acceptSetting(identifier, newValue);
}

//  bool QHttp2Connection::readClientPreface()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QHttp2Connection17readClientPrefaceEv(
    QHttp2Connection *self) {
  return self->readClientPreface();
}

//  QHttp2Connection::QHttp2Connection(QIODevice *socket)
extern "C" Q_DECL_EXPORT
QHttp2Connection *ritual_ZN16QHttp2ConnectionC1EP9QIODevice(
    QIODevice *socket) {
  return new CuteQHttp2Connection(socket);
}

//  a Python function taken by a CuteQHttp2Connection, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHttp2Connection(
    QHttp2Connection *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHttp2Connection *>(self)->take(key, call);
}

//  the method list moc wrote for QHttp2Connection, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHttp2Connection() {
  return &QHttp2Connection::staticMetaObject;
}

//  a QH2Expected<QHttp2Stream *, QHttp2Connection::CreateStreamError> a
//      ritual of QHttp2Connection gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttp2Connection__QH2Expected_QHttp2Stream_QHttp2Connection_CreateStreamError(
    QH2Expected<QHttp2Stream *, QHttp2Connection::CreateStreamError> *self) {
  delete self;
}

//  a std::optional<quint32> a ritual of QHttp2Connection gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttp2Connection__std_optional_quint32(
    std::optional<quint32> *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qlist.h>

//  reads the data member bool QHttp2Connection::waitingForSettingsACK
extern "C" Q_DECL_EXPORT
bool ritual_get_16QHttp2Connection21waitingForSettingsACK(
    QHttp2Connection *self) {
  return self->waitingForSettingsACK;
}

//  writes the data member bool QHttp2Connection::waitingForSettingsACK
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection21waitingForSettingsACK(
    QHttp2Connection *self,
    bool value) {
  self->waitingForSettingsACK = value;
}

//  reads the data member QHttp2Configuration QHttp2Connection::m_config
extern "C" Q_DECL_EXPORT
QHttp2Configuration *ritual_get_16QHttp2Connection8m_config(
    QHttp2Connection *self) {
  return &self->m_config;
}

//  writes the data member QHttp2Configuration QHttp2Connection::m_config
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection8m_config(
    QHttp2Connection *self,
    const QHttp2Configuration *value) {
  self->m_config = *value;
}

//  reads the data member QList<quint32> QHttp2Connection::m_resetStreamIDs
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_16QHttp2Connection16m_resetStreamIDs(
    QHttp2Connection *self) {
  return &self->m_resetStreamIDs;
}

//  writes the data member QList<quint32> QHttp2Connection::m_resetStreamIDs
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection16m_resetStreamIDs(
    QHttp2Connection *self,
    const QList<unsigned int> *value) {
  self->m_resetStreamIDs = *value;
}

//  reads the data member quint32 QHttp2Connection::m_nextStreamID
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QHttp2Connection14m_nextStreamID(
    QHttp2Connection *self) {
  return self->m_nextStreamID;
}

//  writes the data member quint32 QHttp2Connection::m_nextStreamID
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection14m_nextStreamID(
    QHttp2Connection *self,
    quint32 value) {
  self->m_nextStreamID = value;
}

//  reads the data member quint32 QHttp2Connection::maxFrameSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QHttp2Connection12maxFrameSize(QHttp2Connection *self) {
  return self->maxFrameSize;
}

//  writes the data member quint32 QHttp2Connection::maxFrameSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection12maxFrameSize(
    QHttp2Connection *self,
    quint32 value) {
  self->maxFrameSize = value;
}

//  reads the data member Http2::FrameReader QHttp2Connection::frameReader
extern "C" Q_DECL_EXPORT
Http2::FrameReader *ritual_get_16QHttp2Connection11frameReader(
    QHttp2Connection *self) {
  return &self->frameReader;
}

//  writes the data member Http2::FrameReader QHttp2Connection::frameReader
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection11frameReader(
    QHttp2Connection *self,
    const Http2::FrameReader *value) {
  self->frameReader = *value;
}

//  reads the data member Http2::Frame QHttp2Connection::inboundFrame
extern "C" Q_DECL_EXPORT
Http2::Frame *ritual_get_16QHttp2Connection12inboundFrame(
    QHttp2Connection *self) {
  return &self->inboundFrame;
}

//  writes the data member Http2::Frame QHttp2Connection::inboundFrame
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection12inboundFrame(
    QHttp2Connection *self,
    const Http2::Frame *value) {
  self->inboundFrame = *value;
}

//  reads the data member Http2::FrameWriter QHttp2Connection::frameWriter
extern "C" Q_DECL_EXPORT
Http2::FrameWriter *ritual_get_16QHttp2Connection11frameWriter(
    QHttp2Connection *self) {
  return &self->frameWriter;
}

//  writes the data member Http2::FrameWriter QHttp2Connection::frameWriter
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection11frameWriter(
    QHttp2Connection *self,
    const Http2::FrameWriter *value) {
  self->frameWriter = *value;
}

//  reads the data member bool QHttp2Connection::continuationExpected
extern "C" Q_DECL_EXPORT
bool ritual_get_16QHttp2Connection20continuationExpected(
    QHttp2Connection *self) {
  return self->continuationExpected;
}

//  writes the data member bool QHttp2Connection::continuationExpected
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection20continuationExpected(
    QHttp2Connection *self,
    bool value) {
  self->continuationExpected = value;
}

//  reads the data member quint32 QHttp2Connection::m_headerBlockSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QHttp2Connection17m_headerBlockSize(
    QHttp2Connection *self) {
  return self->m_headerBlockSize;
}

//  writes the data member quint32 QHttp2Connection::m_headerBlockSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection17m_headerBlockSize(
    QHttp2Connection *self,
    quint32 value) {
  self->m_headerBlockSize = value;
}

//  reads the data member quint32
//      QHttp2Connection::m_peerMaxConcurrentStreams
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QHttp2Connection26m_peerMaxConcurrentStreams(
    QHttp2Connection *self) {
  return self->m_peerMaxConcurrentStreams;
}

//  writes the data member quint32
//      QHttp2Connection::m_peerMaxConcurrentStreams
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection26m_peerMaxConcurrentStreams(
    QHttp2Connection *self,
    quint32 value) {
  self->m_peerMaxConcurrentStreams = value;
}

//  reads the data member quint32 QHttp2Connection::m_maxConcurrentStreams
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QHttp2Connection22m_maxConcurrentStreams(
    QHttp2Connection *self) {
  return self->m_maxConcurrentStreams;
}

//  writes the data member quint32 QHttp2Connection::m_maxConcurrentStreams
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection22m_maxConcurrentStreams(
    QHttp2Connection *self,
    quint32 value) {
  self->m_maxConcurrentStreams = value;
}

//  reads the data member qint32
//      QHttp2Connection::maxSessionReceiveWindowSize
extern "C" Q_DECL_EXPORT
qint32 ritual_get_16QHttp2Connection27maxSessionReceiveWindowSize(
    QHttp2Connection *self) {
  return self->maxSessionReceiveWindowSize;
}

//  writes the data member qint32
//      QHttp2Connection::maxSessionReceiveWindowSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection27maxSessionReceiveWindowSize(
    QHttp2Connection *self,
    qint32 value) {
  self->maxSessionReceiveWindowSize = value;
}

//  reads the data member qint32 QHttp2Connection::sessionReceiveWindowSize
extern "C" Q_DECL_EXPORT
qint32 ritual_get_16QHttp2Connection24sessionReceiveWindowSize(
    QHttp2Connection *self) {
  return self->sessionReceiveWindowSize;
}

//  writes the data member qint32 QHttp2Connection::sessionReceiveWindowSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection24sessionReceiveWindowSize(
    QHttp2Connection *self,
    qint32 value) {
  self->sessionReceiveWindowSize = value;
}

//  reads the data member qint32
//      QHttp2Connection::streamInitialReceiveWindowSize
extern "C" Q_DECL_EXPORT
qint32 ritual_get_16QHttp2Connection30streamInitialReceiveWindowSize(
    QHttp2Connection *self) {
  return self->streamInitialReceiveWindowSize;
}

//  writes the data member qint32
//      QHttp2Connection::streamInitialReceiveWindowSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection30streamInitialReceiveWindowSize(
    QHttp2Connection *self,
    qint32 value) {
  self->streamInitialReceiveWindowSize = value;
}

//  reads the data member qint32 QHttp2Connection::sessionSendWindowSize
extern "C" Q_DECL_EXPORT
qint32 ritual_get_16QHttp2Connection21sessionSendWindowSize(
    QHttp2Connection *self) {
  return self->sessionSendWindowSize;
}

//  writes the data member qint32 QHttp2Connection::sessionSendWindowSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection21sessionSendWindowSize(
    QHttp2Connection *self,
    qint32 value) {
  self->sessionSendWindowSize = value;
}

//  reads the data member qint32
//      QHttp2Connection::streamInitialSendWindowSize
extern "C" Q_DECL_EXPORT
qint32 ritual_get_16QHttp2Connection27streamInitialSendWindowSize(
    QHttp2Connection *self) {
  return self->streamInitialSendWindowSize;
}

//  writes the data member qint32
//      QHttp2Connection::streamInitialSendWindowSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection27streamInitialSendWindowSize(
    QHttp2Connection *self,
    qint32 value) {
  self->streamInitialSendWindowSize = value;
}

//  reads the data member quint32 QHttp2Connection::m_maxHeaderListSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QHttp2Connection19m_maxHeaderListSize(
    QHttp2Connection *self) {
  return self->m_maxHeaderListSize;
}

//  writes the data member quint32 QHttp2Connection::m_maxHeaderListSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection19m_maxHeaderListSize(
    QHttp2Connection *self,
    quint32 value) {
  self->m_maxHeaderListSize = value;
}

//  reads the data member bool QHttp2Connection::m_upgradedConnection
extern "C" Q_DECL_EXPORT
bool ritual_get_16QHttp2Connection20m_upgradedConnection(
    QHttp2Connection *self) {
  return self->m_upgradedConnection;
}

//  writes the data member bool QHttp2Connection::m_upgradedConnection
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection20m_upgradedConnection(
    QHttp2Connection *self,
    bool value) {
  self->m_upgradedConnection = value;
}

//  reads the data member bool QHttp2Connection::m_goingAway
extern "C" Q_DECL_EXPORT
bool ritual_get_16QHttp2Connection11m_goingAway(QHttp2Connection *self) {
  return self->m_goingAway;
}

//  writes the data member bool QHttp2Connection::m_goingAway
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection11m_goingAway(
    QHttp2Connection *self,
    bool value) {
  self->m_goingAway = value;
}

//  reads the data member bool QHttp2Connection::pushPromiseEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_16QHttp2Connection18pushPromiseEnabled(
    QHttp2Connection *self) {
  return self->pushPromiseEnabled;
}

//  writes the data member bool QHttp2Connection::pushPromiseEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection18pushPromiseEnabled(
    QHttp2Connection *self,
    bool value) {
  self->pushPromiseEnabled = value;
}

//  reads the data member quint32 QHttp2Connection::m_lastIncomingStreamID
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QHttp2Connection22m_lastIncomingStreamID(
    QHttp2Connection *self) {
  return self->m_lastIncomingStreamID;
}

//  writes the data member quint32 QHttp2Connection::m_lastIncomingStreamID
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection22m_lastIncomingStreamID(
    QHttp2Connection *self,
    quint32 value) {
  self->m_lastIncomingStreamID = value;
}

//  reads the data member quint32 QHttp2Connection::m_lastStreamToProcess
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QHttp2Connection21m_lastStreamToProcess(
    QHttp2Connection *self) {
  return self->m_lastStreamToProcess;
}

//  writes the data member quint32 QHttp2Connection::m_lastStreamToProcess
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection21m_lastStreamToProcess(
    QHttp2Connection *self,
    quint32 value) {
  self->m_lastStreamToProcess = value;
}

//  reads the data member QDeadlineTimer QHttp2Connection::m_goawayGraceTimer
extern "C" Q_DECL_EXPORT
QDeadlineTimer *ritual_get_16QHttp2Connection18m_goawayGraceTimer(
    QHttp2Connection *self) {
  return &self->m_goawayGraceTimer;
}

//  writes the data member QDeadlineTimer
//      QHttp2Connection::m_goawayGraceTimer
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection18m_goawayGraceTimer(
    QHttp2Connection *self,
    const QDeadlineTimer *value) {
  self->m_goawayGraceTimer = *value;
}

//  reads the data member bool QHttp2Connection::m_connectionAborted
extern "C" Q_DECL_EXPORT
bool ritual_get_16QHttp2Connection19m_connectionAborted(
    QHttp2Connection *self) {
  return self->m_connectionAborted;
}

//  writes the data member bool QHttp2Connection::m_connectionAborted
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection19m_connectionAborted(
    QHttp2Connection *self,
    bool value) {
  self->m_connectionAborted = value;
}

//  reads the data member GracefulShutdownState
//      QHttp2Connection::m_gracefulShutdownState
extern "C" Q_DECL_EXPORT
QHttp2Connection::GracefulShutdownState ritual_get_16QHttp2Connection23m_gracefulShutdownState(
    QHttp2Connection *self) {
  return self->m_gracefulShutdownState;
}

//  writes the data member GracefulShutdownState
//      QHttp2Connection::m_gracefulShutdownState
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection23m_gracefulShutdownState(
    QHttp2Connection *self,
    QHttp2Connection::GracefulShutdownState value) {
  self->m_gracefulShutdownState = value;
}

//  reads the data member bool QHttp2Connection::m_prefaceSent
extern "C" Q_DECL_EXPORT
bool ritual_get_16QHttp2Connection13m_prefaceSent(QHttp2Connection *self) {
  return self->m_prefaceSent;
}

//  writes the data member bool QHttp2Connection::m_prefaceSent
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection13m_prefaceSent(
    QHttp2Connection *self,
    bool value) {
  self->m_prefaceSent = value;
}

//  reads the data member bool QHttp2Connection::m_waitingForClientPreface
extern "C" Q_DECL_EXPORT
bool ritual_get_16QHttp2Connection25m_waitingForClientPreface(
    QHttp2Connection *self) {
  return self->m_waitingForClientPreface;
}

//  writes the data member bool QHttp2Connection::m_waitingForClientPreface
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection25m_waitingForClientPreface(
    QHttp2Connection *self,
    bool value) {
  self->m_waitingForClientPreface = value;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(http)

//  reads the data member QSet<quint32> QHttp2Connection::m_blockedStreams
extern "C" Q_DECL_EXPORT
QSet<unsigned int> *ritual_get_16QHttp2Connection16m_blockedStreams(
    QHttp2Connection *self) {
  return &self->m_blockedStreams;
}

//  writes the data member QSet<quint32> QHttp2Connection::m_blockedStreams
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection16m_blockedStreams(
    QHttp2Connection *self,
    const QSet<unsigned int> *value) {
  self->m_blockedStreams = *value;
}

//  reads the data member QHash<QUrl, quint32>
//      QHttp2Connection::m_promisedStreams
extern "C" Q_DECL_EXPORT
QHash<QUrl, unsigned int> *ritual_get_16QHttp2Connection17m_promisedStreams(
    QHttp2Connection *self) {
  return &self->m_promisedStreams;
}

//  writes the data member QHash<QUrl, quint32>
//      QHttp2Connection::m_promisedStreams
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection17m_promisedStreams(
    QHttp2Connection *self,
    const QHash<QUrl, unsigned int> *value) {
  self->m_promisedStreams = *value;
}

//  reads the data member std::optional<QByteArray>
//      QHttp2Connection::m_lastPingSignature
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QHttp2Connection19m_lastPingSignature(
    QHttp2Connection *self) {
  return [](std::optional<QByteArray> given) -> QByteArray * {
    return given ? new QByteArray(std::move(*given)) : nullptr;
  }(self->m_lastPingSignature);
}

//  writes the data member std::optional<QByteArray>
//      QHttp2Connection::m_lastPingSignature
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection19m_lastPingSignature(
    QHttp2Connection *self,
    const QByteArray *value) {
  self->m_lastPingSignature = value ? std::optional<QByteArray>(*value) : std::optional<QByteArray>();
}

//  reads the data member std::optional<quint32>
//      QHttp2Connection::m_lastGoAwayLastStreamID
extern "C" Q_DECL_EXPORT
unsigned long long *ritual_get_16QHttp2Connection24m_lastGoAwayLastStreamID(
    QHttp2Connection *self) {
  static thread_local unsigned long long held;
  return [](const std::optional<quint32> &given) -> unsigned long long * {
    if (!given) return nullptr;
    held = static_cast<unsigned long long>(*given);
    return &held;
  }(self->m_lastGoAwayLastStreamID);
}

//  writes the data member std::optional<quint32>
//      QHttp2Connection::m_lastGoAwayLastStreamID
extern "C" Q_DECL_EXPORT
void ritual_set_16QHttp2Connection24m_lastGoAwayLastStreamID(
    QHttp2Connection *self,
    const unsigned long long *value) {
  self->m_lastGoAwayLastStreamID = value ? std::optional<quint32>(static_cast<quint32>(*value)) : std::optional<quint32>();
}

#endif  // QT_CONFIG(http)
