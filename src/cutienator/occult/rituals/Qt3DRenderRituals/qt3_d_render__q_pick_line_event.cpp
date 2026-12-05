//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qpicklineevent.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: 'd_func' gives
//  'Qt3DRender::QPickLineEventPrivate', written in full (the compiler did
//  not know the short name), and 'qt_metacast' is taken out (a Q_OBJECT
//  class gets 'metaObject' only). Kept as it is when the generator runs
//  again.
#include <Qt3DRender/qpicklineevent.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DRender::QPickLineEvent that Python can take functions over in. Every Qt3DRender::QPickLineEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QPickLineEventCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QPickLineEventCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPickLineEventCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPickLineEventCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPickLineEventCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPickLineEventCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPickLineEventCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QPickLineEvent : public Qt3DRender::QPickLineEvent {
public:
  using Qt3DRender::QPickLineEvent::QPickLineEvent;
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
      CuteQt3DRender_QPickLineEventCall0 call = reinterpret_cast<CuteQt3DRender_QPickLineEventCall0>(taken[0]);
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
      CuteQt3DRender_QPickLineEventCall1 call = reinterpret_cast<CuteQt3DRender_QPickLineEventCall1>(taken[1]);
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
      CuteQt3DRender_QPickLineEventCall2 call = reinterpret_cast<CuteQt3DRender_QPickLineEventCall2>(taken[2]);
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
      CuteQt3DRender_QPickLineEventCall3 call = reinterpret_cast<CuteQt3DRender_QPickLineEventCall3>(taken[3]);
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
      CuteQt3DRender_QPickLineEventCall4 call = reinterpret_cast<CuteQt3DRender_QPickLineEventCall4>(taken[4]);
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
      CuteQt3DRender_QPickLineEventCall5 call = reinterpret_cast<CuteQt3DRender_QPickLineEventCall5>(taken[5]);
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
      CuteQt3DRender_QPickLineEventCall6 call = reinterpret_cast<CuteQt3DRender_QPickLineEventCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QPickLineEvent::metaObject();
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
    return Qt3DRender::QPickLineEvent::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QPickLineEvent::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender14QPickLineEvent10metaObjectEv(
    const Qt3DRender::QPickLineEvent *self) {
  return self->metaObject();
}

//  QString Qt3DRender::QPickLineEvent::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender14QPickLineEvent2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QPickLineEvent::tr(s, c, n));
}

//  Qt3DRender::QPickLineEvent::QPickLineEvent()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickLineEvent *ritual_ZN10Qt3DRender14QPickLineEventC1Ev() {
  return new CuteQt3DRender_QPickLineEvent();
}

//  Qt3DRender::QPickLineEvent::QPickLineEvent(const QPointF &position, const
//      QVector3D &worldIntersection, const QVector3D &localIntersection,
//      float distance, uint edgeIndex, uint vertex1Index, uint vertex2Index,
//      Buttons button, int buttons, int modifiers)
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickLineEvent *ritual_ZN10Qt3DRender14QPickLineEventC1ERK7QPointFRK9QVector3DS6_fjjjNS_10QPickEvent7ButtonsEii(
    const QPointF *position,
    const QVector3D *worldIntersection,
    const QVector3D *localIntersection,
    float distance,
    uint edgeIndex,
    uint vertex1Index,
    uint vertex2Index,
    Qt3DRender::QPickEvent::Buttons button,
    int buttons,
    int modifiers) {
  return new CuteQt3DRender_QPickLineEvent(
      *position,
      *worldIntersection,
      *localIntersection,
      distance,
      edgeIndex,
      vertex1Index,
      vertex2Index,
      button,
      buttons,
      modifiers);
}

//  Qt3DRender::QPickLineEventPrivate *
//      Qt3DRender::QPickLineEvent::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickLineEventPrivate *ritual_ZN10Qt3DRender14QPickLineEvent6d_funcEv(
    Qt3DRender::QPickLineEvent *self) {
  return self->d_func();
}

//  const Qt3DRender::QPickLineEventPrivate *
//      Qt3DRender::QPickLineEvent::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QPickLineEventPrivate *ritual_ZNK10Qt3DRender14QPickLineEvent6d_funcEv(
    const Qt3DRender::QPickLineEvent *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DRender_QPickLineEvent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QPickLineEvent(
    Qt3DRender::QPickLineEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QPickLineEvent *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QPickLineEvent, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QPickLineEvent() {
  return &Qt3DRender::QPickLineEvent::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  uint Qt3DRender::QPickLineEvent::edgeIndex() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK10Qt3DRender14QPickLineEvent9edgeIndexEv(
    const Qt3DRender::QPickLineEvent *self) {
  return self->edgeIndex();
}

//  uint Qt3DRender::QPickLineEvent::vertex1Index() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK10Qt3DRender14QPickLineEvent12vertex1IndexEv(
    const Qt3DRender::QPickLineEvent *self) {
  return self->vertex1Index();
}

//  uint Qt3DRender::QPickLineEvent::vertex2Index() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK10Qt3DRender14QPickLineEvent12vertex2IndexEv(
    const Qt3DRender::QPickLineEvent *self) {
  return self->vertex2Index();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void *Qt3DRender::QPickLineEvent::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender14QPickLineEvent11qt_metacastEPKc(
    Qt3DRender::QPickLineEvent *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QPickLineEvent::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender14QPickLineEvent11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QPickLineEvent *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  Qt3DRender::QPickLineEvent::~QPickLineEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QPickLineEventD1Ev(
    Qt3DRender::QPickLineEvent *self) {
  delete self;
}
