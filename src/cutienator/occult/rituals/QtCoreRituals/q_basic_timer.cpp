//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbasictimer.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteTimersEndWith', 'start', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/qbasictimer.h>
#include <QtCore/qmutex.h>
#include <QtCore/qobject.h>
#include <QtCore/qset.h>
#include <QtCore/qmetatype.h>

//  QBasicTimer::QBasicTimer()
extern "C" Q_DECL_EXPORT
QBasicTimer *ritual_ZN11QBasicTimerC1Ev() {
  return new QBasicTimer();
}

//  QBasicTimer::~QBasicTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimerD1Ev(QBasicTimer *self) {
  delete self;
}

//  QBasicTimer::QBasicTimer(QBasicTimer &&other)
extern "C" Q_DECL_EXPORT
QBasicTimer *ritual_ZN11QBasicTimerC1EOS_(QBasicTimer *other) {
  return new QBasicTimer(std::move(*other));
}

//  QBasicTimer &QBasicTimer::operator=(QBasicTimer &&other)
extern "C" Q_DECL_EXPORT
QBasicTimer *ritual_ZN11QBasicTimeraSEOS_(
    QBasicTimer *self,
    QBasicTimer *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QBasicTimer::swap(QBasicTimer &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimer4swapERS_(QBasicTimer *self, QBasicTimer *other) {
  self->swap(*other);
}

//  bool QBasicTimer::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QBasicTimer8isActiveEv(const QBasicTimer *self) {
  return self->isActive();
}

//  int QBasicTimer::timerId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QBasicTimer7timerIdEv(const QBasicTimer *self) {
  return self->timerId();
}

//  Qt::TimerId QBasicTimer::id() const
extern "C" Q_DECL_EXPORT
Qt::TimerId ritual_ZNK11QBasicTimer2idEv(const QBasicTimer *self) {
  return self->id();
}

//  By hand on 2026-12-24 (the ledger's P272): the timers of an object end
//  with it. Qt ends those 'QObject.startTimer' began, and sent the event of
//  a QBasicTimer to an object that was no more. Once for each object, which
//  may be of any thread.
static void cuteTimersEndWith(QObject *object) {
  static QMutex lock;
  static QSet<const QObject *> heard;
  if (!object) return;
  {
    const QMutexLocker locker(&lock);
    if (heard.contains(object)) return;
    heard.insert(object);
  }
  QObject::connect(object, &QObject::destroyed, [](QObject *gone) {
    {
      const QMutexLocker locker(&lock);
      heard.remove(gone);
    }
    if (auto *loop = QAbstractEventDispatcher::instance(gone->thread()))
      loop->unregisterTimers(gone);
  });
}

//  void QBasicTimer::start(int msec, QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimer5startEiP7QObject(
    QBasicTimer *self,
    int msec,
    QObject *obj) {
  self->start(msec, obj);
  cuteTimersEndWith(obj);
}

//  void QBasicTimer::start(int msec, Qt::TimerType timerType, QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimer5startEiN2Qt9TimerTypeEP7QObject(
    QBasicTimer *self,
    int msec,
    Qt::TimerType timerType,
    QObject *obj) {
  self->start(msec, timerType, obj);
  cuteTimersEndWith(obj);
}

//  void QBasicTimer::start(Duration duration, QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimer5startENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEEP7QObject(
    QBasicTimer *self,
    long long duration,
    QObject *obj) {
  self->start(QBasicTimer::Duration(duration), obj);
  cuteTimersEndWith(obj);
}

//  void QBasicTimer::start(Duration duration, Qt::TimerType timerType,
//      QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimer5startENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEEN2Qt9TimerTypeEP7QObject(
    QBasicTimer *self,
    long long duration,
    Qt::TimerType timerType,
    QObject *obj) {
  self->start(QBasicTimer::Duration(duration), timerType, obj);
  cuteTimersEndWith(obj);
}

//  void QBasicTimer::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimer4stopEv(QBasicTimer *self) {
  self->stop();
}

//  the QMetaType of QBasicTimer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBasicTimer() {
  return new QMetaType(QMetaType::fromType<QBasicTimer>());
}
