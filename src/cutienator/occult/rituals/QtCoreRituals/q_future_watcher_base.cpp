//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qfuturewatcher.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQFutureWatcherBase, ritual_ZN18QFutureWatcherBaseC1EP7QObject,
//  ritual_take_QFutureWatcherBase and ritual_method_list_QFutureWatcherBase,
//  written by hand on 2026-12-12 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/qfuturewatcher.h>
#include <QtCore/qfutureinterface.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QFutureWatcherBase may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQFutureWatcherBase : QFutureWatcherBase {
  using QFutureWatcherBase::connectNotify;
  using QFutureWatcherBase::disconnectNotify;
};

//  A QFutureWatcherBase that Python can take functions over in. Every
//  QFutureWatcherBase Python makes is one. Written by hand on 2026-12-12:
//  Qt's class leaves its two 'futureInterface' open (declared '= 0' and
//  private, filled in by Qt's class template QFutureWatcher<T> of its
//  public header), so C++ makes no object of it, and no Cute++ class was
//  written for it. This one fills them in, as QFutureWatcher<T> does, and
//  calls no function Qt keeps private: there is none of Qt's to fall back
//  on.
//
//  As QFutureWatcher<T> holds its QFuture<T>, it holds 'cuteFuture', a
//  copy of the QFutureInterfaceBase the Python function 'futureInterface'
//  gave last, sharing its state, and gives Qt that one. Until Python first
//  gives one, it is a future started, finished and canceled, as Qt's
//  QFuture<T>() is, so Qt's functions of the class read a finished future
//  there and never memory nobody wrote. Where Python gives none (no
//  function written, an exception, a wrong value), it stays the one held:
//  the one given last, or that first one. Each call asks Python again: a
//  program sets another future as QFutureWatcher<T>::setFuture does, by
//  'disconnectOutputInterface(True)', a new future given from then on, and
//  'connectOutputInterface()'. Qt asks from the thread that reports
//  results as well; the copy is assigned only when Python gives another
//  future, which a program does in its own thread only.
//
//  The object goes as QFutureWatcher<T> does: its destructor disconnects
//  from the future it holds, and Python is no longer asked while it goes.
//  Each other function below asks the Python function handed over for
//  it, and runs Qt's own without one.
typedef const QFutureInterfaceBase *(*CuteQFutureWatcherBaseCall0)(
    const void *, int *);
typedef const QFutureInterfaceBase *(*CuteQFutureWatcherBaseCall1)(
    const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFutureWatcherBaseCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFutureWatcherBaseCall3)(
    const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFutureWatcherBaseCall4)(
    const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFutureWatcherBaseCall5)(
    const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFutureWatcherBaseCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFutureWatcherBaseCall7)(
    const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFutureWatcherBaseCall8)(
    const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQFutureWatcherBase : public QFutureWatcherBase {
public:
  using QFutureWatcherBase::QFutureWatcherBase;
  void *taken[9] = {};
  //  The future Qt's functions of the class read; see above.
  mutable QFutureInterfaceBase cuteFuture{QFutureInterfaceBase::State(
      QFutureInterfaceBase::Started | QFutureInterfaceBase::Finished
      | QFutureInterfaceBase::Canceled)};
  //  Set as the object goes: Python is asked no more.
  bool cuteEnding = false;

  ~CuteQFutureWatcherBase() override {
    cuteEnding = true;
    disconnectOutputInterface();
  }

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK18QFutureWatcherBase15futureInterfaceEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QFutureWatcherBase15futureInterfaceEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  Asks the Python function handed over in 'taken[index]' for the
  //  future, and keeps a copy of what it gave in 'cuteFuture' where it is
  //  another future than the one held.
  void cuteAskFuture(int index) const {
    if (cuteEnding || !taken[index]) return;
    int cuteHandled = 0;
    CuteQFutureWatcherBaseCall0 cuteCall =
        reinterpret_cast<CuteQFutureWatcherBaseCall0>(taken[index]);
    const QFutureInterfaceBase *cuteGiven = cuteCall(this, &cuteHandled);
    if (cuteHandled && cuteGiven && *cuteGiven != cuteFuture)
      cuteFuture = *cuteGiven;
  }

  //  const QFutureInterfaceBase &QFutureWatcherBase::futureInterface()
  //      const
  const QFutureInterfaceBase &futureInterface() const override {
    cuteAskFuture(0);
    return cuteFuture;
  }

  //  QFutureInterfaceBase &QFutureWatcherBase::futureInterface()
  QFutureInterfaceBase &futureInterface() override {
    cuteAskFuture(1);
    return cuteFuture;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QFutureWatcherBase::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFutureWatcherBaseCall2 cuteCall =
          reinterpret_cast<CuteQFutureWatcherBaseCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFutureWatcherBase::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQFutureWatcherBaseCall3 cuteCall =
          reinterpret_cast<CuteQFutureWatcherBaseCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFutureWatcherBaseCall4 cuteCall =
          reinterpret_cast<CuteQFutureWatcherBaseCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQFutureWatcherBaseCall5 cuteCall =
          reinterpret_cast<CuteQFutureWatcherBaseCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQFutureWatcherBaseCall6 cuteCall =
          reinterpret_cast<CuteQFutureWatcherBaseCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QFutureWatcherBase::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQFutureWatcherBaseCall7 cuteCall =
          reinterpret_cast<CuteQFutureWatcherBaseCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QFutureWatcherBase::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QFutureWatcherBase::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQFutureWatcherBaseCall8 cuteCall =
          reinterpret_cast<CuteQFutureWatcherBaseCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QFutureWatcherBase::disconnectNotify(signal);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QFutureWatcherBase::metaObject();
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
    return QFutureWatcherBase::qt_metacall(
        cuteKind, cuteIndex, cuteArguments);
  }
};

//  QFutureWatcherBase::QFutureWatcherBase(QObject *parent), written by
//  hand on 2026-12-12: the object made is a CuteQFutureWatcherBase, whose
//  'futureInterface' the class of Python built on QFutureWatcherBase
//  fills in.
extern "C" Q_DECL_EXPORT
QFutureWatcherBase *ritual_ZN18QFutureWatcherBaseC1EP7QObject(
    QObject *parent) {
  return new CuteQFutureWatcherBase(parent);
}

//  a Python function taken by a CuteQFutureWatcherBase, for the function
//      named by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QFutureWatcherBase(
    QFutureWatcherBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFutureWatcherBase *>(self)->take(key, call);
}

//  the method list moc wrote for QFutureWatcherBase, for the extra method
//      lists of the classes of Python built on it; written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QFutureWatcherBase() {
  return &QFutureWatcherBase::staticMetaObject;
}

//  const QMetaObject *QFutureWatcherBase::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QFutureWatcherBase10metaObjectEv(
    const QFutureWatcherBase *self) {
  return self->metaObject();
}

//  void *QFutureWatcherBase::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QFutureWatcherBase11qt_metacastEPKc(
    QFutureWatcherBase *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QFutureWatcherBase::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QFutureWatcherBase11qt_metacallEN11QMetaObject4CallEiPPv(
    QFutureWatcherBase *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QFutureWatcherBase::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QFutureWatcherBase2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QFutureWatcherBase::tr(s, c, n));
}

//  int QFutureWatcherBase::progressValue() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QFutureWatcherBase13progressValueEv(
    const QFutureWatcherBase *self) {
  return self->progressValue();
}

//  int QFutureWatcherBase::progressMinimum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QFutureWatcherBase15progressMinimumEv(
    const QFutureWatcherBase *self) {
  return self->progressMinimum();
}

//  int QFutureWatcherBase::progressMaximum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QFutureWatcherBase15progressMaximumEv(
    const QFutureWatcherBase *self) {
  return self->progressMaximum();
}

//  QString QFutureWatcherBase::progressText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QFutureWatcherBase12progressTextEv(
    const QFutureWatcherBase *self) {
  return new QString(self->progressText());
}

//  bool QFutureWatcherBase::isStarted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QFutureWatcherBase9isStartedEv(
    const QFutureWatcherBase *self) {
  return self->isStarted();
}

//  bool QFutureWatcherBase::isFinished() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QFutureWatcherBase10isFinishedEv(
    const QFutureWatcherBase *self) {
  return self->isFinished();
}

//  bool QFutureWatcherBase::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QFutureWatcherBase9isRunningEv(
    const QFutureWatcherBase *self) {
  return self->isRunning();
}

//  bool QFutureWatcherBase::isCanceled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QFutureWatcherBase10isCanceledEv(
    const QFutureWatcherBase *self) {
  return self->isCanceled();
}

#if QT_DEPRECATED_SINCE(6, 0)
//  bool QFutureWatcherBase::isPaused() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QFutureWatcherBase8isPausedEv(
    const QFutureWatcherBase *self) {
  return self->isPaused();
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  bool QFutureWatcherBase::isSuspending() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QFutureWatcherBase12isSuspendingEv(
    const QFutureWatcherBase *self) {
  return self->isSuspending();
}

//  bool QFutureWatcherBase::isSuspended() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QFutureWatcherBase11isSuspendedEv(
    const QFutureWatcherBase *self) {
  return self->isSuspended();
}

//  void QFutureWatcherBase::waitForFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase15waitForFinishedEv(
    QFutureWatcherBase *self) {
  self->waitForFinished();
}

//  void QFutureWatcherBase::setPendingResultsLimit(int limit)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase22setPendingResultsLimitEi(
    QFutureWatcherBase *self,
    int limit) {
  self->setPendingResultsLimit(limit);
}

//  bool QFutureWatcherBase::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QFutureWatcherBase5eventEP6QEvent(
    QFutureWatcherBase *self,
    QEvent *event) {
  return self->event(event);
}

//  void QFutureWatcherBase::started()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase7startedEv(QFutureWatcherBase *self) {
  self->started();
}

//  void QFutureWatcherBase::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase8finishedEv(QFutureWatcherBase *self) {
  self->finished();
}

//  void QFutureWatcherBase::canceled()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase8canceledEv(QFutureWatcherBase *self) {
  self->canceled();
}

#if QT_DEPRECATED_SINCE(6, 0)
//  void QFutureWatcherBase::paused()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase6pausedEv(QFutureWatcherBase *self) {
  self->paused();
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  void QFutureWatcherBase::suspending()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase10suspendingEv(QFutureWatcherBase *self) {
  self->suspending();
}

//  void QFutureWatcherBase::suspended()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase9suspendedEv(QFutureWatcherBase *self) {
  self->suspended();
}

//  void QFutureWatcherBase::resumed()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase7resumedEv(QFutureWatcherBase *self) {
  self->resumed();
}

//  void QFutureWatcherBase::resultReadyAt(int resultIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase13resultReadyAtEi(
    QFutureWatcherBase *self,
    int resultIndex) {
  self->resultReadyAt(resultIndex);
}

//  void QFutureWatcherBase::resultsReadyAt(int beginIndex, int endIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase14resultsReadyAtEii(
    QFutureWatcherBase *self,
    int beginIndex,
    int endIndex) {
  self->resultsReadyAt(beginIndex, endIndex);
}

//  void QFutureWatcherBase::progressRangeChanged(int minimum, int maximum)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase20progressRangeChangedEii(
    QFutureWatcherBase *self,
    int minimum,
    int maximum) {
  self->progressRangeChanged(minimum, maximum);
}

//  void QFutureWatcherBase::progressValueChanged(int progressValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase20progressValueChangedEi(
    QFutureWatcherBase *self,
    int progressValue) {
  self->progressValueChanged(progressValue);
}

//  void QFutureWatcherBase::progressTextChanged(const QString &progressText)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase19progressTextChangedERK7QString(
    QFutureWatcherBase *self,
    const QString *progressText) {
  self->progressTextChanged(*progressText);
}

//  void QFutureWatcherBase::cancel()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase6cancelEv(QFutureWatcherBase *self) {
  self->cancel();
}

//  void QFutureWatcherBase::setSuspended(bool suspend)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase12setSuspendedEb(
    QFutureWatcherBase *self,
    bool suspend) {
  self->setSuspended(suspend);
}

//  void QFutureWatcherBase::suspend()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase7suspendEv(QFutureWatcherBase *self) {
  self->suspend();
}

//  void QFutureWatcherBase::resume()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase6resumeEv(QFutureWatcherBase *self) {
  self->resume();
}

//  void QFutureWatcherBase::toggleSuspended()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase15toggleSuspendedEv(
    QFutureWatcherBase *self) {
  self->toggleSuspended();
}

#if QT_DEPRECATED_SINCE(6, 0)
//  void QFutureWatcherBase::setPaused(bool paused)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase9setPausedEb(
    QFutureWatcherBase *self,
    bool paused) {
  self->setPaused(paused);
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  void QFutureWatcherBase::pause()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase5pauseEv(QFutureWatcherBase *self) {
  self->pause();
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  void QFutureWatcherBase::togglePaused()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase12togglePausedEv(
    QFutureWatcherBase *self) {
  self->togglePaused();
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  void QFutureWatcherBase::connectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase13connectNotifyERK11QMetaMethod(
    QFutureWatcherBase *self,
    const QMetaMethod *signal) {
  self->connectNotify(*signal);
}

//  void QFutureWatcherBase::disconnectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase16disconnectNotifyERK11QMetaMethod(
    QFutureWatcherBase *self,
    const QMetaMethod *signal) {
  self->disconnectNotify(*signal);
}

//  void QFutureWatcherBase::connectOutputInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase22connectOutputInterfaceEv(
    QFutureWatcherBase *self) {
  self->connectOutputInterface();
}

//  void QFutureWatcherBase::disconnectOutputInterface(bool
//      pendingAssignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFutureWatcherBase25disconnectOutputInterfaceEb(
    QFutureWatcherBase *self,
    bool pendingAssignment) {
  self->disconnectOutputInterface(pendingAssignment);
}

//  bool QFutureWatcherBase::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QFutureWatcherBase5eventEP6QEvent(
    QFutureWatcherBase *self,
    QEvent *event) {
  return self->QFutureWatcherBase::event(event);
}

//  void QFutureWatcherBase::connectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QFutureWatcherBase13connectNotifyERK11QMetaMethod(
    QFutureWatcherBase *self,
    const QMetaMethod *signal) {
  static_cast<OwnQFutureWatcherBase *>(self)->OwnQFutureWatcherBase::connectNotify(
      *signal);
}

//  void QFutureWatcherBase::disconnectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QFutureWatcherBase16disconnectNotifyERK11QMetaMethod(
    QFutureWatcherBase *self,
    const QMetaMethod *signal) {
  static_cast<OwnQFutureWatcherBase *>(self)->OwnQFutureWatcherBase::disconnectNotify(
      *signal);
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
