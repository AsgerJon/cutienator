//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P239, P240 and P245), and on 2026-12-24 (P262): four things of QObjects
//  and loops that Qt has no function for.
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qeventloop.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmutex.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qset.h>
#include <QtCore/qthread.h>
#include <QtCore/private/qcoreapplication_p.h>
#include <QtCore/private/qeventloop_p.h>
#include <QtCore/private/qhooks_p.h>
#include <QtCore/private/qglobal_p.h>
#include <QtCore/private/qthread_p.h>
#include <algorithm>
#include <atomic>
#include <utility>

//  P240. A function of the program that Qt called has raised. The exception
//  goes on where Python was: out of the call of Qt that led there. Where
//  that is 'signal.emit()', or 'app.processEvents()', it returns by itself,
//  and the program may catch what it raises. Where it is the 'exec' of a
//  loop, that has to be told to stop, or it runs on. Which of the two it is
//  nobody knows as it is raised. So the innermost loop alone is told, as the
//  events of the thread turn with the exception still on its way; and once
//  Python raises it, each loop that was told and runs still is told to go
//  on: the call it came out of was one inside of that loop.
//
//  'QCoreApplication::exit' and 'QThread::exit' stop every loop of the
//  thread, and leave a mark that ends each one started later at once, which
//  only the next 'app.exec()' or 'QThread::exec' takes away.

namespace {

//  An exception on its way.
struct CuteRaised {
  //  A loop that was told to stop, in which thread, and whether it is that
  //  of 'QCoreApplication::exec'.
  struct Told {
    QThread *thread;
    QEventLoop *loop;
    bool isApp;
  };

  std::atomic<int> users{1};
  //  Whether a thread has raised it, and whether that is the one it was
  //  raised in.
  std::atomic<bool> isTaken{false};
  std::atomic<bool> isOut{false};
  QMutex lock;
  QList<Told> told;

  void drop() {
    if (users.fetch_sub(1) == 1)
      delete this;
  }
};

//  Gives the loops that run in this thread, the outermost first.
const QStack<QEventLoop *> &cuteLoopsHere() {
  auto *thread = QObjectPrivate::get(QThread::currentThread());
  return static_cast<QThreadPrivate *>(thread)->data->eventLoops;
}

//  Gives what is private of the application, where this is its thread.
QCoreApplicationPrivate *cuteAppHere() {
  QCoreApplication *app = QCoreApplication::instance();
  if (!app || app->thread() != QThread::currentThread())
    return nullptr;
  return static_cast<QCoreApplicationPrivate *>(QObjectPrivate::get(app));
}

}  // namespace

//  Whether a program made it, asked in the files of these classes.
bool cuteIsMadeThread(const QThread *thread);
bool cuteIsMadeLoop(const QEventLoop *loop);

namespace {

//  Whether the innermost loop here is one that a program runs. A thread of
//  Qt's own, as the one a QQmlEngine loads by, or that of D-Bus, has a loop
//  that nobody starts again: whoever asks that thread next would wait for
//  ever.
bool cuteMayEnd(const QEventLoop *loop) {
  QThread *thread = QThread::currentThread();
  auto *held = static_cast<QThreadPrivate *>(QObjectPrivate::get(thread));
  return QThread::isMainThread() || held->data->isAdopted ||
         cuteIsMadeThread(thread) || cuteIsMadeLoop(loop);
}

//  P262. While an exception is on its way no function of the program is
//  called, and Qt goes on with what else is due in the same turn: a QTimer
//  that fires once had fired for nobody, a signal sent from another thread
//  was told to nobody, and a program that caught the exception waited for
//  them for ever. So the events posted to the objects of this thread wait
//  until it is out, and so do its timers; then they come, in their order.
//  What belongs to the very event it was raised in is not among them: that is
//  cut short, as any call in Python is.
struct CuteWaiting {
  struct Posted {
    QPointer<QObject> receiver;
    QEvent *event;
    int priority;
  };
  struct Timer {
    QPointer<QObject> receiver;
    Qt::TimerId id;
  };

  //  The exception they wait for, and what looks at the loops meanwhile.
  const void *raised = nullptr;
  QPointer<QObject> watcher;
  bool isOn = false;
  int turns = 0;
  QList<Posted> posted;
  QList<Timer> timers;

  static QThreadData *here() {
    auto *thread = QObjectPrivate::get(QThread::currentThread());
    return static_cast<QThreadPrivate *>(thread)->data;
  }

  //  Puts one back where 'QPostEventList::addEvent', which Qt keeps to
  //  itself, puts a new one. Not by 'postEvent': that asks 'compressEvent' of
  //  the application, which was asked about it as it was posted.
  static void putBack(QThreadData *data, const QPostEvent &one) {
    QList<QPostEvent> &list = data->postEventList;
    const qsizetype offset = data->postEventList.insertionOffset;
    if (list.isEmpty() || list.constLast().priority >= one.priority ||
        offset >= list.size())
      list.append(one);
    else
      list.insert(std::upper_bound(list.begin() + offset, list.end(), one),
                  one);
    QObjectPrivate::get(one.receiver)->postedEvents.fetchAndAddRelaxed(1);
    data->canWait = false;
  }

  //  Takes what was posted out of Qt's list, as 'QObject::moveToThread' does.
  //  One that has an object removed calls no function of the program and stays,
  //  as Qt counts the loops it was posted in; and so does what is for an
  //  object that is on its end, which takes it away itself.
  void take() {
    QThreadData *data = here();
    const QMutexLocker locker(&data->postEventList.mutex);
    for (const QPostEvent &each : std::as_const(data->postEventList)) {
      if (!each.event || each.event->type() == QEvent::DeferredDelete)
        continue;
      auto *receiver = QObjectPrivate::get(each.receiver);
      if (receiver->wasDeleted)
        continue;
      posted.append({each.receiver, each.event, each.priority});
      receiver->postedEvents.fetchAndSubRelease(1);
      const_cast<QPostEvent &>(each).event = nullptr;
    }
  }

  //  Notes a timer that is due, once.
  void note(QObject *receiver, Qt::TimerId id) {
    for (const Timer &each : std::as_const(timers)) {
      if (each.receiver == receiver && each.id == id)
        return;
    }
    timers.append({receiver, id});
  }

  //  Has them come. What was posted since waits behind them.
  void release() {
    if (!isOn)
      return;
    if (!posted.isEmpty())
      take();
    isOn = false;
    const auto events = std::exchange(posted, {});
    const auto due = std::exchange(timers, {});
    auto *dispatcher = QAbstractEventDispatcher::instance();
    if (!events.isEmpty()) {
      QThreadData *data = here();
      QMutexLocker locker(&data->postEventList.mutex);
      const auto isHere = [data](const Posted &each) {
        return QObjectPrivate::get(each.receiver.data())
                   ->threadData.loadRelaxed() == data;
      };
      for (const Posted &each : events) {
        if (each.receiver && isHere(each))
          putBack(data, {each.receiver, each.event, each.priority});
      }
      locker.unlock();
      for (const Posted &each : events) {
        if (!each.receiver)
          delete each.event;
        else if (!isHere(each))
          //  Something of Qt moved the object to another thread since.
          QCoreApplication::postEvent(each.receiver, each.event,
                                      each.priority);
      }
      if (dispatcher)
        dispatcher->wakeUp();
    }
    for (const Timer &each : due) {
      if (!each.receiver || !dispatcher)
        continue;
      const auto running = dispatcher->timersForObject(each.receiver);
      for (const auto &one : running) {
        if (one.timerId != each.id)
          continue;
        QCoreApplication::postEvent(each.receiver, new QTimerEvent(each.id));
        break;
      }
    }
  }
};

//  Never removed: its end would come after that of Python.
CuteWaiting &cuteWaits() {
  static thread_local CuteWaiting *const waits = new CuteWaiting;
  return *waits;
}

//  Tells the innermost loop of a thread as its events turn, for as long as
//  the exception is on its way there. By the signals of the dispatcher and
//  not by a timer: that would be work, and 'processEvents' with a time given
//  goes on while there is any.
class CuteLoopEnder final : public QObject {
public:
  //  'isElsewhere' for a thread it was not raised in.
  CuteLoopEnder(CuteRaised *raised, bool isElsewhere)
      : m_raised(raised), m_isElsewhere(isElsewhere) {
    raised->users.fetch_add(1);
    auto *dispatcher = QAbstractEventDispatcher::instance();
    connect(dispatcher, &QAbstractEventDispatcher::awake, this,
            [this] { look(false); });
    connect(dispatcher, &QAbstractEventDispatcher::aboutToBlock, this,
            [this] { look(true); });
  }
  ~CuteLoopEnder() override { m_raised->drop(); }

private:
  void look(bool isBlocking) {
    CuteWaiting &waits = cuteWaits();
    const bool isWaiting = waits.isOn && waits.raised == m_raised;
    const bool isOver = m_isElsewhere ? m_raised->isTaken : m_raised->isOut;
    if (isOver || (cuteLoopsHere().isEmpty() && !isWaiting)) {
      disconnect(QAbstractEventDispatcher::instance(), nullptr, this,
                 nullptr);
      deleteLater();
      return;
    }
    const bool isTold = tell();
    if (!isWaiting)
      return;
    //  A function of Qt may turn the events until one of them has come: it
    //  gets them where no loop ends, and after a few turns in any case.
    if (++waits.turns > 8 || (isBlocking && !isTold))
      waits.release();
    else
      waits.take();
  }

  //  Tells the innermost loop, where there is one that may end.
  bool tell() {
    const auto &loops = cuteLoopsHere();
    if (loops.isEmpty())
      return false;
    QEventLoop *loop = loops.last();
    if (!loop->isRunning() || !cuteMayEnd(loop))
      return false;
    const auto *app = cuteAppHere();
    {
      const QMutexLocker locker(&m_raised->lock);
      m_raised->told.append({QThread::currentThread(), loop,
                             loops.size() == 1 && app && app->in_exec});
    }
    loop->exit(1);
    return true;
  }

  CuteRaised *const m_raised;
  const bool m_isElsewhere;
};

}  // namespace

//  Python keeps an exception that was raised in this thread, 'isAny' where
//  whichever thread comes back from Qt first is to raise it: the loop of the
//  application is told as well then, or it would run on and ask nothing of
//  Python any more. Gives what 'ritual_cute_raise_goes' is told by.
extern "C" Q_DECL_EXPORT
void *ritual_cute_raise_kept(bool isAny) {
  auto *raised = new CuteRaised;
  QObject *watcher = nullptr;
  if (!cuteLoopsHere().isEmpty() ||
      (!isAny && QAbstractEventDispatcher::instance()))
    watcher = new CuteLoopEnder(raised, false);
  if (!isAny && watcher) {
    CuteWaiting &waits = cuteWaits();
    waits.release();
    waits.raised = raised;
    waits.watcher = watcher;
    waits.isOn = true;
    waits.turns = 0;
    waits.take();
  }
  QCoreApplication *app = QCoreApplication::instance();
  if (isAny && app && app->thread() != QThread::currentThread()) {
    raised->users.fetch_add(1);
    QMetaObject::invokeMethod(
        app,
        [raised] {
          if (!raised->isTaken && !cuteLoopsHere().isEmpty())
            new CuteLoopEnder(raised, true);
          raised->drop();
        },
        Qt::QueuedConnection);
  }
  return raised;
}

//  Python raises it now, 'isHere' where this is the thread it was raised in:
//  it goes on by itself from here, and so do the loops of this thread that
//  run still. Where it is another one, the loops it came from end as before:
//  their thread may be waited for.
extern "C" Q_DECL_EXPORT
void ritual_cute_raise_goes(void *kept, bool isHere) {
  auto *raised = static_cast<CuteRaised *>(kept);
  raised->isTaken = true;
  if (isHere)
    raised->isOut = true;
  QList<CuteRaised::Told> told;
  {
    const QMutexLocker locker(&raised->lock);
    told = raised->told;
  }
  if (CuteWaiting &waits = cuteWaits(); waits.raised == raised) {
    waits.raised = nullptr;
    delete waits.watcher;
    waits.release();
  }
  raised->drop();
  for (const CuteRaised::Told &each : std::as_const(told)) {
    if (each.thread != QThread::currentThread())
      continue;
    if (cuteLoopsHere().contains(each.loop)) {
      static_cast<QEventLoopPrivate *>(QObjectPrivate::get(each.loop))
          ->exit.storeRelease(false);
      continue;
    }
    //  The application has ended, which 'QCoreApplication::exit' tells of.
    auto *app = cuteAppHere();
    if (each.isApp && app && !app->in_exec && !app->aboutToQuitEmitted) {
      app->aboutToQuitEmitted = true;
      QMetaObject::invokeMethod(QCoreApplication::instance(), "aboutToQuit",
                                Qt::DirectConnection);
    }
  }
}

//  P239. Python lets go of a QObject, which goes by 'deleteLater', while the
//  thread that lives in may be removing it, as after
//  'worker.done.connect(worker.deleteLater)'. A QPointer says whether it is
//  there, but not that it stays for the next line. Qt has a hook every
//  QObject passes as it ends, before its memory is given back: there it
//  waits here for whoever has just looked.
static QRecursiveMutex &cuteEndsLock() {
  static QRecursiveMutex *const lock = new QRecursiveMutex;
  return *lock;
}

//  What cute_kept_indexes.cpp notes of the models among them (P237).
void cuteObjectCame(const QObject *object);
void cuteObjectWent(const QObject *object);

//  What q_concatenate_tables_proxy_model.cpp has called as one goes, once a
//  source was added to a joining proxy (P241).
std::atomic<void (*)(const QObject *)> cuteSourceWentCall{nullptr};

//  What was hooked in before, as by a debugger of Qt's.
static quintptr cuteCameBefore = 0;
static quintptr cuteEndsBefore = 0;

//  P245. Which objects there are, each from the end of the constructor of
//  QObject until near the end of its destructor. Many a class of Qt keeps
//  the bare address of an object it was handed, as a QStyleOption that of its
//  widget, and hands it out once that is gone: Python asks here before it
//  looks at an object it does not know. Kept in many parts, each with a lock
//  of its own, as every thread makes objects.
struct CuteLiving {
  QBasicMutex lock;
  QSet<const void *> objects;
};

static CuteLiving &cuteLivingAt(const void *object) {
  static CuteLiving *const all = new CuteLiving[64];
  return all[(reinterpret_cast<quintptr>(object) >> 6) % 64];
}

static void cuteLives(const void *object, bool isThere) {
  CuteLiving &living = cuteLivingAt(object);
  const QMutexLocker locker(&living.lock);
  if (isThere)
    living.objects.insert(object);
  else
    living.objects.remove(object);
}

//  Whether an application was there before this file: then others are of
//  whose coming nobody was told.
static bool cuteCameLate = false;

//  Whether there is a QObject at an address.
extern "C" Q_DECL_EXPORT
bool ritual_cute_is_object(const void *address) {
  if (cuteCameLate)
    return true;
  CuteLiving &living = cuteLivingAt(address);
  const QMutexLocker locker(&living.lock);
  return living.objects.contains(address);
}

//  Qt tells the parent of a new child before the hook tells of it: every
//  event passes here first, and a timer that is to wait is kept here (P262).
static bool cuteEventComes(void **data) {
  const auto *event = static_cast<const QEvent *>(data[1]);
  if (!event)
    return false;
  if (event->type() == QEvent::ChildAdded)
    cuteLives(static_cast<const QChildEvent *>(event)->child(), true);
  if (event->type() == QEvent::Timer) {
    if (CuteWaiting &waits = cuteWaits(); waits.isOn) {
      waits.note(static_cast<QObject *>(data[0]),
                 static_cast<const QTimerEvent *>(event)->id());
      return true;
    }
  }
  return false;
}

static void cuteObjectBegins(QObject *object) {
  cuteLives(object, true);
  cuteObjectCame(object);
  if (cuteCameBefore)
    reinterpret_cast<QHooks::AddQObjectCallback>(cuteCameBefore)(object);
}

static void cuteObjectEnds(QObject *object) {
  cuteEndsLock().lock();
  cuteEndsLock().unlock();
  if (const auto call = cuteSourceWentCall.load(std::memory_order_acquire))
    call(object);
  cuteObjectWent(object);
  cuteLives(object, false);
  if (cuteEndsBefore)
    reinterpret_cast<QHooks::RemoveQObjectCallback>(cuteEndsBefore)(object);
}

static const bool cuteHooked = [] {
  cuteCameLate = QCoreApplication::instance() != nullptr;
  QInternal::registerCallback(
      QInternal::EventNotifyCallback, &cuteEventComes);
  cuteCameBefore = qtHookData[QHooks::AddQObject];
  cuteEndsBefore = qtHookData[QHooks::RemoveQObject];
  qtHookData[QHooks::AddQObject] =
      reinterpret_cast<quintptr>(&cuteObjectBegins);
  qtHookData[QHooks::RemoveQObject] =
      reinterpret_cast<quintptr>(&cuteObjectEnds);
  return true;
}();

//  Takes one function of the program back from a QObject, where that is
//  there and has no parent, by the QPointer watching it: 'take' is the
//  ritual that handed it over, which is told null in its place. The lock is
//  held for this alone, and never while Python runs: its collector, or
//  Ctrl+C, would get in between.
extern "C" Q_DECL_EXPORT
bool ritual_cute_let_go_take(
    const QPointer<QObject> *watcher,
    void *take,
    void *self,
    const char *key) {
  const QMutexLocker locker(&cuteEndsLock());
  const QObject *object = watcher->data();
  if (!object || object->parent())
    return false;
  reinterpret_cast<bool (*)(void *, const char *, void *)>(take)(
      self, key, nullptr);
  return true;
}

//  Has such a QObject go as soon as the loop of its thread gets to it.
extern "C" Q_DECL_EXPORT
bool ritual_cute_let_go(const QPointer<QObject> *watcher) {
  const QMutexLocker locker(&cuteEndsLock());
  QObject *object = watcher->data();
  if (!object || object->parent())
    return false;
  object->deleteLater();
  return true;
}
