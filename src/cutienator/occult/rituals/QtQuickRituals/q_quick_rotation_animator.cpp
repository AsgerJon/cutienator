//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanimator_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickanimator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuickRotationAnimator may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickRotationAnimator : QQuickRotationAnimator {
  using QQuickRotationAnimator::createJob;
  using QQuickRotationAnimator::propertyName;
};

//  A QQuickRotationAnimator that Python can take functions over in. Every QQuickRotationAnimator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuickRotationAnimatorCall0)(const void *, int *);
typedef QString * (*CuteQQuickRotationAnimatorCall1)(const void *, int *);
typedef int (*CuteQQuickRotationAnimatorCall2)(const void *, int *);
typedef void * (*CuteQQuickRotationAnimatorCall3)(const void *, QQuickStateActions *, QQmlProperties *, int, QObject *, int *);
typedef void (*CuteQQuickRotationAnimatorCall4)(const void *, int *);
typedef void (*CuteQQuickRotationAnimatorCall5)(const void *, int *);
typedef void (*CuteQQuickRotationAnimatorCall6)(const void *, const QQmlProperty *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickRotationAnimatorCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickRotationAnimatorCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickRotationAnimatorCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickRotationAnimatorCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickRotationAnimatorCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickRotationAnimatorCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickRotationAnimatorCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickRotationAnimator : public QQuickRotationAnimator {
public:
  using QQuickRotationAnimator::QQuickRotationAnimator;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK14QQuickAnimator9createJobEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QQuickAnimator12propertyNameEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QQuickAbstractAnimation14threadingModelEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QQuickAbstractAnimation10transitionER5QListI17QQuickStateActionERS0_I12QQmlPropertyENS_19TransitionDirectionEP7QObject")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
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

  //  QQuickAnimatorJob *QQuickRotationAnimator::createJob() const
  QQuickAnimatorJob *createJob() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickRotationAnimatorCall0 call = reinterpret_cast<CuteQQuickRotationAnimatorCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQuickAnimatorJob *>(given);
    }
    return QQuickRotationAnimator::createJob();
  }

  //  QString QQuickRotationAnimator::propertyName() const
  QString propertyName() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickRotationAnimatorCall1 call = reinterpret_cast<CuteQQuickRotationAnimatorCall1>(taken[1]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QQuickRotationAnimator::propertyName();
  }

  //  ThreadingModel QQuickAnimator::threadingModel() const
  QQuickAbstractAnimation::ThreadingModel threadingModel() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickRotationAnimatorCall2 call = reinterpret_cast<CuteQQuickRotationAnimatorCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QQuickAbstractAnimation::ThreadingModel>(given);
    }
    return QQuickAnimator::threadingModel();
  }

  //  QAbstractAnimationJob *QQuickAnimator::transition(QQuickStateActions
  //      &actions, QQmlProperties &modified, TransitionDirection a2,
  //      QObject *a3)
  QAbstractAnimationJob *transition(
      QQuickStateActions &actions,
      QQmlProperties &modified,
      QQuickAbstractAnimation::TransitionDirection a2,
      QObject *a3) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickRotationAnimatorCall3 call = reinterpret_cast<CuteQQuickRotationAnimatorCall3>(taken[3]);
      void * given = call(this, &actions, &modified, static_cast<int>(a2), a3, &handled);
      if (handled) return static_cast<QAbstractAnimationJob *>(given);
    }
    return QQuickAnimator::transition(actions, modified, a2, a3);
  }

  //  void QQuickAbstractAnimation::classBegin()
  void classBegin() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickRotationAnimatorCall4 call = reinterpret_cast<CuteQQuickRotationAnimatorCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::classBegin();
  }

  //  void QQuickAbstractAnimation::componentComplete()
  void componentComplete() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickRotationAnimatorCall5 call = reinterpret_cast<CuteQQuickRotationAnimatorCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::componentComplete();
  }

  //  void QQuickAbstractAnimation::setTarget(const QQmlProperty &a0)
  void setTarget(const QQmlProperty &a0) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickRotationAnimatorCall6 call = reinterpret_cast<CuteQQuickRotationAnimatorCall6>(taken[6]);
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
      CuteQQuickRotationAnimatorCall7 call = reinterpret_cast<CuteQQuickRotationAnimatorCall7>(taken[7]);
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
      CuteQQuickRotationAnimatorCall8 call = reinterpret_cast<CuteQQuickRotationAnimatorCall8>(taken[8]);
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
      CuteQQuickRotationAnimatorCall9 call = reinterpret_cast<CuteQQuickRotationAnimatorCall9>(taken[9]);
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
      CuteQQuickRotationAnimatorCall10 call = reinterpret_cast<CuteQQuickRotationAnimatorCall10>(taken[10]);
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
      CuteQQuickRotationAnimatorCall11 call = reinterpret_cast<CuteQQuickRotationAnimatorCall11>(taken[11]);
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
      CuteQQuickRotationAnimatorCall12 call = reinterpret_cast<CuteQQuickRotationAnimatorCall12>(taken[12]);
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
      CuteQQuickRotationAnimatorCall13 call = reinterpret_cast<CuteQQuickRotationAnimatorCall13>(taken[13]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickRotationAnimator::metaObject();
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
    return QQuickRotationAnimator::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickRotationAnimator::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QQuickRotationAnimator10metaObjectEv(
    const QQuickRotationAnimator *self) {
  return self->metaObject();
}

//  void *QQuickRotationAnimator::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QQuickRotationAnimator11qt_metacastEPKc(
    QQuickRotationAnimator *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickRotationAnimator::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQuickRotationAnimator11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickRotationAnimator *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickRotationAnimator::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QQuickRotationAnimator2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickRotationAnimator::tr(s, c, n));
}

//  QQuickRotationAnimatorPrivate *QQuickRotationAnimator::d_func()
extern "C" Q_DECL_EXPORT
QQuickRotationAnimatorPrivate *ritual_ZN22QQuickRotationAnimator6d_funcEv(
    QQuickRotationAnimator *self) {
  return self->d_func();
}

//  const QQuickRotationAnimatorPrivate *QQuickRotationAnimator::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickRotationAnimatorPrivate *ritual_ZNK22QQuickRotationAnimator6d_funcEv(
    const QQuickRotationAnimator *self) {
  return self->d_func();
}

//  QQuickRotationAnimator::QQuickRotationAnimator(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickRotationAnimator *ritual_ZN22QQuickRotationAnimatorC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickRotationAnimator(parent);
}

//  void QQuickRotationAnimator::setDirection(RotationDirection dir)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickRotationAnimator12setDirectionENS_17RotationDirectionE(
    QQuickRotationAnimator *self,
    QQuickRotationAnimator::RotationDirection dir) {
  self->setDirection(dir);
}

//  RotationDirection QQuickRotationAnimator::direction() const
extern "C" Q_DECL_EXPORT
QQuickRotationAnimator::RotationDirection ritual_ZNK22QQuickRotationAnimator9directionEv(
    const QQuickRotationAnimator *self) {
  return self->direction();
}

//  void QQuickRotationAnimator::directionChanged(QQuickRotationAnimator::Rot
//      ationDirection dir)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickRotationAnimator16directionChangedENS_17RotationDirectionE(
    QQuickRotationAnimator *self,
    QQuickRotationAnimator::RotationDirection dir) {
  self->directionChanged(dir);
}

//  QQuickAnimatorJob *QQuickRotationAnimator::createJob() const
extern "C" Q_DECL_EXPORT
QQuickAnimatorJob *ritual_ZNK22QQuickRotationAnimator9createJobEv(
    const QQuickRotationAnimator *self) {
  return self->createJob();
}

//  QString QQuickRotationAnimator::propertyName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QQuickRotationAnimator12propertyNameEv(
    const QQuickRotationAnimator *self) {
  return new QString(self->propertyName());
}

//  a Python function taken by a CuteQQuickRotationAnimator, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickRotationAnimator(
    QQuickRotationAnimator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickRotationAnimator *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickRotationAnimator, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickRotationAnimator() {
  return &QQuickRotationAnimator::staticMetaObject;
}

//  QQuickAnimatorJob *QQuickRotationAnimator::createJob() const
extern "C" Q_DECL_EXPORT
QQuickAnimatorJob *ritual_own_ZNK22QQuickRotationAnimator9createJobEv(
    const QQuickRotationAnimator *self) {
  return static_cast<const OwnQQuickRotationAnimator *>(self)->OwnQQuickRotationAnimator::createJob();
}

//  QString QQuickRotationAnimator::propertyName() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK22QQuickRotationAnimator12propertyNameEv(
    const QQuickRotationAnimator *self) {
  return new QString(
      static_cast<const OwnQQuickRotationAnimator *>(self)->OwnQQuickRotationAnimator::propertyName());
}
