//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qsingleshottimer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qsingleshottimer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdeadlinetimer.h>
#include <cstring>

//  A QSingleShotTimer::StartTimerEvent that Python can take functions over in. Every QSingleShotTimer::StartTimerEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQSingleShotTimer_StartTimerEventCall0)(const void *, int *);
typedef void (*CuteQSingleShotTimer_StartTimerEventCall1)(const void *, bool, int *);
class CuteQSingleShotTimer_StartTimerEvent : public QSingleShotTimer::StartTimerEvent {
public:
  using QSingleShotTimer::StartTimerEvent::StartTimerEvent;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  QTimerEvent *QTimerEvent::clone() const
  QTimerEvent *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSingleShotTimer_StartTimerEventCall0 call = reinterpret_cast<CuteQSingleShotTimer_StartTimerEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QTimerEvent *>(given);
    }
    return QTimerEvent::clone();
  }

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSingleShotTimer_StartTimerEventCall1 call = reinterpret_cast<CuteQSingleShotTimer_StartTimerEventCall1>(taken[1]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QSingleShotTimer::StartTimerEvent::StartTimerEvent(QSingleShotTimer
//      *timer, const QDeadlineTimer &deadline)
extern "C" Q_DECL_EXPORT
QSingleShotTimer::StartTimerEvent *ritual_ZN16QSingleShotTimer15StartTimerEventC1EPS_RK14QDeadlineTimer(
    QSingleShotTimer *timer,
    const QDeadlineTimer *deadline) {
  return new CuteQSingleShotTimer_StartTimerEvent(timer, *deadline);
}

//  reads the data member QDeadlineTimer
//      QSingleShotTimer::StartTimerEvent::deadline
extern "C" Q_DECL_EXPORT
QDeadlineTimer *ritual_get_16QSingleShotTimer15StartTimerEvent8deadline(
    QSingleShotTimer::StartTimerEvent *self) {
  return &self->deadline;
}

//  writes the data member QDeadlineTimer
//      QSingleShotTimer::StartTimerEvent::deadline
extern "C" Q_DECL_EXPORT
void ritual_set_16QSingleShotTimer15StartTimerEvent8deadline(
    QSingleShotTimer::StartTimerEvent *self,
    const QDeadlineTimer *value) {
  self->deadline = *value;
}

//  a Python function taken by a CuteQSingleShotTimer_StartTimerEvent, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSingleShotTimer_StartTimerEvent(
    QSingleShotTimer::StartTimerEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSingleShotTimer_StartTimerEvent *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSingleShotTimer::StartTimerEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSingleShotTimer_StartTimerEvent() {
  return new QMetaType(QMetaType::fromType<QSingleShotTimer::StartTimerEvent>());
}
