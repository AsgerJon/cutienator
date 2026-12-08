//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qlidsensor.h, Qt 6.12.0. Changes made here are lost.
#include <QtSensors/qlidsensor.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QLidReading that Python can take functions over in. Every QLidReading
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQLidReadingCall0)(const void *, QSensorReading *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLidReadingCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLidReadingCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLidReadingCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLidReadingCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLidReadingCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLidReadingCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLidReadingCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQLidReading : public QLidReading {
public:
  using QLidReading::QLidReading;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QSensorReading14copyValuesFromEPS_")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QLidReading::copyValuesFrom(QSensorReading *other)
  void copyValuesFrom(QSensorReading *other) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQLidReadingCall0 cuteCall = reinterpret_cast<CuteQLidReadingCall0>(taken[0]);
      cuteCall(this, other, &cuteHandled);
      if (cuteHandled) return;
    }
    QLidReading::copyValuesFrom(other);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQLidReadingCall1 cuteCall = reinterpret_cast<CuteQLidReadingCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQLidReadingCall2 cuteCall = reinterpret_cast<CuteQLidReadingCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQLidReadingCall3 cuteCall = reinterpret_cast<CuteQLidReadingCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQLidReadingCall4 cuteCall = reinterpret_cast<CuteQLidReadingCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQLidReadingCall5 cuteCall = reinterpret_cast<CuteQLidReadingCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQLidReadingCall6 cuteCall = reinterpret_cast<CuteQLidReadingCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQLidReadingCall7 cuteCall = reinterpret_cast<CuteQLidReadingCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QLidReading::metaObject();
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
    return QLidReading::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QLidReading::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QLidReading10metaObjectEv(
    const QLidReading *self) {
  return self->metaObject();
}

//  void *QLidReading::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QLidReading11qt_metacastEPKc(
    QLidReading *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QLidReading::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QLidReading11qt_metacallEN11QMetaObject4CallEiPPv(
    QLidReading *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QLidReading::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QLidReading2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QLidReading::tr(s, c, n));
}

//  QLidReading::QLidReading(QObject *parent)
extern "C" Q_DECL_EXPORT
QLidReading *ritual_ZN11QLidReadingC1EP7QObject(QObject *parent) {
  return new CuteQLidReading(parent);
}

//  QLidReading::~QLidReading()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLidReadingD1Ev(QLidReading *self) {
  delete self;
}

//  void QLidReading::copyValuesFrom(QSensorReading *other)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLidReading14copyValuesFromEP14QSensorReading(
    QLidReading *self,
    QSensorReading *other) {
  self->copyValuesFrom(other);
}

//  bool QLidReading::backLidClosed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QLidReading13backLidClosedEv(const QLidReading *self) {
  return self->backLidClosed();
}

//  void QLidReading::setBackLidClosed(bool closed)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLidReading16setBackLidClosedEb(
    QLidReading *self,
    bool closed) {
  self->setBackLidClosed(closed);
}

//  bool QLidReading::frontLidClosed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QLidReading14frontLidClosedEv(const QLidReading *self) {
  return self->frontLidClosed();
}

//  void QLidReading::setFrontLidClosed(bool closed)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLidReading17setFrontLidClosedEb(
    QLidReading *self,
    bool closed) {
  self->setFrontLidClosed(closed);
}

//  void QLidReading::backLidChanged(bool closed)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLidReading14backLidChangedEb(
    QLidReading *self,
    bool closed) {
  self->backLidChanged(closed);
}

//  void QLidReading::frontLidChanged(bool closed)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLidReading15frontLidChangedEb(
    QLidReading *self,
    bool closed) {
  self->frontLidChanged(closed);
}

//  a Python function taken by a CuteQLidReading, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLidReading(
    QLidReading *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLidReading *>(self)->take(key, call);
}

//  the method list moc wrote for QLidReading, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLidReading() {
  return &QLidReading::staticMetaObject;
}

//  void QLidReading::copyValuesFrom(QSensorReading *other)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QLidReading14copyValuesFromEP14QSensorReading(
    QLidReading *self,
    QSensorReading *other) {
  self->QLidReading::copyValuesFrom(other);
}
