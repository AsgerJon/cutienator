//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlDesignSupport/6.12.0/QtQmlDesignSupport/private/qobjectregistry_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlDesignSupport/QtQmlDesignSupport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlDesignSupport/6.12.0/QtQmlDesignSupport/private/qobjectregistry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QObjectRegistryAttachedType that Python can take functions over in. Every QObjectRegistryAttachedType
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQObjectRegistryAttachedTypeCall0)(const void *, int *);
typedef void (*CuteQObjectRegistryAttachedTypeCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQObjectRegistryAttachedTypeCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQObjectRegistryAttachedTypeCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQObjectRegistryAttachedTypeCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQObjectRegistryAttachedTypeCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQObjectRegistryAttachedTypeCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQObjectRegistryAttachedTypeCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQObjectRegistryAttachedTypeCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQObjectRegistryAttachedType : public QObjectRegistryAttachedType {
public:
  using QObjectRegistryAttachedType::QObjectRegistryAttachedType;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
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

  //  void QObjectRegistryAttachedType::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQObjectRegistryAttachedTypeCall0 call = reinterpret_cast<CuteQObjectRegistryAttachedTypeCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QObjectRegistryAttachedType::classBegin();
  }

  //  void QObjectRegistryAttachedType::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQObjectRegistryAttachedTypeCall1 call = reinterpret_cast<CuteQObjectRegistryAttachedTypeCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QObjectRegistryAttachedType::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQObjectRegistryAttachedTypeCall2 call = reinterpret_cast<CuteQObjectRegistryAttachedTypeCall2>(taken[2]);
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
      CuteQObjectRegistryAttachedTypeCall3 call = reinterpret_cast<CuteQObjectRegistryAttachedTypeCall3>(taken[3]);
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
      CuteQObjectRegistryAttachedTypeCall4 call = reinterpret_cast<CuteQObjectRegistryAttachedTypeCall4>(taken[4]);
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
      CuteQObjectRegistryAttachedTypeCall5 call = reinterpret_cast<CuteQObjectRegistryAttachedTypeCall5>(taken[5]);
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
      CuteQObjectRegistryAttachedTypeCall6 call = reinterpret_cast<CuteQObjectRegistryAttachedTypeCall6>(taken[6]);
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
      CuteQObjectRegistryAttachedTypeCall7 call = reinterpret_cast<CuteQObjectRegistryAttachedTypeCall7>(taken[7]);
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
      CuteQObjectRegistryAttachedTypeCall8 call = reinterpret_cast<CuteQObjectRegistryAttachedTypeCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QObjectRegistryAttachedType::metaObject();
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
    return QObjectRegistryAttachedType::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QObjectRegistryAttachedType::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QObjectRegistryAttachedType10metaObjectEv(
    const QObjectRegistryAttachedType *self) {
  return self->metaObject();
}

//  void *QObjectRegistryAttachedType::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QObjectRegistryAttachedType11qt_metacastEPKc(
    QObjectRegistryAttachedType *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QObjectRegistryAttachedType::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QObjectRegistryAttachedType11qt_metacallEN11QMetaObject4CallEiPPv(
    QObjectRegistryAttachedType *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QObjectRegistryAttachedType::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QObjectRegistryAttachedType2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QObjectRegistryAttachedType::tr(s, c, n));
}

//  void QObjectRegistryAttachedType::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QObjectRegistryAttachedType22qt_qmlMarker_anonymousEv(
    QObjectRegistryAttachedType *self) {
  self->qt_qmlMarker_anonymous();
}

//  QObjectRegistryAttachedType::QObjectRegistryAttachedType(QObject *parent)
extern "C" Q_DECL_EXPORT
QObjectRegistryAttachedType *ritual_ZN27QObjectRegistryAttachedTypeC1EP7QObject(
    QObject *parent) {
  return new CuteQObjectRegistryAttachedType(parent);
}

//  QObjectRegistryAttachedType::~QObjectRegistryAttachedType()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QObjectRegistryAttachedTypeD1Ev(
    QObjectRegistryAttachedType *self) {
  delete self;
}

//  QString QObjectRegistryAttachedType::key() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QObjectRegistryAttachedType3keyEv(
    const QObjectRegistryAttachedType *self) {
  return new QString(self->key());
}

//  void QObjectRegistryAttachedType::setKey(const QString &key)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QObjectRegistryAttachedType6setKeyERK7QString(
    QObjectRegistryAttachedType *self,
    const QString *key) {
  self->setKey(*key);
}

//  void QObjectRegistryAttachedType::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QObjectRegistryAttachedType10classBeginEv(
    QObjectRegistryAttachedType *self) {
  self->classBegin();
}

//  void QObjectRegistryAttachedType::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QObjectRegistryAttachedType17componentCompleteEv(
    QObjectRegistryAttachedType *self) {
  self->componentComplete();
}

//  void QObjectRegistryAttachedType::keyChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QObjectRegistryAttachedType10keyChangedEv(
    QObjectRegistryAttachedType *self) {
  self->keyChanged();
}

//  QObjectRegistryAttachedType as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QObjectRegistryAttachedType_QQmlParserStatus(
    QObjectRegistryAttachedType *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQObjectRegistryAttachedType, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QObjectRegistryAttachedType(
    QObjectRegistryAttachedType *self,
    const char *key,
    void *call) {
  return static_cast<CuteQObjectRegistryAttachedType *>(self)->take(key, call);
}

//  the method list moc wrote for QObjectRegistryAttachedType, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QObjectRegistryAttachedType() {
  return &QObjectRegistryAttachedType::staticMetaObject;
}

//  void QObjectRegistryAttachedType::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QObjectRegistryAttachedType10classBeginEv(
    QObjectRegistryAttachedType *self) {
  self->QObjectRegistryAttachedType::classBegin();
}

//  void QObjectRegistryAttachedType::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QObjectRegistryAttachedType17componentCompleteEv(
    QObjectRegistryAttachedType *self) {
  self->QObjectRegistryAttachedType::componentComplete();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QObjectRegistryAttachedType::m_key
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QObjectRegistryAttachedType5m_key(
    QObjectRegistryAttachedType *self) {
  return new QString(self->m_key);
}

//  writes the data member QString QObjectRegistryAttachedType::m_key
extern "C" Q_DECL_EXPORT
void ritual_set_27QObjectRegistryAttachedType5m_key(
    QObjectRegistryAttachedType *self,
    const QString *value) {
  self->m_key = *value;
}

//  reads the data member bool
//      QObjectRegistryAttachedType::m_qmlSetupInProgress
extern "C" Q_DECL_EXPORT
bool ritual_get_27QObjectRegistryAttachedType20m_qmlSetupInProgress(
    QObjectRegistryAttachedType *self) {
  return self->m_qmlSetupInProgress;
}

//  writes the data member bool
//      QObjectRegistryAttachedType::m_qmlSetupInProgress
extern "C" Q_DECL_EXPORT
void ritual_set_27QObjectRegistryAttachedType20m_qmlSetupInProgress(
    QObjectRegistryAttachedType *self,
    bool value) {
  self->m_qmlSetupInProgress = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQmlDesignSupport/6.12.0/QtQmlDesignSupport/private/qobjectregistrysingleton_p.h>

//  reads the data member QPointer<QObjectRegistrySingleton>
//      QObjectRegistryAttachedType::m_registry
extern "C" Q_DECL_EXPORT
QObjectRegistrySingleton *ritual_get_27QObjectRegistryAttachedType10m_registry(
    QObjectRegistryAttachedType *self) {
  return (self->m_registry).data();
}

//  writes the data member QPointer<QObjectRegistrySingleton>
//      QObjectRegistryAttachedType::m_registry
extern "C" Q_DECL_EXPORT
void ritual_set_27QObjectRegistryAttachedType10m_registry(
    QObjectRegistryAttachedType *self,
    QObjectRegistrySingleton *value) {
  self->m_registry = QPointer<QObjectRegistrySingleton>(value);
}
