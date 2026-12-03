//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractanimation_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qabstractanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QUnifiedTimer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQUnifiedTimer : QUnifiedTimer {
  using QUnifiedTimer::timerEvent;
};

//  A QUnifiedTimer that Python can take functions over in. Every QUnifiedTimer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
typedef void (*CuteQUnifiedTimerCall0)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQUnifiedTimerCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQUnifiedTimerCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUnifiedTimerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUnifiedTimerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUnifiedTimerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUnifiedTimerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQUnifiedTimer : public QUnifiedTimer {
public:
  using QUnifiedTimer::QUnifiedTimer;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(animation)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)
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
#if QT_CONFIG(animation)
  //  void QUnifiedTimer::timerEvent(QTimerEvent *a0)
  void timerEvent(QTimerEvent *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQUnifiedTimerCall0 call = reinterpret_cast<CuteQUnifiedTimerCall0>(taken[0]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QUnifiedTimer::timerEvent(a0);
  }
#endif  // QT_CONFIG(animation)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQUnifiedTimerCall1 call = reinterpret_cast<CuteQUnifiedTimerCall1>(taken[1]);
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
      CuteQUnifiedTimerCall2 call = reinterpret_cast<CuteQUnifiedTimerCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQUnifiedTimerCall3 call = reinterpret_cast<CuteQUnifiedTimerCall3>(taken[3]);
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
      CuteQUnifiedTimerCall4 call = reinterpret_cast<CuteQUnifiedTimerCall4>(taken[4]);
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
      CuteQUnifiedTimerCall5 call = reinterpret_cast<CuteQUnifiedTimerCall5>(taken[5]);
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
      CuteQUnifiedTimerCall6 call = reinterpret_cast<CuteQUnifiedTimerCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QUnifiedTimer::metaObject();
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
    return QUnifiedTimer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QUnifiedTimer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QUnifiedTimer10metaObjectEv(
    const QUnifiedTimer *self) {
  return self->metaObject();
}

//  void *QUnifiedTimer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QUnifiedTimer11qt_metacastEPKc(
    QUnifiedTimer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QUnifiedTimer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QUnifiedTimer11qt_metacallEN11QMetaObject4CallEiPPv(
    QUnifiedTimer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QUnifiedTimer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QUnifiedTimer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QUnifiedTimer::tr(s, c, n));
}

//  QUnifiedTimer::QUnifiedTimer()
extern "C" Q_DECL_EXPORT
QUnifiedTimer *ritual_ZN13QUnifiedTimerC1Ev() {
  return new CuteQUnifiedTimer();
}

//  QUnifiedTimer::~QUnifiedTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimerD1Ev(QUnifiedTimer *self) {
  delete self;
}

//  QUnifiedTimer *QUnifiedTimer::instance()
extern "C" Q_DECL_EXPORT
QUnifiedTimer *ritual_ZN13QUnifiedTimer8instanceEv() {
  return QUnifiedTimer::instance();
}

//  QUnifiedTimer *QUnifiedTimer::instance(bool create)
extern "C" Q_DECL_EXPORT
QUnifiedTimer *ritual_ZN13QUnifiedTimer8instanceEb(bool create) {
  return QUnifiedTimer::instance(create);
}

//  void QUnifiedTimer::startAnimationTimer(QAbstractAnimationTimer *timer)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer19startAnimationTimerEP23QAbstractAnimationTimer(
    QAbstractAnimationTimer *timer) {
  QUnifiedTimer::startAnimationTimer(timer);
}

//  void QUnifiedTimer::stopAnimationTimer(QAbstractAnimationTimer *timer)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer18stopAnimationTimerEP23QAbstractAnimationTimer(
    QAbstractAnimationTimer *timer) {
  QUnifiedTimer::stopAnimationTimer(timer);
}

//  void QUnifiedTimer::pauseAnimationTimer(QAbstractAnimationTimer *timer,
//      int duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer19pauseAnimationTimerEP23QAbstractAnimationTimeri(
    QAbstractAnimationTimer *timer,
    int duration) {
  QUnifiedTimer::pauseAnimationTimer(timer, duration);
}

//  void QUnifiedTimer::resumeAnimationTimer(QAbstractAnimationTimer *timer)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer20resumeAnimationTimerEP23QAbstractAnimationTimer(
    QAbstractAnimationTimer *timer) {
  QUnifiedTimer::resumeAnimationTimer(timer);
}

//  void QUnifiedTimer::setTimingInterval(int interval)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer17setTimingIntervalEi(
    QUnifiedTimer *self,
    int interval) {
  self->setTimingInterval(interval);
}

//  void QUnifiedTimer::setConsistentTiming(bool consistent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer19setConsistentTimingEb(
    QUnifiedTimer *self,
    bool consistent) {
  self->setConsistentTiming(consistent);
}

//  qreal QUnifiedTimer::getSpeedModifier() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QUnifiedTimer16getSpeedModifierEv(
    const QUnifiedTimer *self) {
  return self->getSpeedModifier();
}

//  void QUnifiedTimer::setSpeedModifier(qreal speed)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer16setSpeedModifierEd(
    QUnifiedTimer *self,
    qreal speed) {
  self->setSpeedModifier(speed);
}

//  void QUnifiedTimer::installAnimationDriver(QAnimationDriver *driver)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer22installAnimationDriverEP16QAnimationDriver(
    QUnifiedTimer *self,
    QAnimationDriver *driver) {
  self->installAnimationDriver(driver);
}

//  void QUnifiedTimer::uninstallAnimationDriver(QAnimationDriver *driver)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer24uninstallAnimationDriverEP16QAnimationDriver(
    QUnifiedTimer *self,
    QAnimationDriver *driver) {
  self->uninstallAnimationDriver(driver);
}

//  bool QUnifiedTimer::canUninstallAnimationDriver(QAnimationDriver *driver)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QUnifiedTimer27canUninstallAnimationDriverEP16QAnimationDriver(
    QUnifiedTimer *self,
    QAnimationDriver *driver) {
  return self->canUninstallAnimationDriver(driver);
}

//  void QUnifiedTimer::restart()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer7restartEv(QUnifiedTimer *self) {
  self->restart();
}

//  void QUnifiedTimer::maybeUpdateAnimationsToCurrentTime()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer34maybeUpdateAnimationsToCurrentTimeEv(
    QUnifiedTimer *self) {
  self->maybeUpdateAnimationsToCurrentTime();
}

//  void QUnifiedTimer::updateAnimationTimers()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer21updateAnimationTimersEv(QUnifiedTimer *self) {
  self->updateAnimationTimers();
}

//  qsizetype QUnifiedTimer::runningAnimationCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13QUnifiedTimer21runningAnimationCountEv(
    const QUnifiedTimer *self) {
  return self->runningAnimationCount();
}

//  void QUnifiedTimer::registerProfilerCallback(void (*)(qint64) cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer24registerProfilerCallbackEPFvxE(
    QUnifiedTimer *self,
    void *cb) {
  self->registerProfilerCallback(reinterpret_cast<void (*)(qint64)>(cb));
}

//  void QUnifiedTimer::startAnimationDriver()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer20startAnimationDriverEv(QUnifiedTimer *self) {
  self->startAnimationDriver();
}

//  void QUnifiedTimer::stopAnimationDriver()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer19stopAnimationDriverEv(QUnifiedTimer *self) {
  self->stopAnimationDriver();
}

//  qint64 QUnifiedTimer::elapsed() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK13QUnifiedTimer7elapsedEv(const QUnifiedTimer *self) {
  return self->elapsed();
}

//  void QUnifiedTimer::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer10timerEventEP11QTimerEvent(
    QUnifiedTimer *self,
    QTimerEvent *a0) {
  self->timerEvent(a0);
}

//  void QUnifiedTimer::startTimers()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer11startTimersEv(QUnifiedTimer *self) {
  self->startTimers();
}

//  void QUnifiedTimer::stopTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer9stopTimerEv(QUnifiedTimer *self) {
  self->stopTimer();
}

//  void QUnifiedTimer::localRestart()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnifiedTimer12localRestartEv(QUnifiedTimer *self) {
  self->localRestart();
}

//  int QUnifiedTimer::closestPausedAnimationTimerTimeToFinish()
extern "C" Q_DECL_EXPORT
int ritual_ZN13QUnifiedTimer39closestPausedAnimationTimerTimeToFinishEv(
    QUnifiedTimer *self) {
  return self->closestPausedAnimationTimerTimeToFinish();
}

//  a Python function taken by a CuteQUnifiedTimer, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QUnifiedTimer(
    QUnifiedTimer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQUnifiedTimer *>(self)->take(key, call);
}

//  the method list moc wrote for QUnifiedTimer, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QUnifiedTimer() {
  return &QUnifiedTimer::staticMetaObject;
}

//  void QUnifiedTimer::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QUnifiedTimer10timerEventEP11QTimerEvent(
    QUnifiedTimer *self,
    QTimerEvent *a0) {
  static_cast<OwnQUnifiedTimer *>(self)->OwnQUnifiedTimer::timerEvent(a0);
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qlist.h>

//  reads the data member QAnimationDriver * QUnifiedTimer::driver
extern "C" Q_DECL_EXPORT
QAnimationDriver *ritual_get_13QUnifiedTimer6driver(QUnifiedTimer *self) {
  return self->driver;
}

//  writes the data member QAnimationDriver * QUnifiedTimer::driver
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer6driver(
    QUnifiedTimer *self,
    QAnimationDriver *value) {
  self->driver = value;
}

//  reads the data member QElapsedTimer QUnifiedTimer::time
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_13QUnifiedTimer4time(QUnifiedTimer *self) {
  return &self->time;
}

//  writes the data member QElapsedTimer QUnifiedTimer::time
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer4time(
    QUnifiedTimer *self,
    const QElapsedTimer *value) {
  self->time = *value;
}

//  reads the data member qint64 QUnifiedTimer::lastTick
extern "C" Q_DECL_EXPORT
qint64 ritual_get_13QUnifiedTimer8lastTick(QUnifiedTimer *self) {
  return self->lastTick;
}

//  writes the data member qint64 QUnifiedTimer::lastTick
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer8lastTick(QUnifiedTimer *self, qint64 value) {
  self->lastTick = value;
}

//  reads the data member int QUnifiedTimer::timingInterval
extern "C" Q_DECL_EXPORT
int ritual_get_13QUnifiedTimer14timingInterval(QUnifiedTimer *self) {
  return self->timingInterval;
}

//  writes the data member int QUnifiedTimer::timingInterval
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer14timingInterval(
    QUnifiedTimer *self,
    int value) {
  self->timingInterval = value;
}

//  reads the data member int QUnifiedTimer::currentAnimationIdx
extern "C" Q_DECL_EXPORT
int ritual_get_13QUnifiedTimer19currentAnimationIdx(QUnifiedTimer *self) {
  return self->currentAnimationIdx;
}

//  writes the data member int QUnifiedTimer::currentAnimationIdx
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer19currentAnimationIdx(
    QUnifiedTimer *self,
    int value) {
  self->currentAnimationIdx = value;
}

//  reads the data member bool QUnifiedTimer::insideTick
extern "C" Q_DECL_EXPORT
bool ritual_get_13QUnifiedTimer10insideTick(QUnifiedTimer *self) {
  return self->insideTick;
}

//  writes the data member bool QUnifiedTimer::insideTick
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer10insideTick(
    QUnifiedTimer *self,
    bool value) {
  self->insideTick = value;
}

//  reads the data member bool QUnifiedTimer::insideRestart
extern "C" Q_DECL_EXPORT
bool ritual_get_13QUnifiedTimer13insideRestart(QUnifiedTimer *self) {
  return self->insideRestart;
}

//  writes the data member bool QUnifiedTimer::insideRestart
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer13insideRestart(
    QUnifiedTimer *self,
    bool value) {
  self->insideRestart = value;
}

//  reads the data member bool QUnifiedTimer::consistentTiming
extern "C" Q_DECL_EXPORT
bool ritual_get_13QUnifiedTimer16consistentTiming(QUnifiedTimer *self) {
  return self->consistentTiming;
}

//  writes the data member bool QUnifiedTimer::consistentTiming
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer16consistentTiming(
    QUnifiedTimer *self,
    bool value) {
  self->consistentTiming = value;
}

//  reads the data member bool QUnifiedTimer::startTimersPending
extern "C" Q_DECL_EXPORT
bool ritual_get_13QUnifiedTimer18startTimersPending(QUnifiedTimer *self) {
  return self->startTimersPending;
}

//  writes the data member bool QUnifiedTimer::startTimersPending
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer18startTimersPending(
    QUnifiedTimer *self,
    bool value) {
  self->startTimersPending = value;
}

//  reads the data member bool QUnifiedTimer::stopTimerPending
extern "C" Q_DECL_EXPORT
bool ritual_get_13QUnifiedTimer16stopTimerPending(QUnifiedTimer *self) {
  return self->stopTimerPending;
}

//  writes the data member bool QUnifiedTimer::stopTimerPending
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer16stopTimerPending(
    QUnifiedTimer *self,
    bool value) {
  self->stopTimerPending = value;
}

//  reads the data member bool QUnifiedTimer::allowNegativeDelta
extern "C" Q_DECL_EXPORT
bool ritual_get_13QUnifiedTimer18allowNegativeDelta(QUnifiedTimer *self) {
  return self->allowNegativeDelta;
}

//  writes the data member bool QUnifiedTimer::allowNegativeDelta
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer18allowNegativeDelta(
    QUnifiedTimer *self,
    bool value) {
  self->allowNegativeDelta = value;
}

//  reads the data member qreal QUnifiedTimer::speedModifier
extern "C" Q_DECL_EXPORT
qreal ritual_get_13QUnifiedTimer13speedModifier(QUnifiedTimer *self) {
  return self->speedModifier;
}

//  writes the data member qreal QUnifiedTimer::speedModifier
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer13speedModifier(
    QUnifiedTimer *self,
    qreal value) {
  self->speedModifier = value;
}

//  reads the data member QList<QAbstractAnimationTimer *>
//      QUnifiedTimer::animationTimers
extern "C" Q_DECL_EXPORT
QList<QAbstractAnimationTimer *> *ritual_get_13QUnifiedTimer15animationTimers(
    QUnifiedTimer *self) {
  return &self->animationTimers;
}

//  writes the data member QList<QAbstractAnimationTimer *>
//      QUnifiedTimer::animationTimers
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer15animationTimers(
    QUnifiedTimer *self,
    const QList<QAbstractAnimationTimer *> *value) {
  self->animationTimers = *value;
}

//  reads the data member QList<QAbstractAnimationTimer *>
//      QUnifiedTimer::animationTimersToStart
extern "C" Q_DECL_EXPORT
QList<QAbstractAnimationTimer *> *ritual_get_13QUnifiedTimer22animationTimersToStart(
    QUnifiedTimer *self) {
  return &self->animationTimersToStart;
}

//  writes the data member QList<QAbstractAnimationTimer *>
//      QUnifiedTimer::animationTimersToStart
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer22animationTimersToStart(
    QUnifiedTimer *self,
    const QList<QAbstractAnimationTimer *> *value) {
  self->animationTimersToStart = *value;
}

//  reads the data member QList<QAbstractAnimationTimer *>
//      QUnifiedTimer::pausedAnimationTimers
extern "C" Q_DECL_EXPORT
QList<QAbstractAnimationTimer *> *ritual_get_13QUnifiedTimer21pausedAnimationTimers(
    QUnifiedTimer *self) {
  return &self->pausedAnimationTimers;
}

//  writes the data member QList<QAbstractAnimationTimer *>
//      QUnifiedTimer::pausedAnimationTimers
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer21pausedAnimationTimers(
    QUnifiedTimer *self,
    const QList<QAbstractAnimationTimer *> *value) {
  self->pausedAnimationTimers = *value;
}

//  reads the data member void (*)(qint64) QUnifiedTimer::profilerCallback
extern "C" Q_DECL_EXPORT
void *ritual_get_13QUnifiedTimer16profilerCallback(QUnifiedTimer *self) {
  return reinterpret_cast<void *>(self->profilerCallback);
}

//  writes the data member void (*)(qint64) QUnifiedTimer::profilerCallback
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer16profilerCallback(
    QUnifiedTimer *self,
    void *value) {
  self->profilerCallback = reinterpret_cast<void (*)(qint64)>(value);
}

//  reads the data member qint64 QUnifiedTimer::driverStartTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_13QUnifiedTimer15driverStartTime(QUnifiedTimer *self) {
  return self->driverStartTime;
}

//  writes the data member qint64 QUnifiedTimer::driverStartTime
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer15driverStartTime(
    QUnifiedTimer *self,
    qint64 value) {
  self->driverStartTime = value;
}

//  reads the data member qint64 QUnifiedTimer::temporalDrift
extern "C" Q_DECL_EXPORT
qint64 ritual_get_13QUnifiedTimer13temporalDrift(QUnifiedTimer *self) {
  return self->temporalDrift;
}

//  writes the data member qint64 QUnifiedTimer::temporalDrift
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnifiedTimer13temporalDrift(
    QUnifiedTimer *self,
    qint64 value) {
  self->temporalDrift = value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
