//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qthread.h, Qt 6.12.0. Changes made here are lost, save
//  'ritual_cute_thread_create' and 'cuteIsMadeThread', written by hand on
//  2026-12-06, 2026-12-23 and 2026-12-24, and 'CuteQThread',
//  'CutePlacedQThread', 'ritual_cute_placed_size_QThread',
//  'ritual_cute_place_QThread', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qthread.h>
#include <QtCore/qstring.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <memory>

//  Only a class built on QThread may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQThread : QThread {
  using QThread::run;
};

//  A QThread that Python can take functions over in. Every QThread
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQThreadCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQThreadCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQThreadCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQThreadCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQThreadCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQThreadCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQThreadCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQThreadCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQThread : public QThread {
public:
  using QThread::QThread;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QThread3runEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QThread::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQThreadCall0 call = reinterpret_cast<CuteQThreadCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QThread::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QThread::run()
  void run() override {
    if (taken[1]) {
      int handled = 0;
      CuteQThreadCall1 call = reinterpret_cast<CuteQThreadCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QThread::run();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQThreadCall2 call = reinterpret_cast<CuteQThreadCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQThreadCall3 call = reinterpret_cast<CuteQThreadCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQThreadCall4 call = reinterpret_cast<CuteQThreadCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQThreadCall5 call = reinterpret_cast<CuteQThreadCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQThreadCall6 call = reinterpret_cast<CuteQThreadCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQThreadCall7 call = reinterpret_cast<CuteQThreadCall7>(taken[7]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QThread::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QThread::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QThread::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK7QThread10metaObjectEv(const QThread *self) {
  return self->metaObject();
}

//  void *QThread::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN7QThread11qt_metacastEPKc(QThread *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QThread::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QThread11qt_metacallEN11QMetaObject4CallEiPPv(
    QThread *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QThread::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QThread2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QThread::tr(s, c, n));
}

//  Qt::HANDLE QThread::currentThreadId()
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_ZN7QThread15currentThreadIdEv() {
  return QThread::currentThreadId();
}

//  QThread *QThread::currentThread()
extern "C" Q_DECL_EXPORT
QThread *ritual_ZN7QThread13currentThreadEv() {
  return QThread::currentThread();
}

//  bool QThread::isMainThread()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QThread12isMainThreadEv() {
  return QThread::isMainThread();
}

//  int QThread::idealThreadCount()
extern "C" Q_DECL_EXPORT
int ritual_ZN7QThread16idealThreadCountEv() {
  return QThread::idealThreadCount();
}

//  void QThread::yieldCurrentThread()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread18yieldCurrentThreadEv() {
  QThread::yieldCurrentThread();
}

//  QThread::QThread(QObject *parent)
extern "C" Q_DECL_EXPORT
QThread *ritual_ZN7QThreadC1EP7QObject(QObject *parent) {
  return new CuteQThread(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQThread final : public CuteQThread {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQThread(CuteEnd end)
      : CuteQThread(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQThread() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QThread(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQThread));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QThread *ritual_cute_place_QThread(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQThread(
      reinterpret_cast<CutePlacedQThread::CuteEnd>(end));
}

//  QThread::~QThread()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThreadD1Ev(QThread *self) {
  delete self;
}

//  void QThread::setPriority(Priority priority)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread11setPriorityENS_8PriorityE(
    QThread *self,
    QThread::Priority priority) {
  self->setPriority(priority);
}

//  Priority QThread::priority() const
extern "C" Q_DECL_EXPORT
QThread::Priority ritual_ZNK7QThread8priorityEv(const QThread *self) {
  return self->priority();
}

//  bool QThread::isFinished() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QThread10isFinishedEv(const QThread *self) {
  return self->isFinished();
}

//  bool QThread::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QThread9isRunningEv(const QThread *self) {
  return self->isRunning();
}

//  void QThread::requestInterruption()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread19requestInterruptionEv(QThread *self) {
  self->requestInterruption();
}

//  bool QThread::isInterruptionRequested() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QThread23isInterruptionRequestedEv(const QThread *self) {
  return self->isInterruptionRequested();
}

//  void QThread::setStackSize(uint stackSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread12setStackSizeEj(QThread *self, uint stackSize) {
  self->setStackSize(stackSize);
}

//  uint QThread::stackSize() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK7QThread9stackSizeEv(const QThread *self) {
  return self->stackSize();
}

//  QAbstractEventDispatcher *QThread::eventDispatcher() const
extern "C" Q_DECL_EXPORT
QAbstractEventDispatcher *ritual_ZNK7QThread15eventDispatcherEv(
    const QThread *self) {
  return self->eventDispatcher();
}

//  void QThread::setEventDispatcher(QAbstractEventDispatcher
//      *eventDispatcher)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread18setEventDispatcherEP24QAbstractEventDispatcher(
    QThread *self,
    QAbstractEventDispatcher *eventDispatcher) {
  self->setEventDispatcher(eventDispatcher);
}

//  bool QThread::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QThread5eventEP6QEvent(QThread *self, QEvent *event) {
  return self->event(event);
}

//  int QThread::loopLevel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QThread9loopLevelEv(const QThread *self) {
  return self->loopLevel();
}

//  bool QThread::isCurrentThread() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QThread15isCurrentThreadEv(const QThread *self) {
  return self->isCurrentThread();
}

//  void QThread::setServiceLevel(QualityOfService serviceLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread15setServiceLevelENS_16QualityOfServiceE(
    QThread *self,
    QThread::QualityOfService serviceLevel) {
  self->setServiceLevel(serviceLevel);
}

//  QualityOfService QThread::serviceLevel() const
extern "C" Q_DECL_EXPORT
QThread::QualityOfService ritual_ZNK7QThread12serviceLevelEv(
    const QThread *self) {
  return self->serviceLevel();
}

//  void QThread::start(Priority a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread5startENS_8PriorityE(
    QThread *self,
    QThread::Priority a0) {
  self->start(a0);
}

//  void QThread::terminate()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread9terminateEv(QThread *self) {
  self->terminate();
}

//  void QThread::exit(int retcode)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread4exitEi(QThread *self, int retcode) {
  self->exit(retcode);
}

//  void QThread::quit()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread4quitEv(QThread *self) {
  self->quit();
}

//  bool QThread::wait(QDeadlineTimer deadline)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QThread4waitE14QDeadlineTimer(
    QThread *self,
    const QDeadlineTimer *deadline) {
  return self->wait(*deadline);
}

//  bool QThread::wait(unsigned long time)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QThread4waitEm(QThread *self, unsigned long time) {
  return self->wait(time);
}

//  void QThread::sleep(unsigned long a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread5sleepEm(unsigned long a0) {
  QThread::sleep(a0);
}

//  void QThread::msleep(unsigned long a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread6msleepEm(unsigned long a0) {
  QThread::msleep(a0);
}

//  void QThread::usleep(unsigned long a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread6usleepEm(unsigned long a0) {
  QThread::usleep(a0);
}

//  void QThread::sleep(std::chrono::nanoseconds nsec)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread5sleepENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEE(
    long long nsec) {
  QThread::sleep(std::chrono::nanoseconds(nsec));
}



//  void QThread::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread3runEv(QThread *self) {
  self->run();
}

//  int QThread::exec()
extern "C" Q_DECL_EXPORT
int ritual_ZN7QThread4execEv(QThread *self) {
  return self->exec();
}

//  void QThread::setTerminationEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QThread21setTerminationEnabledEb(bool enabled) {
  QThread::setTerminationEnabled(enabled);
}






//  a Python function taken by a CuteQThread, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QThread(QThread *self, const char *key, void *call) {
  return static_cast<CuteQThread *>(self)->take(key, call);
}

//  the method list moc wrote for QThread, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QThread() {
  return &QThread::staticMetaObject;
}

//  bool QThread::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QThread5eventEP6QEvent(QThread *self, QEvent *event) {
  return self->QThread::event(event);
}

//  void QThread::run()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QThread3runEv(QThread *self) {
  static_cast<OwnQThread *>(self)->OwnQThread::run();
}

//  QThread::create<Function, Args...>(Function &&f, Args &&...args),
//  written by hand on 2026-12-06, for QThread.create: Qt's template with a
//  functor of C++ around two functions of C that Python hands over, and no
//  further arguments, as Python holds those with its function. 'run' of the
//  thread Qt makes calls 'call' with 'key', in that thread. Qt keeps the
//  functor with the thread, in a std::future, and Python its function as
//  long: 'drop' is called with 'key' when the last copy of the functor
//  goes, which is when the function has returned in the thread, as the
//  future lets go of it then, and for a thread never started when the
//  thread is removed. The shared pointer counts the copies, as C++ copies
//  and moves a functor on its way in.
static thread_local bool cuteIsCreated = false;

extern "C" Q_DECL_EXPORT
QThread *ritual_cute_thread_create(
    void (*call)(void *),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  return QThread::create([call, held]() {
    cuteIsCreated = true;
    call(held.get());
  });
}

//  Whether a program made this thread, which is the one that asks;
//  cute_loops.cpp does (by hand on 2026-12-23, the ledger's P247, and on
//  2026-12-24, P278: one of 'QThread.create' too).
bool cuteIsMadeThread(const QThread *thread) {
  return cuteIsCreated || dynamic_cast<const CuteQThread *>(thread);
}
