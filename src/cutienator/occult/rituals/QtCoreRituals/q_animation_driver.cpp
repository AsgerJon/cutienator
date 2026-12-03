//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstractanimation.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/qabstractanimation.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QAnimationDriver may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAnimationDriver : QAnimationDriver {
  using QAnimationDriver::start;
  using QAnimationDriver::stop;
};

//  A QAnimationDriver that Python can take functions over in. Every QAnimationDriver
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(animation)
typedef void (*CuteQAnimationDriverCall0)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef qint64 (*CuteQAnimationDriverCall1)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQAnimationDriverCall2)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
typedef void (*CuteQAnimationDriverCall3)(const void *, int *);
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAnimationDriverCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAnimationDriverCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAnimationDriverCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAnimationDriverCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAnimationDriverCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAnimationDriverCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAnimationDriverCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAnimationDriver : public QAnimationDriver {
public:
  using QAnimationDriver::QAnimationDriver;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN16QAnimationDriver7advanceEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZNK16QAnimationDriver7elapsedEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN16QAnimationDriver5startEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN16QAnimationDriver4stopEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(animation)
  //  void QAnimationDriver::advance()
  void advance() override {
    if (taken[0]) {
      int handled = 0;
      CuteQAnimationDriverCall0 call = reinterpret_cast<CuteQAnimationDriverCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QAnimationDriver::advance();
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  qint64 QAnimationDriver::elapsed() const
  qint64 elapsed() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQAnimationDriverCall1 call = reinterpret_cast<CuteQAnimationDriverCall1>(taken[1]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QAnimationDriver::elapsed();
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QAnimationDriver::start()
  void start() override {
    if (taken[2]) {
      int handled = 0;
      CuteQAnimationDriverCall2 call = reinterpret_cast<CuteQAnimationDriverCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QAnimationDriver::start();
  }
#endif  // QT_CONFIG(animation)

#if QT_CONFIG(animation)
  //  void QAnimationDriver::stop()
  void stop() override {
    if (taken[3]) {
      int handled = 0;
      CuteQAnimationDriverCall3 call = reinterpret_cast<CuteQAnimationDriverCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QAnimationDriver::stop();
  }
#endif  // QT_CONFIG(animation)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQAnimationDriverCall4 call = reinterpret_cast<CuteQAnimationDriverCall4>(taken[4]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQAnimationDriverCall5 call = reinterpret_cast<CuteQAnimationDriverCall5>(taken[5]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQAnimationDriverCall6 call = reinterpret_cast<CuteQAnimationDriverCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQAnimationDriverCall7 call = reinterpret_cast<CuteQAnimationDriverCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQAnimationDriverCall8 call = reinterpret_cast<CuteQAnimationDriverCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQAnimationDriverCall9 call = reinterpret_cast<CuteQAnimationDriverCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQAnimationDriverCall10 call = reinterpret_cast<CuteQAnimationDriverCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QAnimationDriver::metaObject();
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
    return QAnimationDriver::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAnimationDriver::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QAnimationDriver10metaObjectEv(
    const QAnimationDriver *self) {
  return self->metaObject();
}

//  void *QAnimationDriver::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QAnimationDriver11qt_metacastEPKc(
    QAnimationDriver *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAnimationDriver::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QAnimationDriver11qt_metacallEN11QMetaObject4CallEiPPv(
    QAnimationDriver *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAnimationDriver::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QAnimationDriver2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAnimationDriver::tr(s, c, n));
}

//  QAnimationDriverPrivate *QAnimationDriver::d_func()
extern "C" Q_DECL_EXPORT
QAnimationDriverPrivate *ritual_ZN16QAnimationDriver6d_funcEv(
    QAnimationDriver *self) {
  return self->d_func();
}

//  const QAnimationDriverPrivate *QAnimationDriver::d_func() const
extern "C" Q_DECL_EXPORT
const QAnimationDriverPrivate *ritual_ZNK16QAnimationDriver6d_funcEv(
    const QAnimationDriver *self) {
  return self->d_func();
}

//  QAnimationDriver::QAnimationDriver(QObject *parent)
extern "C" Q_DECL_EXPORT
QAnimationDriver *ritual_ZN16QAnimationDriverC1EP7QObject(QObject *parent) {
  return new CuteQAnimationDriver(parent);
}

//  QAnimationDriver::~QAnimationDriver()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAnimationDriverD1Ev(QAnimationDriver *self) {
  delete self;
}

//  void QAnimationDriver::advance()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAnimationDriver7advanceEv(QAnimationDriver *self) {
  self->advance();
}

//  void QAnimationDriver::install()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAnimationDriver7installEv(QAnimationDriver *self) {
  self->install();
}

//  void QAnimationDriver::uninstall()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAnimationDriver9uninstallEv(QAnimationDriver *self) {
  self->uninstall();
}

//  bool QAnimationDriver::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QAnimationDriver9isRunningEv(const QAnimationDriver *self) {
  return self->isRunning();
}

//  qint64 QAnimationDriver::elapsed() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK16QAnimationDriver7elapsedEv(const QAnimationDriver *self) {
  return self->elapsed();
}

//  void QAnimationDriver::started()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAnimationDriver7startedEv(QAnimationDriver *self) {
  self->started();
}

//  void QAnimationDriver::stopped()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAnimationDriver7stoppedEv(QAnimationDriver *self) {
  self->stopped();
}

//  void QAnimationDriver::advanceAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAnimationDriver16advanceAnimationEv(
    QAnimationDriver *self) {
  self->advanceAnimation();
}

//  void QAnimationDriver::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAnimationDriver5startEv(QAnimationDriver *self) {
  self->start();
}

//  void QAnimationDriver::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAnimationDriver4stopEv(QAnimationDriver *self) {
  self->stop();
}

//  QAnimationDriver::QAnimationDriver(QAnimationDriverPrivate &dd, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QAnimationDriver *ritual_ZN16QAnimationDriverC1ER23QAnimationDriverPrivateP7QObject(
    QAnimationDriverPrivate *dd,
    QObject *parent) {
  return new CuteQAnimationDriver(*dd, parent);
}

//  a Python function taken by a CuteQAnimationDriver, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAnimationDriver(
    QAnimationDriver *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAnimationDriver *>(self)->take(key, call);
}

//  the method list moc wrote for QAnimationDriver, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAnimationDriver() {
  return &QAnimationDriver::staticMetaObject;
}

//  void QAnimationDriver::advance()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QAnimationDriver7advanceEv(QAnimationDriver *self) {
  self->QAnimationDriver::advance();
}

//  qint64 QAnimationDriver::elapsed() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK16QAnimationDriver7elapsedEv(
    const QAnimationDriver *self) {
  return self->QAnimationDriver::elapsed();
}

//  void QAnimationDriver::start()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QAnimationDriver5startEv(QAnimationDriver *self) {
  static_cast<OwnQAnimationDriver *>(self)->OwnQAnimationDriver::start();
}

//  void QAnimationDriver::stop()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QAnimationDriver4stopEv(QAnimationDriver *self) {
  static_cast<OwnQAnimationDriver *>(self)->OwnQAnimationDriver::stop();
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
