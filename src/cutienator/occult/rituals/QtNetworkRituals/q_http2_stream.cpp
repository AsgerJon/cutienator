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
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qbytedatabuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#if QT_CONFIG(http)
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/http2frames_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QHttp2Stream that Python can take functions over in. Every QHttp2Stream
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHttp2StreamCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHttp2StreamCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttp2StreamCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttp2StreamCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttp2StreamCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttp2StreamCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttp2StreamCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQHttp2Stream : public QHttp2Stream {
public:
  using QHttp2Stream::QHttp2Stream;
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
      CuteQHttp2StreamCall0 call = reinterpret_cast<CuteQHttp2StreamCall0>(taken[0]);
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
      CuteQHttp2StreamCall1 call = reinterpret_cast<CuteQHttp2StreamCall1>(taken[1]);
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
      CuteQHttp2StreamCall2 call = reinterpret_cast<CuteQHttp2StreamCall2>(taken[2]);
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
      CuteQHttp2StreamCall3 call = reinterpret_cast<CuteQHttp2StreamCall3>(taken[3]);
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
      CuteQHttp2StreamCall4 call = reinterpret_cast<CuteQHttp2StreamCall4>(taken[4]);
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
      CuteQHttp2StreamCall5 call = reinterpret_cast<CuteQHttp2StreamCall5>(taken[5]);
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
      CuteQHttp2StreamCall6 call = reinterpret_cast<CuteQHttp2StreamCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QHttp2Stream::metaObject();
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
    return QHttp2Stream::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QHttp2Stream::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QHttp2Stream10metaObjectEv(
    const QHttp2Stream *self) {
  return self->metaObject();
}

//  void *QHttp2Stream::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QHttp2Stream11qt_metacastEPKc(
    QHttp2Stream *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHttp2Stream::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QHttp2Stream11qt_metacallEN11QMetaObject4CallEiPPv(
    QHttp2Stream *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QHttp2Stream::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QHttp2Stream2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHttp2Stream::tr(s, c, n));
}

//  QHttp2Stream::~QHttp2Stream()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2StreamD1Ev(QHttp2Stream *self) {
  delete self;
}

//  quint32 QHttp2Stream::streamID() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK12QHttp2Stream8streamIDEv(const QHttp2Stream *self) {
  return self->streamID();
}

//  bool QHttp2Stream::isUploadBlocked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QHttp2Stream15isUploadBlockedEv(const QHttp2Stream *self) {
  return self->isUploadBlocked();
}

//  bool QHttp2Stream::isUploadingDATA() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QHttp2Stream15isUploadingDATAEv(const QHttp2Stream *self) {
  return self->isUploadingDATA();
}

//  State QHttp2Stream::state() const
extern "C" Q_DECL_EXPORT
QHttp2Stream::State ritual_ZNK12QHttp2Stream5stateEv(
    const QHttp2Stream *self) {
  return self->state();
}

//  bool QHttp2Stream::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QHttp2Stream8isActiveEv(const QHttp2Stream *self) {
  return self->isActive();
}

//  bool QHttp2Stream::isPromisedStream() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QHttp2Stream16isPromisedStreamEv(const QHttp2Stream *self) {
  return self->isPromisedStream();
}

//  bool QHttp2Stream::wasReset() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QHttp2Stream8wasResetEv(const QHttp2Stream *self) {
  return self->wasReset();
}

//  bool QHttp2Stream::wasResetbyPeer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QHttp2Stream14wasResetbyPeerEv(const QHttp2Stream *self) {
  return self->wasResetbyPeer();
}

//  quint32 QHttp2Stream::RST_STREAMCodeReceived() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK12QHttp2Stream22RST_STREAMCodeReceivedEv(
    const QHttp2Stream *self) {
  return self->RST_STREAMCodeReceived();
}

//  quint32 QHttp2Stream::RST_STREAMCodeSent() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK12QHttp2Stream18RST_STREAMCodeSentEv(
    const QHttp2Stream *self) {
  return self->RST_STREAMCodeSent();
}

//  HPack::HttpHeader QHttp2Stream::receivedHeaders() const
extern "C" Q_DECL_EXPORT
HPack::HttpHeader *ritual_ZNK12QHttp2Stream15receivedHeadersEv(
    const QHttp2Stream *self) {
  return new HPack::HttpHeader(self->receivedHeaders());
}

//  QByteDataBuffer QHttp2Stream::downloadBuffer() const
extern "C" Q_DECL_EXPORT
QByteDataBuffer *ritual_ZNK12QHttp2Stream14downloadBufferEv(
    const QHttp2Stream *self) {
  return new QByteDataBuffer(self->downloadBuffer());
}

//  QByteDataBuffer QHttp2Stream::takeDownloadBuffer()
extern "C" Q_DECL_EXPORT
QByteDataBuffer *ritual_ZN12QHttp2Stream18takeDownloadBufferEv(
    QHttp2Stream *self) {
  return new QByteDataBuffer(self->takeDownloadBuffer());
}

//  void QHttp2Stream::clearDownloadBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream19clearDownloadBufferEv(QHttp2Stream *self) {
  self->clearDownloadBuffer();
}

//  Configuration QHttp2Stream::configuration() const
extern "C" Q_DECL_EXPORT
QHttp2Stream::Configuration *ritual_ZNK12QHttp2Stream13configurationEv(
    const QHttp2Stream *self) {
  return new QHttp2Stream::Configuration(self->configuration());
}

//  void QHttp2Stream::headersReceived(const HPack::HttpHeader &headers, bool
//      endStream)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream15headersReceivedERKSt6vectorIN5HPack11HeaderFieldESaIS2_EEb(
    QHttp2Stream *self,
    const HPack::HttpHeader *headers,
    bool endStream) {
  self->headersReceived(*headers, endStream);
}

//  void QHttp2Stream::headersUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream14headersUpdatedEv(QHttp2Stream *self) {
  self->headersUpdated();
}

//  void QHttp2Stream::errorOccurred(Http2::Http2Error errorCode, const
//      QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream13errorOccurredEN5Http210Http2ErrorERK7QString(
    QHttp2Stream *self,
    Http2::Http2Error errorCode,
    const QString *errorString) {
  self->errorOccurred(errorCode, *errorString);
}

//  void QHttp2Stream::stateChanged(QHttp2Stream::State newState)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream12stateChangedENS_5StateE(
    QHttp2Stream *self,
    QHttp2Stream::State newState) {
  self->stateChanged(newState);
}

//  void QHttp2Stream::promisedStreamReceived(quint32 newStreamID)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream22promisedStreamReceivedEj(
    QHttp2Stream *self,
    quint32 newStreamID) {
  self->promisedStreamReceived(newStreamID);
}

//  void QHttp2Stream::uploadBlocked()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream13uploadBlockedEv(QHttp2Stream *self) {
  self->uploadBlocked();
}

//  void QHttp2Stream::dataReceived(const QByteArray &data, bool endStream)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream12dataReceivedERK10QByteArrayb(
    QHttp2Stream *self,
    const QByteArray *data,
    bool endStream) {
  self->dataReceived(*data, endStream);
}

//  void QHttp2Stream::rstFrameReceived(quint32 errorCode)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream16rstFrameReceivedEj(
    QHttp2Stream *self,
    quint32 errorCode) {
  self->rstFrameReceived(errorCode);
}

//  void QHttp2Stream::bytesWritten(qint64 bytesWritten)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream12bytesWrittenEx(
    QHttp2Stream *self,
    qint64 bytesWritten) {
  self->bytesWritten(bytesWritten);
}

//  void QHttp2Stream::uploadDeviceError(const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream17uploadDeviceErrorERK7QString(
    QHttp2Stream *self,
    const QString *errorString) {
  self->uploadDeviceError(*errorString);
}

//  void QHttp2Stream::uploadFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream14uploadFinishedEv(QHttp2Stream *self) {
  self->uploadFinished();
}

//  bool QHttp2Stream::sendRST_STREAM(Http2::Http2Error errorCode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttp2Stream14sendRST_STREAMEN5Http210Http2ErrorE(
    QHttp2Stream *self,
    Http2::Http2Error errorCode) {
  return self->sendRST_STREAM(errorCode);
}

//  bool QHttp2Stream::sendHEADERS(const HPack::HttpHeader &headers, bool
//      endStream, quint8 priority)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttp2Stream11sendHEADERSERKSt6vectorIN5HPack11HeaderFieldESaIS2_EEbh(
    QHttp2Stream *self,
    const HPack::HttpHeader *headers,
    bool endStream,
    quint8 priority) {
  return self->sendHEADERS(*headers, endStream, priority);
}

//  bool QHttp2Stream::sendDATA(const QByteArray &payload, bool endStream)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttp2Stream8sendDATAERK10QByteArrayb(
    QHttp2Stream *self,
    const QByteArray *payload,
    bool endStream) {
  return self->sendDATA(*payload, endStream);
}

//  bool QHttp2Stream::sendDATA(QIODevice *device, bool endStream)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttp2Stream8sendDATAEP9QIODeviceb(
    QHttp2Stream *self,
    QIODevice *device,
    bool endStream) {
  return self->sendDATA(device, endStream);
}

//  bool QHttp2Stream::sendDATA(QNonContiguousByteDevice *device, bool
//      endStream)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QHttp2Stream8sendDATAEP24QNonContiguousByteDeviceb(
    QHttp2Stream *self,
    QNonContiguousByteDevice *device,
    bool endStream) {
  return self->sendDATA(device, endStream);
}

//  void QHttp2Stream::sendWINDOW_UPDATE(quint32 delta)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream17sendWINDOW_UPDATEEj(
    QHttp2Stream *self,
    quint32 delta) {
  self->sendWINDOW_UPDATE(delta);
}

//  void QHttp2Stream::maybeResumeUpload()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream17maybeResumeUploadEv(QHttp2Stream *self) {
  self->maybeResumeUpload();
}

//  void QHttp2Stream::uploadDeviceReadChannelFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream31uploadDeviceReadChannelFinishedEv(
    QHttp2Stream *self) {
  self->uploadDeviceReadChannelFinished();
}

//  void QHttp2Stream::uploadDeviceDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream21uploadDeviceDestroyedEv(QHttp2Stream *self) {
  self->uploadDeviceDestroyed();
}

//  QHttp2Stream::QHttp2Stream(QHttp2Connection *connection, quint32
//      streamID, Configuration configuration)
extern "C" Q_DECL_EXPORT
QHttp2Stream *ritual_ZN12QHttp2StreamC1EP16QHttp2ConnectionjNS_13ConfigurationE(
    QHttp2Connection *connection,
    quint32 streamID,
    const QHttp2Stream::Configuration *configuration) {
  return new CuteQHttp2Stream(connection, streamID, *configuration);
}

//  QHttp2Connection *QHttp2Stream::getConnection() const
extern "C" Q_DECL_EXPORT
QHttp2Connection *ritual_ZNK12QHttp2Stream13getConnectionEv(
    const QHttp2Stream *self) {
  return self->getConnection();
}

//  void QHttp2Stream::setState(State newState)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream8setStateENS_5StateE(
    QHttp2Stream *self,
    QHttp2Stream::State newState) {
  self->setState(newState);
}

//  void QHttp2Stream::transitionState(StateTransition transition)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream15transitionStateENS_15StateTransitionE(
    QHttp2Stream *self,
    QHttp2Stream::StateTransition transition) {
  self->transitionState(transition);
}

//  void QHttp2Stream::internalSendDATA()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream16internalSendDATAEv(QHttp2Stream *self) {
  self->internalSendDATA();
}

//  void QHttp2Stream::finishSendDATA()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream14finishSendDATAEv(QHttp2Stream *self) {
  self->finishSendDATA();
}

//  void QHttp2Stream::handleDATA(const Http2::Frame &inboundFrame)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream10handleDATAERKN5Http25FrameE(
    QHttp2Stream *self,
    const Http2::Frame *inboundFrame) {
  self->handleDATA(*inboundFrame);
}

//  void QHttp2Stream::handleHEADERS(Http2::FrameFlags frameFlags, const
//      HPack::HttpHeader &headers)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream13handleHEADERSE6QFlagsIN5Http29FrameFlagEERKSt6vectorIN5HPack11HeaderFieldESaIS6_EE(
    QHttp2Stream *self,
    int frameFlags,
    const HPack::HttpHeader *headers) {
  self->handleHEADERS(
      QFlags<Http2::FrameFlag>::fromInt(frameFlags),
      *headers);
}

//  void QHttp2Stream::handleRST_STREAM(const Http2::Frame &inboundFrame)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream16handleRST_STREAMERKN5Http25FrameE(
    QHttp2Stream *self,
    const Http2::Frame *inboundFrame) {
  self->handleRST_STREAM(*inboundFrame);
}

//  void QHttp2Stream::handleWINDOW_UPDATE(const Http2::Frame &inboundFrame)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream19handleWINDOW_UPDATEERKN5Http25FrameE(
    QHttp2Stream *self,
    const Http2::Frame *inboundFrame) {
  self->handleWINDOW_UPDATE(*inboundFrame);
}

//  void QHttp2Stream::finishWithError(Http2::Http2Error errorCode, const
//      QString &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream15finishWithErrorEN5Http210Http2ErrorERK7QString(
    QHttp2Stream *self,
    Http2::Http2Error errorCode,
    const QString *message) {
  self->finishWithError(errorCode, *message);
}

//  void QHttp2Stream::finishWithError(Http2::Http2Error errorCode)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream15finishWithErrorEN5Http210Http2ErrorE(
    QHttp2Stream *self,
    Http2::Http2Error errorCode) {
  self->finishWithError(errorCode);
}

//  void QHttp2Stream::streamError(Http2::Http2Error errorCode, const QString
//      &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QHttp2Stream11streamErrorEN5Http210Http2ErrorERK7QString(
    QHttp2Stream *self,
    Http2::Http2Error errorCode,
    const QString *message) {
  self->streamError(errorCode, *message);
}

//  a Python function taken by a CuteQHttp2Stream, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHttp2Stream(
    QHttp2Stream *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHttp2Stream *>(self)->take(key, call);
}

//  the method list moc wrote for QHttp2Stream, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHttp2Stream() {
  return &QHttp2Stream::staticMetaObject;
}

//  a HPack::HttpHeader a ritual of QHttp2Stream gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHttp2Stream__HPack_HttpHeader(HPack::HttpHeader *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)

//  reads the data member const quint32 QHttp2Stream::m_streamID
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12QHttp2Stream10m_streamID(QHttp2Stream *self) {
  return self->m_streamID;
}

//  reads the data member qint32 QHttp2Stream::m_recvWindow
extern "C" Q_DECL_EXPORT
qint32 ritual_get_12QHttp2Stream12m_recvWindow(QHttp2Stream *self) {
  return self->m_recvWindow;
}

//  writes the data member qint32 QHttp2Stream::m_recvWindow
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream12m_recvWindow(
    QHttp2Stream *self,
    qint32 value) {
  self->m_recvWindow = value;
}

//  reads the data member qint32 QHttp2Stream::m_sendWindow
extern "C" Q_DECL_EXPORT
qint32 ritual_get_12QHttp2Stream12m_sendWindow(QHttp2Stream *self) {
  return self->m_sendWindow;
}

//  writes the data member qint32 QHttp2Stream::m_sendWindow
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream12m_sendWindow(
    QHttp2Stream *self,
    qint32 value) {
  self->m_sendWindow = value;
}

//  reads the data member bool QHttp2Stream::m_endStreamAfterDATA
extern "C" Q_DECL_EXPORT
bool ritual_get_12QHttp2Stream20m_endStreamAfterDATA(QHttp2Stream *self) {
  return self->m_endStreamAfterDATA;
}

//  writes the data member bool QHttp2Stream::m_endStreamAfterDATA
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream20m_endStreamAfterDATA(
    QHttp2Stream *self,
    bool value) {
  self->m_endStreamAfterDATA = value;
}

//  reads the data member QIODevice * QHttp2Stream::m_uploadDevice
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_12QHttp2Stream14m_uploadDevice(QHttp2Stream *self) {
  return self->m_uploadDevice;
}

//  writes the data member QIODevice * QHttp2Stream::m_uploadDevice
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream14m_uploadDevice(
    QHttp2Stream *self,
    QIODevice *value) {
  self->m_uploadDevice = value;
}

//  reads the data member QNonContiguousByteDevice *
//      QHttp2Stream::m_uploadByteDevice
extern "C" Q_DECL_EXPORT
QNonContiguousByteDevice *ritual_get_12QHttp2Stream18m_uploadByteDevice(
    QHttp2Stream *self) {
  return self->m_uploadByteDevice;
}

//  writes the data member QNonContiguousByteDevice *
//      QHttp2Stream::m_uploadByteDevice
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream18m_uploadByteDevice(
    QHttp2Stream *self,
    QNonContiguousByteDevice *value) {
  self->m_uploadByteDevice = value;
}

//  reads the data member QByteDataBuffer QHttp2Stream::m_downloadBuffer
extern "C" Q_DECL_EXPORT
QByteDataBuffer *ritual_get_12QHttp2Stream16m_downloadBuffer(
    QHttp2Stream *self) {
  return &self->m_downloadBuffer;
}

//  writes the data member QByteDataBuffer QHttp2Stream::m_downloadBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream16m_downloadBuffer(
    QHttp2Stream *self,
    const QByteDataBuffer *value) {
  self->m_downloadBuffer = *value;
}

//  reads the data member State QHttp2Stream::m_state
extern "C" Q_DECL_EXPORT
QHttp2Stream::State ritual_get_12QHttp2Stream7m_state(QHttp2Stream *self) {
  return self->m_state;
}

//  writes the data member State QHttp2Stream::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream7m_state(
    QHttp2Stream *self,
    QHttp2Stream::State value) {
  self->m_state = value;
}

//  reads the data member bool QHttp2Stream::m_isReserved
extern "C" Q_DECL_EXPORT
bool ritual_get_12QHttp2Stream12m_isReserved(QHttp2Stream *self) {
  return self->m_isReserved;
}

//  writes the data member bool QHttp2Stream::m_isReserved
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream12m_isReserved(
    QHttp2Stream *self,
    bool value) {
  self->m_isReserved = value;
}

//  reads the data member bool QHttp2Stream::m_owningByteDevice
extern "C" Q_DECL_EXPORT
bool ritual_get_12QHttp2Stream18m_owningByteDevice(QHttp2Stream *self) {
  return self->m_owningByteDevice;
}

//  writes the data member bool QHttp2Stream::m_owningByteDevice
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream18m_owningByteDevice(
    QHttp2Stream *self,
    bool value) {
  self->m_owningByteDevice = value;
}

//  reads the data member const Configuration QHttp2Stream::m_configuration
extern "C" Q_DECL_EXPORT
QHttp2Stream::Configuration *ritual_get_12QHttp2Stream15m_configuration(
    QHttp2Stream *self) {
  return new QHttp2Stream::Configuration(self->m_configuration);
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(http)

//  reads the data member std::optional<quint32>
//      QHttp2Stream::m_RST_STREAM_received
extern "C" Q_DECL_EXPORT
unsigned long long *ritual_get_12QHttp2Stream21m_RST_STREAM_received(
    QHttp2Stream *self) {
  static thread_local unsigned long long held;
  return [](const std::optional<quint32> &given) -> unsigned long long * {
    if (!given) return nullptr;
    held = static_cast<unsigned long long>(*given);
    return &held;
  }(self->m_RST_STREAM_received);
}

//  writes the data member std::optional<quint32>
//      QHttp2Stream::m_RST_STREAM_received
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream21m_RST_STREAM_received(
    QHttp2Stream *self,
    const unsigned long long *value) {
  self->m_RST_STREAM_received = value ? std::optional<quint32>(static_cast<quint32>(*value)) : std::optional<quint32>();
}

//  reads the data member std::optional<quint32>
//      QHttp2Stream::m_RST_STREAM_sent
extern "C" Q_DECL_EXPORT
unsigned long long *ritual_get_12QHttp2Stream17m_RST_STREAM_sent(
    QHttp2Stream *self) {
  static thread_local unsigned long long held;
  return [](const std::optional<quint32> &given) -> unsigned long long * {
    if (!given) return nullptr;
    held = static_cast<unsigned long long>(*given);
    return &held;
  }(self->m_RST_STREAM_sent);
}

//  writes the data member std::optional<quint32>
//      QHttp2Stream::m_RST_STREAM_sent
extern "C" Q_DECL_EXPORT
void ritual_set_12QHttp2Stream17m_RST_STREAM_sent(
    QHttp2Stream *self,
    const unsigned long long *value) {
  self->m_RST_STREAM_sent = value ? std::optional<quint32>(static_cast<quint32>(*value)) : std::optional<quint32>();
}

#endif  // QT_CONFIG(http)
