//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfuturewatcher_p.h, Qt 6.12.0.
//  Edited by hand on 2026-12-01: the code taken for postCallOutEvent
//  calls QFutureInterfaceBasePrivate::internal_setThrottled, which no
//  library of Qt offers on any system: it is taken from Qt's source
//  here too, with the helpers it calls, as the ritual file of
//  QFutureInterfaceBasePrivate takes it.
//  Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qfuturewatcher.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfuturewatcher_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfuturewatcher.h>
#include <QtCore/private/qfuturewatcher_p.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qthread.h>
#include <QtCore/qfuture.h>
#include <QtCore/private/qfutureinterface_p.h>
#include <QtCore/qatomic.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qthread.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/private/qthreadpool_p.h>
#include <QtCore/private/qobject_p.h>
#include <climits> // For INT_MAX
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/thread/qfutureinterface.cpp, line 44, as local:qfutureinterface.cpp:suspendingOrSuspended
namespace {
const auto suspendingOrSuspended =
        QFutureInterfaceBase::Suspending | QFutureInterfaceBase::Suspended;
}  // namespace

//  from src/corelib/thread/qfutureinterface.cpp, line 97, as local:qfutureinterface.cpp:switch_on
static inline int switch_on(QAtomicInt &a, int which)
{
    return a.fetchAndOrRelaxed(which) | which;
}

//  from src/corelib/thread/qfutureinterface.cpp, line 102, as local:qfutureinterface.cpp:switch_off
static inline int switch_off(QAtomicInt &a, int which)
{
    return a.fetchAndAndRelaxed(~which) & ~which;
}

//  from src/corelib/thread/qfutureinterface.cpp, line 789, as _ZN27QFutureInterfaceBasePrivate21internal_setThrottledEb
inline void QFutureInterfaceBasePrivate::internal_setThrottled(bool enable)
{
    // bail out if we are not changing the state
    if ((enable && (state.loadRelaxed() & QFutureInterfaceBase::Throttled))
        || (!enable && !(state.loadRelaxed() & QFutureInterfaceBase::Throttled)))
        return;

    // change the state
    if (enable) {
        switch_on(state, QFutureInterfaceBase::Throttled);
    } else {
        switch_off(state, QFutureInterfaceBase::Throttled);
        if (!(state.loadRelaxed() & suspendingOrSuspended))
            pausedWaitCondition.wakeAll();
    }
}

//  from src/corelib/thread/qfuturewatcher.cpp, line 470, as _ZN25QFutureWatcherBasePrivate16postCallOutEventERK19QFutureCallOutEvent
inline void QFutureWatcherBasePrivate::postCallOutEvent(const QFutureCallOutEvent &callOutEvent)
{
    Q_Q(QFutureWatcherBase);

    if (callOutEvent.callOutType == QFutureCallOutEvent::ResultsReady) {
        if (pendingResultsReady.fetchAndAddRelaxed(1) >= maximumPendingResultsReady)
            q->futureInterface().d->internal_setThrottled(true);
    }

    QCoreApplication::postEvent(q, callOutEvent.clone());
}

//  from src/corelib/thread/qfuturewatcher.cpp, line 482, as _ZN25QFutureWatcherBasePrivate28callOutInterfaceDisconnectedEv
inline void QFutureWatcherBasePrivate::callOutInterfaceDisconnected()
{
    QCoreApplication::removePostedEvents(q_func(), QEvent::FutureCallOut);
}

//  from src/corelib/thread/qfuturewatcher.cpp, line 487, as _ZN25QFutureWatcherBasePrivate16sendCallOutEventEP19QFutureCallOutEvent
inline void QFutureWatcherBasePrivate::sendCallOutEvent(QFutureCallOutEvent *event)
{
    Q_Q(QFutureWatcherBase);

    switch (event->callOutType) {
        case QFutureCallOutEvent::Started:
            emit q->started();
        break;
        case QFutureCallOutEvent::Finished:
            emit q->finished();
        break;
        case QFutureCallOutEvent::Canceled:
            pendingResultsReady.storeRelaxed(0);
            emit q->canceled();
        break;
        case QFutureCallOutEvent::Suspending:
            if (q->futureInterface().isCanceled())
                break;
            emit q->suspending();
#if QT_DEPRECATED_SINCE(6, 0)
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
            emit q->paused();
QT_WARNING_POP
#endif
        break;
        case QFutureCallOutEvent::Suspended:
            if (q->futureInterface().isCanceled())
                break;
            emit q->suspended();
        break;
        case QFutureCallOutEvent::Resumed:
            if (q->futureInterface().isCanceled())
                break;
            emit q->resumed();
        break;
        case QFutureCallOutEvent::ResultsReady: {
            if (q->futureInterface().isCanceled())
                break;

            if (pendingResultsReady.fetchAndAddRelaxed(-1) <= maximumPendingResultsReady)
                q->futureInterface().setThrottled(false);

            const int beginIndex = event->index1;
            const int endIndex = event->index2;

            emit q->resultsReadyAt(beginIndex, endIndex);

            if (resultAtConnected.loadRelaxed() <= 0)
                break;

            for (int i = beginIndex; i < endIndex; ++i)
                emit q->resultReadyAt(i);

        } break;
        case QFutureCallOutEvent::Progress:
            if (q->futureInterface().isCanceled())
                break;

            emit q->progressValueChanged(event->index1);
            if (!event->text.isNull()) // ###
                emit q->progressTextChanged(event->text);
        break;
        case QFutureCallOutEvent::ProgressRange:
            emit q->progressRangeChanged(event->index1, event->index2);
        break;
        default: break;
    }
}

//  from src/corelib/thread/qfuturewatcher.cpp, line 444, as _ZN25QFutureWatcherBasePrivateC1Ev
inline QFutureWatcherBasePrivate::QFutureWatcherBasePrivate()
    : maximumPendingResultsReady(QThread::idealThreadCount() * 2),
      resultAtConnected(0)
{ }
//  -----------------------------------------------------------------------

//  A QFutureWatcherBasePrivate that Python can take functions over in. Every QFutureWatcherBasePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(future)
typedef void (*CuteQFutureWatcherBasePrivateCall0)(const void *, const QFutureCallOutEvent *, int *);
#endif  // QT_CONFIG(future)
#if QT_CONFIG(future)
typedef void (*CuteQFutureWatcherBasePrivateCall1)(const void *, int *);
#endif  // QT_CONFIG(future)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQFutureWatcherBasePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQFutureWatcherBasePrivate : public QFutureWatcherBasePrivate {
public:
  using QFutureWatcherBasePrivate::QFutureWatcherBasePrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(future)
    if (!std::strcmp(key, "_ZN23QFutureCallOutInterface16postCallOutEventERK19QFutureCallOutEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(future)
#if QT_CONFIG(future)
    if (!std::strcmp(key, "_ZN23QFutureCallOutInterface28callOutInterfaceDisconnectedEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(future)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(future)
  //  void QFutureWatcherBasePrivate::postCallOutEvent(const
  //      QFutureCallOutEvent &callOutEvent)
  void postCallOutEvent(const QFutureCallOutEvent &callOutEvent) override {
    if (taken[0]) {
      int handled = 0;
      CuteQFutureWatcherBasePrivateCall0 call = reinterpret_cast<CuteQFutureWatcherBasePrivateCall0>(taken[0]);
      call(this, &callOutEvent, &handled);
      if (handled) return;
    }
    QFutureWatcherBasePrivate::postCallOutEvent(callOutEvent);
  }
#endif  // QT_CONFIG(future)

#if QT_CONFIG(future)
  //  void QFutureWatcherBasePrivate::callOutInterfaceDisconnected()
  void callOutInterfaceDisconnected() override {
    if (taken[1]) {
      int handled = 0;
      CuteQFutureWatcherBasePrivateCall1 call = reinterpret_cast<CuteQFutureWatcherBasePrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QFutureWatcherBasePrivate::callOutInterfaceDisconnected();
  }
#endif  // QT_CONFIG(future)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQFutureWatcherBasePrivateCall2 call = reinterpret_cast<CuteQFutureWatcherBasePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QFutureWatcherBase *QFutureWatcherBasePrivate::q_func()
extern "C" Q_DECL_EXPORT
QFutureWatcherBase *ritual_ZN25QFutureWatcherBasePrivate6q_funcEv(
    QFutureWatcherBasePrivate *self) {
  return self->q_func();
}

//  const QFutureWatcherBase *QFutureWatcherBasePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QFutureWatcherBase *ritual_ZNK25QFutureWatcherBasePrivate6q_funcEv(
    const QFutureWatcherBasePrivate *self) {
  return self->q_func();
}

//  void QFutureWatcherBasePrivate::postCallOutEvent(const
//      QFutureCallOutEvent &callOutEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QFutureWatcherBasePrivate16postCallOutEventERK19QFutureCallOutEvent(
    QFutureWatcherBasePrivate *self,
    const QFutureCallOutEvent *callOutEvent) {
  self->postCallOutEvent(*callOutEvent);
}

//  void QFutureWatcherBasePrivate::callOutInterfaceDisconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QFutureWatcherBasePrivate28callOutInterfaceDisconnectedEv(
    QFutureWatcherBasePrivate *self) {
  self->callOutInterfaceDisconnected();
}

//  void QFutureWatcherBasePrivate::sendCallOutEvent(QFutureCallOutEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QFutureWatcherBasePrivate16sendCallOutEventEP19QFutureCallOutEvent(
    QFutureWatcherBasePrivate *self,
    QFutureCallOutEvent *event) {
  self->sendCallOutEvent(event);
}

//  QFutureWatcherBasePrivate as the QFutureCallOutInterface it is built on
extern "C" Q_DECL_EXPORT
QFutureCallOutInterface *ritual_cast_QFutureWatcherBasePrivate_QFutureCallOutInterface(
    QFutureWatcherBasePrivate *self) {
  return static_cast<QFutureCallOutInterface *>(self);
}

//  a Python function taken by a CuteQFutureWatcherBasePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFutureWatcherBasePrivate(
    QFutureWatcherBasePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFutureWatcherBasePrivate *>(self)->take(key, call);
}

//  void QFutureWatcherBasePrivate::callOutInterfaceDisconnected()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QFutureWatcherBasePrivate28callOutInterfaceDisconnectedEv(
    QFutureWatcherBasePrivate *self) {
  self->QFutureWatcherBasePrivate::callOutInterfaceDisconnected();
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt
//      QFutureWatcherBasePrivate::pendingResultsReady
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_25QFutureWatcherBasePrivate19pendingResultsReady(
    QFutureWatcherBasePrivate *self) {
  return &self->pendingResultsReady;
}

//  writes the data member QAtomicInt
//      QFutureWatcherBasePrivate::pendingResultsReady
extern "C" Q_DECL_EXPORT
void ritual_set_25QFutureWatcherBasePrivate19pendingResultsReady(
    QFutureWatcherBasePrivate *self,
    const QAtomicInt *value) {
  self->pendingResultsReady = *value;
}

//  reads the data member int
//      QFutureWatcherBasePrivate::maximumPendingResultsReady
extern "C" Q_DECL_EXPORT
int ritual_get_25QFutureWatcherBasePrivate26maximumPendingResultsReady(
    QFutureWatcherBasePrivate *self) {
  return self->maximumPendingResultsReady;
}

//  writes the data member int
//      QFutureWatcherBasePrivate::maximumPendingResultsReady
extern "C" Q_DECL_EXPORT
void ritual_set_25QFutureWatcherBasePrivate26maximumPendingResultsReady(
    QFutureWatcherBasePrivate *self,
    int value) {
  self->maximumPendingResultsReady = value;
}

//  reads the data member QAtomicInt
//      QFutureWatcherBasePrivate::resultAtConnected
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_25QFutureWatcherBasePrivate17resultAtConnected(
    QFutureWatcherBasePrivate *self) {
  return &self->resultAtConnected;
}

//  writes the data member QAtomicInt
//      QFutureWatcherBasePrivate::resultAtConnected
extern "C" Q_DECL_EXPORT
void ritual_set_25QFutureWatcherBasePrivate17resultAtConnected(
    QFutureWatcherBasePrivate *self,
    const QAtomicInt *value) {
  self->resultAtConnected = *value;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  void QFutureWatcherBasePrivate::postCallOutEvent(const
//      QFutureCallOutEvent &callOutEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QFutureWatcherBasePrivate16postCallOutEventERK19QFutureCallOutEvent(
    QFutureWatcherBasePrivate *self,
    const QFutureCallOutEvent *callOutEvent) {
  self->QFutureWatcherBasePrivate::postCallOutEvent(*callOutEvent);
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  the QMetaType of QFutureWatcherBasePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFutureWatcherBasePrivate() {
  return new QMetaType(QMetaType::fromType<QFutureWatcherBasePrivate>());
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
