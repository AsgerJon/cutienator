//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qaudiodecoder.h, Qt 6.12.0. Changes made here are lost, save
//  what 'setSourceDevice' does after Qt's own, written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtMultimedia/qaudiodecoder.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtMultimedia/qaudiobuffer.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <functional>
#include <QtCore/qcoreevent.h>
#include <QtCore/qpointer.h>
#include <QtCore/qiodevice.h>

//  By hand on 2026-12-23 (the ledger's P251): runs 'work' before Qt removes
//  an object a program asked to remove by 'deleteLater', until 'device' or
//  'user' is gone, whichever goes first; this goes then too.
namespace {
struct CuteBeforeRemoval final : QObject {
  std::function<void()> work;

  CuteBeforeRemoval(QObject *watched, QObject *device, QObject *user,
                    std::function<void()> given)
      : work(std::move(given)) {
    //  Qt takes a filter of the same thread alone.
    if (watched->thread() == thread())
      watched->installEventFilter(this);
    for (QObject *const end : {device, user})
      QObject::connect(
          end, &QObject::destroyed, this,
          [this] {
            work = nullptr;
            deleteLater();
          },
          Qt::DirectConnection);
  }

  bool eventFilter(QObject *, QEvent *event) override {
    if (event->type() == QEvent::DeferredDelete)
      if (const auto now = work)
        now();
    return false;
  }
};
}  // namespace

//  A QAudioDecoder that Python can take functions over in. Every QAudioDecoder
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAudioDecoderCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAudioDecoderCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioDecoderCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioDecoderCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioDecoderCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioDecoderCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioDecoderCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAudioDecoder : public QAudioDecoder {
public:
  using QAudioDecoder::QAudioDecoder;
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
      int cuteHandled = 0;
      CuteQAudioDecoderCall0 cuteCall = reinterpret_cast<CuteQAudioDecoderCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAudioDecoderCall1 cuteCall = reinterpret_cast<CuteQAudioDecoderCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAudioDecoderCall2 cuteCall = reinterpret_cast<CuteQAudioDecoderCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAudioDecoderCall3 cuteCall = reinterpret_cast<CuteQAudioDecoderCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAudioDecoderCall4 cuteCall = reinterpret_cast<CuteQAudioDecoderCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAudioDecoderCall5 cuteCall = reinterpret_cast<CuteQAudioDecoderCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAudioDecoderCall6 cuteCall = reinterpret_cast<CuteQAudioDecoderCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return cuteClassMeta ? cuteClassMeta : QAudioDecoder::metaObject();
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
    return QAudioDecoder::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAudioDecoder::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QAudioDecoder10metaObjectEv(
    const QAudioDecoder *self) {
  return self->metaObject();
}

//  void *QAudioDecoder::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QAudioDecoder11qt_metacastEPKc(
    QAudioDecoder *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAudioDecoder::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QAudioDecoder11qt_metacallEN11QMetaObject4CallEiPPv(
    QAudioDecoder *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAudioDecoder::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QAudioDecoder2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAudioDecoder::tr(s, c, n));
}

//  QAudioDecoder::QAudioDecoder(QObject *parent)
extern "C" Q_DECL_EXPORT
QAudioDecoder *ritual_ZN13QAudioDecoderC1EP7QObject(QObject *parent) {
  return new CuteQAudioDecoder(parent);
}

//  QAudioDecoder::~QAudioDecoder()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoderD1Ev(QAudioDecoder *self) {
  delete self;
}

//  bool QAudioDecoder::isSupported() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QAudioDecoder11isSupportedEv(const QAudioDecoder *self) {
  return self->isSupported();
}

//  bool QAudioDecoder::isDecoding() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QAudioDecoder10isDecodingEv(const QAudioDecoder *self) {
  return self->isDecoding();
}

//  QUrl QAudioDecoder::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK13QAudioDecoder6sourceEv(const QAudioDecoder *self) {
  return new QUrl(self->source());
}

//  void QAudioDecoder::setSource(const QUrl &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder9setSourceERK4QUrl(
    QAudioDecoder *self,
    const QUrl *fileName) {
  self->setSource(*fileName);
}

//  QIODevice *QAudioDecoder::sourceDevice() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK13QAudioDecoder12sourceDeviceEv(
    const QAudioDecoder *self) {
  return self->sourceDevice();
}

//  void QAudioDecoder::setSourceDevice(QIODevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder15setSourceDeviceEP9QIODevice(
    QAudioDecoder *self,
    QIODevice *device) {
  self->setSourceDevice(device);
  //  By hand on 2026-12-23 (the ledger's P251): Qt reads through the address
  //  of a device that is gone, on a thread of its own: it is stopped before
  //  a removal the program asks of the device or of what that is in, and at
  //  the latest as that is gone.
  if (device) {
    const auto leave = [self, device] {
      if (self->sourceDevice() != device)
        return;
      self->stop();
      self->setSourceDevice(nullptr);
    };
    QObject::connect(device, &QObject::destroyed, self, leave,
                     Qt::DirectConnection);
    for (QObject *above = device; above; above = above->parent())
      new CuteBeforeRemoval(above, device, self, leave);
  }
}

//  QAudioFormat QAudioDecoder::audioFormat() const
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_ZNK13QAudioDecoder11audioFormatEv(
    const QAudioDecoder *self) {
  return new QAudioFormat(self->audioFormat());
}

//  void QAudioDecoder::setAudioFormat(const QAudioFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder14setAudioFormatERK12QAudioFormat(
    QAudioDecoder *self,
    const QAudioFormat *format) {
  self->setAudioFormat(*format);
}

//  Error QAudioDecoder::error() const
extern "C" Q_DECL_EXPORT
QAudioDecoder::Error ritual_ZNK13QAudioDecoder5errorEv(
    const QAudioDecoder *self) {
  return self->error();
}

//  QString QAudioDecoder::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QAudioDecoder11errorStringEv(
    const QAudioDecoder *self) {
  return new QString(self->errorString());
}

//  QAudioBuffer QAudioDecoder::read() const
extern "C" Q_DECL_EXPORT
QAudioBuffer *ritual_ZNK13QAudioDecoder4readEv(const QAudioDecoder *self) {
  return new QAudioBuffer(self->read());
}

//  bool QAudioDecoder::bufferAvailable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QAudioDecoder15bufferAvailableEv(
    const QAudioDecoder *self) {
  return self->bufferAvailable();
}

//  qint64 QAudioDecoder::position() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK13QAudioDecoder8positionEv(const QAudioDecoder *self) {
  return self->position();
}

//  qint64 QAudioDecoder::duration() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK13QAudioDecoder8durationEv(const QAudioDecoder *self) {
  return self->duration();
}

//  void QAudioDecoder::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder5startEv(QAudioDecoder *self) {
  self->start();
}

//  void QAudioDecoder::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder4stopEv(QAudioDecoder *self) {
  self->stop();
}

//  void QAudioDecoder::bufferAvailableChanged(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder22bufferAvailableChangedEb(
    QAudioDecoder *self,
    bool a0) {
  self->bufferAvailableChanged(a0);
}

//  void QAudioDecoder::bufferReady()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder11bufferReadyEv(QAudioDecoder *self) {
  self->bufferReady();
}

//  void QAudioDecoder::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder8finishedEv(QAudioDecoder *self) {
  self->finished();
}

//  void QAudioDecoder::isDecodingChanged(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder17isDecodingChangedEb(
    QAudioDecoder *self,
    bool a0) {
  self->isDecodingChanged(a0);
}

//  void QAudioDecoder::formatChanged(const QAudioFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder13formatChangedERK12QAudioFormat(
    QAudioDecoder *self,
    const QAudioFormat *format) {
  self->formatChanged(*format);
}

//  void QAudioDecoder::error(QAudioDecoder::Error error)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder5errorENS_5ErrorE(
    QAudioDecoder *self,
    QAudioDecoder::Error error) {
  self->error(error);
}

//  void QAudioDecoder::sourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder13sourceChangedEv(QAudioDecoder *self) {
  self->sourceChanged();
}

//  void QAudioDecoder::positionChanged(qint64 position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder15positionChangedEx(
    QAudioDecoder *self,
    qint64 position) {
  self->positionChanged(position);
}

//  void QAudioDecoder::durationChanged(qint64 duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QAudioDecoder15durationChangedEx(
    QAudioDecoder *self,
    qint64 duration) {
  self->durationChanged(duration);
}

//  a Python function taken by a CuteQAudioDecoder, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAudioDecoder(
    QAudioDecoder *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAudioDecoder *>(self)->take(key, call);
}

//  the method list moc wrote for QAudioDecoder, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAudioDecoder() {
  return &QAudioDecoder::staticMetaObject;
}
