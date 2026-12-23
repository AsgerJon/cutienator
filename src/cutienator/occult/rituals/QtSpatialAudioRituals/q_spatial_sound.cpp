//  Written by dev_tooling.RitualGenerator from the records of
//  QtSpatialAudio/qspatialsound.h, Qt 6.12.0. Changes made here are lost,
//  save what the constructor does after Qt's own, written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtSpatialAudio/qspatialsound.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <functional>
#include <QtCore/qcoreevent.h>
#include <QtSpatialAudio/qaudioengine.h>

//  By hand on 2026-12-23 (the ledger's P251): what an engine plays goes on
//  using it by its address, its own removal included. So it goes first, where
//  a program asks to remove the engine, or what that is in.
namespace {
struct CuteBeforeRemoval final : QObject {
  std::function<void()> work;

  CuteBeforeRemoval(QObject *watched, QObject *user,
                    std::function<void()> given)
      : work(std::move(given)) {
    //  Qt takes a filter of the same thread alone.
    if (watched->thread() == thread())
      watched->installEventFilter(this);
    for (QObject *const end : {watched, user})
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

static QSpatialSound *cuteGoFirst(QSpatialSound *self, QAudioEngine *engine) {
  for (QObject *above = engine; above; above = above->parent())
    new CuteBeforeRemoval(above, self, [self] { delete self; });
  return self;
}

//  A QSpatialSound that Python can take functions over in. Every QSpatialSound
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSpatialSoundCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSpatialSoundCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpatialSoundCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpatialSoundCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpatialSoundCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpatialSoundCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpatialSoundCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSpatialSound : public QSpatialSound {
public:
  using QSpatialSound::QSpatialSound;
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
      CuteQSpatialSoundCall0 cuteCall = reinterpret_cast<CuteQSpatialSoundCall0>(taken[0]);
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
      CuteQSpatialSoundCall1 cuteCall = reinterpret_cast<CuteQSpatialSoundCall1>(taken[1]);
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
      CuteQSpatialSoundCall2 cuteCall = reinterpret_cast<CuteQSpatialSoundCall2>(taken[2]);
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
      CuteQSpatialSoundCall3 cuteCall = reinterpret_cast<CuteQSpatialSoundCall3>(taken[3]);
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
      CuteQSpatialSoundCall4 cuteCall = reinterpret_cast<CuteQSpatialSoundCall4>(taken[4]);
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
      CuteQSpatialSoundCall5 cuteCall = reinterpret_cast<CuteQSpatialSoundCall5>(taken[5]);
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
      CuteQSpatialSoundCall6 cuteCall = reinterpret_cast<CuteQSpatialSoundCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QSpatialSound::metaObject();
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
    return QSpatialSound::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSpatialSound::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QSpatialSound10metaObjectEv(
    const QSpatialSound *self) {
  return self->metaObject();
}

//  void *QSpatialSound::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QSpatialSound11qt_metacastEPKc(
    QSpatialSound *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSpatialSound::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QSpatialSound11qt_metacallEN11QMetaObject4CallEiPPv(
    QSpatialSound *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSpatialSound::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QSpatialSound2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSpatialSound::tr(s, c, n));
}

//  QSpatialSound::QSpatialSound(QAudioEngine *engine)
extern "C" Q_DECL_EXPORT
QSpatialSound *ritual_ZN13QSpatialSoundC1EP12QAudioEngine(
    QAudioEngine *engine) {
  return cuteGoFirst(new CuteQSpatialSound(engine), engine);
}

//  QSpatialSound::~QSpatialSound()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSoundD1Ev(QSpatialSound *self) {
  delete self;
}

//  void QSpatialSound::setSource(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound9setSourceERK4QUrl(
    QSpatialSound *self,
    const QUrl *url) {
  self->setSource(*url);
}

//  QUrl QSpatialSound::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK13QSpatialSound6sourceEv(const QSpatialSound *self) {
  return new QUrl(self->source());
}

//  int QSpatialSound::loops() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QSpatialSound5loopsEv(const QSpatialSound *self) {
  return self->loops();
}

//  void QSpatialSound::setLoops(int loops)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound8setLoopsEi(QSpatialSound *self, int loops) {
  self->setLoops(loops);
}

//  bool QSpatialSound::autoPlay() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QSpatialSound8autoPlayEv(const QSpatialSound *self) {
  return self->autoPlay();
}

//  void QSpatialSound::setAutoPlay(bool autoPlay)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound11setAutoPlayEb(
    QSpatialSound *self,
    bool autoPlay) {
  self->setAutoPlay(autoPlay);
}

//  void QSpatialSound::setPosition(QVector3D pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound11setPositionE9QVector3D(
    QSpatialSound *self,
    const QVector3D *pos) {
  self->setPosition(*pos);
}

//  QVector3D QSpatialSound::position() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK13QSpatialSound8positionEv(const QSpatialSound *self) {
  return new QVector3D(self->position());
}

//  void QSpatialSound::setRotation(const QQuaternion &q)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound11setRotationERK11QQuaternion(
    QSpatialSound *self,
    const QQuaternion *q) {
  self->setRotation(*q);
}

//  QQuaternion QSpatialSound::rotation() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK13QSpatialSound8rotationEv(
    const QSpatialSound *self) {
  return new QQuaternion(self->rotation());
}

//  void QSpatialSound::setVolume(float volume)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound9setVolumeEf(
    QSpatialSound *self,
    float volume) {
  self->setVolume(volume);
}

//  float QSpatialSound::volume() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QSpatialSound6volumeEv(const QSpatialSound *self) {
  return self->volume();
}

//  void QSpatialSound::setDistanceModel(DistanceModel model)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound16setDistanceModelENS_13DistanceModelE(
    QSpatialSound *self,
    QSpatialSound::DistanceModel model) {
  self->setDistanceModel(model);
}

//  DistanceModel QSpatialSound::distanceModel() const
extern "C" Q_DECL_EXPORT
QSpatialSound::DistanceModel ritual_ZNK13QSpatialSound13distanceModelEv(
    const QSpatialSound *self) {
  return self->distanceModel();
}

//  void QSpatialSound::setSize(float size)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound7setSizeEf(QSpatialSound *self, float size) {
  self->setSize(size);
}

//  float QSpatialSound::size() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QSpatialSound4sizeEv(const QSpatialSound *self) {
  return self->size();
}

//  void QSpatialSound::setDistanceCutoff(float cutoff)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound17setDistanceCutoffEf(
    QSpatialSound *self,
    float cutoff) {
  self->setDistanceCutoff(cutoff);
}

//  float QSpatialSound::distanceCutoff() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QSpatialSound14distanceCutoffEv(
    const QSpatialSound *self) {
  return self->distanceCutoff();
}

//  void QSpatialSound::setManualAttenuation(float attenuation)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound20setManualAttenuationEf(
    QSpatialSound *self,
    float attenuation) {
  self->setManualAttenuation(attenuation);
}

//  float QSpatialSound::manualAttenuation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QSpatialSound17manualAttenuationEv(
    const QSpatialSound *self) {
  return self->manualAttenuation();
}

//  void QSpatialSound::setOcclusionIntensity(float occlusion)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound21setOcclusionIntensityEf(
    QSpatialSound *self,
    float occlusion) {
  self->setOcclusionIntensity(occlusion);
}

//  float QSpatialSound::occlusionIntensity() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QSpatialSound18occlusionIntensityEv(
    const QSpatialSound *self) {
  return self->occlusionIntensity();
}

//  void QSpatialSound::setDirectivity(float alpha)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound14setDirectivityEf(
    QSpatialSound *self,
    float alpha) {
  self->setDirectivity(alpha);
}

//  float QSpatialSound::directivity() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QSpatialSound11directivityEv(const QSpatialSound *self) {
  return self->directivity();
}

//  void QSpatialSound::setDirectivityOrder(float alpha)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound19setDirectivityOrderEf(
    QSpatialSound *self,
    float alpha) {
  self->setDirectivityOrder(alpha);
}

//  float QSpatialSound::directivityOrder() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QSpatialSound16directivityOrderEv(
    const QSpatialSound *self) {
  return self->directivityOrder();
}

//  void QSpatialSound::setNearFieldGain(float gain)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound16setNearFieldGainEf(
    QSpatialSound *self,
    float gain) {
  self->setNearFieldGain(gain);
}

//  float QSpatialSound::nearFieldGain() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QSpatialSound13nearFieldGainEv(const QSpatialSound *self) {
  return self->nearFieldGain();
}

//  QAudioEngine *QSpatialSound::engine() const
extern "C" Q_DECL_EXPORT
QAudioEngine *ritual_ZNK13QSpatialSound6engineEv(const QSpatialSound *self) {
  return self->engine();
}

//  void QSpatialSound::sourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound13sourceChangedEv(QSpatialSound *self) {
  self->sourceChanged();
}

//  void QSpatialSound::loopsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound12loopsChangedEv(QSpatialSound *self) {
  self->loopsChanged();
}

//  void QSpatialSound::autoPlayChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound15autoPlayChangedEv(QSpatialSound *self) {
  self->autoPlayChanged();
}

//  void QSpatialSound::positionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound15positionChangedEv(QSpatialSound *self) {
  self->positionChanged();
}

//  void QSpatialSound::rotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound15rotationChangedEv(QSpatialSound *self) {
  self->rotationChanged();
}

//  void QSpatialSound::volumeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound13volumeChangedEv(QSpatialSound *self) {
  self->volumeChanged();
}

//  void QSpatialSound::distanceModelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound20distanceModelChangedEv(QSpatialSound *self) {
  self->distanceModelChanged();
}

//  void QSpatialSound::sizeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound11sizeChangedEv(QSpatialSound *self) {
  self->sizeChanged();
}

//  void QSpatialSound::distanceCutoffChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound21distanceCutoffChangedEv(QSpatialSound *self) {
  self->distanceCutoffChanged();
}

//  void QSpatialSound::manualAttenuationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound24manualAttenuationChangedEv(
    QSpatialSound *self) {
  self->manualAttenuationChanged();
}

//  void QSpatialSound::occlusionIntensityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound25occlusionIntensityChangedEv(
    QSpatialSound *self) {
  self->occlusionIntensityChanged();
}

//  void QSpatialSound::directivityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound18directivityChangedEv(QSpatialSound *self) {
  self->directivityChanged();
}

//  void QSpatialSound::directivityOrderChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound23directivityOrderChangedEv(
    QSpatialSound *self) {
  self->directivityOrderChanged();
}

//  void QSpatialSound::nearFieldGainChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound20nearFieldGainChangedEv(QSpatialSound *self) {
  self->nearFieldGainChanged();
}

//  void QSpatialSound::play()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound4playEv(QSpatialSound *self) {
  self->play();
}

//  void QSpatialSound::pause()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound5pauseEv(QSpatialSound *self) {
  self->pause();
}

//  void QSpatialSound::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpatialSound4stopEv(QSpatialSound *self) {
  self->stop();
}

//  a Python function taken by a CuteQSpatialSound, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSpatialSound(
    QSpatialSound *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSpatialSound *>(self)->take(key, call);
}

//  the method list moc wrote for QSpatialSound, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSpatialSound() {
  return &QSpatialSound::staticMetaObject;
}
