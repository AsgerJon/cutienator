//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P239, P240 and P245): three things of QObjects and loops that Qt has no
//  function for.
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
#include <atomic>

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
            &CuteLoopEnder::look);
    connect(dispatcher, &QAbstractEventDispatcher::aboutToBlock, this,
            &CuteLoopEnder::look);
  }
  ~CuteLoopEnder() override { m_raised->drop(); }

private:
  void look() {
    const auto &loops = cuteLoopsHere();
    if (loops.isEmpty() ||
        (m_isElsewhere ? m_raised->isTaken : m_raised->isOut)) {
      disconnect(QAbstractEventDispatcher::instance(), nullptr, this,
                 nullptr);
      deleteLater();
      return;
    }
    QEventLoop *loop = loops.last();
    if (!loop->isRunning() || !cuteMayEnd(loop))
      return;
    const auto *app = cuteAppHere();
    {
      const QMutexLocker locker(&m_raised->lock);
      m_raised->told.append({QThread::currentThread(), loop,
                             loops.size() == 1 && app && app->in_exec});
    }
    loop->exit(1);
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
  if (!cuteLoopsHere().isEmpty())
    new CuteLoopEnder(raised, false);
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
//  event passes here first.
static bool cuteEventComes(void **data) {
  const auto *event = static_cast<const QEvent *>(data[1]);
  if (event && event->type() == QEvent::ChildAdded)
    cuteLives(static_cast<const QChildEvent *>(event)->child(), true);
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
