//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P239, P240 and P245), and on 2026-12-24 (P262, P278 and P285): four
//  things of QObjects and loops that Qt has no function for.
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
#include <QtCore/qthreadpool.h>
#include <QtCore/private/qcoreapplication_p.h>
#include <QtCore/private/qeventloop_p.h>
#include <QtCore/private/qhooks_p.h>
#include <QtCore/private/qglobal_p.h>
#include <QtCore/private/qthread_p.h>
#include <algorithm>
#include <atomic>
#include <cstring>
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
//
//  P278. So does what else a turn begins with: a key, a click and the wish of
//  the user to close a window, which come to a QWindow first; what a file or
//  a socket has to say, as the end of a QProcess, which is told again where
//  nobody read it; and a window that comes to the screen is painted again.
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
  struct Input {
    QPointer<QObject> receiver;
    QEvent *event;
  };

  //  The exception they wait for, and what looks at the loops meanwhile.
  const void *raised = nullptr;
  QPointer<QObject> watcher;
  bool isOn = false;
  int turns = 0;
  QList<Posted> posted;
  QList<Timer> timers;
  //  What the user did, and whether the first of it is on its way.
  QList<Input> inputs;
  bool isTelling = false;
  //  In how many loops one of them is being told, or -1.
  qsizetype toldIn = -1;
  //  The windows that came to the screen.
  QList<QPointer<QObject>> shown;
  //  The window 'isClosedByCall' asks just now.
  const QObject *asked = nullptr;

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

  //  Whether an event is something the user did, as the window system tells a
  //  window of it, or as Qt tells whom it means: by its shortcut, or by the
  //  text an input method has made. Of what is dragged none: that is asked for
  //  an answer, and what it carries is gone later.
  static bool isInput(const QObject *receiver, const QEvent *event) {
    switch (event->type()) {
    case QEvent::Shortcut:
    case QEvent::InputMethod:
      return true;
    case QEvent::MouseButtonPress:
    case QEvent::MouseButtonRelease:
    case QEvent::MouseButtonDblClick:
    case QEvent::MouseMove:
    case QEvent::Wheel:
    case QEvent::KeyPress:
    case QEvent::KeyRelease:
    case QEvent::TouchBegin:
    case QEvent::TouchUpdate:
    case QEvent::TouchEnd:
    case QEvent::TouchCancel:
    case QEvent::TabletPress:
    case QEvent::TabletMove:
    case QEvent::TabletRelease:
    case QEvent::NativeGesture:
    case QEvent::ContextMenu:
    case QEvent::Close:
      return event->spontaneous() && receiver->isWindowType();
    default:
      return false;
    }
  }

  //  Whether a window is closed by a call of 'close()', of the program or of
  //  Qt itself, and not by the user: such a call is told at once whether the
  //  window has closed, and one that had to wait was told that it had not
  //  (P285). A window that is inside of its own 'close()' answers another
  //  one with true, and sends no event; any other sends one, which ends in
  //  'cuteEventComes'. The 'close()' of QWindow itself, whatever a class of
  //  the program calls by that name.
  bool isClosedByCall(QObject *window) {
    const QMetaObject *meta = window->metaObject();
    while (meta && std::strcmp(meta->className(), "QWindow"))
      meta = meta->superClass();
    const int index = meta ? meta->indexOfMethod("close()") : -1;
    if (index < 0)
      return false;
    bool isInside = false;
    const QObject *before = std::exchange(asked, window);
    meta->method(index).invoke(window, Qt::DirectConnection,
                               Q_RETURN_ARG(bool, isInside));
    asked = before;
    return isInside;
  }

  //  Keeps something the user did, where it has to wait: for the exception, or
  //  for what the user did before it. What Qt makes of the one that is told
  //  just now, as a menu of a press, belongs to that one.
  bool holds(QObject *receiver, QEvent *event) {
    if ((!isOn && inputs.isEmpty()) || !isInput(receiver, event))
      return false;
    if (!isOn && toldIn == cuteLoopsHere().size())
      return false;
    if (!isOn && event->type() == QEvent::Close && isClosedByCall(receiver))
      return false;
    QEvent *held = event->clone();
    QCoreApplicationPrivate::setEventSpontaneous(held, event->spontaneous());
    inputs.append({receiver, held});
    //  The window stays until its own answer.
    if (event->type() == QEvent::Close)
      event->ignore();
    if (!isOn)
      tellNext();
    return true;
  }

  //  Forgets what the user did to a window that another one, which is modal,
  //  keeps waiting from now on: Qt would not have told it either.
  void forget(const QObject *window) {
    for (qsizetype index = inputs.size() - 1; index >= 0; --index) {
      if (inputs.at(index).receiver == window)
        delete inputs.takeAt(index).event;
    }
  }

  //  Has the first thing the user did come as the events turn, and the next
  //  one after it, even where the first opens a dialog and turns them there.
  void tellNext() {
    QCoreApplication *app = QCoreApplication::instance();
    if (isTelling || inputs.isEmpty() || !app)
      return;
    isTelling = true;
    QMetaObject::invokeMethod(
        app,
        [this] {
          isTelling = false;
          if (inputs.isEmpty())
            return;
          const Input one = inputs.takeFirst();
          tellNext();
          const auto before = std::exchange(toldIn, cuteLoopsHere().size());
          if (one.receiver)
            tell(one.receiver, one.event);
          toldIn = before;
          delete one.event;
        },
        Qt::QueuedConnection);
  }

  //  Tells an object of an event as 'QCoreApplication::sendEvent' does, which
  //  would have it kept here again, and takes from it who it came from.
  static bool tell(QObject *receiver, QEvent *event) {
    const QScopedScopeLevelCounter counter(here());
    return QCoreApplication::instance()->notify(receiver, event);
  }

  //  A window comes to the screen: Qt has to know at once, and what is in it is
  //  painted without the functions of the program.
  bool shows(QObject *window, QEvent *event) {
    if (!shown.contains(window))
      shown.append(window);
    return tell(window, event);
  }

  //  Has it painted once more, as the events turn. Asked by the application: the
  //  window of a widget hands a call that is queued for it on to the widget,
  //  which runs it as one of its own, and the program ends.
  void paintAgain() {
    QCoreApplication *app = QCoreApplication::instance();
    const auto windows = std::exchange(shown, {});
    if (!app || windows.isEmpty())
      return;
    QMetaObject::invokeMethod(
        app,
        [windows] {
          for (const QPointer<QObject> &each : windows) {
            if (!each)
              continue;
            const QMetaObject *meta = each->metaObject();
            QMetaObject::invokeMethod(
                each,
                meta->indexOfMethod("update()") < 0 ? "requestUpdate"
                                                    : "update",
                Qt::DirectConnection);
          }
        },
        Qt::QueuedConnection);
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
    paintAgain();
    tellNext();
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
  explicit CuteLoopEnder(CuteRaised *raised) : m_raised(raised) {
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
    if (m_raised->isOut || (cuteLoopsHere().isEmpty() && !isWaiting)) {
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
};

//  What Python hears by, in the thread of the application, of an exception that
//  was raised in a thread of Qt's own; null as Python ends.
std::atomic<void (*)(quint64)> cuteHearsCall{nullptr};

}  // namespace

//  Python keeps an exception that was raised in this thread, and that this
//  thread raises. Gives what 'ritual_cute_raise_goes' is told by.
extern "C" Q_DECL_EXPORT
void *ritual_cute_raise_kept() {
  auto *raised = new CuteRaised;
  if (cuteLoopsHere().isEmpty() && !QAbstractEventDispatcher::instance())
    return raised;
  auto *watcher = new CuteLoopEnder(raised);
  CuteWaiting &waits = cuteWaits();
  waits.release();
  waits.raised = raised;
  waits.watcher = watcher;
  waits.isOn = true;
  waits.turns = 0;
  waits.take();
  return raised;
}

//  P278. The same for one that was raised in this thread and that no call of
//  Python here raises: Qt runs the thread itself. Its loop ends, where a program
//  runs it. The thread of the application is told, as its events turn, by the
//  number Python has for the exception, unless another one has raised it.
extern "C" Q_DECL_EXPORT
void *ritual_cute_raise_elsewhere(quint64 key) {
  auto *raised = new CuteRaised;
  const auto &loops = cuteLoopsHere();
  if (!loops.isEmpty() && cuteMayEnd(loops.last()))
    new CuteLoopEnder(raised);
  QCoreApplication *app = QCoreApplication::instance();
  if (app && app->thread() != QThread::currentThread()) {
    raised->users.fetch_add(1);
    QMetaObject::invokeMethod(
        app,
        [raised, key] {
          const auto hears = cuteHearsCall.load(std::memory_order_acquire);
          if (hears && !raised->isTaken)
            hears(key);
          raised->drop();
        },
        Qt::QueuedConnection);
  }
  return raised;
}

//  Takes the function Python hears by, or null as Python ends.
extern "C" Q_DECL_EXPORT
void ritual_cute_raise_heard_by(void *call) {
  cuteHearsCall.store(reinterpret_cast<void (*)(quint64)>(call),
                      std::memory_order_release);
}

//  Gives how many loops run in this thread, where it is that of the
//  application; -1 where that is another one, and -2 where there is none.
extern "C" Q_DECL_EXPORT
int ritual_cute_loops_here() {
  const QCoreApplication *app = QCoreApplication::instance();
  if (!app)
    return -2;
  if (app->thread() != QThread::currentThread())
    return -1;
  return int(cuteLoopsHere().size());
}

//  Gives the number the system has for the thread of the application, which is
//  Python's too, or null where there is none.
extern "C" Q_DECL_EXPORT
void *ritual_cute_application_thread() {
  const QCoreApplication *app = QCoreApplication::instance();
  if (!app || !app->thread())
    return nullptr;
  auto *thread = QObjectPrivate::get(app->thread());
  return static_cast<QThreadPrivate *>(thread)
      ->data->threadId.loadRelaxed();
}

//  Gives a number that this thread alone has: the one of the system goes to the
//  next thread as soon as this one has ended.
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_thread_number() {
  static std::atomic<quint64> last{0};
  static thread_local const quint64 number = ++last;
  return number;
}

//  Gives the QThread of this thread.
extern "C" Q_DECL_EXPORT
void *ritual_cute_thread_here() {
  return QThread::currentThread();
}

//  Whether a program made this thread, or handed a pool what runs in it. Of one
//  that Qt made for itself, as that a window of QML is drawn in, a program
//  knows nothing, and cannot wait for it by name.
extern "C" Q_DECL_EXPORT
bool ritual_cute_thread_is_made() {
  QThread *thread = QThread::currentThread();
  auto *held = static_cast<QThreadPrivate *>(QObjectPrivate::get(thread));
  return held->data->isAdopted || cuteIsMadeThread(thread) ||
         thread->inherits("QThreadPoolThread");
}

//  Whether this thread is one of a pool, or of any pool where that is null.
extern "C" Q_DECL_EXPORT
bool ritual_cute_thread_is_pooled(const QThreadPool *pool) {
  const QThread *thread = QThread::currentThread();
  return pool ? pool->contains(thread) : thread->inherits("QThreadPoolThread");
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
//  event passes here first, and what is to wait for an exception is kept here
//  (P262, P278).
static bool cuteEventComes(void **data) {
  auto *event = static_cast<QEvent *>(data[1]);
  if (!event)
    return false;
  if (event->type() == QEvent::ChildAdded)
    cuteLives(static_cast<const QChildEvent *>(event)->child(), true);
  CuteWaiting &waits = cuteWaits();
  if (!waits.isOn && waits.inputs.isEmpty())
    return false;
  auto *receiver = static_cast<QObject *>(data[0]);
  if (event->type() == QEvent::Close && waits.asked == receiver) {
    event->ignore();
    return true;
  }
  if (event->type() == QEvent::WindowBlocked)
    waits.forget(receiver);
  if (waits.holds(receiver, event))
    return true;
  if (!waits.isOn)
    return false;
  switch (event->type()) {
  case QEvent::Timer:
    waits.note(receiver, static_cast<const QTimerEvent *>(event)->id());
    return true;
  case QEvent::SockAct:
    return true;
  case QEvent::Expose:
  case QEvent::Paint:
    if (!receiver->isWindowType())
      return false;
    *static_cast<bool *>(data[2]) = waits.shows(receiver, event);
    return true;
  default:
    return false;
  }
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
