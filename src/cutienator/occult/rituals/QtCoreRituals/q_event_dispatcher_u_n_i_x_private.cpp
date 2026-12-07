//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qeventdispatcher_unix_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
#include <QtCore/private/qglobal_p.h>
#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qeventdispatcher_unix_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  A QEventDispatcherUNIXPrivate that Python can take functions over in. Every QEventDispatcherUNIXPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQEventDispatcherUNIXPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQEventDispatcherUNIXPrivate : public QEventDispatcherUNIXPrivate {
public:
  using QEventDispatcherUNIXPrivate::QEventDispatcherUNIXPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQEventDispatcherUNIXPrivateCall0 cuteCall = reinterpret_cast<CuteQEventDispatcherUNIXPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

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
  return new CuteQEventDispatcherUNIXPrivate();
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
#include <QtCore/private/qtimerinfo_unix_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  a Python function taken by a CuteQEventDispatcherUNIXPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QEventDispatcherUNIXPrivate(
    QEventDispatcherUNIXPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQEventDispatcherUNIXPrivate *>(self)->take(key, call);
}

//  the QMetaType of QEventDispatcherUNIXPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEventDispatcherUNIXPrivate() {
  return new QMetaType(QMetaType::fromType<QEventDispatcherUNIXPrivate>());
}

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
