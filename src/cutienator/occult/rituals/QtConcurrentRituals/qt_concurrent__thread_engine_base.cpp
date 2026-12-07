//  Written by dev_tooling.RitualGenerator from the records of
//  QtConcurrent/qtconcurrentthreadengine.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtConcurrent/qtconcurrent_global.h>
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#include <QtConcurrent/qtconcurrentthreadengine.h>
#if QT_CONFIG(future)
#include <QtCore/qexception.h>
#endif
#include <cstring>

//  Only a class built on QtConcurrent::ThreadEngineBase may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQtConcurrent_ThreadEngineBase : QtConcurrent::ThreadEngineBase {
  using QtConcurrent::ThreadEngineBase::start;
  using QtConcurrent::ThreadEngineBase::finish;
  using QtConcurrent::ThreadEngineBase::threadFunction;
  using QtConcurrent::ThreadEngineBase::shouldStartThread;
  using QtConcurrent::ThreadEngineBase::shouldThrottleThread;
};

//  A QtConcurrent::ThreadEngineBase that Python can take functions over in. Every QtConcurrent::ThreadEngineBase
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
typedef void (*CuteQtConcurrent_ThreadEngineBaseCall0)(const void *, int *);
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
typedef void (*CuteQtConcurrent_ThreadEngineBaseCall1)(const void *, int *);
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
typedef int (*CuteQtConcurrent_ThreadEngineBaseCall2)(const void *, int *);
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
typedef bool (*CuteQtConcurrent_ThreadEngineBaseCall3)(const void *, int *);
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
typedef bool (*CuteQtConcurrent_ThreadEngineBaseCall4)(const void *, int *);
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
typedef void (*CuteQtConcurrent_ThreadEngineBaseCall5)(const void *, int *);
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
typedef void (*CuteQtConcurrent_ThreadEngineBaseCall6)(const void *, int *);
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
class CuteQtConcurrent_ThreadEngineBase : public QtConcurrent::ThreadEngineBase {
public:
  using QtConcurrent::ThreadEngineBase::ThreadEngineBase;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN12QtConcurrent16ThreadEngineBase5startEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN12QtConcurrent16ThreadEngineBase6finishEv")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN12QtConcurrent16ThreadEngineBase14threadFunctionEv")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN12QtConcurrent16ThreadEngineBase17shouldStartThreadEv")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN12QtConcurrent16ThreadEngineBase20shouldThrottleThreadEv")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN9QRunnable3runEv")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN12QtConcurrent16ThreadEngineBase18asynchronousFinishEv")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
    return false;
  }

#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
  //  void QtConcurrent::ThreadEngineBase::start()
  void start() override {
    if (taken[0]) {
      int handled = 0;
      CuteQtConcurrent_ThreadEngineBaseCall0 call = reinterpret_cast<CuteQtConcurrent_ThreadEngineBaseCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QtConcurrent::ThreadEngineBase::start();
  }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)

#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
  //  void QtConcurrent::ThreadEngineBase::finish()
  void finish() override {
    if (taken[1]) {
      int handled = 0;
      CuteQtConcurrent_ThreadEngineBaseCall1 call = reinterpret_cast<CuteQtConcurrent_ThreadEngineBaseCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QtConcurrent::ThreadEngineBase::finish();
  }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)

#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
  //  ThreadFunctionResult QtConcurrent::ThreadEngineBase::threadFunction()
  QtConcurrent::ThreadFunctionResult threadFunction() override {
    if (taken[2]) {
      int handled = 0;
      CuteQtConcurrent_ThreadEngineBaseCall2 call = reinterpret_cast<CuteQtConcurrent_ThreadEngineBaseCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QtConcurrent::ThreadFunctionResult>(given);
    }
    return QtConcurrent::ThreadEngineBase::threadFunction();
  }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)

#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
  //  bool QtConcurrent::ThreadEngineBase::shouldStartThread()
  bool shouldStartThread() override {
    if (taken[3]) {
      int handled = 0;
      CuteQtConcurrent_ThreadEngineBaseCall3 call = reinterpret_cast<CuteQtConcurrent_ThreadEngineBaseCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QtConcurrent::ThreadEngineBase::shouldStartThread();
  }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)

#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
  //  bool QtConcurrent::ThreadEngineBase::shouldThrottleThread()
  bool shouldThrottleThread() override {
    if (taken[4]) {
      int handled = 0;
      CuteQtConcurrent_ThreadEngineBaseCall4 call = reinterpret_cast<CuteQtConcurrent_ThreadEngineBaseCall4>(taken[4]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QtConcurrent::ThreadEngineBase::shouldThrottleThread();
  }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)

#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
  //  void QtConcurrent::ThreadEngineBase::run()
  void run() override {
    if (taken[5]) {
      int handled = 0;
      CuteQtConcurrent_ThreadEngineBaseCall5 call = reinterpret_cast<CuteQtConcurrent_ThreadEngineBaseCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QtConcurrent::ThreadEngineBase::run();
  }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)

#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
  //  void QtConcurrent::ThreadEngineBase::asynchronousFinish()
  void asynchronousFinish() override {
    if (taken[6]) {
      int handled = 0;
      CuteQtConcurrent_ThreadEngineBaseCall6 call = reinterpret_cast<CuteQtConcurrent_ThreadEngineBaseCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
  }
#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
};

//  QtConcurrent::ThreadEngineBase::ThreadEngineBase(QThreadPool *pool)
extern "C" Q_DECL_EXPORT
QtConcurrent::ThreadEngineBase *ritual_ZN12QtConcurrent16ThreadEngineBaseC1EP11QThreadPool(
    QThreadPool *pool) {
  return new CuteQtConcurrent_ThreadEngineBase(pool);
}

//  QtConcurrent::ThreadEngineBase::~ThreadEngineBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBaseD1Ev(
    QtConcurrent::ThreadEngineBase *self) {
  delete self;
}

//  void QtConcurrent::ThreadEngineBase::startSingleThreaded()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase19startSingleThreadedEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->startSingleThreaded();
}

//  void QtConcurrent::ThreadEngineBase::startThread()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase11startThreadEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->startThread();
}

//  bool QtConcurrent::ThreadEngineBase::isCanceled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QtConcurrent16ThreadEngineBase10isCanceledEv(
    QtConcurrent::ThreadEngineBase *self) {
  return self->isCanceled();
}

//  void QtConcurrent::ThreadEngineBase::waitForResume()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase13waitForResumeEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->waitForResume();
}

//  bool QtConcurrent::ThreadEngineBase::isProgressReportingEnabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QtConcurrent16ThreadEngineBase26isProgressReportingEnabledEv(
    QtConcurrent::ThreadEngineBase *self) {
  return self->isProgressReportingEnabled();
}

//  void QtConcurrent::ThreadEngineBase::setProgressValue(int progress)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase16setProgressValueEi(
    QtConcurrent::ThreadEngineBase *self,
    int progress) {
  self->setProgressValue(progress);
}

//  void QtConcurrent::ThreadEngineBase::setProgressRange(int minimum, int
//      maximum)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase16setProgressRangeEii(
    QtConcurrent::ThreadEngineBase *self,
    int minimum,
    int maximum) {
  self->setProgressRange(minimum, maximum);
}

//  void QtConcurrent::ThreadEngineBase::acquireBarrierSemaphore()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase23acquireBarrierSemaphoreEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->acquireBarrierSemaphore();
}

//  void QtConcurrent::ThreadEngineBase::reportIfSuspensionDone() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12QtConcurrent16ThreadEngineBase22reportIfSuspensionDoneEv(
    const QtConcurrent::ThreadEngineBase *self) {
  self->reportIfSuspensionDone();
}

//  void QtConcurrent::ThreadEngineBase::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase5startEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->start();
}

//  void QtConcurrent::ThreadEngineBase::finish()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase6finishEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->finish();
}

//  ThreadFunctionResult QtConcurrent::ThreadEngineBase::threadFunction()
extern "C" Q_DECL_EXPORT
QtConcurrent::ThreadFunctionResult ritual_ZN12QtConcurrent16ThreadEngineBase14threadFunctionEv(
    QtConcurrent::ThreadEngineBase *self) {
  return self->threadFunction();
}

//  bool QtConcurrent::ThreadEngineBase::shouldStartThread()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QtConcurrent16ThreadEngineBase17shouldStartThreadEv(
    QtConcurrent::ThreadEngineBase *self) {
  return self->shouldStartThread();
}

//  bool QtConcurrent::ThreadEngineBase::shouldThrottleThread()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QtConcurrent16ThreadEngineBase20shouldThrottleThreadEv(
    QtConcurrent::ThreadEngineBase *self) {
  return self->shouldThrottleThread();
}

//  bool QtConcurrent::ThreadEngineBase::startThreadInternal()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QtConcurrent16ThreadEngineBase19startThreadInternalEv(
    QtConcurrent::ThreadEngineBase *self) {
  return self->startThreadInternal();
}

//  void QtConcurrent::ThreadEngineBase::startThreads()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase12startThreadsEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->startThreads();
}

//  void QtConcurrent::ThreadEngineBase::threadExit()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase10threadExitEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->threadExit();
}

//  bool QtConcurrent::ThreadEngineBase::threadThrottleExit()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QtConcurrent16ThreadEngineBase18threadThrottleExitEv(
    QtConcurrent::ThreadEngineBase *self) {
  return self->threadThrottleExit();
}

//  void QtConcurrent::ThreadEngineBase::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase3runEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->run();
}

//  void QtConcurrent::ThreadEngineBase::asynchronousFinish()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase18asynchronousFinishEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->asynchronousFinish();
}

#if !defined(QT_NO_EXCEPTIONS)
//  void QtConcurrent::ThreadEngineBase::handleException(const QException
//      &exception)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16ThreadEngineBase15handleExceptionERK10QException(
    QtConcurrent::ThreadEngineBase *self,
    const QException *exception) {
  self->handleException(*exception);
}
#endif  // !defined(QT_NO_EXCEPTIONS)

//  a Python function taken by a CuteQtConcurrent_ThreadEngineBase, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtConcurrent_ThreadEngineBase(
    QtConcurrent::ThreadEngineBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtConcurrent_ThreadEngineBase *>(self)->take(key, call);
}

//  void QtConcurrent::ThreadEngineBase::start()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QtConcurrent16ThreadEngineBase5startEv(
    QtConcurrent::ThreadEngineBase *self) {
  static_cast<OwnQtConcurrent_ThreadEngineBase *>(self)->OwnQtConcurrent_ThreadEngineBase::start();
}

//  void QtConcurrent::ThreadEngineBase::finish()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QtConcurrent16ThreadEngineBase6finishEv(
    QtConcurrent::ThreadEngineBase *self) {
  static_cast<OwnQtConcurrent_ThreadEngineBase *>(self)->OwnQtConcurrent_ThreadEngineBase::finish();
}

//  ThreadFunctionResult QtConcurrent::ThreadEngineBase::threadFunction()
extern "C" Q_DECL_EXPORT
QtConcurrent::ThreadFunctionResult ritual_own_ZN12QtConcurrent16ThreadEngineBase14threadFunctionEv(
    QtConcurrent::ThreadEngineBase *self) {
  return static_cast<OwnQtConcurrent_ThreadEngineBase *>(self)->OwnQtConcurrent_ThreadEngineBase::threadFunction();
}

//  bool QtConcurrent::ThreadEngineBase::shouldStartThread()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QtConcurrent16ThreadEngineBase17shouldStartThreadEv(
    QtConcurrent::ThreadEngineBase *self) {
  return static_cast<OwnQtConcurrent_ThreadEngineBase *>(self)->OwnQtConcurrent_ThreadEngineBase::shouldStartThread();
}

//  bool QtConcurrent::ThreadEngineBase::shouldThrottleThread()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QtConcurrent16ThreadEngineBase20shouldThrottleThreadEv(
    QtConcurrent::ThreadEngineBase *self) {
  return static_cast<OwnQtConcurrent_ThreadEngineBase *>(self)->OwnQtConcurrent_ThreadEngineBase::shouldThrottleThread();
}

//  void QtConcurrent::ThreadEngineBase::run()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QtConcurrent16ThreadEngineBase3runEv(
    QtConcurrent::ThreadEngineBase *self) {
  self->QtConcurrent::ThreadEngineBase::run();
}

#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)

//  reads the data member QFutureInterfaceBase *
//      QtConcurrent::ThreadEngineBase::futureInterface
extern "C" Q_DECL_EXPORT
QFutureInterfaceBase *ritual_get_12QtConcurrent16ThreadEngineBase15futureInterface(
    QtConcurrent::ThreadEngineBase *self) {
  return self->futureInterface;
}

//  writes the data member QFutureInterfaceBase *
//      QtConcurrent::ThreadEngineBase::futureInterface
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent16ThreadEngineBase15futureInterface(
    QtConcurrent::ThreadEngineBase *self,
    QFutureInterfaceBase *value) {
  self->futureInterface = value;
}

//  reads the data member QThreadPool *
//      QtConcurrent::ThreadEngineBase::threadPool
extern "C" Q_DECL_EXPORT
QThreadPool *ritual_get_12QtConcurrent16ThreadEngineBase10threadPool(
    QtConcurrent::ThreadEngineBase *self) {
  return self->threadPool;
}

//  writes the data member QThreadPool *
//      QtConcurrent::ThreadEngineBase::threadPool
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent16ThreadEngineBase10threadPool(
    QtConcurrent::ThreadEngineBase *self,
    QThreadPool *value) {
  self->threadPool = value;
}

//  reads the data member QtPrivate::ExceptionStore
//      QtConcurrent::ThreadEngineBase::exceptionStore
extern "C" Q_DECL_EXPORT
QtPrivate::ExceptionStore *ritual_get_12QtConcurrent16ThreadEngineBase14exceptionStore(
    QtConcurrent::ThreadEngineBase *self) {
  return &self->exceptionStore;
}

//  writes the data member QtPrivate::ExceptionStore
//      QtConcurrent::ThreadEngineBase::exceptionStore
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent16ThreadEngineBase14exceptionStore(
    QtConcurrent::ThreadEngineBase *self,
    const QtPrivate::ExceptionStore *value) {
  self->exceptionStore = *value;
}

#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)

//  the QMetaType of QtConcurrent::ThreadEngineBase, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtConcurrent_ThreadEngineBase() {
  return new QMetaType(QMetaType::fromType<QtConcurrent::ThreadEngineBase>());
}

#endif  // !defined(QT_NO_CONCURRENT) ||defined(Q_QDOC)
