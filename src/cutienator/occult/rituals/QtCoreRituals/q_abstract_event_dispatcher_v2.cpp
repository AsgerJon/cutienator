//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstracteventdispatcher.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-08 (Qt's public API alone): registerTimer,
//  unregisterTimer, registeredTimers and remainingTime of the old
//  integer-based API, which QAbstractEventDispatcherV2 overrides
//  privately, are called through Qt's public QAbstractEventDispatcher.
//  Edited by hand on 2026-12-12 (gap items of 2026-12-12, group core2):
//  the Cute++ class takes over Qt's two abstract methods it lacked,
//  registerTimer(Qt::TimerId, Duration, ...) and remainingTime(Qt::TimerId)
//  const, the span of time handed as its count of nanoseconds, and takes
//  the keys of the old, integer-based functions QAbstractEventDispatcherV2
//  declares 'final'; ritual_ZN26QAbstractEventDispatcherV2C1EP7QObject
//  makes one, for QAbstractEventDispatcherV2.__init__.
#include <QtCore/qglobal.h>
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/qstring.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QList>
#include <QtCore/QAbstractEventDispatcher>

//  A QAbstractEventDispatcherV2 that Python can take functions over in. Every QAbstractEventDispatcherV2
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQAbstractEventDispatcherV2Call0)(const void *, int, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef const QList<QAbstractEventDispatcher::TimerInfoV2> * (*CuteQAbstractEventDispatcherV2Call1)(const void *, QObject *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQAbstractEventDispatcherV2Call2)(const void *, int, const QDeadlineTimer *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQAbstractEventDispatcherV2Call3)(const void *, int, int *);
typedef void (*CuteQAbstractEventDispatcherV2Call4)(const void *, QSocketNotifier *, int *);
typedef void (*CuteQAbstractEventDispatcherV2Call5)(const void *, QSocketNotifier *, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQAbstractEventDispatcherV2Call6)(const void *, QObject *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQAbstractEventDispatcherV2Call7)(const void *, int *);
typedef void (*CuteQAbstractEventDispatcherV2Call8)(const void *, int *);
typedef void (*CuteQAbstractEventDispatcherV2Call9)(const void *, int *);
typedef void (*CuteQAbstractEventDispatcherV2Call10)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractEventDispatcherV2Call11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractEventDispatcherV2Call12)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractEventDispatcherV2Call13)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractEventDispatcherV2Call14)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractEventDispatcherV2Call15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractEventDispatcherV2Call16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractEventDispatcherV2Call17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  Added by hand on 2026-12-12: the two abstract methods of
//  QAbstractEventDispatcherV2 taking and giving a span of time, handed to
//  Python as its count of nanoseconds.
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQAbstractEventDispatcherV2Call18)(const void *, int, long long, int, QObject *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef long long (*CuteQAbstractEventDispatcherV2Call19)(const void *, int, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
class CuteQAbstractEventDispatcherV2 : public QAbstractEventDispatcherV2 {
public:
  using QAbstractEventDispatcherV2::QAbstractEventDispatcherV2;
  void *taken[20] = {};

  bool take(const char *key, void *call) {
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher15unregisterTimerEN2Qt7TimerIdE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZNK24QAbstractEventDispatcher15timersForObjectEP7QObject")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN26QAbstractEventDispatcherV225processEventsWithDeadlineE6QFlagsIN10QEventLoop17ProcessEventsFlagEE14QDeadlineTimer")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher13processEventsE6QFlagsIN10QEventLoop17ProcessEventsFlagEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher22registerSocketNotifierEP15QSocketNotifier")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher24unregisterSocketNotifierEP15QSocketNotifier")) {
      taken[5] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher16unregisterTimersEP7QObject")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher6wakeUpEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher9interruptEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher10startingUpEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher11closingDownEv")) {
      taken[10] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    //  Added by hand on 2026-12-12: the two abstract methods below, under
    //  the keys of the functions of QAbstractEventDispatcher they stand
    //  for, as unregisterTimer and timersForObject above.
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher13registerTimerEN2Qt7TimerIdENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEENS0_9TimerTypeEP7QObject")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZNK24QAbstractEventDispatcher13remainingTimeEN2Qt7TimerIdE")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    //  Added by hand on 2026-12-12: the old, integer-based registerTimer,
    //  unregisterTimer and remainingTime, which QAbstractEventDispatcherV2
    //  writes itself and declares 'final', so no class built on it takes
    //  them over: Qt runs its own, which calls the new function of the name
    //  taken above. A class of Python writing one of these names anew, for
    //  the new function, hands this key over as well, the name being one;
    //  it is taken, and nothing is kept for it. registeredTimers, final as
    //  well, has no new function of its name, and stays refused.
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN24QAbstractEventDispatcher13registerTimerEixN2Qt9TimerTypeEP7QObject")
        || !std::strcmp(key, "_ZN24QAbstractEventDispatcher15unregisterTimerEi")
        || !std::strcmp(key, "_ZN24QAbstractEventDispatcher13remainingTimeEi")) {
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    return false;
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  void QAbstractEventDispatcherV2::registerTimer(Qt::TimerId timerId,
  //      Duration interval, Qt::TimerType timerType, QObject *object)
  //  Added by hand on 2026-12-12: an abstract method of Qt, which the class
  //  of Python built on QAbstractEventDispatcherV2 writes; the span of time
  //  is handed over as its count of nanoseconds.
  void registerTimer(
      Qt::TimerId timerId,
      QAbstractEventDispatcher::Duration interval,
      Qt::TimerType timerType,
      QObject *object) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call18 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call18>(taken[18]);
      cuteCall(this, static_cast<int>(timerId), static_cast<long long>(interval.count()), static_cast<int>(timerType), object, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  Duration QAbstractEventDispatcherV2::remainingTime(Qt::TimerId timerId)
  //      const
  //  Added by hand on 2026-12-12: an abstract method of Qt, which the class
  //  of Python built on QAbstractEventDispatcherV2 writes, giving the count
  //  of nanoseconds. With no answer from Python it gives what Qt's own
  //  dispatchers give for a timer they do not know, Duration::min().
  QAbstractEventDispatcher::Duration remainingTime(
      Qt::TimerId timerId) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call19 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call19>(taken[19]);
      long long cuteGiven = cuteCall(this, static_cast<int>(timerId), &cuteHandled);
      if (cuteHandled) return QAbstractEventDispatcher::Duration(cuteGiven);
    }
    return QAbstractEventDispatcher::Duration::min();
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QAbstractEventDispatcherV2::unregisterTimer(Qt::TimerId timerId)
  bool unregisterTimer(Qt::TimerId timerId) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call0 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(timerId), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  QList<TimerInfoV2>
  //      QAbstractEventDispatcherV2::timersForObject(QObject *object)
  //      const
  QList<QAbstractEventDispatcher::TimerInfoV2> timersForObject(
      QObject *object) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call1 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call1>(taken[1]);
      const QList<QAbstractEventDispatcher::TimerInfoV2> * cuteGiven = cuteCall(this, object, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QAbstractEventDispatcher::TimerInfoV2>();
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QAbstractEventDispatcherV2::processEventsWithDeadline(QEventLoop
  //      ::ProcessEventsFlags flags, QDeadlineTimer deadline)
  bool processEventsWithDeadline(
      QEventLoop::ProcessEventsFlags flags,
      QDeadlineTimer deadline) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call2 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call2>(taken[2]);
      bool cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &deadline, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractEventDispatcherV2::processEventsWithDeadline(flags, deadline);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  bool QAbstractEventDispatcher::processEvents(QEventLoop::ProcessEvent
  //      sFlags flags)
  bool processEvents(QEventLoop::ProcessEventsFlags flags) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call3 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call3>(taken[3]);
      bool cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QAbstractEventDispatcher::registerSocketNotifier(QSocketNotifier
  //      *notifier)
  void registerSocketNotifier(QSocketNotifier *notifier) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call4 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call4>(taken[4]);
      cuteCall(this, notifier, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      QAbstractEventDispatcher::unregisterSocketNotifier(QSocketNotifie
  //      r *notifier)
  void unregisterSocketNotifier(QSocketNotifier *notifier) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call5 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call5>(taken[5]);
      cuteCall(this, notifier, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QAbstractEventDispatcher::unregisterTimers(QObject *object)
  bool unregisterTimers(QObject *object) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call6 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call6>(taken[6]);
      bool cuteGiven = cuteCall(this, object, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QAbstractEventDispatcher::wakeUp()
  void wakeUp() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call7 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QAbstractEventDispatcher::interrupt()
  void interrupt() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call8 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QAbstractEventDispatcher::startingUp()
  void startingUp() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call9 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractEventDispatcher::startingUp();
  }

  //  void QAbstractEventDispatcher::closingDown()
  void closingDown() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call10 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractEventDispatcher::closingDown();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call11 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call11>(taken[11]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call12 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call12>(taken[12]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call13 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call14 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call15 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call16 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call16>(taken[16]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAbstractEventDispatcherV2Call17 cuteCall = reinterpret_cast<CuteQAbstractEventDispatcherV2Call17>(taken[17]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractEventDispatcherV2::metaObject();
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
    return QAbstractEventDispatcherV2::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractEventDispatcherV2::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK26QAbstractEventDispatcherV210metaObjectEv(
    const QAbstractEventDispatcherV2 *self) {
  return self->metaObject();
}

//  void *QAbstractEventDispatcherV2::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN26QAbstractEventDispatcherV211qt_metacastEPKc(
    QAbstractEventDispatcherV2 *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractEventDispatcherV2::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QAbstractEventDispatcherV211qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractEventDispatcherV2 *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractEventDispatcherV2::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAbstractEventDispatcherV22trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractEventDispatcherV2::tr(s, c, n));
}

//  QAbstractEventDispatcherV2::QAbstractEventDispatcherV2(QObject *parent)
//  Added by hand on 2026-12-12, for QAbstractEventDispatcherV2.__init__:
//  the Cute++ class fills in every abstract method Qt leaves open now.
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcherV2 *ritual_ZN26QAbstractEventDispatcherV2C1EP7QObject(
    QObject *parent) {
  return new CuteQAbstractEventDispatcherV2(parent);
}

//  QAbstractEventDispatcherV2::~QAbstractEventDispatcherV2()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractEventDispatcherV2D1Ev(
    QAbstractEventDispatcherV2 *self) {
  delete self;
}

//  void QAbstractEventDispatcherV2::registerTimer(Qt::TimerId timerId,
//      Duration interval, Qt::TimerType timerType, QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractEventDispatcherV213registerTimerEN2Qt7TimerIdENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEENS0_9TimerTypeEP7QObject(
    QAbstractEventDispatcherV2 *self,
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

//  bool QAbstractEventDispatcherV2::unregisterTimer(Qt::TimerId timerId)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QAbstractEventDispatcherV215unregisterTimerEN2Qt7TimerIdE(
    QAbstractEventDispatcherV2 *self,
    Qt::TimerId timerId) {
  return self->unregisterTimer(timerId);
}

//  QList<TimerInfoV2> QAbstractEventDispatcherV2::timersForObject(QObject
//      *object) const
extern "C" Q_DECL_EXPORT
QList<QAbstractEventDispatcher::TimerInfoV2> *ritual_ZNK26QAbstractEventDispatcherV215timersForObjectEP7QObject(
    const QAbstractEventDispatcherV2 *self,
    QObject *object) {
  return new QList<QAbstractEventDispatcher::TimerInfoV2>(
      self->timersForObject(
          object));
}

//  Duration QAbstractEventDispatcherV2::remainingTime(Qt::TimerId timerId)
//      const
extern "C" Q_DECL_EXPORT
long long ritual_ZNK26QAbstractEventDispatcherV213remainingTimeEN2Qt7TimerIdE(
    const QAbstractEventDispatcherV2 *self,
    Qt::TimerId timerId) {
  return static_cast<long long>(self->remainingTime(timerId).count());
}

//  bool QAbstractEventDispatcherV2::processEventsWithDeadline(QEventLoop::Pr
//      ocessEventsFlags flags, QDeadlineTimer deadline)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QAbstractEventDispatcherV225processEventsWithDeadlineE6QFlagsIN10QEventLoop17ProcessEventsFlagEE14QDeadlineTimer(
    QAbstractEventDispatcherV2 *self,
    int flags,
    const QDeadlineTimer *deadline) {
  return self->processEventsWithDeadline(
      QFlags<QEventLoop::ProcessEventsFlag>::fromInt(flags),
      *deadline);
}

//  void QAbstractEventDispatcherV2::registerTimer(int timerId, qint64
//      interval, Qt::TimerType timerType, QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractEventDispatcherV213registerTimerEixN2Qt9TimerTypeEP7QObject(
    QAbstractEventDispatcherV2 *self,
    int timerId,
    qint64 interval,
    Qt::TimerType timerType,
    QObject *object) {
  //  Through Qt's public base, whose virtual function this one overrides
  //  privately (by hand on 2026-12-08): the same code runs.
  static_cast<QAbstractEventDispatcher *>(self)->registerTimer(
      timerId, interval, timerType, object);
}

//  bool QAbstractEventDispatcherV2::unregisterTimer(int timerId)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QAbstractEventDispatcherV215unregisterTimerEi(
    QAbstractEventDispatcherV2 *self,
    int timerId) {
  //  Through Qt's public base (by hand on 2026-12-08), as above.
  return static_cast<QAbstractEventDispatcher *>(self)->unregisterTimer(
      timerId);
}

//  QList<TimerInfo> QAbstractEventDispatcherV2::registeredTimers(QObject
//      *object) const
extern "C" Q_DECL_EXPORT
QList<QAbstractEventDispatcher::TimerInfo> *ritual_ZNK26QAbstractEventDispatcherV216registeredTimersEP7QObject(
    const QAbstractEventDispatcherV2 *self,
    QObject *object) {
  return new QList<QAbstractEventDispatcher::TimerInfo>(
      //  Through Qt's public base (by hand on 2026-12-08), as above.
      static_cast<const QAbstractEventDispatcher *>(self)->registeredTimers(
          object));
}

//  int QAbstractEventDispatcherV2::remainingTime(int timerId)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QAbstractEventDispatcherV213remainingTimeEi(
    QAbstractEventDispatcherV2 *self,
    int timerId) {
  //  Through Qt's public base (by hand on 2026-12-08), as above.
  return static_cast<QAbstractEventDispatcher *>(self)->remainingTime(
      timerId);
}

//  a Python function taken by a CuteQAbstractEventDispatcherV2, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractEventDispatcherV2(
    QAbstractEventDispatcherV2 *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractEventDispatcherV2 *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractEventDispatcherV2, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractEventDispatcherV2() {
  return &QAbstractEventDispatcherV2::staticMetaObject;
}

//  bool QAbstractEventDispatcherV2::processEventsWithDeadline(QEventLoop::Pr
//      ocessEventsFlags flags, QDeadlineTimer deadline)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN26QAbstractEventDispatcherV225processEventsWithDeadlineE6QFlagsIN10QEventLoop17ProcessEventsFlagEE14QDeadlineTimer(
    QAbstractEventDispatcherV2 *self,
    int flags,
    const QDeadlineTimer *deadline) {
  return self->QAbstractEventDispatcherV2::processEventsWithDeadline(
      QFlags<QEventLoop::ProcessEventsFlag>::fromInt(flags),
      *deadline);
}

//  a QList<QAbstractEventDispatcher::TimerInfoV2> a ritual of
//      QAbstractEventDispatcherV2 gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractEventDispatcherV2__QList_QAbstractEventDispatcher_TimerInfoV2(
    QList<QAbstractEventDispatcher::TimerInfoV2> *self) {
  delete self;
}

//  a QList<QAbstractEventDispatcher::TimerInfo> a ritual of
//      QAbstractEventDispatcherV2 gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractEventDispatcherV2__QList_QAbstractEventDispatcher_TimerInfo(
    QList<QAbstractEventDispatcher::TimerInfo> *self) {
  delete self;
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
