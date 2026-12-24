//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qsoundeffect.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQSoundEffect', 'CutePlacedQSoundEffect',
//  'ritual_cute_placed_size_QSoundEffect', 'ritual_cute_place_QSoundEffect',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtMultimedia/qsoundeffect.h>
#include <QtCore/qstring.h>
#include <QtMultimedia/qaudiodevice.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QSoundEffect that Python can take functions over in. Every QSoundEffect
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSoundEffectCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSoundEffectCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSoundEffectCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSoundEffectCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSoundEffectCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSoundEffectCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSoundEffectCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSoundEffect : public QSoundEffect {
public:
  using QSoundEffect::QSoundEffect;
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
      CuteQSoundEffectCall0 cuteCall = reinterpret_cast<CuteQSoundEffectCall0>(taken[0]);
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
      CuteQSoundEffectCall1 cuteCall = reinterpret_cast<CuteQSoundEffectCall1>(taken[1]);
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
      CuteQSoundEffectCall2 cuteCall = reinterpret_cast<CuteQSoundEffectCall2>(taken[2]);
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
      CuteQSoundEffectCall3 cuteCall = reinterpret_cast<CuteQSoundEffectCall3>(taken[3]);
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
      CuteQSoundEffectCall4 cuteCall = reinterpret_cast<CuteQSoundEffectCall4>(taken[4]);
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
      CuteQSoundEffectCall5 cuteCall = reinterpret_cast<CuteQSoundEffectCall5>(taken[5]);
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
      CuteQSoundEffectCall6 cuteCall = reinterpret_cast<CuteQSoundEffectCall6>(taken[6]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QSoundEffect::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QSoundEffect::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSoundEffect::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QSoundEffect10metaObjectEv(
    const QSoundEffect *self) {
  return self->metaObject();
}

//  void *QSoundEffect::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QSoundEffect11qt_metacastEPKc(
    QSoundEffect *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSoundEffect::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QSoundEffect11qt_metacallEN11QMetaObject4CallEiPPv(
    QSoundEffect *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSoundEffect::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QSoundEffect2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSoundEffect::tr(s, c, n));
}

//  QSoundEffect::QSoundEffect(QObject *parent)
extern "C" Q_DECL_EXPORT
QSoundEffect *ritual_ZN12QSoundEffectC1EP7QObject(QObject *parent) {
  return new CuteQSoundEffect(parent);
}

//  QSoundEffect::QSoundEffect(const QAudioDevice &audioDevice, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QSoundEffect *ritual_ZN12QSoundEffectC1ERK12QAudioDeviceP7QObject(
    const QAudioDevice *audioDevice,
    QObject *parent) {
  return new CuteQSoundEffect(*audioDevice, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQSoundEffect final : public CuteQSoundEffect {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQSoundEffect(CuteEnd end)
      : CuteQSoundEffect(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQSoundEffect() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QSoundEffect(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQSoundEffect));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QSoundEffect *ritual_cute_place_QSoundEffect(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQSoundEffect(
      reinterpret_cast<CutePlacedQSoundEffect::CuteEnd>(end));
}

//  QSoundEffect::~QSoundEffect()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffectD1Ev(QSoundEffect *self) {
  delete self;
}

//  QStringList QSoundEffect::supportedMimeTypes()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN12QSoundEffect18supportedMimeTypesEv() {
  return new QList<QString>(QSoundEffect::supportedMimeTypes());
}

//  QUrl QSoundEffect::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK12QSoundEffect6sourceEv(const QSoundEffect *self) {
  return new QUrl(self->source());
}

//  void QSoundEffect::setSource(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect9setSourceERK4QUrl(
    QSoundEffect *self,
    const QUrl *url) {
  self->setSource(*url);
}

//  int QSoundEffect::loopCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QSoundEffect9loopCountEv(const QSoundEffect *self) {
  return self->loopCount();
}

//  int QSoundEffect::loopsRemaining() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QSoundEffect14loopsRemainingEv(const QSoundEffect *self) {
  return self->loopsRemaining();
}

//  void QSoundEffect::setLoopCount(int loopCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect12setLoopCountEi(
    QSoundEffect *self,
    int loopCount) {
  self->setLoopCount(loopCount);
}

//  QAudioDevice QSoundEffect::audioDevice()
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZN12QSoundEffect11audioDeviceEv(QSoundEffect *self) {
  return new QAudioDevice(self->audioDevice());
}

//  void QSoundEffect::setAudioDevice(const QAudioDevice &device)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect14setAudioDeviceERK12QAudioDevice(
    QSoundEffect *self,
    const QAudioDevice *device) {
  self->setAudioDevice(*device);
}

//  float QSoundEffect::volume() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK12QSoundEffect6volumeEv(const QSoundEffect *self) {
  return self->volume();
}

//  void QSoundEffect::setVolume(float volume)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect9setVolumeEf(QSoundEffect *self, float volume) {
  self->setVolume(volume);
}

//  bool QSoundEffect::isMuted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSoundEffect7isMutedEv(const QSoundEffect *self) {
  return self->isMuted();
}

//  void QSoundEffect::setMuted(bool muted)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect8setMutedEb(QSoundEffect *self, bool muted) {
  self->setMuted(muted);
}

//  bool QSoundEffect::isLoaded() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSoundEffect8isLoadedEv(const QSoundEffect *self) {
  return self->isLoaded();
}

//  bool QSoundEffect::isPlaying() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSoundEffect9isPlayingEv(const QSoundEffect *self) {
  return self->isPlaying();
}

//  Status QSoundEffect::status() const
extern "C" Q_DECL_EXPORT
QSoundEffect::Status ritual_ZNK12QSoundEffect6statusEv(
    const QSoundEffect *self) {
  return self->status();
}

//  void QSoundEffect::sourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect13sourceChangedEv(QSoundEffect *self) {
  self->sourceChanged();
}

//  void QSoundEffect::loopCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect16loopCountChangedEv(QSoundEffect *self) {
  self->loopCountChanged();
}

//  void QSoundEffect::loopsRemainingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect21loopsRemainingChangedEv(QSoundEffect *self) {
  self->loopsRemainingChanged();
}

//  void QSoundEffect::volumeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect13volumeChangedEv(QSoundEffect *self) {
  self->volumeChanged();
}

//  void QSoundEffect::mutedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect12mutedChangedEv(QSoundEffect *self) {
  self->mutedChanged();
}

//  void QSoundEffect::loadedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect13loadedChangedEv(QSoundEffect *self) {
  self->loadedChanged();
}

//  void QSoundEffect::playingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect14playingChangedEv(QSoundEffect *self) {
  self->playingChanged();
}

//  void QSoundEffect::statusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect13statusChangedEv(QSoundEffect *self) {
  self->statusChanged();
}

//  void QSoundEffect::audioDeviceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect18audioDeviceChangedEv(QSoundEffect *self) {
  self->audioDeviceChanged();
}

//  void QSoundEffect::play()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect4playEv(QSoundEffect *self) {
  self->play();
}

//  void QSoundEffect::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSoundEffect4stopEv(QSoundEffect *self) {
  self->stop();
}

//  a Python function taken by a CuteQSoundEffect, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSoundEffect(
    QSoundEffect *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSoundEffect *>(self)->take(key, call);
}

//  the method list moc wrote for QSoundEffect, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSoundEffect() {
  return &QSoundEffect::staticMetaObject;
}
