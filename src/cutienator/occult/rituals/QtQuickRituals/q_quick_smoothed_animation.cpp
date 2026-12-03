//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicksmoothedanimation_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquicksmoothedanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuickSmoothedAnimation that Python can take functions over in. Every QQuickSmoothedAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQQuickSmoothedAnimationCall0)(const void *, int *);
typedef void (*CuteQQuickSmoothedAnimationCall1)(const void *, int, int *);
typedef void * (*CuteQQuickSmoothedAnimationCall2)(const void *, QQuickStateActions *, QQmlProperties *, int, QObject *, int *);
typedef void (*CuteQQuickSmoothedAnimationCall3)(const void *, int *);
typedef void (*CuteQQuickSmoothedAnimationCall4)(const void *, int *);
typedef int (*CuteQQuickSmoothedAnimationCall5)(const void *, int *);
typedef void (*CuteQQuickSmoothedAnimationCall6)(const void *, const QQmlProperty *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickSmoothedAnimationCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickSmoothedAnimationCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickSmoothedAnimationCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickSmoothedAnimationCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickSmoothedAnimationCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickSmoothedAnimationCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickSmoothedAnimationCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickSmoothedAnimation : public QQuickSmoothedAnimation {
public:
  using QQuickSmoothedAnimation::QQuickSmoothedAnimation;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK23QQuickAbstractAnimation8durationEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QQuickPropertyAnimation11setDurationEi")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QQuickAbstractAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyENS_19TransitionDirectionEP7QObject")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QQuickAbstractAnimation14threadingModelEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QQmlPropertyValueSource9setTargetERK12QQmlProperty")) {
      taken[6] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  int QQuickSmoothedAnimation::duration() const
  int duration() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall0 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickSmoothedAnimation::duration();
  }

  //  void QQuickSmoothedAnimation::setDuration(int a0)
  void setDuration(int a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall1 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickSmoothedAnimation::setDuration(a0);
  }

  //  QAbstractAnimationJob
  //      *QQuickSmoothedAnimation::transition(QQuickStateActions &actions,
  //      QQmlProperties &modified, TransitionDirection direction, QObject
  //      *defaultTarget)
  QAbstractAnimationJob *transition(
      QQuickStateActions &actions,
      QQmlProperties &modified,
      QQuickAbstractAnimation::TransitionDirection direction,
      QObject *defaultTarget) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall2 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall2>(taken[2]);
      void * given = call(this, &actions, &modified, static_cast<int>(direction), defaultTarget, &handled);
      if (handled) return static_cast<QAbstractAnimationJob *>(given);
    }
    return QQuickSmoothedAnimation::transition(actions, modified, direction, defaultTarget);
  }

  //  void QQuickAbstractAnimation::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall3 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::classBegin();
  }

  //  void QQuickAbstractAnimation::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall4 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::componentComplete();
  }

  //  ThreadingModel QQuickAbstractAnimation::threadingModel() const
  QQuickAbstractAnimation::ThreadingModel threadingModel() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall5 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall5>(taken[5]);
      int given = call(this, &handled);
      if (handled) return static_cast<QQuickAbstractAnimation::ThreadingModel>(given);
    }
    return QQuickAbstractAnimation::threadingModel();
  }

  //  void QQuickAbstractAnimation::setTarget(const QQmlProperty &a0)
  void setTarget(const QQmlProperty &a0) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall6 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall6>(taken[6]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::setTarget(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall7 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall7>(taken[7]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall8 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall8>(taken[8]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall9 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall10 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall11 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall12 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall12>(taken[12]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickSmoothedAnimationCall13 call = reinterpret_cast<CuteQQuickSmoothedAnimationCall13>(taken[13]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickSmoothedAnimation::metaObject();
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
    return QQuickSmoothedAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickSmoothedAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickSmoothedAnimation10metaObjectEv(
    const QQuickSmoothedAnimation *self) {
  return self->metaObject();
}

//  void *QQuickSmoothedAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQuickSmoothedAnimation11qt_metacastEPKc(
    QQuickSmoothedAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickSmoothedAnimation::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickSmoothedAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickSmoothedAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickSmoothedAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQuickSmoothedAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickSmoothedAnimation::tr(s, c, n));
}

//  QQuickSmoothedAnimationPrivate *QQuickSmoothedAnimation::d_func()
extern "C" Q_DECL_EXPORT
QQuickSmoothedAnimationPrivate *ritual_ZN23QQuickSmoothedAnimation6d_funcEv(
    QQuickSmoothedAnimation *self) {
  return self->d_func();
}

//  const QQuickSmoothedAnimationPrivate *QQuickSmoothedAnimation::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickSmoothedAnimationPrivate *ritual_ZNK23QQuickSmoothedAnimation6d_funcEv(
    const QQuickSmoothedAnimation *self) {
  return self->d_func();
}

//  QQuickSmoothedAnimation::QQuickSmoothedAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickSmoothedAnimation *ritual_ZN23QQuickSmoothedAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickSmoothedAnimation(parent);
}

//  ReversingMode QQuickSmoothedAnimation::reversingMode() const
extern "C" Q_DECL_EXPORT
QQuickSmoothedAnimation::ReversingMode ritual_ZNK23QQuickSmoothedAnimation13reversingModeEv(
    const QQuickSmoothedAnimation *self) {
  return self->reversingMode();
}

//  void QQuickSmoothedAnimation::setReversingMode(ReversingMode a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickSmoothedAnimation16setReversingModeENS_13ReversingModeE(
    QQuickSmoothedAnimation *self,
    QQuickSmoothedAnimation::ReversingMode a0) {
  self->setReversingMode(a0);
}

//  int QQuickSmoothedAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QQuickSmoothedAnimation8durationEv(
    const QQuickSmoothedAnimation *self) {
  return self->duration();
}

//  void QQuickSmoothedAnimation::setDuration(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickSmoothedAnimation11setDurationEi(
    QQuickSmoothedAnimation *self,
    int a0) {
  self->setDuration(a0);
}

//  qreal QQuickSmoothedAnimation::velocity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK23QQuickSmoothedAnimation8velocityEv(
    const QQuickSmoothedAnimation *self) {
  return self->velocity();
}

//  void QQuickSmoothedAnimation::setVelocity(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickSmoothedAnimation11setVelocityEd(
    QQuickSmoothedAnimation *self,
    qreal a0) {
  self->setVelocity(a0);
}

//  int QQuickSmoothedAnimation::maximumEasingTime() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QQuickSmoothedAnimation17maximumEasingTimeEv(
    const QQuickSmoothedAnimation *self) {
  return self->maximumEasingTime();
}

//  void QQuickSmoothedAnimation::setMaximumEasingTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickSmoothedAnimation20setMaximumEasingTimeEi(
    QQuickSmoothedAnimation *self,
    int a0) {
  self->setMaximumEasingTime(a0);
}

//  QAbstractAnimationJob
//      *QQuickSmoothedAnimation::transition(QQuickStateActions &actions,
//      QQmlProperties &modified, TransitionDirection direction, QObject
//      *defaultTarget)
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_ZN23QQuickSmoothedAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19TransitionDirectionEP7QObject(
    QQuickSmoothedAnimation *self,
    QQuickStateActions *actions,
    QQmlProperties *modified,
    QQuickAbstractAnimation::TransitionDirection direction,
    QObject *defaultTarget) {
  return self->transition(*actions, *modified, direction, defaultTarget);
}

//  void QQuickSmoothedAnimation::velocityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickSmoothedAnimation15velocityChangedEv(
    QQuickSmoothedAnimation *self) {
  self->velocityChanged();
}

//  void QQuickSmoothedAnimation::reversingModeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickSmoothedAnimation20reversingModeChangedEv(
    QQuickSmoothedAnimation *self) {
  self->reversingModeChanged();
}

//  void QQuickSmoothedAnimation::maximumEasingTimeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickSmoothedAnimation24maximumEasingTimeChangedEv(
    QQuickSmoothedAnimation *self) {
  self->maximumEasingTimeChanged();
}

//  a Python function taken by a CuteQQuickSmoothedAnimation, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickSmoothedAnimation(
    QQuickSmoothedAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickSmoothedAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickSmoothedAnimation, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickSmoothedAnimation() {
  return &QQuickSmoothedAnimation::staticMetaObject;
}

//  int QQuickSmoothedAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QQuickSmoothedAnimation8durationEv(
    const QQuickSmoothedAnimation *self) {
  return self->QQuickSmoothedAnimation::duration();
}

//  void QQuickSmoothedAnimation::setDuration(int a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickSmoothedAnimation11setDurationEi(
    QQuickSmoothedAnimation *self,
    int a0) {
  self->QQuickSmoothedAnimation::setDuration(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QAbstractAnimationJob
//      *QQuickSmoothedAnimation::transition(QQuickStateActions &actions,
//      QQmlProperties &modified, TransitionDirection direction, QObject
//      *defaultTarget)
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_own_ZN23QQuickSmoothedAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19TransitionDirectionEP7QObject(
    QQuickSmoothedAnimation *self,
    QQuickStateActions *actions,
    QQmlProperties *modified,
    QQuickAbstractAnimation::TransitionDirection direction,
    QObject *defaultTarget) {
  return self->QQuickSmoothedAnimation::transition(
      *actions,
      *modified,
      direction,
      defaultTarget);
}
