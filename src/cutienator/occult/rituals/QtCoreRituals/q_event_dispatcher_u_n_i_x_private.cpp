//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qeventdispatcher_unix_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qeventdispatcher_unix_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QEventDispatcherUNIX *QEventDispatcherUNIXPrivate::q_func()
extern "C" Q_DECL_EXPORT
QEventDispatcherUNIX *ritual_ZN27QEventDispatcherUNIXPrivate6q_funcEv(
    QEventDispatcherUNIXPrivate *self) {
  return self->q_func();
}

//  const QEventDispatcherUNIX *QEventDispatcherUNIXPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QEventDispatcherUNIX *ritual_ZNK27QEventDispatcherUNIXPrivate6q_funcEv(
    const QEventDispatcherUNIXPrivate *self) {
  return self->q_func();
}

//  QEventDispatcherUNIXPrivate::QEventDispatcherUNIXPrivate()
extern "C" Q_DECL_EXPORT
QEventDispatcherUNIXPrivate *ritual_ZN27QEventDispatcherUNIXPrivateC1Ev() {
  return new QEventDispatcherUNIXPrivate();
}

//  QEventDispatcherUNIXPrivate::~QEventDispatcherUNIXPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QEventDispatcherUNIXPrivateD1Ev(
    QEventDispatcherUNIXPrivate *self) {
  delete self;
}

//  int QEventDispatcherUNIXPrivate::activateTimers()
extern "C" Q_DECL_EXPORT
int ritual_ZN27QEventDispatcherUNIXPrivate14activateTimersEv(
    QEventDispatcherUNIXPrivate *self) {
  return self->activateTimers();
}

//  void QEventDispatcherUNIXPrivate::markPendingSocketNotifiers()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QEventDispatcherUNIXPrivate26markPendingSocketNotifiersEv(
    QEventDispatcherUNIXPrivate *self) {
  self->markPendingSocketNotifiers();
}

//  int QEventDispatcherUNIXPrivate::activateSocketNotifiers()
extern "C" Q_DECL_EXPORT
int ritual_ZN27QEventDispatcherUNIXPrivate23activateSocketNotifiersEv(
    QEventDispatcherUNIXPrivate *self) {
  return self->activateSocketNotifiers();
}

//  void
//      QEventDispatcherUNIXPrivate::setSocketNotifierPending(QSocketNotifier
//      *notifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QEventDispatcherUNIXPrivate24setSocketNotifierPendingEP15QSocketNotifier(
    QEventDispatcherUNIXPrivate *self,
    QSocketNotifier *notifier) {
  self->setSocketNotifierPending(notifier);
}

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
#include <QtCore/qsocketnotifier.h>
#include <QtCore/6.12.0/QtCore/private/qtimerinfo_unix_p.h>
#include <QtCore/qatomic.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QThreadPipe QEventDispatcherUNIXPrivate::threadPipe
extern "C" Q_DECL_EXPORT
QThreadPipe *ritual_get_27QEventDispatcherUNIXPrivate10threadPipe(
    QEventDispatcherUNIXPrivate *self) {
  return &self->threadPipe;
}

//  writes the data member QThreadPipe
//      QEventDispatcherUNIXPrivate::threadPipe
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherUNIXPrivate10threadPipe(
    QEventDispatcherUNIXPrivate *self,
    const QThreadPipe *value) {
  self->threadPipe = *value;
}

//  reads the data member QHash<int, QSocketNotifierSetUNIX>
//      QEventDispatcherUNIXPrivate::socketNotifiers
extern "C" Q_DECL_EXPORT
QHash<int, QSocketNotifierSetUNIX> *ritual_get_27QEventDispatcherUNIXPrivate15socketNotifiers(
    QEventDispatcherUNIXPrivate *self) {
  return &self->socketNotifiers;
}

//  writes the data member QHash<int, QSocketNotifierSetUNIX>
//      QEventDispatcherUNIXPrivate::socketNotifiers
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherUNIXPrivate15socketNotifiers(
    QEventDispatcherUNIXPrivate *self,
    const QHash<int, QSocketNotifierSetUNIX> *value) {
  self->socketNotifiers = *value;
}

//  reads the data member QList<QSocketNotifier *>
//      QEventDispatcherUNIXPrivate::pendingNotifiers
extern "C" Q_DECL_EXPORT
QList<QSocketNotifier *> *ritual_get_27QEventDispatcherUNIXPrivate16pendingNotifiers(
    QEventDispatcherUNIXPrivate *self) {
  return &self->pendingNotifiers;
}

//  writes the data member QList<QSocketNotifier *>
//      QEventDispatcherUNIXPrivate::pendingNotifiers
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherUNIXPrivate16pendingNotifiers(
    QEventDispatcherUNIXPrivate *self,
    const QList<QSocketNotifier *> *value) {
  self->pendingNotifiers = *value;
}

//  reads the data member QTimerInfoList
//      QEventDispatcherUNIXPrivate::timerList
extern "C" Q_DECL_EXPORT
QTimerInfoList *ritual_get_27QEventDispatcherUNIXPrivate9timerList(
    QEventDispatcherUNIXPrivate *self) {
  return &self->timerList;
}

//  writes the data member QTimerInfoList
//      QEventDispatcherUNIXPrivate::timerList
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherUNIXPrivate9timerList(
    QEventDispatcherUNIXPrivate *self,
    const QTimerInfoList *value) {
  self->timerList = *value;
}

//  reads the data member QAtomicInt QEventDispatcherUNIXPrivate::interrupt
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_27QEventDispatcherUNIXPrivate9interrupt(
    QEventDispatcherUNIXPrivate *self) {
  return &self->interrupt;
}

//  writes the data member QAtomicInt QEventDispatcherUNIXPrivate::interrupt
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherUNIXPrivate9interrupt(
    QEventDispatcherUNIXPrivate *self,
    const QAtomicInt *value) {
  self->interrupt = *value;
}

//  reads the data member QAtomicInt
//      QEventDispatcherUNIXPrivate::wakeUpCalledDuringProcessEvents
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_27QEventDispatcherUNIXPrivate31wakeUpCalledDuringProcessEvents(
    QEventDispatcherUNIXPrivate *self) {
  return &self->wakeUpCalledDuringProcessEvents;
}

//  writes the data member QAtomicInt
//      QEventDispatcherUNIXPrivate::wakeUpCalledDuringProcessEvents
extern "C" Q_DECL_EXPORT
void ritual_set_27QEventDispatcherUNIXPrivate31wakeUpCalledDuringProcessEvents(
    QEventDispatcherUNIXPrivate *self,
    const QAtomicInt *value) {
  self->wakeUpCalledDuringProcessEvents = *value;
}

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
