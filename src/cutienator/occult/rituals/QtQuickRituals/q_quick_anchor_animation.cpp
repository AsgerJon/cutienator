//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemanimation_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickitemanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(easingcurve)
#include <QtCore/qeasingcurve.h>
#endif
#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtQuick/QQuickItem>

//  Only a class built on QQuickAnchorAnimation may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickAnchorAnimation : QQuickAnchorAnimation {
  using QQuickAnchorAnimation::transition;
};

//  A QQuickAnchorAnimation that Python can take functions over in. Every QQuickAnchorAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuickAnchorAnimationCall0)(const void *, QQuickStateActions *, QQmlProperties *, int, QObject *, int *);
typedef void (*CuteQQuickAnchorAnimationCall1)(const void *, int *);
typedef void (*CuteQQuickAnchorAnimationCall2)(const void *, int *);
typedef int (*CuteQQuickAnchorAnimationCall3)(const void *, int *);
typedef void (*CuteQQuickAnchorAnimationCall4)(const void *, const QQmlProperty *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickAnchorAnimationCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickAnchorAnimationCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAnchorAnimationCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAnchorAnimationCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAnchorAnimationCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAnchorAnimationCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAnchorAnimationCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickAnchorAnimation : public QQuickAnchorAnimation {
public:
  using QQuickAnchorAnimation::QQuickAnchorAnimation;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN23QQuickAbstractAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyENS_19TransitionDirectionEP7QObject")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QQuickAbstractAnimation14threadingModelEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QQmlPropertyValueSource9setTargetERK12QQmlProperty")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QAbstractAnimationJob
  //      *QQuickAnchorAnimation::transition(QQuickStateActions &actions,
  //      QQmlProperties &modified, TransitionDirection direction, QObject
  //      *defaultTarget)
  QAbstractAnimationJob *transition(
      QQuickStateActions &actions,
      QQmlProperties &modified,
      QQuickAbstractAnimation::TransitionDirection direction,
      QObject *defaultTarget) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall0 call = reinterpret_cast<CuteQQuickAnchorAnimationCall0>(taken[0]);
      void * given = call(this, &actions, &modified, static_cast<int>(direction), defaultTarget, &handled);
      if (handled) return static_cast<QAbstractAnimationJob *>(given);
    }
    return QQuickAnchorAnimation::transition(actions, modified, direction, defaultTarget);
  }

  //  void QQuickAbstractAnimation::classBegin()
  void classBegin() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall1 call = reinterpret_cast<CuteQQuickAnchorAnimationCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::classBegin();
  }

  //  void QQuickAbstractAnimation::componentComplete()
  void componentComplete() override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall2 call = reinterpret_cast<CuteQQuickAnchorAnimationCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::componentComplete();
  }

  //  ThreadingModel QQuickAbstractAnimation::threadingModel() const
  QQuickAbstractAnimation::ThreadingModel threadingModel() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall3 call = reinterpret_cast<CuteQQuickAnchorAnimationCall3>(taken[3]);
      int given = call(this, &handled);
      if (handled) return static_cast<QQuickAbstractAnimation::ThreadingModel>(given);
    }
    return QQuickAbstractAnimation::threadingModel();
  }

  //  void QQuickAbstractAnimation::setTarget(const QQmlProperty &a0)
  void setTarget(const QQmlProperty &a0) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall4 call = reinterpret_cast<CuteQQuickAnchorAnimationCall4>(taken[4]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::setTarget(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall5 call = reinterpret_cast<CuteQQuickAnchorAnimationCall5>(taken[5]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall6 call = reinterpret_cast<CuteQQuickAnchorAnimationCall6>(taken[6]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall7 call = reinterpret_cast<CuteQQuickAnchorAnimationCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall8 call = reinterpret_cast<CuteQQuickAnchorAnimationCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall9 call = reinterpret_cast<CuteQQuickAnchorAnimationCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall10 call = reinterpret_cast<CuteQQuickAnchorAnimationCall10>(taken[10]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickAnchorAnimationCall11 call = reinterpret_cast<CuteQQuickAnchorAnimationCall11>(taken[11]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickAnchorAnimation::metaObject();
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
    return QQuickAnchorAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickAnchorAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QQuickAnchorAnimation10metaObjectEv(
    const QQuickAnchorAnimation *self) {
  return self->metaObject();
}

//  void *QQuickAnchorAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QQuickAnchorAnimation11qt_metacastEPKc(
    QQuickAnchorAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickAnchorAnimation::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QQuickAnchorAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickAnchorAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickAnchorAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QQuickAnchorAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickAnchorAnimation::tr(s, c, n));
}

//  QQuickAnchorAnimationPrivate *QQuickAnchorAnimation::d_func()
extern "C" Q_DECL_EXPORT
QQuickAnchorAnimationPrivate *ritual_ZN21QQuickAnchorAnimation6d_funcEv(
    QQuickAnchorAnimation *self) {
  return self->d_func();
}

//  const QQuickAnchorAnimationPrivate *QQuickAnchorAnimation::d_func() const
extern "C" Q_DECL_EXPORT
const QQuickAnchorAnimationPrivate *ritual_ZNK21QQuickAnchorAnimation6d_funcEv(
    const QQuickAnchorAnimation *self) {
  return self->d_func();
}

//  QQuickAnchorAnimation::QQuickAnchorAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickAnchorAnimation *ritual_ZN21QQuickAnchorAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickAnchorAnimation(parent);
}

//  QQmlListProperty<QQuickItem> QQuickAnchorAnimation::targets()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQuickItem> *ritual_ZN21QQuickAnchorAnimation7targetsEv(
    QQuickAnchorAnimation *self) {
  return new QQmlListProperty<QQuickItem>(self->targets());
}

//  int QQuickAnchorAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QQuickAnchorAnimation8durationEv(
    const QQuickAnchorAnimation *self) {
  return self->duration();
}

//  void QQuickAnchorAnimation::setDuration(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickAnchorAnimation11setDurationEi(
    QQuickAnchorAnimation *self,
    int a0) {
  self->setDuration(a0);
}

//  QEasingCurve QQuickAnchorAnimation::easing() const
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZNK21QQuickAnchorAnimation6easingEv(
    const QQuickAnchorAnimation *self) {
  return new QEasingCurve(self->easing());
}

//  void QQuickAnchorAnimation::setEasing(const QEasingCurve &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickAnchorAnimation9setEasingERK12QEasingCurve(
    QQuickAnchorAnimation *self,
    const QEasingCurve *a0) {
  self->setEasing(*a0);
}

//  void QQuickAnchorAnimation::durationChanged(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickAnchorAnimation15durationChangedEi(
    QQuickAnchorAnimation *self,
    int a0) {
  self->durationChanged(a0);
}

//  void QQuickAnchorAnimation::easingChanged(const QEasingCurve &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickAnchorAnimation13easingChangedERK12QEasingCurve(
    QQuickAnchorAnimation *self,
    const QEasingCurve *a0) {
  self->easingChanged(*a0);
}

//  QAbstractAnimationJob
//      *QQuickAnchorAnimation::transition(QQuickStateActions &actions,
//      QQmlProperties &modified, TransitionDirection direction, QObject
//      *defaultTarget)
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_ZN21QQuickAnchorAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19TransitionDirectionEP7QObject(
    QQuickAnchorAnimation *self,
    QQuickStateActions *actions,
    QQmlProperties *modified,
    QQuickAbstractAnimation::TransitionDirection direction,
    QObject *defaultTarget) {
  return self->transition(*actions, *modified, direction, defaultTarget);
}

//  a Python function taken by a CuteQQuickAnchorAnimation, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickAnchorAnimation(
    QQuickAnchorAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickAnchorAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickAnchorAnimation, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickAnchorAnimation() {
  return &QQuickAnchorAnimation::staticMetaObject;
}

//  a QQmlListProperty<QQuickItem> a ritual of QQuickAnchorAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickAnchorAnimation__QQmlListProperty_QQuickItem(
    QQmlListProperty<QQuickItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QAbstractAnimationJob
//      *QQuickAnchorAnimation::transition(QQuickStateActions &actions,
//      QQmlProperties &modified, TransitionDirection direction, QObject
//      *defaultTarget)
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_own_ZN21QQuickAnchorAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19TransitionDirectionEP7QObject(
    QQuickAnchorAnimation *self,
    QQuickStateActions *actions,
    QQmlProperties *modified,
    QQuickAbstractAnimation::TransitionDirection direction,
    QObject *defaultTarget) {
  return static_cast<OwnQQuickAnchorAnimation *>(self)->OwnQQuickAnchorAnimation::transition(
      *actions,
      *modified,
      direction,
      defaultTarget);
}
