//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qaudiosink.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_audio_sink_start, for
//  QAudioSink.startImpl, with the three lines bringing in QSpan, the sized
//  numbers of C++ and std::shared_ptr for it.
//  Edited by hand on 2026-12-06: ritual_cute_audio_sink_start_abi, for
//  QAudioSink.startABIImpl, with the line bringing in std::variant for it.
#include <QtMultimedia/qaudiosink.h>
#include <QtCore/qstring.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtMultimedia/qaudiodevice.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qspan.h>
#include <cstdint>
#include <cstring>
#include <memory>
#include <variant>

//  A QAudioSink that Python can take functions over in. Every QAudioSink
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAudioSinkCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAudioSinkCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioSinkCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioSinkCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioSinkCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioSinkCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioSinkCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAudioSink : public QAudioSink {
public:
  using QAudioSink::QAudioSink;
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
      CuteQAudioSinkCall0 call = reinterpret_cast<CuteQAudioSinkCall0>(taken[0]);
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
      CuteQAudioSinkCall1 call = reinterpret_cast<CuteQAudioSinkCall1>(taken[1]);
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
      CuteQAudioSinkCall2 call = reinterpret_cast<CuteQAudioSinkCall2>(taken[2]);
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
      CuteQAudioSinkCall3 call = reinterpret_cast<CuteQAudioSinkCall3>(taken[3]);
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
      CuteQAudioSinkCall4 call = reinterpret_cast<CuteQAudioSinkCall4>(taken[4]);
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
      CuteQAudioSinkCall5 call = reinterpret_cast<CuteQAudioSinkCall5>(taken[5]);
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
      CuteQAudioSinkCall6 call = reinterpret_cast<CuteQAudioSinkCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QAudioSink::metaObject();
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
    return QAudioSink::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAudioSink::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QAudioSink10metaObjectEv(
    const QAudioSink *self) {
  return self->metaObject();
}

//  void *QAudioSink::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QAudioSink11qt_metacastEPKc(
    QAudioSink *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAudioSink::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QAudioSink11qt_metacallEN11QMetaObject4CallEiPPv(
    QAudioSink *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAudioSink::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QAudioSink2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAudioSink::tr(s, c, n));
}

//  QAudioSink::QAudioSink(const QAudioFormat &format, QObject *parent)
extern "C" Q_DECL_EXPORT
QAudioSink *ritual_ZN10QAudioSinkC1ERK12QAudioFormatP7QObject(
    const QAudioFormat *format,
    QObject *parent) {
  return new CuteQAudioSink(*format, parent);
}

//  QAudioSink::QAudioSink(const QAudioDevice &audioDeviceInfo, const
//      QAudioFormat &format, QObject *parent)
extern "C" Q_DECL_EXPORT
QAudioSink *ritual_ZN10QAudioSinkC1ERK12QAudioDeviceRK12QAudioFormatP7QObject(
    const QAudioDevice *audioDeviceInfo,
    const QAudioFormat *format,
    QObject *parent) {
  return new CuteQAudioSink(*audioDeviceInfo, *format, parent);
}

//  QAudioSink::~QAudioSink()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSinkD1Ev(QAudioSink *self) {
  delete self;
}

//  bool QAudioSink::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QAudioSink6isNullEv(const QAudioSink *self) {
  return self->isNull();
}

//  QAudioFormat QAudioSink::format() const
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_ZNK10QAudioSink6formatEv(const QAudioSink *self) {
  return new QAudioFormat(self->format());
}

//  void QAudioSink::start(QIODevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink5startEP9QIODevice(
    QAudioSink *self,
    QIODevice *device) {
  self->start(device);
}

//  QIODevice *QAudioSink::start()
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZN10QAudioSink5startEv(QAudioSink *self) {
  return self->start();
}

//  void QAudioSink::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink4stopEv(QAudioSink *self) {
  self->stop();
}

//  void QAudioSink::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink5resetEv(QAudioSink *self) {
  self->reset();
}

//  void QAudioSink::suspend()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink7suspendEv(QAudioSink *self) {
  self->suspend();
}

//  void QAudioSink::resume()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink6resumeEv(QAudioSink *self) {
  self->resume();
}

//  void QAudioSink::setBufferSize(qsizetype bytes)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink13setBufferSizeEx(
    QAudioSink *self,
    qsizetype bytes) {
  self->setBufferSize(bytes);
}

//  qsizetype QAudioSink::bufferSize() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QAudioSink10bufferSizeEv(const QAudioSink *self) {
  return self->bufferSize();
}

//  void QAudioSink::setBufferFrameCount(qsizetype framesCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink19setBufferFrameCountEx(
    QAudioSink *self,
    qsizetype framesCount) {
  self->setBufferFrameCount(framesCount);
}

//  qsizetype QAudioSink::bufferFrameCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QAudioSink16bufferFrameCountEv(
    const QAudioSink *self) {
  return self->bufferFrameCount();
}

//  void QAudioSink::setNativePeriodFrameCount(qsizetype frameCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink25setNativePeriodFrameCountEx(
    QAudioSink *self,
    qsizetype frameCount) {
  self->setNativePeriodFrameCount(frameCount);
}

//  qsizetype QAudioSink::nativePeriodFrameCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QAudioSink22nativePeriodFrameCountEv(
    const QAudioSink *self) {
  return self->nativePeriodFrameCount();
}

//  qsizetype QAudioSink::bytesFree() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QAudioSink9bytesFreeEv(const QAudioSink *self) {
  return self->bytesFree();
}

//  qsizetype QAudioSink::framesFree() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QAudioSink10framesFreeEv(const QAudioSink *self) {
  return self->framesFree();
}

//  qint64 QAudioSink::processedUSecs() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK10QAudioSink14processedUSecsEv(const QAudioSink *self) {
  return self->processedUSecs();
}

//  qint64 QAudioSink::elapsedUSecs() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK10QAudioSink12elapsedUSecsEv(const QAudioSink *self) {
  return self->elapsedUSecs();
}

//  QtAudio::Error QAudioSink::error() const
extern "C" Q_DECL_EXPORT
QtAudio::Error ritual_ZNK10QAudioSink5errorEv(const QAudioSink *self) {
  return self->error();
}

//  QtAudio::State QAudioSink::state() const
extern "C" Q_DECL_EXPORT
QtAudio::State ritual_ZNK10QAudioSink5stateEv(const QAudioSink *self) {
  return self->state();
}

//  void QAudioSink::setVolume(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink9setVolumeEd(QAudioSink *self, qreal a0) {
  self->setVolume(a0);
}

//  qreal QAudioSink::volume() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QAudioSink6volumeEv(const QAudioSink *self) {
  return self->volume();
}

#if !(defined(Q_QDOC))
//  void QAudioSink::stateChanged(QAudio::State state)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink12stateChangedEN6QAudio5StateE(
    QAudioSink *self,
    QAudio::State state) {
  self->stateChanged(state);
}
#endif  // !(defined(Q_QDOC))

//  void QAudioSink::startABIImpl(QtAudioPrivate::AudioSinkCallback &&a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QAudioSink12startABIImplEOSt7variantIJSt8functionIFv5QSpanIfLm18446744073709551615EEEES1_IFvS2_IhLm18446744073709551615EEEES1_IFvS2_IsLm18446744073709551615EEEES1_IFvS2_IiLm18446744073709551615EEEEEE(
    QAudioSink *self,
    QtAudioPrivate::AudioSinkCallback *a0) {
  self->startABIImpl(std::move(*a0));
}

//  a Python function taken by a CuteQAudioSink, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAudioSink(QAudioSink *self, const char *key, void *call) {
  return static_cast<CuteQAudioSink *>(self)->take(key, call);
}

//  the method list moc wrote for QAudioSink, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAudioSink() {
  return &QAudioSink::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPlatformAudioSink * QAudioSink::d
extern "C" Q_DECL_EXPORT
QPlatformAudioSink *ritual_get_10QAudioSink1d(QAudioSink *self) {
  return self->d;
}

//  writes the data member QPlatformAudioSink * QAudioSink::d
extern "C" Q_DECL_EXPORT
void ritual_set_10QAudioSink1d(QAudioSink *self, QPlatformAudioSink *value) {
  self->d = value;
}

//  QAudioSink::startImpl<T>(callback), written by hand on 2026-12-06, for
//  QAudioSink.startImpl: Qt's template with a functor of C++ around two
//  functions of C that Python hands over.
//
//  Qt writes the template in its .cpp alone and its library offers it
//  under no name on every system, so it is reached as Qt's own code
//  reaches it: by the public template 'start(Callback &&cb)', which makes
//  Qt's variant of the functor and hands it to 'startABIImpl', and that
//  to 'startImpl'. The type of sample the functor takes says which of the
//  four alternatives of the variant it is; 'sampleFormat' is the number
//  of the QAudioFormat::SampleFormat of the sink, and any other number
//  than those of UInt8, Int16 and Int32 gives the functor of 'float',
//  Qt's for Float.
//
//  Qt calls the functor on its audio thread each time it wants sound:
//  'call' gets 'key', where the samples to write begin and how many they
//  are. Qt keeps the functor until the sink stops, and Python its function
//  as long: 'drop' is called with 'key' when the last copy of the functor
//  goes, which is before this returns where Qt does not start. The shared
//  pointer counts the copies, as C++ copies and moves a functor on its
//  way in.
namespace {

template <typename Sample>
void cuteStartAudioSink(
    QAudioSink *self,
    void (*call)(void *, void *, qsizetype),
    const std::shared_ptr<void> &held) {
  self->start([call, held](QSpan<Sample> samples) {
    call(held.get(), samples.data(), samples.size());
  });
}

}  // namespace

extern "C" Q_DECL_EXPORT
void ritual_cute_audio_sink_start(
    QAudioSink *self,
    void (*call)(void *, void *, qsizetype),
    void (*drop)(void *),
    void *key,
    int sampleFormat) {
  std::shared_ptr<void> held(key, drop);
  switch (sampleFormat) {
  case QAudioFormat::UInt8:
    cuteStartAudioSink<std::uint8_t>(self, call, held);
    break;
  case QAudioFormat::Int16:
    cuteStartAudioSink<std::int16_t>(self, call, held);
    break;
  case QAudioFormat::Int32:
    cuteStartAudioSink<std::int32_t>(self, call, held);
    break;
  default:
    cuteStartAudioSink<float>(self, call, held);
    break;
  }
}

//  void QAudioSink::startABIImpl(QtAudioPrivate::AudioSinkCallback &&),
//  written by hand on 2026-12-06, for QAudioSink.startABIImpl: Qt's function
//  with its variant made of a functor of C++ around two functions of C that
//  Python hands over, and moved in, as the public template 'start(Callback
//  &&cb)' makes and moves it. Python keeps its own function, which is only
//  called through the functor.
//
//  The variant holds one of four functors, by the type of sample it takes.
//  'sampleFormat' says which: it is the number of the
//  QAudioFormat::SampleFormat of the sink, and any other number than those
//  of UInt8, Int16 and Int32 gives the functor of 'float', Qt's for Float,
//  which Qt then refuses as it refuses a functor that is not of the format
//  of the sink.
//
//  Qt calls the functor on its audio thread each time it wants sound: 'call'
//  gets 'key', where the samples to write begin and how many they are. Qt
//  keeps the functor until the sink stops, and Python its function as long:
//  'drop' is called with 'key' when the last copy of the functor goes, which
//  is before this returns where Qt does not start. The shared pointer counts
//  the copies, as C++ copies and moves a functor on its way in.
namespace {

template <typename Sample>
void cuteStartAudioSinkABI(
    QAudioSink *self,
    void (*call)(void *, void *, qsizetype),
    const std::shared_ptr<void> &held) {
  QtAudioPrivate::AudioSinkCallback callback(
      std::in_place_type<QtAudioPrivate::AudioSinkCallbackType<Sample>>,
      [call, held](QSpan<Sample> samples) {
        call(held.get(), samples.data(), samples.size());
      });
  self->startABIImpl(std::move(callback));
}

}  // namespace

extern "C" Q_DECL_EXPORT
void ritual_cute_audio_sink_start_abi(
    QAudioSink *self,
    void (*call)(void *, void *, qsizetype),
    void (*drop)(void *),
    void *key,
    int sampleFormat) {
  std::shared_ptr<void> held(key, drop);
  switch (sampleFormat) {
  case QAudioFormat::UInt8:
    cuteStartAudioSinkABI<std::uint8_t>(self, call, held);
    break;
  case QAudioFormat::Int16:
    cuteStartAudioSinkABI<std::int16_t>(self, call, held);
    break;
  case QAudioFormat::Int32:
    cuteStartAudioSinkABI<std::int32_t>(self, call, held);
    break;
  default:
    cuteStartAudioSinkABI<float>(self, call, held);
    break;
  }
}
