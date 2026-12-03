//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dquaternionanimation_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3D/6.12.0/QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dquaternionanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qquaternion.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuick3DQuaternionAnimation that Python can take functions over in. Every QQuick3DQuaternionAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQQuick3DQuaternionAnimationCall0)(const void *, int *);
typedef void (*CuteQQuick3DQuaternionAnimationCall1)(const void *, int, int *);
typedef void * (*CuteQQuick3DQuaternionAnimationCall2)(const void *, QQuickStateActions *, QQmlProperties *, int, QObject *, int *);
typedef void (*CuteQQuick3DQuaternionAnimationCall3)(const void *, int *);
typedef void (*CuteQQuick3DQuaternionAnimationCall4)(const void *, int *);
typedef int (*CuteQQuick3DQuaternionAnimationCall5)(const void *, int *);
typedef void (*CuteQQuick3DQuaternionAnimationCall6)(const void *, const QQmlProperty *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DQuaternionAnimationCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DQuaternionAnimationCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DQuaternionAnimationCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DQuaternionAnimationCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DQuaternionAnimationCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DQuaternionAnimationCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DQuaternionAnimationCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DQuaternionAnimation : public QQuick3DQuaternionAnimation {
public:
  using QQuick3DQuaternionAnimation::QQuick3DQuaternionAnimation;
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
      CuteQQuick3DQuaternionAnimationCall0 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickPropertyAnimation::duration();
  }

  //  void QQuickPropertyAnimation::setDuration(int a0)
  void setDuration(int a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DQuaternionAnimationCall1 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall1>(taken[1]);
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
      CuteQQuick3DQuaternionAnimationCall2 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall2>(taken[2]);
      void * given = call(this, &actions, &modified, static_cast<int>(direction), defaultTarget, &handled);
      if (handled) return static_cast<QAbstractAnimationJob *>(given);
    }
    return QQuickPropertyAnimation::transition(actions, modified, direction, defaultTarget);
  }

  //  void QQuickAbstractAnimation::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuick3DQuaternionAnimationCall3 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::classBegin();
  }

  //  void QQuickAbstractAnimation::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuick3DQuaternionAnimationCall4 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimation::componentComplete();
  }

  //  ThreadingModel QQuickAbstractAnimation::threadingModel() const
  QQuickAbstractAnimation::ThreadingModel threadingModel() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuick3DQuaternionAnimationCall5 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall5>(taken[5]);
      int given = call(this, &handled);
      if (handled) return static_cast<QQuickAbstractAnimation::ThreadingModel>(given);
    }
    return QQuickAbstractAnimation::threadingModel();
  }

  //  void QQuickAbstractAnimation::setTarget(const QQmlProperty &a0)
  void setTarget(const QQmlProperty &a0) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuick3DQuaternionAnimationCall6 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall6>(taken[6]);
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
      CuteQQuick3DQuaternionAnimationCall7 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall7>(taken[7]);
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
      CuteQQuick3DQuaternionAnimationCall8 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall8>(taken[8]);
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
      CuteQQuick3DQuaternionAnimationCall9 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall9>(taken[9]);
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
      CuteQQuick3DQuaternionAnimationCall10 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall10>(taken[10]);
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
      CuteQQuick3DQuaternionAnimationCall11 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall11>(taken[11]);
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
      CuteQQuick3DQuaternionAnimationCall12 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall12>(taken[12]);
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
      CuteQQuick3DQuaternionAnimationCall13 call = reinterpret_cast<CuteQQuick3DQuaternionAnimationCall13>(taken[13]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DQuaternionAnimation::metaObject();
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
    return QQuick3DQuaternionAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DQuaternionAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QQuick3DQuaternionAnimation10metaObjectEv(
    const QQuick3DQuaternionAnimation *self) {
  return self->metaObject();
}

//  void *QQuick3DQuaternionAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QQuick3DQuaternionAnimation11qt_metacastEPKc(
    QQuick3DQuaternionAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DQuaternionAnimation::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QQuick3DQuaternionAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DQuaternionAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DQuaternionAnimation::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QQuick3DQuaternionAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DQuaternionAnimation::tr(s, c, n));
}

//  QQuick3DQuaternionAnimationPrivate *QQuick3DQuaternionAnimation::d_func()
extern "C" Q_DECL_EXPORT
QQuick3DQuaternionAnimationPrivate *ritual_ZN27QQuick3DQuaternionAnimation6d_funcEv(
    QQuick3DQuaternionAnimation *self) {
  return self->d_func();
}

//  const QQuick3DQuaternionAnimationPrivate
//      *QQuick3DQuaternionAnimation::d_func() const
extern "C" Q_DECL_EXPORT
const QQuick3DQuaternionAnimationPrivate *ritual_ZNK27QQuick3DQuaternionAnimation6d_funcEv(
    const QQuick3DQuaternionAnimation *self) {
  return self->d_func();
}

//  QQuick3DQuaternionAnimation::QQuick3DQuaternionAnimation(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuick3DQuaternionAnimation *ritual_ZN27QQuick3DQuaternionAnimationC1EP7QObject(
    QObject *parent) {
  return new CuteQQuick3DQuaternionAnimation(parent);
}

//  QQuaternion QQuick3DQuaternionAnimation::from() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK27QQuick3DQuaternionAnimation4fromEv(
    const QQuick3DQuaternionAnimation *self) {
  return new QQuaternion(self->from());
}

//  void QQuick3DQuaternionAnimation::setFrom(const QQuaternion &f)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation7setFromERK11QQuaternion(
    QQuick3DQuaternionAnimation *self,
    const QQuaternion *f) {
  self->setFrom(*f);
}

//  QQuaternion QQuick3DQuaternionAnimation::to() const
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_ZNK27QQuick3DQuaternionAnimation2toEv(
    const QQuick3DQuaternionAnimation *self) {
  return new QQuaternion(self->to());
}

//  void QQuick3DQuaternionAnimation::setTo(const QQuaternion &t)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation5setToERK11QQuaternion(
    QQuick3DQuaternionAnimation *self,
    const QQuaternion *t) {
  self->setTo(*t);
}

//  Type QQuick3DQuaternionAnimation::type() const
extern "C" Q_DECL_EXPORT
QQuick3DQuaternionAnimation::Type ritual_ZNK27QQuick3DQuaternionAnimation4typeEv(
    const QQuick3DQuaternionAnimation *self) {
  return self->type();
}

//  void QQuick3DQuaternionAnimation::setType(Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation7setTypeENS_4TypeE(
    QQuick3DQuaternionAnimation *self,
    QQuick3DQuaternionAnimation::Type type) {
  self->setType(type);
}

//  float QQuick3DQuaternionAnimation::fromXRotation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK27QQuick3DQuaternionAnimation13fromXRotationEv(
    const QQuick3DQuaternionAnimation *self) {
  return self->fromXRotation();
}

//  void QQuick3DQuaternionAnimation::setFromXRotation(float f)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation16setFromXRotationEf(
    QQuick3DQuaternionAnimation *self,
    float f) {
  self->setFromXRotation(f);
}

//  float QQuick3DQuaternionAnimation::fromYRotation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK27QQuick3DQuaternionAnimation13fromYRotationEv(
    const QQuick3DQuaternionAnimation *self) {
  return self->fromYRotation();
}

//  void QQuick3DQuaternionAnimation::setFromYRotation(float f)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation16setFromYRotationEf(
    QQuick3DQuaternionAnimation *self,
    float f) {
  self->setFromYRotation(f);
}

//  float QQuick3DQuaternionAnimation::fromZRotation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK27QQuick3DQuaternionAnimation13fromZRotationEv(
    const QQuick3DQuaternionAnimation *self) {
  return self->fromZRotation();
}

//  void QQuick3DQuaternionAnimation::setFromZRotation(float f)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation16setFromZRotationEf(
    QQuick3DQuaternionAnimation *self,
    float f) {
  self->setFromZRotation(f);
}

//  float QQuick3DQuaternionAnimation::toXRotation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK27QQuick3DQuaternionAnimation11toXRotationEv(
    const QQuick3DQuaternionAnimation *self) {
  return self->toXRotation();
}

//  void QQuick3DQuaternionAnimation::setToXRotation(float f)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation14setToXRotationEf(
    QQuick3DQuaternionAnimation *self,
    float f) {
  self->setToXRotation(f);
}

//  float QQuick3DQuaternionAnimation::toYRotation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK27QQuick3DQuaternionAnimation11toYRotationEv(
    const QQuick3DQuaternionAnimation *self) {
  return self->toYRotation();
}

//  void QQuick3DQuaternionAnimation::setToYRotation(float f)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation14setToYRotationEf(
    QQuick3DQuaternionAnimation *self,
    float f) {
  self->setToYRotation(f);
}

//  float QQuick3DQuaternionAnimation::toZRotation() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK27QQuick3DQuaternionAnimation11toZRotationEv(
    const QQuick3DQuaternionAnimation *self) {
  return self->toZRotation();
}

//  void QQuick3DQuaternionAnimation::setToZRotation(float f)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation14setToZRotationEf(
    QQuick3DQuaternionAnimation *self,
    float f) {
  self->setToZRotation(f);
}

//  void QQuick3DQuaternionAnimation::typeChanged(QQuick3DQuaternionAnimation
//      ::Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation11typeChangedENS_4TypeE(
    QQuick3DQuaternionAnimation *self,
    QQuick3DQuaternionAnimation::Type type) {
  self->typeChanged(type);
}

//  void QQuick3DQuaternionAnimation::fromXRotationChanged(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation20fromXRotationChangedEf(
    QQuick3DQuaternionAnimation *self,
    float value) {
  self->fromXRotationChanged(value);
}

//  void QQuick3DQuaternionAnimation::fromYRotationChanged(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation20fromYRotationChangedEf(
    QQuick3DQuaternionAnimation *self,
    float value) {
  self->fromYRotationChanged(value);
}

//  void QQuick3DQuaternionAnimation::fromZRotationChanged(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation20fromZRotationChangedEf(
    QQuick3DQuaternionAnimation *self,
    float value) {
  self->fromZRotationChanged(value);
}

//  void QQuick3DQuaternionAnimation::toXRotationChanged(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation18toXRotationChangedEf(
    QQuick3DQuaternionAnimation *self,
    float value) {
  self->toXRotationChanged(value);
}

//  void QQuick3DQuaternionAnimation::toYRotationChanged(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation18toYRotationChangedEf(
    QQuick3DQuaternionAnimation *self,
    float value) {
  self->toYRotationChanged(value);
}

//  void QQuick3DQuaternionAnimation::toZRotationChanged(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuick3DQuaternionAnimation18toZRotationChangedEf(
    QQuick3DQuaternionAnimation *self,
    float value) {
  self->toZRotationChanged(value);
}

//  a Python function taken by a CuteQQuick3DQuaternionAnimation, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DQuaternionAnimation(
    QQuick3DQuaternionAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DQuaternionAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DQuaternionAnimation, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DQuaternionAnimation() {
  return &QQuick3DQuaternionAnimation::staticMetaObject;
}
