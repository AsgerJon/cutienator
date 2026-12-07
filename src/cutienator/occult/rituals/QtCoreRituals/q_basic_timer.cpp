//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbasictimer.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qbasictimer.h>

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

//  void QBasicTimer::start(int msec, QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimer5startEiP7QObject(
    QBasicTimer *self,
    int msec,
    QObject *obj) {
  self->start(msec, obj);
}

//  void QBasicTimer::start(int msec, Qt::TimerType timerType, QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimer5startEiN2Qt9TimerTypeEP7QObject(
    QBasicTimer *self,
    int msec,
    Qt::TimerType timerType,
    QObject *obj) {
  self->start(msec, timerType, obj);
}

//  void QBasicTimer::start(Duration duration, QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimer5startENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEEP7QObject(
    QBasicTimer *self,
    long long duration,
    QObject *obj) {
  self->start(QBasicTimer::Duration(duration), obj);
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
}

//  void QBasicTimer::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBasicTimer4stopEv(QBasicTimer *self) {
  self->stop();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt::TimerId QBasicTimer::m_id
extern "C" Q_DECL_EXPORT
Qt::TimerId ritual_get_11QBasicTimer4m_id(QBasicTimer *self) {
  return self->m_id;
}

//  writes the data member Qt::TimerId QBasicTimer::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_11QBasicTimer4m_id(QBasicTimer *self, Qt::TimerId value) {
  self->m_id = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBasicTimer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBasicTimer() {
  return new QMetaType(QMetaType::fromType<QBasicTimer>());
}
