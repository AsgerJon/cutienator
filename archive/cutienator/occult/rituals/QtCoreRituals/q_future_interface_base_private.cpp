//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfutureinterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfutureinterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from src/corelib/thread/qfutureinterface.cpp, line 714, as _ZN27QFutureInterfaceBasePrivateC1EN20QFutureInterfaceBase5StateE
inline QFutureInterfaceBasePrivate::QFutureInterfaceBasePrivate(QFutureInterfaceBase::State initialState)
    : state(initialState)
{
    progressTime.invalidate();
}

//  from src/corelib/thread/qfutureinterface.cpp, line 720, as _ZN27QFutureInterfaceBasePrivateD1Ev
inline QFutureInterfaceBasePrivate::~QFutureInterfaceBasePrivate()
{
    if (hasException)
        data.m_exceptionStore.~ExceptionStore();
    else
        data.m_results.~ResultStoreBase();
}

//  from src/corelib/thread/qfutureinterface.cpp, line 728, as _ZNK27QFutureInterfaceBasePrivate20internal_resultCountEv
inline int QFutureInterfaceBasePrivate::internal_resultCount() const
{
    return hasException ? 0 : data.m_results.count(); // ### subtract canceled results.
}

//  from src/corelib/thread/qfutureinterface.cpp, line 733, as _ZNK27QFutureInterfaceBasePrivate24internal_isResultReadyAtEi
inline bool QFutureInterfaceBasePrivate::internal_isResultReadyAt(int index) const
{
    return hasException ? false : (data.m_results.contains(index));
}

//  from src/corelib/thread/qfutureinterface.cpp, line 738, as _ZN27QFutureInterfaceBasePrivate26internal_waitForNextResultEv
inline bool QFutureInterfaceBasePrivate::internal_waitForNextResult()
{
    if (hasException)
        return false;

    if (data.m_results.hasNextResult())
        return true;

    while ((state.loadRelaxed() & QFutureInterfaceBase::Running)
           && data.m_results.hasNextResult() == false)
        waitCondition.wait(&m_mutex);

    return !(state.loadRelaxed() & QFutureInterfaceBase::Canceled)
            && data.m_results.hasNextResult();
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

//  from src/corelib/thread/qfutureinterface.cpp, line 806, as _ZN27QFutureInterfaceBasePrivate11sendCallOutERK19QFutureCallOutEvent
inline void QFutureInterfaceBasePrivate::sendCallOut(const QFutureCallOutEvent &callOutEvent)
{
    if (outputConnections.isEmpty())
        return;

    for (int i = 0; i < outputConnections.size(); ++i)
        outputConnections.at(i)->postCallOutEvent(callOutEvent);
}

//  from src/corelib/thread/qfutureinterface.cpp, line 815, as _ZN27QFutureInterfaceBasePrivate12sendCallOutsERK19QFutureCallOutEventS2_
inline void QFutureInterfaceBasePrivate::sendCallOuts(const QFutureCallOutEvent &callOutEvent1,
                                     const QFutureCallOutEvent &callOutEvent2)
{
    if (outputConnections.isEmpty())
        return;

    for (int i = 0; i < outputConnections.size(); ++i) {
        QFutureCallOutInterface *iface = outputConnections.at(i);
        iface->postCallOutEvent(callOutEvent1);
        iface->postCallOutEvent(callOutEvent2);
    }
}

//  from src/corelib/thread/qfutureinterface.cpp, line 831, as _ZN27QFutureInterfaceBasePrivate22connectOutputInterfaceEP23QFutureCallOutInterface
inline void QFutureInterfaceBasePrivate::connectOutputInterface(QFutureCallOutInterface *iface)
{
    QMutexLocker locker(&m_mutex);

    const auto currentState = state.loadRelaxed();
    if (currentState & QFutureInterfaceBase::Started) {
        iface->postCallOutEvent(QFutureCallOutEvent(QFutureCallOutEvent::Started));
        if (m_progress) {
            iface->postCallOutEvent(QFutureCallOutEvent(QFutureCallOutEvent::ProgressRange,
                                                        m_progress->minimum,
                                                        m_progress->maximum));
            iface->postCallOutEvent(QFutureCallOutEvent(QFutureCallOutEvent::Progress,
                                                        m_progressValue,
                                                        m_progress->text));
        } else {
            iface->postCallOutEvent(QFutureCallOutEvent(QFutureCallOutEvent::ProgressRange,
                                                        0,
                                                        0));
            iface->postCallOutEvent(QFutureCallOutEvent(QFutureCallOutEvent::Progress,
                                                        m_progressValue,
                                                        QString()));
        }
    }

    if (!hasException) {
        QtPrivate::ResultIteratorBase it = data.m_results.begin();
        while (it != data.m_results.end()) {
            const int begin = it.resultIndex();
            const int end = begin + it.batchSize();
            iface->postCallOutEvent(QFutureCallOutEvent(QFutureCallOutEvent::ResultsReady,
                                                        begin,
                                                        end));
            it.batchedAdvance();
        }
    }

    if (currentState & QFutureInterfaceBase::Suspended)
        iface->postCallOutEvent(QFutureCallOutEvent(QFutureCallOutEvent::Suspended));
    else if (currentState & QFutureInterfaceBase::Suspending)
        iface->postCallOutEvent(QFutureCallOutEvent(QFutureCallOutEvent::Suspending));

    if (currentState & QFutureInterfaceBase::Canceled)
        iface->postCallOutEvent(QFutureCallOutEvent(QFutureCallOutEvent::Canceled));

    if (currentState & QFutureInterfaceBase::Finished)
        iface->postCallOutEvent(QFutureCallOutEvent(QFutureCallOutEvent::Finished));

    outputConnections.append(iface);
}

//  from src/corelib/thread/qfutureinterface.cpp, line 881, as _ZN27QFutureInterfaceBasePrivate25disconnectOutputInterfaceEP23QFutureCallOutInterface
inline void QFutureInterfaceBasePrivate::disconnectOutputInterface(QFutureCallOutInterface *iface)
{
    QMutexLocker lock(&m_mutex);
    const qsizetype index = outputConnections.indexOf(iface);
    if (index == -1)
        return;
    outputConnections.removeAt(index);

    iface->callOutInterfaceDisconnected();
}

//  from src/corelib/thread/qfutureinterface.cpp, line 892, as _ZN27QFutureInterfaceBasePrivate8setStateEN20QFutureInterfaceBase5StateE
inline void QFutureInterfaceBasePrivate::setState(QFutureInterfaceBase::State newState)
{
    state.storeRelaxed(newState);
}

//  from src/corelib/thread/qfutureinterface.cpp, line 107, as local:qfutureinterface.cpp:switch_from_to
static inline int switch_from_to(QAtomicInt &a, int from, int to)
{
    const auto adjusted = [&](int old) { return (old & ~from) | to; };
    int value = a.loadRelaxed();
    while (!a.testAndSetRelaxed(value, adjusted(value), value))
        qYieldCpu();
    return value;
}

//  from src/corelib/thread/qfutureinterface.cpp, line 116, as _ZN27QFutureInterfaceBasePrivate10cancelImplEN20QFutureInterfaceBase10CancelModeE6QFlagsINS_12CancelOptionEE
inline void QFutureInterfaceBasePrivate::cancelImpl(QFutureInterfaceBase::CancelMode mode,
                                             CancelOptions options)
{
    QMutexLocker locker(&m_mutex);

    const auto oldState = state.loadRelaxed();

    switch (mode) {
    case QFutureInterfaceBase::CancelMode::CancelAndFinish:
        if ((oldState & QFutureInterfaceBase::Finished)
            && (oldState & QFutureInterfaceBase::Canceled)) {
            return;
        }
        switch_from_to(state, suspendingOrSuspended | QFutureInterfaceBase::Running,
                       QFutureInterfaceBase::Canceled | QFutureInterfaceBase::Finished);
        break;
    case QFutureInterfaceBase::CancelMode::CancelOnly:
        if (oldState & QFutureInterfaceBase::Canceled)
            return;
        switch_from_to(state, suspendingOrSuspended, QFutureInterfaceBase::Canceled);
        break;
    }

    if (options & CancelOption::CancelContinuations) {
        // Cancel the continuations chain
        QMutexLocker continuationLocker(&continuationMutex);
        QFutureInterfaceBasePrivate *next = continuationData;
        while (next) {
            QMutexLocker nextLocker(&next->continuationMutex);
            if (next->continuationType == QFutureInterfaceBase::ContinuationType::Then) {
                next->continuationState = QFutureInterfaceBasePrivate::Canceled;
                next = next->continuationData;
            } else {
                break;
            }
        }
    }

    waitCondition.wakeAll();
    pausedWaitCondition.wakeAll();

    if (!(oldState & QFutureInterfaceBase::Canceled))
        sendCallOut(QFutureCallOutEvent(QFutureCallOutEvent::Canceled));
    if (mode == QFutureInterfaceBase::CancelMode::CancelAndFinish
        && !(oldState & QFutureInterfaceBase::Finished)) {
        sendCallOut(QFutureCallOutEvent(QFutureCallOutEvent::Finished));
    }

    isValid = false;
}
//  -----------------------------------------------------------------------

//  QFutureInterfaceBasePrivate::QFutureInterfaceBasePrivate(QFutureInterface
//      Base::State initialState)
extern "C" Q_DECL_EXPORT
QFutureInterfaceBasePrivate *ritual_ZN27QFutureInterfaceBasePrivateC1EN20QFutureInterfaceBase5StateE(
    QFutureInterfaceBase::State initialState) {
  return new QFutureInterfaceBasePrivate(initialState);
}

//  QFutureInterfaceBasePrivate::~QFutureInterfaceBasePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivateD1Ev(
    QFutureInterfaceBasePrivate *self) {
  delete self;
}

//  QThreadPool *QFutureInterfaceBasePrivate::pool() const
extern "C" Q_DECL_EXPORT
QThreadPool *ritual_ZNK27QFutureInterfaceBasePrivate4poolEv(
    const QFutureInterfaceBasePrivate *self) {
  return self->pool();
}

//  int QFutureInterfaceBasePrivate::internal_resultCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK27QFutureInterfaceBasePrivate20internal_resultCountEv(
    const QFutureInterfaceBasePrivate *self) {
  return self->internal_resultCount();
}

//  bool QFutureInterfaceBasePrivate::internal_isResultReadyAt(int index)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QFutureInterfaceBasePrivate24internal_isResultReadyAtEi(
    const QFutureInterfaceBasePrivate *self,
    int index) {
  return self->internal_isResultReadyAt(index);
}

//  bool QFutureInterfaceBasePrivate::internal_waitForNextResult()
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QFutureInterfaceBasePrivate26internal_waitForNextResultEv(
    QFutureInterfaceBasePrivate *self) {
  return self->internal_waitForNextResult();
}

//  void QFutureInterfaceBasePrivate::internal_setThrottled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate21internal_setThrottledEb(
    QFutureInterfaceBasePrivate *self,
    bool enable) {
  self->internal_setThrottled(enable);
}

//  void QFutureInterfaceBasePrivate::sendCallOut(const QFutureCallOutEvent
//      &callOut)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate11sendCallOutERK19QFutureCallOutEvent(
    QFutureInterfaceBasePrivate *self,
    const QFutureCallOutEvent *callOut) {
  self->sendCallOut(*callOut);
}

//  void QFutureInterfaceBasePrivate::sendCallOuts(const QFutureCallOutEvent
//      &callOut1, const QFutureCallOutEvent &callOut2)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate12sendCallOutsERK19QFutureCallOutEventS2_(
    QFutureInterfaceBasePrivate *self,
    const QFutureCallOutEvent *callOut1,
    const QFutureCallOutEvent *callOut2) {
  self->sendCallOuts(*callOut1, *callOut2);
}

//  void QFutureInterfaceBasePrivate::connectOutputInterface(QFutureCallOutIn
//      terface *iface)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate22connectOutputInterfaceEP23QFutureCallOutInterface(
    QFutureInterfaceBasePrivate *self,
    QFutureCallOutInterface *iface) {
  self->connectOutputInterface(iface);
}

//  void QFutureInterfaceBasePrivate::disconnectOutputInterface(QFutureCallOu
//      tInterface *iface)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate25disconnectOutputInterfaceEP23QFutureCallOutInterface(
    QFutureInterfaceBasePrivate *self,
    QFutureCallOutInterface *iface) {
  self->disconnectOutputInterface(iface);
}

//  void QFutureInterfaceBasePrivate::setState(QFutureInterfaceBase::State
//      state)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate8setStateEN20QFutureInterfaceBase5StateE(
    QFutureInterfaceBasePrivate *self,
    QFutureInterfaceBase::State state) {
  self->setState(state);
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QFutureCallOutInterface *>
//      QFutureInterfaceBasePrivate::outputConnections
extern "C" Q_DECL_EXPORT
QList<QFutureCallOutInterface *> *ritual_get_27QFutureInterfaceBasePrivate17outputConnections(
    QFutureInterfaceBasePrivate *self) {
  return &self->outputConnections;
}

//  writes the data member QList<QFutureCallOutInterface *>
//      QFutureInterfaceBasePrivate::outputConnections
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate17outputConnections(
    QFutureInterfaceBasePrivate *self,
    const QList<QFutureCallOutInterface *> *value) {
  self->outputConnections = *value;
}

//  reads the data member QElapsedTimer
//      QFutureInterfaceBasePrivate::progressTime
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_27QFutureInterfaceBasePrivate12progressTime(
    QFutureInterfaceBasePrivate *self) {
  return &self->progressTime;
}

//  writes the data member QElapsedTimer
//      QFutureInterfaceBasePrivate::progressTime
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate12progressTime(
    QFutureInterfaceBasePrivate *self,
    const QElapsedTimer *value) {
  self->progressTime = *value;
}

//  reads the data member QRunnable * QFutureInterfaceBasePrivate::runnable
extern "C" Q_DECL_EXPORT
QRunnable *ritual_get_27QFutureInterfaceBasePrivate8runnable(
    QFutureInterfaceBasePrivate *self) {
  return self->runnable;
}

//  writes the data member QRunnable * QFutureInterfaceBasePrivate::runnable
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate8runnable(
    QFutureInterfaceBasePrivate *self,
    QRunnable *value) {
  self->runnable = value;
}

//  reads the data member QThreadPool * QFutureInterfaceBasePrivate::m_pool
extern "C" Q_DECL_EXPORT
QThreadPool *ritual_get_27QFutureInterfaceBasePrivate6m_pool(
    QFutureInterfaceBasePrivate *self) {
  return self->m_pool;
}

//  writes the data member QThreadPool * QFutureInterfaceBasePrivate::m_pool
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate6m_pool(
    QFutureInterfaceBasePrivate *self,
    QThreadPool *value) {
  self->m_pool = value;
}

//  reads the data member QFutureInterfaceBasePrivate *
//      QFutureInterfaceBasePrivate::continuationData
extern "C" Q_DECL_EXPORT
QFutureInterfaceBasePrivate *ritual_get_27QFutureInterfaceBasePrivate16continuationData(
    QFutureInterfaceBasePrivate *self) {
  return self->continuationData;
}

//  writes the data member QFutureInterfaceBasePrivate *
//      QFutureInterfaceBasePrivate::continuationData
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate16continuationData(
    QFutureInterfaceBasePrivate *self,
    QFutureInterfaceBasePrivate *value) {
  self->continuationData = value;
}

//  reads the data member QFutureInterfaceBasePrivate *
//      QFutureInterfaceBasePrivate::nonConcludedParent
extern "C" Q_DECL_EXPORT
QFutureInterfaceBasePrivate *ritual_get_27QFutureInterfaceBasePrivate18nonConcludedParent(
    QFutureInterfaceBasePrivate *self) {
  return self->nonConcludedParent;
}

//  writes the data member QFutureInterfaceBasePrivate *
//      QFutureInterfaceBasePrivate::nonConcludedParent
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate18nonConcludedParent(
    QFutureInterfaceBasePrivate *self,
    QFutureInterfaceBasePrivate *value) {
  self->nonConcludedParent = value;
}

//  reads the data member RefCount QFutureInterfaceBasePrivate::refCount
extern "C" Q_DECL_EXPORT
QFutureInterfaceBasePrivate::RefCount *ritual_get_27QFutureInterfaceBasePrivate8refCount(
    QFutureInterfaceBasePrivate *self) {
  return &self->refCount;
}

//  writes the data member RefCount QFutureInterfaceBasePrivate::refCount
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate8refCount(
    QFutureInterfaceBasePrivate *self,
    const QFutureInterfaceBasePrivate::RefCount *value) {
  self->refCount = *value;
}

//  reads the data member QAtomicInt QFutureInterfaceBasePrivate::state
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_27QFutureInterfaceBasePrivate5state(
    QFutureInterfaceBasePrivate *self) {
  return &self->state;
}

//  writes the data member QAtomicInt QFutureInterfaceBasePrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate5state(
    QFutureInterfaceBasePrivate *self,
    const QAtomicInt *value) {
  self->state = *value;
}

//  reads the data member int QFutureInterfaceBasePrivate::m_progressValue
extern "C" Q_DECL_EXPORT
int ritual_get_27QFutureInterfaceBasePrivate15m_progressValue(
    QFutureInterfaceBasePrivate *self) {
  return self->m_progressValue;
}

//  writes the data member int QFutureInterfaceBasePrivate::m_progressValue
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate15m_progressValue(
    QFutureInterfaceBasePrivate *self,
    int value) {
  self->m_progressValue = value;
}

//  reads the data member int
//      QFutureInterfaceBasePrivate::m_expectedResultCount
extern "C" Q_DECL_EXPORT
int ritual_get_27QFutureInterfaceBasePrivate21m_expectedResultCount(
    QFutureInterfaceBasePrivate *self) {
  return self->m_expectedResultCount;
}

//  writes the data member int
//      QFutureInterfaceBasePrivate::m_expectedResultCount
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate21m_expectedResultCount(
    QFutureInterfaceBasePrivate *self,
    int value) {
  self->m_expectedResultCount = value;
}

//  reads the data member bool QFutureInterfaceBasePrivate::launchAsync
extern "C" Q_DECL_EXPORT
bool ritual_get_27QFutureInterfaceBasePrivate11launchAsync(
    QFutureInterfaceBasePrivate *self) {
  return self->launchAsync;
}

//  writes the data member bool QFutureInterfaceBasePrivate::launchAsync
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate11launchAsync(
    QFutureInterfaceBasePrivate *self,
    bool value) {
  self->launchAsync = value;
}

//  reads the data member bool QFutureInterfaceBasePrivate::isValid
extern "C" Q_DECL_EXPORT
bool ritual_get_27QFutureInterfaceBasePrivate7isValid(
    QFutureInterfaceBasePrivate *self) {
  return self->isValid;
}

//  writes the data member bool QFutureInterfaceBasePrivate::isValid
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate7isValid(
    QFutureInterfaceBasePrivate *self,
    bool value) {
  self->isValid = value;
}

//  reads the data member bool QFutureInterfaceBasePrivate::hasException
extern "C" Q_DECL_EXPORT
bool ritual_get_27QFutureInterfaceBasePrivate12hasException(
    QFutureInterfaceBasePrivate *self) {
  return self->hasException;
}

//  writes the data member bool QFutureInterfaceBasePrivate::hasException
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate12hasException(
    QFutureInterfaceBasePrivate *self,
    bool value) {
  self->hasException = value;
}

//  reads the data member bool
//      QFutureInterfaceBasePrivate::addResultsIfCanceled
extern "C" Q_DECL_EXPORT
bool ritual_get_27QFutureInterfaceBasePrivate20addResultsIfCanceled(
    QFutureInterfaceBasePrivate *self) {
  return self->addResultsIfCanceled;
}

//  writes the data member bool
//      QFutureInterfaceBasePrivate::addResultsIfCanceled
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate20addResultsIfCanceled(
    QFutureInterfaceBasePrivate *self,
    bool value) {
  self->addResultsIfCanceled = value;
}

//  reads the data member bool
//      QFutureInterfaceBasePrivate::continuationExecuted
extern "C" Q_DECL_EXPORT
bool ritual_get_27QFutureInterfaceBasePrivate20continuationExecuted(
    QFutureInterfaceBasePrivate *self) {
  return self->continuationExecuted;
}

//  writes the data member bool
//      QFutureInterfaceBasePrivate::continuationExecuted
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate20continuationExecuted(
    QFutureInterfaceBasePrivate *self,
    bool value) {
  self->continuationExecuted = value;
}

//  reads the data member QFutureInterfaceBase::ContinuationType
//      QFutureInterfaceBasePrivate::continuationType
extern "C" Q_DECL_EXPORT
QFutureInterfaceBase::ContinuationType ritual_get_27QFutureInterfaceBasePrivate16continuationType(
    QFutureInterfaceBasePrivate *self) {
  return self->continuationType;
}

//  writes the data member QFutureInterfaceBase::ContinuationType
//      QFutureInterfaceBasePrivate::continuationType
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate16continuationType(
    QFutureInterfaceBasePrivate *self,
    QFutureInterfaceBase::ContinuationType value) {
  self->continuationType = value;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  void
//      QFutureInterfaceBasePrivate::cancelImpl(QFutureInterfaceBase::CancelM
//      ode mode, CancelOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate10cancelImplEN20QFutureInterfaceBase10CancelModeE6QFlagsINS_12CancelOptionEE(
    QFutureInterfaceBasePrivate *self,
    QFutureInterfaceBase::CancelMode mode,
    int options) {
  self->cancelImpl(
      mode,
      QFlags<QFutureInterfaceBasePrivate::CancelOption>::fromInt(options));
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  the QMetaType of QFutureInterfaceBasePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFutureInterfaceBasePrivate() {
  return new QMetaType(QMetaType::fromType<QFutureInterfaceBasePrivate>());
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
