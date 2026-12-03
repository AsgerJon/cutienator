//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/q3dobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtDataVisualization/q3dobject.h>
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Q3DObject that Python can take functions over in. Every Q3DObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQ3DObjectCall0)(const void *, const Q3DObject *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQ3DObjectCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQ3DObjectCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DObjectCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DObjectCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DObjectCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DObjectCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DObjectCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQ3DObject : public Q3DObject {
public:
  using Q3DObject::Q3DObject;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9Q3DObject14copyValuesFromERKS_")) {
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

  //  void Q3DObject::copyValuesFrom(const Q3DObject &source)
  void copyValuesFrom(const Q3DObject &source) override {
    if (taken[0]) {
      int handled = 0;
      CuteQ3DObjectCall0 call = reinterpret_cast<CuteQ3DObjectCall0>(taken[0]);
      call(this, &source, &handled);
      if (handled) return;
    }
    Q3DObject::copyValuesFrom(source);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQ3DObjectCall1 call = reinterpret_cast<CuteQ3DObjectCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQ3DObjectCall2 call = reinterpret_cast<CuteQ3DObjectCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQ3DObjectCall3 call = reinterpret_cast<CuteQ3DObjectCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQ3DObjectCall4 call = reinterpret_cast<CuteQ3DObjectCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQ3DObjectCall5 call = reinterpret_cast<CuteQ3DObjectCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQ3DObjectCall6 call = reinterpret_cast<CuteQ3DObjectCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQ3DObjectCall7 call = reinterpret_cast<CuteQ3DObjectCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : Q3DObject::metaObject();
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
    return Q3DObject::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Q3DObject::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9Q3DObject10metaObjectEv(
    const Q3DObject *self) {
  return self->metaObject();
}

//  void *Q3DObject::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9Q3DObject11qt_metacastEPKc(Q3DObject *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int Q3DObject::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9Q3DObject11qt_metacallEN11QMetaObject4CallEiPPv(
    Q3DObject *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Q3DObject::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9Q3DObject2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Q3DObject::tr(s, c, n));
}

//  Q3DObject::Q3DObject(QObject *parent)
extern "C" Q_DECL_EXPORT
Q3DObject *ritual_ZN9Q3DObjectC1EP7QObject(QObject *parent) {
  return new CuteQ3DObject(parent);
}

//  Q3DObject::~Q3DObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DObjectD1Ev(Q3DObject *self) {
  delete self;
}

//  void Q3DObject::copyValuesFrom(const Q3DObject &source)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DObject14copyValuesFromERKS_(
    Q3DObject *self,
    const Q3DObject *source) {
  self->copyValuesFrom(*source);
}

//  Q3DScene *Q3DObject::parentScene()
extern "C" Q_DECL_EXPORT
Q3DScene *ritual_ZN9Q3DObject11parentSceneEv(Q3DObject *self) {
  return self->parentScene();
}

//  QVector3D Q3DObject::position() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK9Q3DObject8positionEv(const Q3DObject *self) {
  return new QVector3D(self->position());
}

//  void Q3DObject::setPosition(const QVector3D &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DObject11setPositionERK9QVector3D(
    Q3DObject *self,
    const QVector3D *position) {
  self->setPosition(*position);
}

//  void Q3DObject::positionChanged(const QVector3D &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DObject15positionChangedERK9QVector3D(
    Q3DObject *self,
    const QVector3D *position) {
  self->positionChanged(*position);
}

//  void Q3DObject::setDirty(bool dirty)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Q3DObject8setDirtyEb(Q3DObject *self, bool dirty) {
  self->setDirty(dirty);
}

//  bool Q3DObject::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9Q3DObject7isDirtyEv(const Q3DObject *self) {
  return self->isDirty();
}

//  a Python function taken by a CuteQ3DObject, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_Q3DObject(Q3DObject *self, const char *key, void *call) {
  return static_cast<CuteQ3DObject *>(self)->take(key, call);
}

//  the method list moc wrote for Q3DObject, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Q3DObject() {
  return &Q3DObject::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Q3DObject::copyValuesFrom(const Q3DObject &source)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9Q3DObject14copyValuesFromERKS_(
    Q3DObject *self,
    const Q3DObject *source) {
  self->Q3DObject::copyValuesFrom(*source);
}
