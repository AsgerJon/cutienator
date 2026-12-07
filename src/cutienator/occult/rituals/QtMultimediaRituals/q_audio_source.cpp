//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qaudiosource.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_audio_source_start, for
//  QAudioSource.startImpl, with the three lines bringing in QSpan, the sized
//  numbers of C++ and std::shared_ptr for it.
//  Edited by hand on 2026-12-06: ritual_cute_audio_source_start_abi, for
//  QAudioSource.startABIImpl, with the line bringing in std::variant for it.
#include <QtMultimedia/qaudiosource.h>
#include <QtCore/qstring.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtMultimedia/qaudiodevice.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qspan.h>
#include <cstdint>
#include <cstring>
#include <memory>
#include <variant>

//  A QAudioSource that Python can take functions over in. Every QAudioSource
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAudioSourceCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAudioSourceCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioSourceCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioSourceCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioSourceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioSourceCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioSourceCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAudioSource : public QAudioSource {
public:
  using QAudioSource::QAudioSource;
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
      CuteQAudioSourceCall0 call = reinterpret_cast<CuteQAudioSourceCall0>(taken[0]);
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
      CuteQAudioSourceCall1 call = reinterpret_cast<CuteQAudioSourceCall1>(taken[1]);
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
      CuteQAudioSourceCall2 call = reinterpret_cast<CuteQAudioSourceCall2>(taken[2]);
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
      CuteQAudioSourceCall3 call = reinterpret_cast<CuteQAudioSourceCall3>(taken[3]);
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
      CuteQAudioSourceCall4 call = reinterpret_cast<CuteQAudioSourceCall4>(taken[4]);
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
      CuteQAudioSourceCall5 call = reinterpret_cast<CuteQAudioSourceCall5>(taken[5]);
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
      CuteQAudioSourceCall6 call = reinterpret_cast<CuteQAudioSourceCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QAudioSource::metaObject();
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
    return QAudioSource::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAudioSource::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QAudioSource10metaObjectEv(
    const QAudioSource *self) {
  return self->metaObject();
}

//  void *QAudioSource::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QAudioSource11qt_metacastEPKc(
    QAudioSource *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAudioSource::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QAudioSource11qt_metacallEN11QMetaObject4CallEiPPv(
    QAudioSource *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAudioSource::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QAudioSource2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAudioSource::tr(s, c, n));
}

//  QAudioSource::QAudioSource(const QAudioFormat &format, QObject *parent)
extern "C" Q_DECL_EXPORT
QAudioSource *ritual_ZN12QAudioSourceC1ERK12QAudioFormatP7QObject(
    const QAudioFormat *format,
    QObject *parent) {
  return new CuteQAudioSource(*format, parent);
}

//  QAudioSource::QAudioSource(const QAudioDevice &audioDeviceInfo, const
//      QAudioFormat &format, QObject *parent)
extern "C" Q_DECL_EXPORT
QAudioSource *ritual_ZN12QAudioSourceC1ERK12QAudioDeviceRK12QAudioFormatP7QObject(
    const QAudioDevice *audioDeviceInfo,
    const QAudioFormat *format,
    QObject *parent) {
  return new CuteQAudioSource(*audioDeviceInfo, *format, parent);
}

//  QAudioSource::~QAudioSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSourceD1Ev(QAudioSource *self) {
  delete self;
}

//  bool QAudioSource::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QAudioSource6isNullEv(const QAudioSource *self) {
  return self->isNull();
}

//  QAudioFormat QAudioSource::format() const
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_ZNK12QAudioSource6formatEv(const QAudioSource *self) {
  return new QAudioFormat(self->format());
}

//  void QAudioSource::start(QIODevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource5startEP9QIODevice(
    QAudioSource *self,
    QIODevice *device) {
  self->start(device);
}

//  QIODevice *QAudioSource::start()
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZN12QAudioSource5startEv(QAudioSource *self) {
  return self->start();
}

//  void QAudioSource::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource4stopEv(QAudioSource *self) {
  self->stop();
}

//  void QAudioSource::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource5resetEv(QAudioSource *self) {
  self->reset();
}

//  void QAudioSource::suspend()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource7suspendEv(QAudioSource *self) {
  self->suspend();
}

//  void QAudioSource::resume()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource6resumeEv(QAudioSource *self) {
  self->resume();
}

//  void QAudioSource::setBufferSize(qsizetype bytes)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource13setBufferSizeEx(
    QAudioSource *self,
    qsizetype bytes) {
  self->setBufferSize(bytes);
}

//  qsizetype QAudioSource::bufferSize() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK12QAudioSource10bufferSizeEv(const QAudioSource *self) {
  return self->bufferSize();
}

//  void QAudioSource::setBufferFrameCount(qsizetype frames)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource19setBufferFrameCountEx(
    QAudioSource *self,
    qsizetype frames) {
  self->setBufferFrameCount(frames);
}

//  qsizetype QAudioSource::bufferFrameCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK12QAudioSource16bufferFrameCountEv(
    const QAudioSource *self) {
  return self->bufferFrameCount();
}

//  void QAudioSource::setNativePeriodFrameCount(qsizetype frameCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource25setNativePeriodFrameCountEx(
    QAudioSource *self,
    qsizetype frameCount) {
  self->setNativePeriodFrameCount(frameCount);
}

//  qsizetype QAudioSource::nativePeriodFrameCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK12QAudioSource22nativePeriodFrameCountEv(
    const QAudioSource *self) {
  return self->nativePeriodFrameCount();
}

//  qsizetype QAudioSource::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK12QAudioSource14bytesAvailableEv(
    const QAudioSource *self) {
  return self->bytesAvailable();
}

//  qsizetype QAudioSource::framesAvailable() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK12QAudioSource15framesAvailableEv(
    const QAudioSource *self) {
  return self->framesAvailable();
}

//  void QAudioSource::setVolume(qreal volume)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource9setVolumeEd(QAudioSource *self, qreal volume) {
  self->setVolume(volume);
}

//  qreal QAudioSource::volume() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QAudioSource6volumeEv(const QAudioSource *self) {
  return self->volume();
}

//  qint64 QAudioSource::processedUSecs() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QAudioSource14processedUSecsEv(const QAudioSource *self) {
  return self->processedUSecs();
}

//  qint64 QAudioSource::elapsedUSecs() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QAudioSource12elapsedUSecsEv(const QAudioSource *self) {
  return self->elapsedUSecs();
}

//  QtAudio::Error QAudioSource::error() const
extern "C" Q_DECL_EXPORT
QtAudio::Error ritual_ZNK12QAudioSource5errorEv(const QAudioSource *self) {
  return self->error();
}

//  QtAudio::State QAudioSource::state() const
extern "C" Q_DECL_EXPORT
QtAudio::State ritual_ZNK12QAudioSource5stateEv(const QAudioSource *self) {
  return self->state();
}

#if !(defined(Q_QDOC))
//  void QAudioSource::stateChanged(QAudio::State state)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource12stateChangedEN6QAudio5StateE(
    QAudioSource *self,
    QAudio::State state) {
  self->stateChanged(state);
}
#endif  // !(defined(Q_QDOC))

//  void QAudioSource::startABIImpl(QtAudioPrivate::AudioSourceCallback &&a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioSource12startABIImplEOSt7variantIJSt8functionIFv5QSpanIKfLm18446744073709551615EEEES1_IFvS2_IKhLm18446744073709551615EEEES1_IFvS2_IKsLm18446744073709551615EEEES1_IFvS2_IKiLm18446744073709551615EEEEEE(
    QAudioSource *self,
    QtAudioPrivate::AudioSourceCallback *a0) {
  self->startABIImpl(std::move(*a0));
}

//  a Python function taken by a CuteQAudioSource, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAudioSource(
    QAudioSource *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAudioSource *>(self)->take(key, call);
}

//  the method list moc wrote for QAudioSource, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAudioSource() {
  return &QAudioSource::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPlatformAudioSource * QAudioSource::d
extern "C" Q_DECL_EXPORT
QPlatformAudioSource *ritual_get_12QAudioSource1d(QAudioSource *self) {
  return self->d;
}

//  writes the data member QPlatformAudioSource * QAudioSource::d
extern "C" Q_DECL_EXPORT
void ritual_set_12QAudioSource1d(
    QAudioSource *self,
    QPlatformAudioSource *value) {
  self->d = value;
}

//  QAudioSource::startImpl<T>(callback), written by hand on 2026-12-06,
//  for QAudioSource.startImpl: Qt's template with a functor of C++ around
//  two functions of C that Python hands over.
//
//  Qt writes the template in its .cpp alone and its library offers it
//  under no name on every system, so it is reached as Qt's own code
//  reaches it: by the public template 'start(Callback &&cb)', which makes
//  Qt's variant of the functor and hands it to 'startABIImpl', and that
//  to 'startImpl'. The type of sample the functor takes says which of the
//  four alternatives of the variant it is; 'sampleFormat' is the number
//  of the QAudioFormat::SampleFormat of the source, and any other number
//  than those of UInt8, Int16 and Int32 gives the functor of 'float',
//  Qt's for Float.
//
//  Qt calls the functor on its audio thread each time it has sound:
//  'call' gets 'key', where the samples begin, which it only reads, and
//  how many they are. Qt keeps the functor until the source stops, and
//  Python its function as long: 'drop' is called with 'key' when the last
//  copy of the functor goes, which is before this returns where Qt does
//  not start. The shared pointer counts the copies, as C++ copies and
//  moves a functor on its way in.
namespace {

template <typename Sample>
void cuteStartAudioSource(
    QAudioSource *self,
    void (*call)(void *, const void *, qsizetype),
    const std::shared_ptr<void> &held) {
  self->start([call, held](QSpan<const Sample> samples) {
    call(held.get(), samples.data(), samples.size());
  });
}

}  // namespace

extern "C" Q_DECL_EXPORT
void ritual_cute_audio_source_start(
    QAudioSource *self,
    void (*call)(void *, const void *, qsizetype),
    void (*drop)(void *),
    void *key,
    int sampleFormat) {
  std::shared_ptr<void> held(key, drop);
  switch (sampleFormat) {
  case QAudioFormat::UInt8:
    cuteStartAudioSource<std::uint8_t>(self, call, held);
    break;
  case QAudioFormat::Int16:
    cuteStartAudioSource<std::int16_t>(self, call, held);
    break;
  case QAudioFormat::Int32:
    cuteStartAudioSource<std::int32_t>(self, call, held);
    break;
  default:
    cuteStartAudioSource<float>(self, call, held);
    break;
  }
}

//  void QAudioSource::startABIImpl(QtAudioPrivate::AudioSourceCallback &&),
//  written by hand on 2026-12-06, for QAudioSource.startABIImpl: Qt's
//  function with its variant made of a functor of C++ around two functions
//  of C that Python hands over, and moved in, as the public template
//  'start(Callback &&cb)' makes and moves it. Python keeps its own function,
//  which is only called through the functor.
//
//  The variant holds one of four functors, by the type of sample it takes.
//  'sampleFormat' says which: it is the number of the
//  QAudioFormat::SampleFormat of the source, and any other number than those
//  of UInt8, Int16 and Int32 gives the functor of 'float', Qt's for Float,
//  which Qt then refuses as it refuses a functor that is not of the format
//  of the source.
//
//  Qt calls the functor on its audio thread each time it has sound: 'call'
//  gets 'key', where the samples begin, which it only reads, and how many
//  they are. Qt keeps the functor until the source stops, and Python its
//  function as long: 'drop' is called with 'key' when the last copy of the
//  functor goes, which is before this returns where Qt does not start. The
//  shared pointer counts the copies, as C++ copies and moves a functor on
//  its way in.
namespace {

template <typename Sample>
void cuteStartAudioSourceABI(
    QAudioSource *self,
    void (*call)(void *, const void *, qsizetype),
    const std::shared_ptr<void> &held) {
  QtAudioPrivate::AudioSourceCallback callback(
      std::in_place_type<QtAudioPrivate::AudioSourceCallbackType<Sample>>,
      [call, held](QSpan<const Sample> samples) {
        call(held.get(), samples.data(), samples.size());
      });
  self->startABIImpl(std::move(callback));
}

}  // namespace

extern "C" Q_DECL_EXPORT
void ritual_cute_audio_source_start_abi(
    QAudioSource *self,
    void (*call)(void *, const void *, qsizetype),
    void (*drop)(void *),
    void *key,
    int sampleFormat) {
  std::shared_ptr<void> held(key, drop);
  switch (sampleFormat) {
  case QAudioFormat::UInt8:
    cuteStartAudioSourceABI<std::uint8_t>(self, call, held);
    break;
  case QAudioFormat::Int16:
    cuteStartAudioSourceABI<std::int16_t>(self, call, held);
    break;
  case QAudioFormat::Int32:
    cuteStartAudioSourceABI<std::int32_t>(self, call, held);
    break;
  default:
    cuteStartAudioSourceABI<float>(self, call, held);
    break;
  }
}
