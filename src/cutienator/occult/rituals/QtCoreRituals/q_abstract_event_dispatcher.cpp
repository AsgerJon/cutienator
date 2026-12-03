//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstracteventdispatcher.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QList>
#include <QtCore/QAbstractEventDispatcher>

//  A QAbstractEventDispatcher that Python can take functions over in. Every QAbstractEventDispatcher
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQAbstractEventDispatcherCall0)(const void *, int, int *);
typedef void (*CuteQAbstractEventDispatcherCall1)(const void *, QSocketNotifier *, int *);
typedef void (*CuteQAbstractEventDispatcherCall2)(const void *, QSocketNotifier *, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQAbstractEventDispatcherCall3)(const void *, int, qint64, int, QObject *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQAbstractEventDispatcherCall4)(const void *, int, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQAbstractEventDispatcherCall5)(const void *, QObject *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef const QList<QAbstractEventDispatcher::TimerInfo> * (*CuteQAbstractEventDispatcherCall6)(const void *, QObject *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef int (*CuteQAbstractEventDispatcherCall7)(const void *, int, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQAbstractEventDispatcherCall8)(const void *, int *);
typedef void (*CuteQAbstractEventDispatcherCall9)(const void *, int *);
typedef void (*CuteQAbstractEventDispatcherCall10)(const void *, int *);
typedef void (*CuteQAbstractEventDispatcherCall11)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractEventDispatcherCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractEventDispatcherCall13)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractEventDispatcherCall14)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractEventDispatcherCall15)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractEventDispatcherCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractEventDispatcherCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractEventDispatcherCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractEventDispatcher : public QAbstractEventDispatcher {
public:
  using QAbstractEventDispatcher::QAbstractEventDispatcher;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher13processEventsE6QFlagsIN10QEventLoop17ProcessEventsFlagEE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher22registerSocketNotifierEP15QSocketNotifier")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher24unregisterSocketNotifierEP15QSocketNotifier")) {
      taken[2] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher13registerTimerEixN2Qt9TimerTypeEP7QObject")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher15unregisterTimerEi")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher16unregisterTimersEP7QObject")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZNK24QAbstractEventDispatcher16registeredTimersEP7QObject")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher13remainingTimeEi")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher6wakeUpEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher9interruptEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher10startingUpEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher11closingDownEv")) {
      taken[11] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QAbstractEventDispatcher::processEvents(QEventLoop::ProcessEvent
  //      sFlags flags)
  bool processEvents(QEventLoop::ProcessEventsFlags flags) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall0 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QAbstractEventDispatcher::registerSocketNotifier(QSocketNotifier
  //      *notifier)
  void registerSocketNotifier(QSocketNotifier *notifier) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall1 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall1>(taken[1]);
      cuteCall(this, notifier, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      QAbstractEventDispatcher::unregisterSocketNotifier(QSocketNotifie
  //      r *notifier)
  void unregisterSocketNotifier(QSocketNotifier *notifier) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall2 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall2>(taken[2]);
      cuteCall(this, notifier, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  void QAbstractEventDispatcher::registerTimer(int timerId, qint64
  //      interval, Qt::TimerType timerType, QObject *object)
  void registerTimer(
      int timerId,
      qint64 interval,
      Qt::TimerType timerType,
      QObject *object) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall3 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall3>(taken[3]);
      cuteCall(this, timerId, interval, static_cast<int>(timerType), object, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QAbstractEventDispatcher::unregisterTimer(int timerId)
  bool unregisterTimer(int timerId) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall4 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, timerId, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QAbstractEventDispatcher::unregisterTimers(QObject *object)
  bool unregisterTimers(QObject *object) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall5 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, object, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  QList<TimerInfo> QAbstractEventDispatcher::registeredTimers(QObject
  //      *object) const
  QList<QAbstractEventDispatcher::TimerInfo> registeredTimers(
      QObject *object) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall6 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall6>(taken[6]);
      const QList<QAbstractEventDispatcher::TimerInfo> * cuteGiven = cuteCall(this, object, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QAbstractEventDispatcher::TimerInfo>();
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  int QAbstractEventDispatcher::remainingTime(int timerId)
  int remainingTime(int timerId) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall7 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall7>(taken[7]);
      int cuteGiven = cuteCall(this, timerId, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QAbstractEventDispatcher::wakeUp()
  void wakeUp() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall8 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QAbstractEventDispatcher::interrupt()
  void interrupt() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall9 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QAbstractEventDispatcher::startingUp()
  void startingUp() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall10 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractEventDispatcher::startingUp();
  }

  //  void QAbstractEventDispatcher::closingDown()
  void closingDown() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall11 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractEventDispatcher::closingDown();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall12 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall13 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall14 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall15 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall16 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall17 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall17>(taken[17]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherCall18 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherCall18>(taken[18]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractEventDispatcher::metaObject();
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
    return QAbstractEventDispatcher::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractEventDispatcher::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QAbstractEventDispatcher10metaObjectEv(
    const QAbstractEventDispatcher *self) {
  return self->metaObject();
}

//  void *QAbstractEventDispatcher::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QAbstractEventDispatcher11qt_metacastEPKc(
    QAbstractEventDispatcher *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractEventDispatcher::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QAbstractEventDispatcher11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractEventDispatcher *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractEventDispatcher::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QAbstractEventDispatcher2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractEventDispatcher::tr(s, c, n));
}

//  QAbstractEventDispatcherPrivate *QAbstractEventDispatcher::d_func()
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcherPrivate *ritual_ZN24QAbstractEventDispatcher6d_funcEv(
    QAbstractEventDispatcher *self) {
  return self->d_func();
}

//  const QAbstractEventDispatcherPrivate *QAbstractEventDispatcher::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QAbstractEventDispatcherPrivate *ritual_ZNK24QAbstractEventDispatcher6d_funcEv(
    const QAbstractEventDispatcher *self) {
  return self->d_func();
}

//  QAbstractEventDispatcher::~QAbstractEventDispatcher()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcherD1Ev(
    QAbstractEventDispatcher *self) {
  delete self;
}

//  QAbstractEventDispatcher *QAbstractEventDispatcher::instance(QThread
//      *thread)
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher *ritual_ZN24QAbstractEventDispatcher8instanceEP7QThread(
    QThread *thread) {
  return QAbstractEventDispatcher::instance(thread);
}

//  bool
//      QAbstractEventDispatcher::processEvents(QEventLoop::ProcessEventsFlag
//      s flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QAbstractEventDispatcher13processEventsE6QFlagsIN10QEventLoop17ProcessEventsFlagEE(
    QAbstractEventDispatcher *self,
    int flags) {
  return self->processEvents(
      QFlags<QEventLoop::ProcessEventsFlag>::fromInt(flags));
}

//  void QAbstractEventDispatcher::registerSocketNotifier(QSocketNotifier
//      *notifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher22registerSocketNotifierEP15QSocketNotifier(
    QAbstractEventDispatcher *self,
    QSocketNotifier *notifier) {
  self->registerSocketNotifier(notifier);
}

//  void QAbstractEventDispatcher::unregisterSocketNotifier(QSocketNotifier
//      *notifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher24unregisterSocketNotifierEP15QSocketNotifier(
    QAbstractEventDispatcher *self,
    QSocketNotifier *notifier) {
  self->unregisterSocketNotifier(notifier);
}

//  Qt::TimerId QAbstractEventDispatcher::registerTimer(Duration interval,
//      Qt::TimerType timerType, QObject *object)
extern "C" Q_DECL_EXPORT
Qt::TimerId ritual_ZN24QAbstractEventDispatcher13registerTimerENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEEN2Qt9TimerTypeEP7QObject(
    QAbstractEventDispatcher *self,
    long long interval,
    Qt::TimerType timerType,
    QObject *object) {
  return self->registerTimer(
      QAbstractEventDispatcher::Duration(interval),
      timerType,
      object);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  int QAbstractEventDispatcher::registerTimer(qint64 interval,
//      Qt::TimerType timerType, QObject *object)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QAbstractEventDispatcher13registerTimerExN2Qt9TimerTypeEP7QObject(
    QAbstractEventDispatcher *self,
    qint64 interval,
    Qt::TimerType timerType,
    QObject *object) {
  return self->registerTimer(interval, timerType, object);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  void QAbstractEventDispatcher::registerTimer(int timerId, qint64
//      interval, Qt::TimerType timerType, QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher13registerTimerEixN2Qt9TimerTypeEP7QObject(
    QAbstractEventDispatcher *self,
    int timerId,
    qint64 interval,
    Qt::TimerType timerType,
    QObject *object) {
  self->registerTimer(timerId, interval, timerType, object);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  bool QAbstractEventDispatcher::unregisterTimer(int timerId)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QAbstractEventDispatcher15unregisterTimerEi(
    QAbstractEventDispatcher *self,
    int timerId) {
  return self->unregisterTimer(timerId);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  bool QAbstractEventDispatcher::unregisterTimers(QObject *object)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QAbstractEventDispatcher16unregisterTimersEP7QObject(
    QAbstractEventDispatcher *self,
    QObject *object) {
  return self->unregisterTimers(object);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  QList<TimerInfo> QAbstractEventDispatcher::registeredTimers(QObject
//      *object) const
extern "C" Q_DECL_EXPORT
QList<QAbstractEventDispatcher::TimerInfo> *ritual_ZNK24QAbstractEventDispatcher16registeredTimersEP7QObject(
    const QAbstractEventDispatcher *self,
    QObject *object) {
  return new QList<QAbstractEventDispatcher::TimerInfo>(
      self->registeredTimers(
          object));
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  int QAbstractEventDispatcher::remainingTime(int timerId)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QAbstractEventDispatcher13remainingTimeEi(
    QAbstractEventDispatcher *self,
    int timerId) {
  return self->remainingTime(timerId);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  void QAbstractEventDispatcher::registerTimer(Qt::TimerId timerId,
//      Duration interval, Qt::TimerType timerType, QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher13registerTimerEN2Qt7TimerIdENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEENS0_9TimerTypeEP7QObject(
    QAbstractEventDispatcher *self,
    Qt::TimerId timerId,
    long long interval,
    Qt::TimerType timerType,
    QObject *object) {
  self->registerTimer(
      timerId,
      QAbstractEventDispatcher::Duration(interval),
      timerType,
      object);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  bool QAbstractEventDispatcher::unregisterTimer(Qt::TimerId timerId)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QAbstractEventDispatcher15unregisterTimerEN2Qt7TimerIdE(
    QAbstractEventDispatcher *self,
    Qt::TimerId timerId) {
  return self->unregisterTimer(timerId);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  QList<TimerInfoV2> QAbstractEventDispatcher::timersForObject(QObject
//      *object) const
extern "C" Q_DECL_EXPORT
QList<QAbstractEventDispatcher::TimerInfoV2> *ritual_ZNK24QAbstractEventDispatcher15timersForObjectEP7QObject(
    const QAbstractEventDispatcher *self,
    QObject *object) {
  return new QList<QAbstractEventDispatcher::TimerInfoV2>(
      self->timersForObject(
          object));
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  Duration QAbstractEventDispatcher::remainingTime(Qt::TimerId timerId)
//      const
extern "C" Q_DECL_EXPORT
long long ritual_ZNK24QAbstractEventDispatcher13remainingTimeEN2Qt7TimerIdE(
    const QAbstractEventDispatcher *self,
    Qt::TimerId timerId) {
  return static_cast<long long>(self->remainingTime(timerId).count());
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  void QAbstractEventDispatcher::wakeUp()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher6wakeUpEv(
    QAbstractEventDispatcher *self) {
  self->wakeUp();
}

//  void QAbstractEventDispatcher::interrupt()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher9interruptEv(
    QAbstractEventDispatcher *self) {
  self->interrupt();
}

//  void QAbstractEventDispatcher::startingUp()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher10startingUpEv(
    QAbstractEventDispatcher *self) {
  self->startingUp();
}

//  void QAbstractEventDispatcher::closingDown()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher11closingDownEv(
    QAbstractEventDispatcher *self) {
  self->closingDown();
}

//  void QAbstractEventDispatcher::installNativeEventFilter(QAbstractNativeEv
//      entFilter *filterObj)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher24installNativeEventFilterEP26QAbstractNativeEventFilter(
    QAbstractEventDispatcher *self,
    QAbstractNativeEventFilter *filterObj) {
  self->installNativeEventFilter(filterObj);
}

//  void QAbstractEventDispatcher::removeNativeEventFilter(QAbstractNativeEve
//      ntFilter *filterObj)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher23removeNativeEventFilterEP26QAbstractNativeEventFilter(
    QAbstractEventDispatcher *self,
    QAbstractNativeEventFilter *filterObj) {
  self->removeNativeEventFilter(filterObj);
}

//  bool QAbstractEventDispatcher::filterNativeEvent(const QByteArray
//      &eventType, void *message, qintptr *result)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QAbstractEventDispatcher17filterNativeEventERK10QByteArrayPvPx(
    QAbstractEventDispatcher *self,
    const QByteArray *eventType,
    void *message,
    qintptr *result) {
  return self->filterNativeEvent(*eventType, message, result);
}

//  void QAbstractEventDispatcher::aboutToBlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher12aboutToBlockEv(
    QAbstractEventDispatcher *self) {
  self->aboutToBlock();
}

//  void QAbstractEventDispatcher::awake()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractEventDispatcher5awakeEv(
    QAbstractEventDispatcher *self) {
  self->awake();
}

//  a Python function taken by a CuteQAbstractEventDispatcher, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractEventDispatcher(
    QAbstractEventDispatcher *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractEventDispatcher *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractEventDispatcher, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractEventDispatcher() {
  return &QAbstractEventDispatcher::staticMetaObject;
}

//  void QAbstractEventDispatcher::startingUp()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QAbstractEventDispatcher10startingUpEv(
    QAbstractEventDispatcher *self) {
  self->QAbstractEventDispatcher::startingUp();
}

//  void QAbstractEventDispatcher::closingDown()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QAbstractEventDispatcher11closingDownEv(
    QAbstractEventDispatcher *self) {
  self->QAbstractEventDispatcher::closingDown();
}

//  a QList<QAbstractEventDispatcher::TimerInfo> a ritual of
//      QAbstractEventDispatcher gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractEventDispatcher__QList_QAbstractEventDispatcher_TimerInfo(
    QList<QAbstractEventDispatcher::TimerInfo> *self) {
  delete self;
}

//  a QList<QAbstractEventDispatcher::TimerInfoV2> a ritual of
//      QAbstractEventDispatcher gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractEventDispatcher__QList_QAbstractEventDispatcher_TimerInfoV2(
    QList<QAbstractEventDispatcher::TimerInfoV2> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QAbstractEventDispatcher::QAbstractEventDispatcher(QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher *ritual_ZN24QAbstractEventDispatcherC1EP7QObject(
    QObject *parent) {
  return new CuteQAbstractEventDispatcher(parent);
}

//  QAbstractEventDispatcher::QAbstractEventDispatcher(QAbstractEventDispatch
//      erPrivate &a0, QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher *ritual_ZN24QAbstractEventDispatcherC1ER31QAbstractEventDispatcherPrivateP7QObject(
    QAbstractEventDispatcherPrivate *a0,
    QObject *parent) {
  return new CuteQAbstractEventDispatcher(*a0, parent);
}
