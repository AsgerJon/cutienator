//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlespritesequence_p.h
//  , Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlespritesequence_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuick3DParticleSpriteSequence may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DParticleSpriteSequence : QQuick3DParticleSpriteSequence {
  using QQuick3DParticleSpriteSequence::componentComplete;
  using QQuick3DParticleSpriteSequence::classBegin;
};

//  A QQuick3DParticleSpriteSequence that Python can take functions over in. Every QQuick3DParticleSpriteSequence
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuick3DParticleSpriteSequenceCall0)(const void *, int *);
typedef void (*CuteQQuick3DParticleSpriteSequenceCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DParticleSpriteSequenceCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DParticleSpriteSequenceCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DParticleSpriteSequenceCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DParticleSpriteSequenceCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DParticleSpriteSequenceCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DParticleSpriteSequenceCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DParticleSpriteSequenceCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DParticleSpriteSequence : public QQuick3DParticleSpriteSequence {
public:
  using QQuick3DParticleSpriteSequence::QQuick3DParticleSpriteSequence;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQuick3DParticleSpriteSequence::componentComplete()
  void componentComplete() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DParticleSpriteSequenceCall0 call = reinterpret_cast<CuteQQuick3DParticleSpriteSequenceCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DParticleSpriteSequence::componentComplete();
  }

  //  void QQuick3DParticleSpriteSequence::classBegin()
  void classBegin() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DParticleSpriteSequenceCall1 call = reinterpret_cast<CuteQQuick3DParticleSpriteSequenceCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DParticleSpriteSequence::classBegin();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuick3DParticleSpriteSequenceCall2 call = reinterpret_cast<CuteQQuick3DParticleSpriteSequenceCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuick3DParticleSpriteSequenceCall3 call = reinterpret_cast<CuteQQuick3DParticleSpriteSequenceCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuick3DParticleSpriteSequenceCall4 call = reinterpret_cast<CuteQQuick3DParticleSpriteSequenceCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuick3DParticleSpriteSequenceCall5 call = reinterpret_cast<CuteQQuick3DParticleSpriteSequenceCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuick3DParticleSpriteSequenceCall6 call = reinterpret_cast<CuteQQuick3DParticleSpriteSequenceCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuick3DParticleSpriteSequenceCall7 call = reinterpret_cast<CuteQQuick3DParticleSpriteSequenceCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuick3DParticleSpriteSequenceCall8 call = reinterpret_cast<CuteQQuick3DParticleSpriteSequenceCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DParticleSpriteSequence::metaObject();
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
    return QQuick3DParticleSpriteSequence::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DParticleSpriteSequence::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK30QQuick3DParticleSpriteSequence10metaObjectEv(
    const QQuick3DParticleSpriteSequence *self) {
  return self->metaObject();
}

//  void *QQuick3DParticleSpriteSequence::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN30QQuick3DParticleSpriteSequence11qt_metacastEPKc(
    QQuick3DParticleSpriteSequence *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DParticleSpriteSequence::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN30QQuick3DParticleSpriteSequence11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DParticleSpriteSequence *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DParticleSpriteSequence::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN30QQuick3DParticleSpriteSequence2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DParticleSpriteSequence::tr(s, c, n));
}

//  QQuick3DParticleSpriteSequence::QQuick3DParticleSpriteSequence(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QQuick3DParticleSpriteSequence *ritual_ZN30QQuick3DParticleSpriteSequenceC1EP7QObject(
    QObject *parent) {
  return new CuteQQuick3DParticleSpriteSequence(parent);
}

//  QQuick3DParticleSpriteSequence::~QQuick3DParticleSpriteSequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequenceD1Ev(
    QQuick3DParticleSpriteSequence *self) {
  delete self;
}

//  int QQuick3DParticleSpriteSequence::frameCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK30QQuick3DParticleSpriteSequence10frameCountEv(
    const QQuick3DParticleSpriteSequence *self) {
  return self->frameCount();
}

//  int QQuick3DParticleSpriteSequence::frameIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK30QQuick3DParticleSpriteSequence10frameIndexEv(
    const QQuick3DParticleSpriteSequence *self) {
  return self->frameIndex();
}

//  bool QQuick3DParticleSpriteSequence::interpolate() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QQuick3DParticleSpriteSequence11interpolateEv(
    const QQuick3DParticleSpriteSequence *self) {
  return self->interpolate();
}

//  int QQuick3DParticleSpriteSequence::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK30QQuick3DParticleSpriteSequence8durationEv(
    const QQuick3DParticleSpriteSequence *self) {
  return self->duration();
}

//  int QQuick3DParticleSpriteSequence::durationVariation() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK30QQuick3DParticleSpriteSequence17durationVariationEv(
    const QQuick3DParticleSpriteSequence *self) {
  return self->durationVariation();
}

//  bool QQuick3DParticleSpriteSequence::randomStart() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QQuick3DParticleSpriteSequence11randomStartEv(
    const QQuick3DParticleSpriteSequence *self) {
  return self->randomStart();
}

//  AnimationDirection QQuick3DParticleSpriteSequence::animationDirection()
//      const
extern "C" Q_DECL_EXPORT
QQuick3DParticleSpriteSequence::AnimationDirection ritual_ZNK30QQuick3DParticleSpriteSequence18animationDirectionEv(
    const QQuick3DParticleSpriteSequence *self) {
  return self->animationDirection();
}

//  void QQuick3DParticleSpriteSequence::setFrameCount(int frameCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence13setFrameCountEi(
    QQuick3DParticleSpriteSequence *self,
    int frameCount) {
  self->setFrameCount(frameCount);
}

//  void QQuick3DParticleSpriteSequence::setFrameIndex(int frameIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence13setFrameIndexEi(
    QQuick3DParticleSpriteSequence *self,
    int frameIndex) {
  self->setFrameIndex(frameIndex);
}

//  void QQuick3DParticleSpriteSequence::setInterpolate(bool interpolate)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence14setInterpolateEb(
    QQuick3DParticleSpriteSequence *self,
    bool interpolate) {
  self->setInterpolate(interpolate);
}

//  void QQuick3DParticleSpriteSequence::setDuration(int duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence11setDurationEi(
    QQuick3DParticleSpriteSequence *self,
    int duration) {
  self->setDuration(duration);
}

//  void QQuick3DParticleSpriteSequence::setDurationVariation(int
//      durationVariation)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence20setDurationVariationEi(
    QQuick3DParticleSpriteSequence *self,
    int durationVariation) {
  self->setDurationVariation(durationVariation);
}

//  void QQuick3DParticleSpriteSequence::setRandomStart(bool randomStart)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence14setRandomStartEb(
    QQuick3DParticleSpriteSequence *self,
    bool randomStart) {
  self->setRandomStart(randomStart);
}

//  void QQuick3DParticleSpriteSequence::setAnimationDirection(QQuick3DPartic
//      leSpriteSequence::AnimationDirection animationDirection)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence21setAnimationDirectionENS_18AnimationDirectionE(
    QQuick3DParticleSpriteSequence *self,
    QQuick3DParticleSpriteSequence::AnimationDirection animationDirection) {
  self->setAnimationDirection(animationDirection);
}

//  void QQuick3DParticleSpriteSequence::frameCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence17frameCountChangedEv(
    QQuick3DParticleSpriteSequence *self) {
  self->frameCountChanged();
}

//  void QQuick3DParticleSpriteSequence::frameIndexChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence17frameIndexChangedEv(
    QQuick3DParticleSpriteSequence *self) {
  self->frameIndexChanged();
}

//  void QQuick3DParticleSpriteSequence::interpolateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence18interpolateChangedEv(
    QQuick3DParticleSpriteSequence *self) {
  self->interpolateChanged();
}

//  void QQuick3DParticleSpriteSequence::durationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence15durationChangedEv(
    QQuick3DParticleSpriteSequence *self) {
  self->durationChanged();
}

//  void QQuick3DParticleSpriteSequence::durationVariationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence24durationVariationChangedEv(
    QQuick3DParticleSpriteSequence *self) {
  self->durationVariationChanged();
}

//  void QQuick3DParticleSpriteSequence::randomStartChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence18randomStartChangedEv(
    QQuick3DParticleSpriteSequence *self) {
  self->randomStartChanged();
}

//  void QQuick3DParticleSpriteSequence::animationDirectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence25animationDirectionChangedEv(
    QQuick3DParticleSpriteSequence *self) {
  self->animationDirectionChanged();
}

//  void QQuick3DParticleSpriteSequence::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence17componentCompleteEv(
    QQuick3DParticleSpriteSequence *self) {
  self->componentComplete();
}

//  void QQuick3DParticleSpriteSequence::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence10classBeginEv(
    QQuick3DParticleSpriteSequence *self) {
  self->classBegin();
}

//  void QQuick3DParticleSpriteSequence::markNodesDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteSequence14markNodesDirtyEv(
    QQuick3DParticleSpriteSequence *self) {
  self->markNodesDirty();
}

//  float QQuick3DParticleSpriteSequence::firstFrame(int index, bool
//      singleFrame)
extern "C" Q_DECL_EXPORT
float ritual_ZN30QQuick3DParticleSpriteSequence10firstFrameEib(
    QQuick3DParticleSpriteSequence *self,
    int index,
    bool singleFrame) {
  return self->firstFrame(index, singleFrame);
}

//  QQuick3DParticleSpriteSequence as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QQuick3DParticleSpriteSequence_QQmlParserStatus(
    QQuick3DParticleSpriteSequence *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQQuick3DParticleSpriteSequence, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DParticleSpriteSequence(
    QQuick3DParticleSpriteSequence *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DParticleSpriteSequence *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DParticleSpriteSequence, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DParticleSpriteSequence() {
  return &QQuick3DParticleSpriteSequence::staticMetaObject;
}

//  void QQuick3DParticleSpriteSequence::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN30QQuick3DParticleSpriteSequence17componentCompleteEv(
    QQuick3DParticleSpriteSequence *self) {
  static_cast<OwnQQuick3DParticleSpriteSequence *>(self)->OwnQQuick3DParticleSpriteSequence::componentComplete();
}

//  void QQuick3DParticleSpriteSequence::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN30QQuick3DParticleSpriteSequence10classBeginEv(
    QQuick3DParticleSpriteSequence *self) {
  static_cast<OwnQQuick3DParticleSpriteSequence *>(self)->OwnQQuick3DParticleSpriteSequence::classBegin();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuick3DParticleSpriteParticle *
//      QQuick3DParticleSpriteSequence::m_parentParticle
extern "C" Q_DECL_EXPORT
QQuick3DParticleSpriteParticle *ritual_get_30QQuick3DParticleSpriteSequence16m_parentParticle(
    QQuick3DParticleSpriteSequence *self) {
  return self->m_parentParticle;
}

//  writes the data member QQuick3DParticleSpriteParticle *
//      QQuick3DParticleSpriteSequence::m_parentParticle
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteSequence16m_parentParticle(
    QQuick3DParticleSpriteSequence *self,
    QQuick3DParticleSpriteParticle *value) {
  self->m_parentParticle = value;
}

//  reads the data member int QQuick3DParticleSpriteSequence::m_frameCount
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuick3DParticleSpriteSequence12m_frameCount(
    QQuick3DParticleSpriteSequence *self) {
  return self->m_frameCount;
}

//  writes the data member int QQuick3DParticleSpriteSequence::m_frameCount
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteSequence12m_frameCount(
    QQuick3DParticleSpriteSequence *self,
    int value) {
  self->m_frameCount = value;
}

//  reads the data member int QQuick3DParticleSpriteSequence::m_frameIndex
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuick3DParticleSpriteSequence12m_frameIndex(
    QQuick3DParticleSpriteSequence *self) {
  return self->m_frameIndex;
}

//  writes the data member int QQuick3DParticleSpriteSequence::m_frameIndex
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteSequence12m_frameIndex(
    QQuick3DParticleSpriteSequence *self,
    int value) {
  self->m_frameIndex = value;
}

//  reads the data member bool QQuick3DParticleSpriteSequence::m_interpolate
extern "C" Q_DECL_EXPORT
bool ritual_get_30QQuick3DParticleSpriteSequence13m_interpolate(
    QQuick3DParticleSpriteSequence *self) {
  return self->m_interpolate;
}

//  writes the data member bool QQuick3DParticleSpriteSequence::m_interpolate
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteSequence13m_interpolate(
    QQuick3DParticleSpriteSequence *self,
    bool value) {
  self->m_interpolate = value;
}

//  reads the data member int QQuick3DParticleSpriteSequence::m_duration
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuick3DParticleSpriteSequence10m_duration(
    QQuick3DParticleSpriteSequence *self) {
  return self->m_duration;
}

//  writes the data member int QQuick3DParticleSpriteSequence::m_duration
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteSequence10m_duration(
    QQuick3DParticleSpriteSequence *self,
    int value) {
  self->m_duration = value;
}

//  reads the data member int
//      QQuick3DParticleSpriteSequence::m_durationVariation
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuick3DParticleSpriteSequence19m_durationVariation(
    QQuick3DParticleSpriteSequence *self) {
  return self->m_durationVariation;
}

//  writes the data member int
//      QQuick3DParticleSpriteSequence::m_durationVariation
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteSequence19m_durationVariation(
    QQuick3DParticleSpriteSequence *self,
    int value) {
  self->m_durationVariation = value;
}

//  reads the data member bool QQuick3DParticleSpriteSequence::m_randomStart
extern "C" Q_DECL_EXPORT
bool ritual_get_30QQuick3DParticleSpriteSequence13m_randomStart(
    QQuick3DParticleSpriteSequence *self) {
  return self->m_randomStart;
}

//  writes the data member bool QQuick3DParticleSpriteSequence::m_randomStart
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteSequence13m_randomStart(
    QQuick3DParticleSpriteSequence *self,
    bool value) {
  self->m_randomStart = value;
}

//  reads the data member AnimationDirection
//      QQuick3DParticleSpriteSequence::m_animationDirection
extern "C" Q_DECL_EXPORT
QQuick3DParticleSpriteSequence::AnimationDirection ritual_get_30QQuick3DParticleSpriteSequence20m_animationDirection(
    QQuick3DParticleSpriteSequence *self) {
  return self->m_animationDirection;
}

//  writes the data member AnimationDirection
//      QQuick3DParticleSpriteSequence::m_animationDirection
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteSequence20m_animationDirection(
    QQuick3DParticleSpriteSequence *self,
    QQuick3DParticleSpriteSequence::AnimationDirection value) {
  self->m_animationDirection = value;
}
