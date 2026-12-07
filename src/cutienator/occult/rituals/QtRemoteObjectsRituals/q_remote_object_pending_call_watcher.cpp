//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qremoteobjectpendingcall.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtRemoteObjects/qremoteobjectpendingcall.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QRemoteObjectPendingCallWatcher that Python can take functions over in. Every QRemoteObjectPendingCallWatcher
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectPendingCallWatcherCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectPendingCallWatcherCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectPendingCallWatcherCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectPendingCallWatcherCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectPendingCallWatcherCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectPendingCallWatcherCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectPendingCallWatcherCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRemoteObjectPendingCallWatcher : public QRemoteObjectPendingCallWatcher {
public:
  using QRemoteObjectPendingCallWatcher::QRemoteObjectPendingCallWatcher;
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
      CuteQRemoteObjectPendingCallWatcherCall0 call = reinterpret_cast<CuteQRemoteObjectPendingCallWatcherCall0>(taken[0]);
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
      CuteQRemoteObjectPendingCallWatcherCall1 call = reinterpret_cast<CuteQRemoteObjectPendingCallWatcherCall1>(taken[1]);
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
      CuteQRemoteObjectPendingCallWatcherCall2 call = reinterpret_cast<CuteQRemoteObjectPendingCallWatcherCall2>(taken[2]);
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
      CuteQRemoteObjectPendingCallWatcherCall3 call = reinterpret_cast<CuteQRemoteObjectPendingCallWatcherCall3>(taken[3]);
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
      CuteQRemoteObjectPendingCallWatcherCall4 call = reinterpret_cast<CuteQRemoteObjectPendingCallWatcherCall4>(taken[4]);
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
      CuteQRemoteObjectPendingCallWatcherCall5 call = reinterpret_cast<CuteQRemoteObjectPendingCallWatcherCall5>(taken[5]);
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
      CuteQRemoteObjectPendingCallWatcherCall6 call = reinterpret_cast<CuteQRemoteObjectPendingCallWatcherCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QRemoteObjectPendingCallWatcher::metaObject();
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
    return QRemoteObjectPendingCallWatcher::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRemoteObjectPendingCallWatcher::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK31QRemoteObjectPendingCallWatcher10metaObjectEv(
    const QRemoteObjectPendingCallWatcher *self) {
  return self->metaObject();
}

//  void *QRemoteObjectPendingCallWatcher::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN31QRemoteObjectPendingCallWatcher11qt_metacastEPKc(
    QRemoteObjectPendingCallWatcher *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRemoteObjectPendingCallWatcher::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN31QRemoteObjectPendingCallWatcher11qt_metacallEN11QMetaObject4CallEiPPv(
    QRemoteObjectPendingCallWatcher *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRemoteObjectPendingCallWatcher::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN31QRemoteObjectPendingCallWatcher2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRemoteObjectPendingCallWatcher::tr(s, c, n));
}

//  QRemoteObjectPendingCallWatcher::QRemoteObjectPendingCallWatcher(const
//      QRemoteObjectPendingCall &call, QObject *parent)
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCallWatcher *ritual_ZN31QRemoteObjectPendingCallWatcherC1ERK24QRemoteObjectPendingCallP7QObject(
    const QRemoteObjectPendingCall *call,
    QObject *parent) {
  return new CuteQRemoteObjectPendingCallWatcher(*call, parent);
}

//  QRemoteObjectPendingCallWatcher::~QRemoteObjectPendingCallWatcher()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QRemoteObjectPendingCallWatcherD1Ev(
    QRemoteObjectPendingCallWatcher *self) {
  delete self;
}

//  bool QRemoteObjectPendingCallWatcher::isFinished() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QRemoteObjectPendingCallWatcher10isFinishedEv(
    const QRemoteObjectPendingCallWatcher *self) {
  return self->isFinished();
}

//  void QRemoteObjectPendingCallWatcher::waitForFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QRemoteObjectPendingCallWatcher15waitForFinishedEv(
    QRemoteObjectPendingCallWatcher *self) {
  self->waitForFinished();
}

//  void
//      QRemoteObjectPendingCallWatcher::finished(QRemoteObjectPendingCallWat
//      cher *self_)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QRemoteObjectPendingCallWatcher8finishedEPS_(
    QRemoteObjectPendingCallWatcher *self,
    QRemoteObjectPendingCallWatcher *self_) {
  self->finished(self_);
}

//  QRemoteObjectPendingCallWatcherPrivate
//      *QRemoteObjectPendingCallWatcher::d_func()
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCallWatcherPrivate *ritual_ZN31QRemoteObjectPendingCallWatcher6d_funcEv(
    QRemoteObjectPendingCallWatcher *self) {
  return self->d_func();
}

//  const QRemoteObjectPendingCallWatcherPrivate
//      *QRemoteObjectPendingCallWatcher::d_func() const
extern "C" Q_DECL_EXPORT
const QRemoteObjectPendingCallWatcherPrivate *ritual_ZNK31QRemoteObjectPendingCallWatcher6d_funcEv(
    const QRemoteObjectPendingCallWatcher *self) {
  return self->d_func();
}

//  QRemoteObjectPendingCallWatcher as the QRemoteObjectPendingCall it is
//      built on
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCall *ritual_cast_QRemoteObjectPendingCallWatcher_QRemoteObjectPendingCall(
    QRemoteObjectPendingCallWatcher *self) {
  return static_cast<QRemoteObjectPendingCall *>(self);
}

//  a Python function taken by a CuteQRemoteObjectPendingCallWatcher, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectPendingCallWatcher(
    QRemoteObjectPendingCallWatcher *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectPendingCallWatcher *>(self)->take(key, call);
}

//  the method list moc wrote for QRemoteObjectPendingCallWatcher, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRemoteObjectPendingCallWatcher() {
  return &QRemoteObjectPendingCallWatcher::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QRemoteObjectPendingCallWatcher *>::QList()
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectPendingCallWatcher *> *ritual_list_make_QRemoteObjectPendingCallWatcher_ptr() {
  return new QList<QRemoteObjectPendingCallWatcher *>();
}

//  void QList<QRemoteObjectPendingCallWatcher *>::append(const
//      QRemoteObjectPendingCallWatcher * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRemoteObjectPendingCallWatcher_ptr(
    QList<QRemoteObjectPendingCallWatcher *> *self,
    QRemoteObjectPendingCallWatcher *element) {
  self->append(element);
}

//  qsizetype QList<QRemoteObjectPendingCallWatcher *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRemoteObjectPendingCallWatcher_ptr(
    const QList<QRemoteObjectPendingCallWatcher *> *self) {
  return self->size();
}

//  const QRemoteObjectPendingCallWatcher *
//      &QList<QRemoteObjectPendingCallWatcher *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRemoteObjectPendingCallWatcher *ritual_list_at_QRemoteObjectPendingCallWatcher_ptr(
    const QList<QRemoteObjectPendingCallWatcher *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QRemoteObjectPendingCallWatcher *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRemoteObjectPendingCallWatcher_ptr(
    QList<QRemoteObjectPendingCallWatcher *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QRemoteObjectPendingCallWatcher *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRemoteObjectPendingCallWatcher_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QRemoteObjectPendingCallWatcher *>>());
}

//  the QMetaSequence of QList<QRemoteObjectPendingCallWatcher *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRemoteObjectPendingCallWatcher_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRemoteObjectPendingCallWatcher *>>());
}
