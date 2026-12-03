//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qsetfence.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qsetfence.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DRender::QSetFence that Python can take functions over in. Every Qt3DRender::QSetFence
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QSetFenceCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QSetFenceCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSetFenceCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSetFenceCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSetFenceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSetFenceCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSetFenceCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QSetFence : public Qt3DRender::QSetFence {
public:
  using Qt3DRender::QSetFence::QSetFence;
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
      CuteQt3DRender_QSetFenceCall0 call = reinterpret_cast<CuteQt3DRender_QSetFenceCall0>(taken[0]);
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
      CuteQt3DRender_QSetFenceCall1 call = reinterpret_cast<CuteQt3DRender_QSetFenceCall1>(taken[1]);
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
      CuteQt3DRender_QSetFenceCall2 call = reinterpret_cast<CuteQt3DRender_QSetFenceCall2>(taken[2]);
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
      CuteQt3DRender_QSetFenceCall3 call = reinterpret_cast<CuteQt3DRender_QSetFenceCall3>(taken[3]);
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
      CuteQt3DRender_QSetFenceCall4 call = reinterpret_cast<CuteQt3DRender_QSetFenceCall4>(taken[4]);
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
      CuteQt3DRender_QSetFenceCall5 call = reinterpret_cast<CuteQt3DRender_QSetFenceCall5>(taken[5]);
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
      CuteQt3DRender_QSetFenceCall6 call = reinterpret_cast<CuteQt3DRender_QSetFenceCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QSetFence::metaObject();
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
    return Qt3DRender::QSetFence::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QSetFence::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender9QSetFence10metaObjectEv(
    const Qt3DRender::QSetFence *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QSetFence::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender9QSetFence11qt_metacastEPKc(
    Qt3DRender::QSetFence *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QSetFence::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender9QSetFence11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QSetFence *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QSetFence::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender9QSetFence2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QSetFence::tr(s, c, n));
}

//  Qt3DRender::QSetFence::QSetFence(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QSetFence *ritual_ZN10Qt3DRender9QSetFenceC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QSetFence(parent);
}

//  Qt3DRender::QSetFence::~QSetFence()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender9QSetFenceD1Ev(Qt3DRender::QSetFence *self) {
  delete self;
}

//  HandleType Qt3DRender::QSetFence::handleType() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QSetFence::HandleType ritual_ZNK10Qt3DRender9QSetFence10handleTypeEv(
    const Qt3DRender::QSetFence *self) {
  return self->handleType();
}

//  QVariant Qt3DRender::QSetFence::handle() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK10Qt3DRender9QSetFence6handleEv(
    const Qt3DRender::QSetFence *self) {
  return new QVariant(self->handle());
}

//  void Qt3DRender::QSetFence::handleTypeChanged(HandleType handleType)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender9QSetFence17handleTypeChangedENS0_10HandleTypeE(
    Qt3DRender::QSetFence *self,
    Qt3DRender::QSetFence::HandleType handleType) {
  self->handleTypeChanged(handleType);
}

//  void Qt3DRender::QSetFence::handleChanged(QVariant handle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender9QSetFence13handleChangedE8QVariant(
    Qt3DRender::QSetFence *self,
    const QVariant *handle) {
  self->handleChanged(*handle);
}

//  Qt3DRender::QSetFence::QSetFence(QSetFencePrivate &dd, Qt3DCore::QNode
//      *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QSetFence *ritual_ZN10Qt3DRender9QSetFenceC1ERNS_16QSetFencePrivateEPN8Qt3DCore5QNodeE(
    Qt3DRender::QSetFencePrivate *dd,
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QSetFence(*dd, parent);
}

//  QSetFencePrivate *Qt3DRender::QSetFence::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QSetFencePrivate *ritual_ZN10Qt3DRender9QSetFence6d_funcEv(
    Qt3DRender::QSetFence *self) {
  return self->d_func();
}

//  const QSetFencePrivate *Qt3DRender::QSetFence::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QSetFencePrivate *ritual_ZNK10Qt3DRender9QSetFence6d_funcEv(
    const Qt3DRender::QSetFence *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DRender_QSetFence, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QSetFence(
    Qt3DRender::QSetFence *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QSetFence *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QSetFence, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QSetFence() {
  return &Qt3DRender::QSetFence::staticMetaObject;
}
