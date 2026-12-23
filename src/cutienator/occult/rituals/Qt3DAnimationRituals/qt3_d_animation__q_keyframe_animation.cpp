//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qkeyframeanimation.h, Qt 6.12.0. Changes made here are
//  lost, save what 'setTarget', 'setKeyframes' and 'addKeyframe' do after
//  Qt's own, written by hand on 2026-12-23, and the look at some properties
//  ('cuteChecked'), written by hand on 2026-12-23, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <Qt3DAnimation/qkeyframeanimation.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(easingcurve)
#include <QtCore/qeasingcurve.h>
#endif
#include <QtCore/QList>
#include <Qt3DCore/Qt3DCore>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  By hand on 2026-12-23 (the ledger's P251): Qt reads through the address of
//  a keyframe that is gone. With one less than it has positions, an animation
//  leaves its target as it is.
static void cuteFollowKeyframe(Qt3DAnimation::QKeyframeAnimation *self,
                               Qt3DCore::QTransform *keyframe) {
  if (keyframe)
    QObject::connect(
        keyframe, &QObject::destroyed, self,
        [self, keyframe] { self->removeKeyframe(keyframe); },
        Qt::DirectConnection);
}

//  A Qt3DAnimation::QKeyframeAnimation that Python can take functions over in. Every Qt3DAnimation::QKeyframeAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QKeyframeAnimationCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QKeyframeAnimationCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QKeyframeAnimationCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QKeyframeAnimationCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QKeyframeAnimationCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QKeyframeAnimationCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QKeyframeAnimationCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DAnimation_QKeyframeAnimation : public Qt3DAnimation::QKeyframeAnimation {
public:
  using Qt3DAnimation::QKeyframeAnimation::QKeyframeAnimation;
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
      CuteQt3DAnimation_QKeyframeAnimationCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QKeyframeAnimationCall0>(taken[0]);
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
      CuteQt3DAnimation_QKeyframeAnimationCall1 cuteCall = reinterpret_cast<CuteQt3DAnimation_QKeyframeAnimationCall1>(taken[1]);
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
      CuteQt3DAnimation_QKeyframeAnimationCall2 cuteCall = reinterpret_cast<CuteQt3DAnimation_QKeyframeAnimationCall2>(taken[2]);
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
      CuteQt3DAnimation_QKeyframeAnimationCall3 cuteCall = reinterpret_cast<CuteQt3DAnimation_QKeyframeAnimationCall3>(taken[3]);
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
      CuteQt3DAnimation_QKeyframeAnimationCall4 cuteCall = reinterpret_cast<CuteQt3DAnimation_QKeyframeAnimationCall4>(taken[4]);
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
      CuteQt3DAnimation_QKeyframeAnimationCall5 cuteCall = reinterpret_cast<CuteQt3DAnimation_QKeyframeAnimationCall5>(taken[5]);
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
      CuteQt3DAnimation_QKeyframeAnimationCall6 cuteCall = reinterpret_cast<CuteQt3DAnimation_QKeyframeAnimationCall6>(taken[6]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : Qt3DAnimation::QKeyframeAnimation::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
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
    return Qt3DAnimation::QKeyframeAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DAnimation::QKeyframeAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13Qt3DAnimation18QKeyframeAnimation10metaObjectEv(
    const Qt3DAnimation::QKeyframeAnimation *self) {
  return self->metaObject();
}

//  void *Qt3DAnimation::QKeyframeAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13Qt3DAnimation18QKeyframeAnimation11qt_metacastEPKc(
    Qt3DAnimation::QKeyframeAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DAnimation::QKeyframeAnimation::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13Qt3DAnimation18QKeyframeAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DAnimation::QKeyframeAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DAnimation::QKeyframeAnimation::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13Qt3DAnimation18QKeyframeAnimation2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DAnimation::QKeyframeAnimation::tr(s, c, n));
}

//  Qt3DAnimation::QKeyframeAnimation::QKeyframeAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyframeAnimation *ritual_ZN13Qt3DAnimation18QKeyframeAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DAnimation_QKeyframeAnimation(parent);
}

//  QList<float> Qt3DAnimation::QKeyframeAnimation::framePositions() const
extern "C" Q_DECL_EXPORT
QList<float> *ritual_ZNK13Qt3DAnimation18QKeyframeAnimation14framePositionsEv(
    const Qt3DAnimation::QKeyframeAnimation *self) {
  return new QList<float>(self->framePositions());
}

//  QList<Qt3DCore::QTransform *>
//      Qt3DAnimation::QKeyframeAnimation::keyframeList() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QTransform *> *ritual_ZNK13Qt3DAnimation18QKeyframeAnimation12keyframeListEv(
    const Qt3DAnimation::QKeyframeAnimation *self) {
  return new QList<Qt3DCore::QTransform *>(self->keyframeList());
}

//  Qt3DCore::QTransform *Qt3DAnimation::QKeyframeAnimation::target() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QTransform *ritual_ZNK13Qt3DAnimation18QKeyframeAnimation6targetEv(
    const Qt3DAnimation::QKeyframeAnimation *self) {
  return self->target();
}

//  QEasingCurve Qt3DAnimation::QKeyframeAnimation::easing() const
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZNK13Qt3DAnimation18QKeyframeAnimation6easingEv(
    const Qt3DAnimation::QKeyframeAnimation *self) {
  return new QEasingCurve(self->easing());
}

//  QString Qt3DAnimation::QKeyframeAnimation::targetName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13Qt3DAnimation18QKeyframeAnimation10targetNameEv(
    const Qt3DAnimation::QKeyframeAnimation *self) {
  return new QString(self->targetName());
}

//  RepeatMode Qt3DAnimation::QKeyframeAnimation::startMode() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyframeAnimation::RepeatMode ritual_ZNK13Qt3DAnimation18QKeyframeAnimation9startModeEv(
    const Qt3DAnimation::QKeyframeAnimation *self) {
  return self->startMode();
}

//  RepeatMode Qt3DAnimation::QKeyframeAnimation::endMode() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyframeAnimation::RepeatMode ritual_ZNK13Qt3DAnimation18QKeyframeAnimation7endModeEv(
    const Qt3DAnimation::QKeyframeAnimation *self) {
  return self->endMode();
}

//  void Qt3DAnimation::QKeyframeAnimation::setKeyframes(const
//      QList<Qt3DCore::QTransform *> &keyframes)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation12setKeyframesERK5QListIPN8Qt3DCore10QTransformEE(
    Qt3DAnimation::QKeyframeAnimation *self,
    const QList<Qt3DCore::QTransform *> *keyframes) {
  self->setKeyframes(*keyframes);
  for (Qt3DCore::QTransform *const keyframe : *keyframes)
    cuteFollowKeyframe(self, keyframe);
}

//  void Qt3DAnimation::QKeyframeAnimation::addKeyframe(Qt3DCore::QTransform
//      *keyframe)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation11addKeyframeEPN8Qt3DCore10QTransformE(
    Qt3DAnimation::QKeyframeAnimation *self,
    Qt3DCore::QTransform *keyframe) {
  self->addKeyframe(keyframe);
  cuteFollowKeyframe(self, keyframe);
}

//  void
//      Qt3DAnimation::QKeyframeAnimation::removeKeyframe(Qt3DCore::QTransfor
//      m *keyframe)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation14removeKeyframeEPN8Qt3DCore10QTransformE(
    Qt3DAnimation::QKeyframeAnimation *self,
    Qt3DCore::QTransform *keyframe) {
  self->removeKeyframe(keyframe);
}

//  void Qt3DAnimation::QKeyframeAnimation::setFramePositions(const
//      QList<float> &positions)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation17setFramePositionsERK5QListIfE(
    Qt3DAnimation::QKeyframeAnimation *self,
    const QList<float> *positions) {
  self->setFramePositions(*positions);
}

//  void Qt3DAnimation::QKeyframeAnimation::setTarget(Qt3DCore::QTransform
//      *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation9setTargetEPN8Qt3DCore10QTransformE(
    Qt3DAnimation::QKeyframeAnimation *self,
    Qt3DCore::QTransform *target) {
  self->setTarget(target);
  //  By hand on 2026-12-23 (the ledger's P251): Qt reads through the
  //  address of a target that is gone.
  if (target)
    QObject::connect(
        target, &QObject::destroyed, self,
        [self, target] {
          if (self->target() == target)
            self->setTarget(nullptr);
        },
        Qt::DirectConnection);
}

//  void Qt3DAnimation::QKeyframeAnimation::setEasing(const QEasingCurve
//      &easing)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation9setEasingERK12QEasingCurve(
    Qt3DAnimation::QKeyframeAnimation *self,
    const QEasingCurve *easing) {
  self->setEasing(*easing);
}

//  void Qt3DAnimation::QKeyframeAnimation::setTargetName(const QString
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation13setTargetNameERK7QString(
    Qt3DAnimation::QKeyframeAnimation *self,
    const QString *name) {
  self->setTargetName(*name);
}

//  void Qt3DAnimation::QKeyframeAnimation::setStartMode(RepeatMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation12setStartModeENS0_10RepeatModeE(
    Qt3DAnimation::QKeyframeAnimation *self,
    Qt3DAnimation::QKeyframeAnimation::RepeatMode mode) {
  self->setStartMode(mode);
}

//  void Qt3DAnimation::QKeyframeAnimation::setEndMode(RepeatMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation10setEndModeENS0_10RepeatModeE(
    Qt3DAnimation::QKeyframeAnimation *self,
    Qt3DAnimation::QKeyframeAnimation::RepeatMode mode) {
  self->setEndMode(mode);
}

//  void Qt3DAnimation::QKeyframeAnimation::framePositionsChanged(const
//      QList<float> &positions)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation21framePositionsChangedERK5QListIfE(
    Qt3DAnimation::QKeyframeAnimation *self,
    const QList<float> *positions) {
  self->framePositionsChanged(*positions);
}

//  void
//      Qt3DAnimation::QKeyframeAnimation::targetChanged(Qt3DCore::QTransform
//      *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation13targetChangedEPN8Qt3DCore10QTransformE(
    Qt3DAnimation::QKeyframeAnimation *self,
    Qt3DCore::QTransform *target) {
  self->targetChanged(target);
}

//  void Qt3DAnimation::QKeyframeAnimation::easingChanged(const QEasingCurve
//      &easing)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation13easingChangedERK12QEasingCurve(
    Qt3DAnimation::QKeyframeAnimation *self,
    const QEasingCurve *easing) {
  self->easingChanged(*easing);
}

//  void Qt3DAnimation::QKeyframeAnimation::targetNameChanged(const QString
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation17targetNameChangedERK7QString(
    Qt3DAnimation::QKeyframeAnimation *self,
    const QString *name) {
  self->targetNameChanged(*name);
}

//  void Qt3DAnimation::QKeyframeAnimation::startModeChanged(QKeyframeAnimati
//      on::RepeatMode startMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation16startModeChangedENS0_10RepeatModeE(
    Qt3DAnimation::QKeyframeAnimation *self,
    Qt3DAnimation::QKeyframeAnimation::RepeatMode startMode) {
  self->startModeChanged(startMode);
}

//  void Qt3DAnimation::QKeyframeAnimation::endModeChanged(QKeyframeAnimation
//      ::RepeatMode endMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QKeyframeAnimation14endModeChangedENS0_10RepeatModeE(
    Qt3DAnimation::QKeyframeAnimation *self,
    Qt3DAnimation::QKeyframeAnimation::RepeatMode endMode) {
  self->endModeChanged(endMode);
}




//  a QList<float> a ritual of Qt3DAnimation::QKeyframeAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_QKeyframeAnimation__QList_float(
    QList<float> *self) {
  delete self;
}

//  a QList<Qt3DCore::QTransform *> a ritual of
//      Qt3DAnimation::QKeyframeAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_QKeyframeAnimation__QList_Qt3DCore_QTransform(
    QList<Qt3DCore::QTransform *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a Python function taken by a CuteQt3DAnimation_QKeyframeAnimation, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QKeyframeAnimation(
    Qt3DAnimation::QKeyframeAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QKeyframeAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DAnimation::QKeyframeAnimation, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DAnimation_QKeyframeAnimation() {
  return &Qt3DAnimation::QKeyframeAnimation::staticMetaObject;
}
