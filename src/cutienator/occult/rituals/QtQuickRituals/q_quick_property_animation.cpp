//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanimation_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#if QT_CONFIG(easingcurve)
#include <QtCore/qeasingcurve.h>
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickstate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>

//  Only a class built on QQuickPropertyAnimation may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickPropertyAnimation : QQuickPropertyAnimation {
  using QQuickPropertyAnimation::transition;
};

//  A QQuickPropertyAnimation that Python can take functions over in. Every QQuickPropertyAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQQuickPropertyAnimationCall0)(const void *, int *);
typedef void (*CuteQQuickPropertyAnimationCall1)(const void *, int, int *);
typedef void * (*CuteQQuickPropertyAnimationCall2)(const void *, QQuickStateActions *, QQmlProperties *, int, QObject *, int *);
typedef void (*CuteQQuickPropertyAnimationCall3)(const void *, int *);
typedef void (*CuteQQuickPropertyAnimationCall4)(const void *, int *);
typedef int (*CuteQQuickPropertyAnimationCall5)(const void *, int *);
typedef void (*CuteQQuickPropertyAnimationCall6)(const void *, const QQmlProperty *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickPropertyAnimationCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickPropertyAnimationCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPropertyAnimationCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPropertyAnimationCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPropertyAnimationCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPropertyAnimationCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPropertyAnimationCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickPropertyAnimation : public QQuickPropertyAnimation {
public:
  using QQuickPropertyAnimation::QQuickPropertyAnimation;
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

  //  int QQuickPropertyAnimation::duration() const
  int duration() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickPropertyAnimationCall0 call = reinterpret_cast<CuteQQuickPropertyAnimationCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickPropertyAnimation::duration();
  }

  //  void QQuickPropertyAnimation::setDuration(int a0)
  void setDuration(int a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickPropertyAnimationCall1 call = reinterpret_cast<CuteQQuickPropertyAnimationCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickPropertyAnimation::setDuration(a0);
  }

  //  QAbstractAnimationJob
  //      *QQuickPropertyAnimation::transition(QQuickStateActions &actions,
  //      QQmlProperties &modified, TransitionDirection direction, QObject
  //      *defaultTarget)
  QAbstractAnimationJob *transition(
      QQuickStateActions &actions,
      QQmlProperties &modified,
      QQuickAbstractAnimation::TransitionDirection direction,
      QObject *defaultTarget) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickPropertyAnimationCall2 call = reinterpret_cast<CuteQQuickPropertyAnimationCall2>(taken[2]);
      void * given = call(this, &actions, &modified, static_cast<int>(direction), defaultTarget, &handled);
      if (handled) return static_cast<QAbstractAnimationJob *>(given);
    }
    return QQuickPropertyAnimation::transition(actions, modified, direction, defaultTarget);
  }

  //  void QQuickAbstractAnimation::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickPropertyAnimationCall3 call = reinterpret_cast<CuteQQuickPropertyAnimationCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::classBegin();
  }

  //  void QQuickAbstractAnimation::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickPropertyAnimationCall4 call = reinterpret_cast<CuteQQuickPropertyAnimationCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::componentComplete();
  }

  //  ThreadingModel QQuickAbstractAnimation::threadingModel() const
  QQuickAbstractAnimation::ThreadingModel threadingModel() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickPropertyAnimationCall5 call = reinterpret_cast<CuteQQuickPropertyAnimationCall5>(taken[5]);
      int given = call(this, &handled);
      if (handled) return static_cast<QQuickAbstractAnimation::ThreadingModel>(given);
    }
    return QQuickAbstractAnimation::threadingModel();
  }

  //  void QQuickAbstractAnimation::setTarget(const QQmlProperty &a0)
  void setTarget(const QQmlProperty &a0) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickPropertyAnimationCall6 call = reinterpret_cast<CuteQQuickPropertyAnimationCall6>(taken[6]);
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
      CuteQQuickPropertyAnimationCall7 call = reinterpret_cast<CuteQQuickPropertyAnimationCall7>(taken[7]);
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
      CuteQQuickPropertyAnimationCall8 call = reinterpret_cast<CuteQQuickPropertyAnimationCall8>(taken[8]);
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
      CuteQQuickPropertyAnimationCall9 call = reinterpret_cast<CuteQQuickPropertyAnimationCall9>(taken[9]);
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
      CuteQQuickPropertyAnimationCall10 call = reinterpret_cast<CuteQQuickPropertyAnimationCall10>(taken[10]);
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
      CuteQQuickPropertyAnimationCall11 call = reinterpret_cast<CuteQQuickPropertyAnimationCall11>(taken[11]);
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
      CuteQQuickPropertyAnimationCall12 call = reinterpret_cast<CuteQQuickPropertyAnimationCall12>(taken[12]);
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
      CuteQQuickPropertyAnimationCall13 call = reinterpret_cast<CuteQQuickPropertyAnimationCall13>(taken[13]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickPropertyAnimation::metaObject();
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
    return QQuickPropertyAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickPropertyAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickPropertyAnimation10metaObjectEv(
    const QQuickPropertyAnimation *self) {
  return self->metaObject();
}

//  void *QQuickPropertyAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQuickPropertyAnimation11qt_metacastEPKc(
    QQuickPropertyAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPropertyAnimation::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickPropertyAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPropertyAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPropertyAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQuickPropertyAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPropertyAnimation::tr(s, c, n));
}

//  QQuickPropertyAnimationPrivate *QQuickPropertyAnimation::d_func()
extern "C" Q_DECL_EXPORT
QQuickPropertyAnimationPrivate *ritual_ZN23QQuickPropertyAnimation6d_funcEv(
    QQuickPropertyAnimation *self) {
  return self->d_func();
}

//  const QQuickPropertyAnimationPrivate *QQuickPropertyAnimation::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickPropertyAnimationPrivate *ritual_ZNK23QQuickPropertyAnimation6d_funcEv(
    const QQuickPropertyAnimation *self) {
  return self->d_func();
}

//  QQuickPropertyAnimation::QQuickPropertyAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickPropertyAnimation *ritual_ZN23QQuickPropertyAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickPropertyAnimation(parent);
}

//  QQuickPropertyAnimation::~QQuickPropertyAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimationD1Ev(QQuickPropertyAnimation *self) {
  delete self;
}

//  int QQuickPropertyAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QQuickPropertyAnimation8durationEv(
    const QQuickPropertyAnimation *self) {
  return self->duration();
}

//  void QQuickPropertyAnimation::setDuration(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation11setDurationEi(
    QQuickPropertyAnimation *self,
    int a0) {
  self->setDuration(a0);
}

//  QVariant QQuickPropertyAnimation::from() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK23QQuickPropertyAnimation4fromEv(
    const QQuickPropertyAnimation *self) {
  return new QVariant(self->from());
}

//  void QQuickPropertyAnimation::setFrom(const QVariant &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation7setFromERK8QVariant(
    QQuickPropertyAnimation *self,
    const QVariant *a0) {
  self->setFrom(*a0);
}

//  QVariant QQuickPropertyAnimation::to() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK23QQuickPropertyAnimation2toEv(
    const QQuickPropertyAnimation *self) {
  return new QVariant(self->to());
}

//  void QQuickPropertyAnimation::setTo(const QVariant &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation5setToERK8QVariant(
    QQuickPropertyAnimation *self,
    const QVariant *a0) {
  self->setTo(*a0);
}

//  QEasingCurve QQuickPropertyAnimation::easing() const
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_ZNK23QQuickPropertyAnimation6easingEv(
    const QQuickPropertyAnimation *self) {
  return new QEasingCurve(self->easing());
}

//  void QQuickPropertyAnimation::setEasing(const QEasingCurve &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation9setEasingERK12QEasingCurve(
    QQuickPropertyAnimation *self,
    const QEasingCurve *a0) {
  self->setEasing(*a0);
}

//  QObject *QQuickPropertyAnimation::target() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK23QQuickPropertyAnimation6targetEv(
    const QQuickPropertyAnimation *self) {
  return self->target();
}

//  void QQuickPropertyAnimation::setTargetObject(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation15setTargetObjectEP7QObject(
    QQuickPropertyAnimation *self,
    QObject *a0) {
  self->setTargetObject(a0);
}

//  QString QQuickPropertyAnimation::property() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QQuickPropertyAnimation8propertyEv(
    const QQuickPropertyAnimation *self) {
  return new QString(self->property());
}

//  void QQuickPropertyAnimation::setProperty(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation11setPropertyERK7QString(
    QQuickPropertyAnimation *self,
    const QString *a0) {
  self->setProperty(*a0);
}

//  QString QQuickPropertyAnimation::properties() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QQuickPropertyAnimation10propertiesEv(
    const QQuickPropertyAnimation *self) {
  return new QString(self->properties());
}

//  void QQuickPropertyAnimation::setProperties(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation13setPropertiesERK7QString(
    QQuickPropertyAnimation *self,
    const QString *a0) {
  self->setProperties(*a0);
}

//  QQmlListProperty<QObject> QQuickPropertyAnimation::targets()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN23QQuickPropertyAnimation7targetsEv(
    QQuickPropertyAnimation *self) {
  return new QQmlListProperty<QObject>(self->targets());
}

//  QQmlListProperty<QObject> QQuickPropertyAnimation::exclude()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN23QQuickPropertyAnimation7excludeEv(
    QQuickPropertyAnimation *self) {
  return new QQmlListProperty<QObject>(self->exclude());
}

//  QQuickStateActions
//      QQuickPropertyAnimation::createTransitionActions(QQuickStateActions
//      &actions, QQmlProperties &modified, QObject *defaultTarget)
extern "C" Q_DECL_EXPORT
QList<QQuickStateAction> *ritual_ZN23QQuickPropertyAnimation23createTransitionActionsER5QListI17QQuickStateActionERS0_I12QQmlPropertyEP7QObject(
    QQuickPropertyAnimation *self,
    QQuickStateActions *actions,
    QQmlProperties *modified,
    QObject *defaultTarget) {
  return new QList<QQuickStateAction>(
      self->createTransitionActions(
          *actions,
          *modified,
          defaultTarget));
}

//  QQuickPropertyAnimation::QQuickPropertyAnimation(QQuickPropertyAnimationP
//      rivate &dd, QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickPropertyAnimation *ritual_ZN23QQuickPropertyAnimationC1ER30QQuickPropertyAnimationPrivateP7QObject(
    QQuickPropertyAnimationPrivate *dd,
    QObject *parent) {
  return new CuteQQuickPropertyAnimation(*dd, parent);
}

//  QAbstractAnimationJob
//      *QQuickPropertyAnimation::transition(QQuickStateActions &actions,
//      QQmlProperties &modified, TransitionDirection direction, QObject
//      *defaultTarget)
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_ZN23QQuickPropertyAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19TransitionDirectionEP7QObject(
    QQuickPropertyAnimation *self,
    QQuickStateActions *actions,
    QQmlProperties *modified,
    QQuickAbstractAnimation::TransitionDirection direction,
    QObject *defaultTarget) {
  return self->transition(*actions, *modified, direction, defaultTarget);
}

//  void QQuickPropertyAnimation::durationChanged(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation15durationChangedEi(
    QQuickPropertyAnimation *self,
    int a0) {
  self->durationChanged(a0);
}

//  void QQuickPropertyAnimation::fromChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation11fromChangedEv(
    QQuickPropertyAnimation *self) {
  self->fromChanged();
}

//  void QQuickPropertyAnimation::toChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation9toChangedEv(
    QQuickPropertyAnimation *self) {
  self->toChanged();
}

//  void QQuickPropertyAnimation::easingChanged(const QEasingCurve &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation13easingChangedERK12QEasingCurve(
    QQuickPropertyAnimation *self,
    const QEasingCurve *a0) {
  self->easingChanged(*a0);
}

//  void QQuickPropertyAnimation::propertiesChanged(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation17propertiesChangedERK7QString(
    QQuickPropertyAnimation *self,
    const QString *a0) {
  self->propertiesChanged(*a0);
}

//  void QQuickPropertyAnimation::targetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation13targetChangedEv(
    QQuickPropertyAnimation *self) {
  self->targetChanged();
}

//  void QQuickPropertyAnimation::propertyChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickPropertyAnimation15propertyChangedEv(
    QQuickPropertyAnimation *self) {
  self->propertyChanged();
}

//  a Python function taken by a CuteQQuickPropertyAnimation, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPropertyAnimation(
    QQuickPropertyAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPropertyAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickPropertyAnimation, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickPropertyAnimation() {
  return &QQuickPropertyAnimation::staticMetaObject;
}

//  int QQuickPropertyAnimation::duration() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QQuickPropertyAnimation8durationEv(
    const QQuickPropertyAnimation *self) {
  return self->QQuickPropertyAnimation::duration();
}

//  void QQuickPropertyAnimation::setDuration(int a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickPropertyAnimation11setDurationEi(
    QQuickPropertyAnimation *self,
    int a0) {
  self->QQuickPropertyAnimation::setDuration(a0);
}

//  a QQmlListProperty<QObject> a ritual of QQuickPropertyAnimation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickPropertyAnimation__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QAbstractAnimationJob
//      *QQuickPropertyAnimation::transition(QQuickStateActions &actions,
//      QQmlProperties &modified, TransitionDirection direction, QObject
//      *defaultTarget)
extern "C" Q_DECL_EXPORT
QAbstractAnimationJob *ritual_own_ZN23QQuickPropertyAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19TransitionDirectionEP7QObject(
    QQuickPropertyAnimation *self,
    QQuickStateActions *actions,
    QQmlProperties *modified,
    QQuickAbstractAnimation::TransitionDirection direction,
    QObject *defaultTarget) {
  return static_cast<OwnQQuickPropertyAnimation *>(self)->OwnQQuickPropertyAnimation::transition(
      *actions,
      *modified,
      direction,
      defaultTarget);
}
