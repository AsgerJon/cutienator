//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qthreadpool_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qthreadpool.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qthreadpool_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdeadlinetimer.h>
#include <cstring>

//  A QThreadPoolPrivate that Python can take functions over in. Every QThreadPoolPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQThreadPoolPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQThreadPoolPrivate : public QThreadPoolPrivate {
public:
  using QThreadPoolPrivate::QThreadPoolPrivate;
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
      CuteQThreadPoolPrivateCall0 cuteCall = reinterpret_cast<CuteQThreadPoolPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QThreadPool *QThreadPoolPrivate::q_func()
extern "C" Q_DECL_EXPORT
QThreadPool *ritual_ZN18QThreadPoolPrivate6q_funcEv(
    QThreadPoolPrivate *self) {
  return self->q_func();
}

//  const QThreadPool *QThreadPoolPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QThreadPool *ritual_ZNK18QThreadPoolPrivate6q_funcEv(
    const QThreadPoolPrivate *self) {
  return self->q_func();
}

//  QThreadPoolPrivate::QThreadPoolPrivate()
extern "C" Q_DECL_EXPORT
QThreadPoolPrivate *ritual_ZN18QThreadPoolPrivateC1Ev() {
  return new CuteQThreadPoolPrivate();
}

//  bool QThreadPoolPrivate::tryStart(QRunnable *task)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QThreadPoolPrivate8tryStartEP9QRunnable(
    QThreadPoolPrivate *self,
    QRunnable *task) {
  return self->tryStart(task);
}

//  void QThreadPoolPrivate::enqueueTask(QRunnable *task, int priority)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QThreadPoolPrivate11enqueueTaskEP9QRunnablei(
    QThreadPoolPrivate *self,
    QRunnable *task,
    int priority) {
  self->enqueueTask(task, priority);
}

//  int QThreadPoolPrivate::activeThreadCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QThreadPoolPrivate17activeThreadCountEv(
    const QThreadPoolPrivate *self) {
  return self->activeThreadCount();
}

//  void QThreadPoolPrivate::tryToStartMoreThreads()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QThreadPoolPrivate21tryToStartMoreThreadsEv(
    QThreadPoolPrivate *self) {
  self->tryToStartMoreThreads();
}

//  bool QThreadPoolPrivate::areAllThreadsActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QThreadPoolPrivate19areAllThreadsActiveEv(
    const QThreadPoolPrivate *self) {
  return self->areAllThreadsActive();
}

//  bool QThreadPoolPrivate::tooManyThreadsActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QThreadPoolPrivate20tooManyThreadsActiveEv(
    const QThreadPoolPrivate *self) {
  return self->tooManyThreadsActive();
}

//  int QThreadPoolPrivate::maxThreadCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QThreadPoolPrivate14maxThreadCountEv(
    const QThreadPoolPrivate *self) {
  return self->maxThreadCount();
}

//  void QThreadPoolPrivate::startThread(QRunnable *runnable)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QThreadPoolPrivate11startThreadEP9QRunnable(
    QThreadPoolPrivate *self,
    QRunnable *runnable) {
  self->startThread(runnable);
}

//  void QThreadPoolPrivate::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QThreadPoolPrivate5resetEv(QThreadPoolPrivate *self) {
  self->reset();
}

//  bool QThreadPoolPrivate::waitForDone(const QDeadlineTimer &timer)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QThreadPoolPrivate11waitForDoneERK14QDeadlineTimer(
    QThreadPoolPrivate *self,
    const QDeadlineTimer *timer) {
  return self->waitForDone(*timer);
}

//  void QThreadPoolPrivate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QThreadPoolPrivate5clearEv(QThreadPoolPrivate *self) {
  self->clear();
}

//  void QThreadPoolPrivate::stealAndRunRunnable(QRunnable *runnable)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QThreadPoolPrivate19stealAndRunRunnableEP9QRunnable(
    QThreadPoolPrivate *self,
    QRunnable *runnable) {
  self->stealAndRunRunnable(runnable);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QueuePage *> QThreadPoolPrivate::queue
extern "C" Q_DECL_EXPORT
QList<QueuePage *> *ritual_get_18QThreadPoolPrivate5queue(
    QThreadPoolPrivate *self) {
  return &self->queue;
}

//  writes the data member QList<QueuePage *> QThreadPoolPrivate::queue
extern "C" Q_DECL_EXPORT
void ritual_set_18QThreadPoolPrivate5queue(
    QThreadPoolPrivate *self,
    const QList<QueuePage *> *value) {
  self->queue = *value;
}

//  reads the data member QString QThreadPoolPrivate::objectName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QThreadPoolPrivate10objectName(
    QThreadPoolPrivate *self) {
  return new QString(self->objectName);
}

//  writes the data member QString QThreadPoolPrivate::objectName
extern "C" Q_DECL_EXPORT
void ritual_set_18QThreadPoolPrivate10objectName(
    QThreadPoolPrivate *self,
    const QString *value) {
  self->objectName = *value;
}

//  reads the data member std::chrono::duration<int, std::milli>
//      QThreadPoolPrivate::expiryTimeout
extern "C" Q_DECL_EXPORT
long long ritual_get_18QThreadPoolPrivate13expiryTimeout(
    QThreadPoolPrivate *self) {
  return static_cast<long long>(self->expiryTimeout.count());
}

//  writes the data member std::chrono::duration<int, std::milli>
//      QThreadPoolPrivate::expiryTimeout
extern "C" Q_DECL_EXPORT
void ritual_set_18QThreadPoolPrivate13expiryTimeout(
    QThreadPoolPrivate *self,
    long long value) {
  self->expiryTimeout = std::chrono::duration<int, std::milli>(value);
}

//  reads the data member int QThreadPoolPrivate::requestedMaxThreadCount
extern "C" Q_DECL_EXPORT
int ritual_get_18QThreadPoolPrivate23requestedMaxThreadCount(
    QThreadPoolPrivate *self) {
  return self->requestedMaxThreadCount;
}

//  writes the data member int QThreadPoolPrivate::requestedMaxThreadCount
extern "C" Q_DECL_EXPORT
void ritual_set_18QThreadPoolPrivate23requestedMaxThreadCount(
    QThreadPoolPrivate *self,
    int value) {
  self->requestedMaxThreadCount = value;
}

//  reads the data member int QThreadPoolPrivate::reservedThreads
extern "C" Q_DECL_EXPORT
int ritual_get_18QThreadPoolPrivate15reservedThreads(
    QThreadPoolPrivate *self) {
  return self->reservedThreads;
}

//  writes the data member int QThreadPoolPrivate::reservedThreads
extern "C" Q_DECL_EXPORT
void ritual_set_18QThreadPoolPrivate15reservedThreads(
    QThreadPoolPrivate *self,
    int value) {
  self->reservedThreads = value;
}

//  reads the data member int QThreadPoolPrivate::activeThreads
extern "C" Q_DECL_EXPORT
int ritual_get_18QThreadPoolPrivate13activeThreads(
    QThreadPoolPrivate *self) {
  return self->activeThreads;
}

//  writes the data member int QThreadPoolPrivate::activeThreads
extern "C" Q_DECL_EXPORT
void ritual_set_18QThreadPoolPrivate13activeThreads(
    QThreadPoolPrivate *self,
    int value) {
  self->activeThreads = value;
}

//  reads the data member uint QThreadPoolPrivate::stackSize
extern "C" Q_DECL_EXPORT
uint ritual_get_18QThreadPoolPrivate9stackSize(QThreadPoolPrivate *self) {
  return self->stackSize;
}

//  writes the data member uint QThreadPoolPrivate::stackSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QThreadPoolPrivate9stackSize(
    QThreadPoolPrivate *self,
    uint value) {
  self->stackSize = value;
}

//  reads the data member QThread::Priority
//      QThreadPoolPrivate::threadPriority
extern "C" Q_DECL_EXPORT
QThread::Priority ritual_get_18QThreadPoolPrivate14threadPriority(
    QThreadPoolPrivate *self) {
  return self->threadPriority;
}

//  writes the data member QThread::Priority
//      QThreadPoolPrivate::threadPriority
extern "C" Q_DECL_EXPORT
void ritual_set_18QThreadPoolPrivate14threadPriority(
    QThreadPoolPrivate *self,
    QThread::Priority value) {
  self->threadPriority = value;
}

//  reads the data member QThread::QualityOfService
//      QThreadPoolPrivate::serviceLevel
extern "C" Q_DECL_EXPORT
QThread::QualityOfService ritual_get_18QThreadPoolPrivate12serviceLevel(
    QThreadPoolPrivate *self) {
  return self->serviceLevel;
}

//  writes the data member QThread::QualityOfService
//      QThreadPoolPrivate::serviceLevel
extern "C" Q_DECL_EXPORT
void ritual_set_18QThreadPoolPrivate12serviceLevel(
    QThreadPoolPrivate *self,
    QThread::QualityOfService value) {
  self->serviceLevel = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQThreadPoolPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QThreadPoolPrivate(
    QThreadPoolPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQThreadPoolPrivate *>(self)->take(key, call);
}

//  the QMetaType of QThreadPoolPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QThreadPoolPrivate() {
  return new QMetaType(QMetaType::fromType<QThreadPoolPrivate>());
}
