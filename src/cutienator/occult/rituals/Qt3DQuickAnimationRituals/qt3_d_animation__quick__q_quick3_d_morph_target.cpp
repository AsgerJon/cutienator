//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/quick3dmorphtarget_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/quick3dmorphtarget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <Qt3DCore/Qt3DCore>

//  A Qt3DAnimation::Quick::QQuick3DMorphTarget that Python can take functions over in. Every Qt3DAnimation::Quick::QQuick3DMorphTarget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DAnimation_Quick_QQuick3DMorphTarget : public Qt3DAnimation::Quick::QQuick3DMorphTarget {
public:
  using Qt3DAnimation::Quick::QQuick3DMorphTarget::QQuick3DMorphTarget;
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
      CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall0 call = reinterpret_cast<CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall0>(taken[0]);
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
      CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall1 call = reinterpret_cast<CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall1>(taken[1]);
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
      CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall2 call = reinterpret_cast<CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall2>(taken[2]);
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
      CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall3 call = reinterpret_cast<CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall3>(taken[3]);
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
      CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall4 call = reinterpret_cast<CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall4>(taken[4]);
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
      CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall5 call = reinterpret_cast<CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall5>(taken[5]);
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
      CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall6 call = reinterpret_cast<CuteQt3DAnimation_Quick_QQuick3DMorphTargetCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DAnimation::Quick::QQuick3DMorphTarget::metaObject();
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
    return Qt3DAnimation::Quick::QQuick3DMorphTarget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *Qt3DAnimation::Quick::QQuick3DMorphTarget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13Qt3DAnimation5Quick19QQuick3DMorphTarget10metaObjectEv(
    const Qt3DAnimation::Quick::QQuick3DMorphTarget *self) {
  return self->metaObject();
}

//  void *Qt3DAnimation::Quick::QQuick3DMorphTarget::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13Qt3DAnimation5Quick19QQuick3DMorphTarget11qt_metacastEPKc(
    Qt3DAnimation::Quick::QQuick3DMorphTarget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      Qt3DAnimation::Quick::QQuick3DMorphTarget::qt_metacall(QMetaObject::C
//      all a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13Qt3DAnimation5Quick19QQuick3DMorphTarget11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DAnimation::Quick::QQuick3DMorphTarget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DAnimation::Quick::QQuick3DMorphTarget::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13Qt3DAnimation5Quick19QQuick3DMorphTarget2trEPKcS3_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DAnimation::Quick::QQuick3DMorphTarget::tr(s, c, n));
}

//  Qt3DAnimation::Quick::QQuick3DMorphTarget::QQuick3DMorphTarget(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Quick::QQuick3DMorphTarget *ritual_ZN13Qt3DAnimation5Quick19QQuick3DMorphTargetC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DAnimation_Quick_QQuick3DMorphTarget(parent);
}

//  QMorphTarget
//      *Qt3DAnimation::Quick::QQuick3DMorphTarget::parentMorphTarget() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_ZNK13Qt3DAnimation5Quick19QQuick3DMorphTarget17parentMorphTargetEv(
    const Qt3DAnimation::Quick::QQuick3DMorphTarget *self) {
  return self->parentMorphTarget();
}

//  QQmlListProperty<Qt3DCore::QAttribute>
//      Qt3DAnimation::Quick::QQuick3DMorphTarget::attributes()
extern "C" Q_DECL_EXPORT
QQmlListProperty<Qt3DCore::QAttribute> *ritual_ZN13Qt3DAnimation5Quick19QQuick3DMorphTarget10attributesEv(
    Qt3DAnimation::Quick::QQuick3DMorphTarget *self) {
  return new QQmlListProperty<Qt3DCore::QAttribute>(self->attributes());
}

//  a Python function taken by a CuteQt3DAnimation_Quick_QQuick3DMorphTarget,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_Quick_QQuick3DMorphTarget(
    Qt3DAnimation::Quick::QQuick3DMorphTarget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_Quick_QQuick3DMorphTarget *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DAnimation::Quick::QQuick3DMorphTarget,
//      for the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DAnimation_Quick_QQuick3DMorphTarget() {
  return &Qt3DAnimation::Quick::QQuick3DMorphTarget::staticMetaObject;
}

//  a QQmlListProperty<Qt3DCore::QAttribute> a ritual of
//      Qt3DAnimation::Quick::QQuick3DMorphTarget gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_Quick_QQuick3DMorphTarget__QQmlListProperty_Qt3DCore_QAttribute(
    QQmlListProperty<Qt3DCore::QAttribute> *self) {
  delete self;
}
