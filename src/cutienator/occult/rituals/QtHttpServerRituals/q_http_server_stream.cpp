//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverstream_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QHttpServerStream' is
//  pasted in, cut from what the moc of Qt 6.12.0 writes for its header: Qt's
//  library keeps it to itself; added are 2 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverstream_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtNetwork/qhttpheaders.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtHttpServer/private/qhttpserverrequest_p.h>
#include <QtHttpServer/private/qhttpserverparser_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtNetwork/qhttpheaders.h>
#if QT_CONFIG(http)
#include <QtNetwork/private/qhttp2connection_p.h>
#endif
#include <limits>
#include <QtHttpServer/qhttpserverresponder.h>
#include <QtHttpServer/qhttpserverrequest.h>
#include <QtHttpServer/qhttpserverresponse.h>
#include <QtHttpServer/private/qhttpserverresponder_p.h>
#include <QtHttpServer/private/qhttpserverliterals_p.h>
#include <QtHttpServer/private/qhttpserverrequest_p.h>
#include <QtHttpServer/private/qhttpserverresponse_p.h>
#include <QtHttpServer/private/qhttpserverstream_p.h>
#include <QtCore/qjsondocument.h>
#include <QtCore/qloggingcategory.h>
#include <memory>
#include <QtHttpServer/private/qhttpserverstream_p.h>
#include <QtHttpServer/private/qhttpserverresponder_p.h>
#include <QtNetwork/qtcpsocket.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/qsslsocket.h>
#endif
#if QT_CONFIG(localserver)
#include <QtNetwork/qlocalsocket.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qthttpserver/src/httpserver/qhttpserverstream.cpp, line 19, as local:qhttpserverstream.cpp:initParserFromSocket
static QHttpServerParser initParserFromSocket(QIODevice *socket, QHttpServerRequestFilter *filter)
{
    QTcpSocket *tcpSocket = qobject_cast<QTcpSocket *>(socket);
    if (tcpSocket) {
        return QHttpServerParser(tcpSocket->peerAddress(), tcpSocket->peerPort(),
                                 tcpSocket->localAddress(), tcpSocket->localPort(), filter);
    }
    return QHttpServerParser(QHostAddress::LocalHost, 0, QHostAddress::LocalHost, 0, filter);
}

//  from ../qthttpserver/src/httpserver/qhttpserverstream.cpp, line 30, as local:qhttpserverstream.cpp:initSslConfigurationFromSocket
#if QT_CONFIG(ssl)
static QSslConfiguration initSslConfigurationFromSocket(QIODevice *socket)
{
    if (auto *ssl = qobject_cast<const QSslSocket *>(socket))
        return ssl->sslConfiguration();

    return QSslConfiguration();
}
#endif  // QT_CONFIG(ssl)

//  from QtHttpServer__QHttpServerStream.cpp, line 1, as moc:QHttpServerStream
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN17QHttpServerStreamE_t {};
} // unnamed namespace

template <> constexpr inline auto QHttpServerStream::qt_create_metaobjectdata<qt_meta_tag_ZN17QHttpServerStreamE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QHttpServerStream"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QHttpServerStream, qt_meta_tag_ZN17QHttpServerStreamE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QHttpServerStream::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN17QHttpServerStreamE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN17QHttpServerStreamE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN17QHttpServerStreamE_t>.metaTypes,
    nullptr
} };

void QHttpServerStream::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QHttpServerStream *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QHttpServerStream::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QHttpServerStream::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN17QHttpServerStreamE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int QHttpServerStream::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 351, as _ZN17QHttpServerParserC1ERK12QHostAddresstS2_tP24QHttpServerRequestFilter
inline QHttpServerParser::QHttpServerParser(const QHostAddress &remoteAddress, quint16 remotePort,
                                     const QHostAddress &localAddress, quint16 localPort,
                                     QHttpServerRequestFilter *filter)
    : remoteAddress(remoteAddress),
      remotePort(remotePort),
      localAddress(localAddress),
      localPort(localPort),
      filter(filter)
{
    clear();
    headerParser.setMaxHeaderFieldSize(std::numeric_limits<qsizetype>::max());
    headerParser.setMaxTotalHeaderSize(std::numeric_limits<qsizetype>::max());
    headerParser.setMaxHeaderFields(std::numeric_limits<qsizetype>::max());
}

//  from ../qthttpserver/src/httpserver/qhttpserverresponder.cpp, line 124, as _ZN27QHttpServerResponderPrivate6cancelEv
inline void QHttpServerResponderPrivate::cancel()
{
    canceled = true;
}

//  from ../qthttpserver/src/httpserver/qhttpserverparser.cpp, line 454, as _ZN17QHttpServerParser5clearEv
inline void QHttpServerParser::clear()
{
    headerParser.clear();
    bodyLength = -1;
    contentRead = 0;
    chunkedTransferEncoding = false;
    lastChunkRead = false;
    currentChunkRead = 0;
    currentChunkSize = 0;
    upgrade = false;
    majorVersion = 0;
    minorVersion = 0;

    fragment.clear();
    bodyBuffer.clear();

    url.clear();
    method = QHttpServerRequest::Method::Unknown;
    headers.clear();
    body.clear();
}

//  from ../qthttpserver/src/httpserver/qhttpserverstream.cpp, line 39, as _ZN17QHttpServerStreamC1EP9QIODeviceP24QHttpServerRequestFilterP7QObject
inline QHttpServerStream::QHttpServerStream(QIODevice *socket, QHttpServerRequestFilter *filter,
                                     QObject *parent)
    : QObject(parent)
    , parser(initParserFromSocket(socket, filter))
#if QT_CONFIG(ssl)
    , sslConfiguration(initSslConfigurationFromSocket(socket))
#endif
    , clientSocket(socket)
{
}

//  from ../qthttpserver/src/httpserver/qhttpserverstream.cpp, line 50, as _ZN17QHttpServerStream16connectResponderEP27QHttpServerResponderPrivate
inline void QHttpServerStream::connectResponder(QHttpServerResponderPrivate *responder)
{
    if (QTcpSocket *tcpSocket = qobject_cast<QTcpSocket *>(clientSocket)) {
        responderConnections.insert(responder->m_streamId,
                                    connect(tcpSocket, &QAbstractSocket::disconnected, tcpSocket,
                                            [responder]() { responder->cancel(); }));
#if QT_CONFIG(localserver)
    } else if (QLocalSocket *localSocket = qobject_cast<QLocalSocket *>(clientSocket)) {
        responderConnections.insert(responder->m_streamId,
                                    connect(localSocket, &QLocalSocket::disconnected, localSocket,
                                            [responder]() { responder->cancel(); }));
#endif
    }
}

//  from ../qthttpserver/src/httpserver/qhttpserverstream.cpp, line 65, as _ZN17QHttpServerStream19disconnectResponderEj
inline void QHttpServerStream::disconnectResponder(quint32 streamId)
{
    auto connection = responderConnections.take(streamId);
    if (connection)
        disconnect(connection);
}
//  -----------------------------------------------------------------------

//  A QHttpServerStream that Python can take functions over in. Every QHttpServerStream
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQHttpServerStreamCall0)(const void *, quint32, int *);
typedef void (*CuteQHttpServerStreamCall1)(const void *, int *);
typedef void (*CuteQHttpServerStreamCall2)(const void *, int *);
typedef void (*CuteQHttpServerStreamCall3)(const void *, const QByteArray *, const QHttpHeaders *, int, quint32, int *);
typedef void (*CuteQHttpServerStreamCall4)(const void *, int, quint32, int *);
typedef void (*CuteQHttpServerStreamCall5)(const void *, QIODevice *, const QHttpHeaders *, int, quint32, int *);
typedef void (*CuteQHttpServerStreamCall6)(const void *, const QHttpHeaders *, int, quint32, int *);
typedef void (*CuteQHttpServerStreamCall7)(const void *, const QByteArray *, quint32, int *);
typedef void (*CuteQHttpServerStreamCall8)(const void *, const QByteArray *, const QHttpHeaders *, quint32, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHttpServerStreamCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHttpServerStreamCall10)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpServerStreamCall11)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpServerStreamCall12)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpServerStreamCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpServerStreamCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpServerStreamCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQHttpServerStream : public QHttpServerStream {
public:
  using QHttpServerStream::QHttpServerStream;
  void *taken[16] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QHttpServerStream18responderDestroyedEj")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QHttpServerStream20startHandlingRequestEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QHttpServerStream18socketDisconnectedEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QHttpServerStream5writeERK10QByteArrayRK12QHttpHeadersN20QHttpServerResponder10StatusCodeEj")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QHttpServerStream5writeEN20QHttpServerResponder10StatusCodeEj")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QHttpServerStream5writeEP9QIODeviceRK12QHttpHeadersN20QHttpServerResponder10StatusCodeEj")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QHttpServerStream17writeBeginChunkedERK12QHttpHeadersN20QHttpServerResponder10StatusCodeEj")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QHttpServerStream10writeChunkERK10QByteArrayj")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QHttpServerStream15writeEndChunkedERK10QByteArrayRK12QHttpHeadersj")) {
      taken[8] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QHttpServerStream::responderDestroyed(quint32 streamId)
  void responderDestroyed(quint32 streamId) override {
    if (taken[0]) {
      int handled = 0;
      CuteQHttpServerStreamCall0 call = reinterpret_cast<CuteQHttpServerStreamCall0>(taken[0]);
      call(this, streamId, &handled);
      if (handled) return;
    }
  }

  //  void QHttpServerStream::startHandlingRequest()
  void startHandlingRequest() override {
    if (taken[1]) {
      int handled = 0;
      CuteQHttpServerStreamCall1 call = reinterpret_cast<CuteQHttpServerStreamCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QHttpServerStream::socketDisconnected()
  void socketDisconnected() override {
    if (taken[2]) {
      int handled = 0;
      CuteQHttpServerStreamCall2 call = reinterpret_cast<CuteQHttpServerStreamCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QHttpServerStream::write(const QByteArray &body, const
  //      QHttpHeaders &headers, QHttpServerResponder::StatusCode status,
  //      quint32 streamId)
  void write(
      const QByteArray &body,
      const QHttpHeaders &headers,
      QHttpServerResponder::StatusCode status,
      quint32 streamId) override {
    if (taken[3]) {
      int handled = 0;
      CuteQHttpServerStreamCall3 call = reinterpret_cast<CuteQHttpServerStreamCall3>(taken[3]);
      call(this, &body, &headers, static_cast<int>(status), streamId, &handled);
      if (handled) return;
    }
  }

  //  void QHttpServerStream::write(QHttpServerResponder::StatusCode
  //      status, quint32 streamId)
  void write(
      QHttpServerResponder::StatusCode status,
      quint32 streamId) override {
    if (taken[4]) {
      int handled = 0;
      CuteQHttpServerStreamCall4 call = reinterpret_cast<CuteQHttpServerStreamCall4>(taken[4]);
      call(this, static_cast<int>(status), streamId, &handled);
      if (handled) return;
    }
  }

  //  void QHttpServerStream::write(QIODevice *data, const QHttpHeaders
  //      &headers, QHttpServerResponder::StatusCode status, quint32
  //      streamId)
  void write(
      QIODevice *data,
      const QHttpHeaders &headers,
      QHttpServerResponder::StatusCode status,
      quint32 streamId) override {
    if (taken[5]) {
      int handled = 0;
      CuteQHttpServerStreamCall5 call = reinterpret_cast<CuteQHttpServerStreamCall5>(taken[5]);
      call(this, data, &headers, static_cast<int>(status), streamId, &handled);
      if (handled) return;
    }
  }

  //  void QHttpServerStream::writeBeginChunked(const QHttpHeaders
  //      &headers, QHttpServerResponder::StatusCode status, quint32
  //      streamId)
  void writeBeginChunked(
      const QHttpHeaders &headers,
      QHttpServerResponder::StatusCode status,
      quint32 streamId) override {
    if (taken[6]) {
      int handled = 0;
      CuteQHttpServerStreamCall6 call = reinterpret_cast<CuteQHttpServerStreamCall6>(taken[6]);
      call(this, &headers, static_cast<int>(status), streamId, &handled);
      if (handled) return;
    }
  }

  //  void QHttpServerStream::writeChunk(const QByteArray &body, quint32
  //      streamId)
  void writeChunk(const QByteArray &body, quint32 streamId) override {
    if (taken[7]) {
      int handled = 0;
      CuteQHttpServerStreamCall7 call = reinterpret_cast<CuteQHttpServerStreamCall7>(taken[7]);
      call(this, &body, streamId, &handled);
      if (handled) return;
    }
  }

  //  void QHttpServerStream::writeEndChunked(const QByteArray &data, const
  //      QHttpHeaders &trailers, quint32 streamId)
  void writeEndChunked(
      const QByteArray &data,
      const QHttpHeaders &trailers,
      quint32 streamId) override {
    if (taken[8]) {
      int handled = 0;
      CuteQHttpServerStreamCall8 call = reinterpret_cast<CuteQHttpServerStreamCall8>(taken[8]);
      call(this, &data, &trailers, streamId, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQHttpServerStreamCall9 call = reinterpret_cast<CuteQHttpServerStreamCall9>(taken[9]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQHttpServerStreamCall10 call = reinterpret_cast<CuteQHttpServerStreamCall10>(taken[10]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQHttpServerStreamCall11 call = reinterpret_cast<CuteQHttpServerStreamCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQHttpServerStreamCall12 call = reinterpret_cast<CuteQHttpServerStreamCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQHttpServerStreamCall13 call = reinterpret_cast<CuteQHttpServerStreamCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int handled = 0;
      CuteQHttpServerStreamCall14 call = reinterpret_cast<CuteQHttpServerStreamCall14>(taken[14]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int handled = 0;
      CuteQHttpServerStreamCall15 call = reinterpret_cast<CuteQHttpServerStreamCall15>(taken[15]);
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
    return cuteClassMeta ? cuteClassMeta : QHttpServerStream::metaObject();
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
    return QHttpServerStream::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QHttpServerStream::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QHttpServerStream10metaObjectEv(
    const QHttpServerStream *self) {
  return self->metaObject();
}

//  void *QHttpServerStream::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QHttpServerStream11qt_metacastEPKc(
    QHttpServerStream *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHttpServerStream::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QHttpServerStream11qt_metacallEN11QMetaObject4CallEiPPv(
    QHttpServerStream *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QHttpServerStream::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QHttpServerStream2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHttpServerStream::tr(s, c, n));
}

//  QHttpServerStream::QHttpServerStream(QIODevice *socket,
//      QHttpServerRequestFilter *filter, QObject *parent)
extern "C" Q_DECL_EXPORT
QHttpServerStream *ritual_ZN17QHttpServerStreamC1EP9QIODeviceP24QHttpServerRequestFilterP7QObject(
    QIODevice *socket,
    QHttpServerRequestFilter *filter,
    QObject *parent) {
  return new CuteQHttpServerStream(socket, filter, parent);
}

//  void QHttpServerStream::responderDestroyed(quint32 streamId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream18responderDestroyedEj(
    QHttpServerStream *self,
    quint32 streamId) {
  self->responderDestroyed(streamId);
}

//  void QHttpServerStream::startHandlingRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream20startHandlingRequestEv(
    QHttpServerStream *self) {
  self->startHandlingRequest();
}

//  void QHttpServerStream::socketDisconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream18socketDisconnectedEv(
    QHttpServerStream *self) {
  self->socketDisconnected();
}

//  void QHttpServerStream::write(const QByteArray &body, const QHttpHeaders
//      &headers, QHttpServerResponder::StatusCode status, quint32 streamId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream5writeERK10QByteArrayRK12QHttpHeadersN20QHttpServerResponder10StatusCodeEj(
    QHttpServerStream *self,
    const QByteArray *body,
    const QHttpHeaders *headers,
    QHttpServerResponder::StatusCode status,
    quint32 streamId) {
  self->write(*body, *headers, status, streamId);
}

//  void QHttpServerStream::write(QHttpServerResponder::StatusCode status,
//      quint32 streamId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream5writeEN20QHttpServerResponder10StatusCodeEj(
    QHttpServerStream *self,
    QHttpServerResponder::StatusCode status,
    quint32 streamId) {
  self->write(status, streamId);
}

//  void QHttpServerStream::write(QIODevice *data, const QHttpHeaders
//      &headers, QHttpServerResponder::StatusCode status, quint32 streamId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream5writeEP9QIODeviceRK12QHttpHeadersN20QHttpServerResponder10StatusCodeEj(
    QHttpServerStream *self,
    QIODevice *data,
    const QHttpHeaders *headers,
    QHttpServerResponder::StatusCode status,
    quint32 streamId) {
  self->write(data, *headers, status, streamId);
}

//  void QHttpServerStream::writeBeginChunked(const QHttpHeaders &headers,
//      QHttpServerResponder::StatusCode status, quint32 streamId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream17writeBeginChunkedERK12QHttpHeadersN20QHttpServerResponder10StatusCodeEj(
    QHttpServerStream *self,
    const QHttpHeaders *headers,
    QHttpServerResponder::StatusCode status,
    quint32 streamId) {
  self->writeBeginChunked(*headers, status, streamId);
}

//  void QHttpServerStream::writeChunk(const QByteArray &body, quint32
//      streamId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream10writeChunkERK10QByteArrayj(
    QHttpServerStream *self,
    const QByteArray *body,
    quint32 streamId) {
  self->writeChunk(*body, streamId);
}

//  void QHttpServerStream::writeEndChunked(const QByteArray &data, const
//      QHttpHeaders &trailers, quint32 streamId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream15writeEndChunkedERK10QByteArrayRK12QHttpHeadersj(
    QHttpServerStream *self,
    const QByteArray *data,
    const QHttpHeaders *trailers,
    quint32 streamId) {
  self->writeEndChunked(*data, *trailers, streamId);
}

//  void QHttpServerStream::connectResponder(QHttpServerResponderPrivate
//      *responder)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream16connectResponderEP27QHttpServerResponderPrivate(
    QHttpServerStream *self,
    QHttpServerResponderPrivate *responder) {
  self->connectResponder(responder);
}

//  void QHttpServerStream::disconnectResponder(quint32 streamId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerStream19disconnectResponderEj(
    QHttpServerStream *self,
    quint32 streamId) {
  self->disconnectResponder(streamId);
}

//  a Python function taken by a CuteQHttpServerStream, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHttpServerStream(
    QHttpServerStream *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHttpServerStream *>(self)->take(key, call);
}

//  the method list moc wrote for QHttpServerStream, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHttpServerStream() {
  return &QHttpServerStream::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverparser_p.h>
#include <QtNetwork/qsslconfiguration.h>

//  reads the data member QHttpServerParser QHttpServerStream::parser
extern "C" Q_DECL_EXPORT
QHttpServerParser *ritual_get_17QHttpServerStream6parser(
    QHttpServerStream *self) {
  return &self->parser;
}

//  writes the data member QHttpServerParser QHttpServerStream::parser
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerStream6parser(
    QHttpServerStream *self,
    const QHttpServerParser *value) {
  self->parser = *value;
}

#if QT_CONFIG(ssl)
//  reads the data member QSslConfiguration
//      QHttpServerStream::sslConfiguration
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_get_17QHttpServerStream16sslConfiguration(
    QHttpServerStream *self) {
  return &self->sslConfiguration;
}
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
//  writes the data member QSslConfiguration
//      QHttpServerStream::sslConfiguration
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerStream16sslConfiguration(
    QHttpServerStream *self,
    const QSslConfiguration *value) {
  self->sslConfiguration = *value;
}
#endif  // QT_CONFIG(ssl)

//  reads the data member QIODevice * QHttpServerStream::clientSocket
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_17QHttpServerStream12clientSocket(
    QHttpServerStream *self) {
  return self->clientSocket;
}

//  writes the data member QIODevice * QHttpServerStream::clientSocket
extern "C" Q_DECL_EXPORT
void ritual_set_17QHttpServerStream12clientSocket(
    QHttpServerStream *self,
    QIODevice *value) {
  self->clientSocket = value;
}
