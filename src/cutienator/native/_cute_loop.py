"""CuteLoop runs coroutines of asyncio on Qt's own loop."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import asyncio
import math
import signal
import threading
from typing import TYPE_CHECKING

from ._cute_selector import CuteSelector

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Optional

#  How long, in seconds, callbacks that are ready run on before Qt gets its
#  turn, and the longest a QTimer is set to, in milliseconds.
TURN, LONGEST = 0.004, 24 * 60 * 60 * 1000


class CuteLoop(asyncio.SelectorEventLoop):
  """
  A loop of asyncio that is Qt's own loop: its coroutines run in the thread
  of Qt, and work with windows as any function of yours does.

    async def main():
      label = QLabel('wait')
      label.show()
      await asyncio.sleep(1)
      label.setText('done')
      await asyncio.Event().wait()        # until the window is closed

    app = QApplication([])
    asyncio.run(main(), loop_factory=CuteLoop)

  Written by hand on 2026-12-23 (the ledger's P224, his word "loop").

  A signal is awaited as anything else:

    checked = await button.clicked
    text = await asyncio.wait_for(edit.textChanged, 10)

  You provide
  -----------

  - A QApplication, or a QGuiApplication or QCoreApplication, made first.
  - The coroutine. 'asyncio.run' has 'loop_factory' from Python 3.12 on, and
    3.11 has 'asyncio.Runner(loop_factory=CuteLoop)'. Before that
    'CuteLoop().run_until_complete(main())' runs it, and ends no task that
    'main' leaves over.

  In the place of 'app.exec()', where no one coroutine is the program:

    loop = CuteLoop()
    button.clicked.connect(lambda: asyncio.ensure_future(work()))
    loop.run_forever()                    # until the program quits

  What runs when
  --------------

  - While a coroutine awaits, Qt runs: it draws, hears the mouse, and calls
    the functions connected to signals. These may start tasks, as above.
  - While a function of Python runs, nothing else does, a coroutine between
    two 'await' among that, as ever in Qt's thread. What takes long goes to
    'await asyncio.to_thread(f)'.
  - Tasks go on while a dialog is open that a function opened by 'exec()',
    also where a coroutine did: that one waits for it. Of two dialogs open at
    once the one opened first waits for the other, as ever in Qt.
  - Qt has its turn again after each round of the callbacks that are ready,
    or after several where they are done within 4 ms.

  As the program quits
  --------------------

  - Once the last window is closed, or 'app.quit()' is called, the coroutine
    is cancelled: 'asyncio.CancelledError' is raised where it awaits, so that
    its 'finally' runs, and it may await in there. 'asyncio.run' then gives
    None, as 'app.exec()' comes back, and does not raise it. A coroutine that
    catches it and goes on is asked again at the next such time. One whose
    'await' had just ended goes on, as after 'await app.aboutToQuit', and is
    cancelled at its next.
  - Where the coroutine itself closes the last window, by 'close()' or at the
    end of a dialog it opened, it knows, and goes on. A window another task
    closes, or that Qt removes, ends it.
  - 'app.setQuitOnLastWindowClosed(False)' leaves closing windows without
    meaning, as with 'app.exec()'.
  - Where the coroutine ends first, 'asyncio.run' gives what it returned, and
    'app.aboutToQuit' is not emitted.
  - Ctrl+C is heard at once, and does what it does with any asyncio loop;
    from Python 3.8 on.

  What to expect
  --------------

  - All of asyncio is there: tasks, timeouts, queues, sockets, streams, TLS,
    'to_thread'. Processes are too, but not on Windows, where asyncio has
    them on a loop of another kind alone: Qt's QProcess runs one there.
  - It runs inside a loop of Qt that runs already, as in a function connected
    to a signal: that function waits for the coroutine, as for a dialog. A
    second one meanwhile is refused with RuntimeError: asyncio runs one loop
    in a thread, whose 'asyncio.ensure_future' starts another task.
  - It runs in a thread of its own as well, with no windows, as in all of Qt.
  - What a function that Qt called raises comes out of 'asyncio.run', as it
    comes out of 'app.exec()'; while a coroutine has a dialog open, out of
    'dialog.exec()'.
  - Two tasks made with one and the same 'context=' do not go on inside each
    other's dialogs: Python enters a context once.
  - 'NativeTasks' awaits beside Qt's loop, in a thread of its own, for a
    program that runs 'app.exec()'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  While it runs: the QTimer that calls '_takeTurn', and when it is set to,
  #  by 'time': 0 for at once, None where it is not set.
  __turn_timer__ = None  # type: Any
  __turn_due__ = None  # type: Optional[float]
  #  How many turns run now, one inside another where a callback runs a loop
  #  of Qt itself, as 'dialog.exec()' does.
  __turn_depth__ = 0
  #  A callback that does nothing; see '_takeTurn'.
  __nothing__ = None  # type: Optional[asyncio.Handle]
  #  The QEventLoop it runs, None where it is that of the application;
  #  whether it was told to come back by this class; and whether Qt asked the
  #  thread to quit meanwhile, which starts no loop any more.
  __inner_loop__ = None  # type: Any
  __told_back__ = False
  __quit_inside__ = False
  #  What 'run_until_complete' runs for, whether Qt asked the program to quit
  #  since, and whether that very task closed the last window just now.
  __awaited_task__ = None  # type: Any
  __quit_asked__ = False
  __closed_own__ = False
  #  What keeps Qt from quitting by itself until the turn is over in which
  #  that task closed the last window.
  __quit_locker__ = None  # type: Any
  #  How deep in loops of Qt this one runs: any deeper, one is open in it.
  __own_level__ = 1
  #  Whether 'asyncio.run' closes this loop: nothing is cancelled any more.
  __shuts_down__ = False
  #  Whether a task was made in the round of callbacks that runs.
  __made_task__ = False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __new__(cls) -> Any:
    """
    Refuses to make one with no application: asyncio's own '__del__' asks an
    object that was half made whether it was closed.

    Raises
    ------

    RuntimeError
      There is no QCoreApplication.
    """
    cls._getApplication()
    return super().__new__(cls)

  def __init__(self) -> None:
    super().__init__(CuteSelector())
    self.__nothing__ = asyncio.Handle(int, (), self)
    self.__nothing__.cancel()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _getApplication() -> Any:
    """
    Gives the QCoreApplication there is.

    Raises
    ------

    RuntimeError
      There is none.
    """
    from ..QtCore import QCoreApplication
    application = QCoreApplication.instance()
    if application is None:
      infoSpec = """'CuteLoop' runs coroutines on the loop of a
      QApplication: make that first, as 'app = QApplication([])', before
      'asyncio.run', and not inside the coroutine."""
      raise RuntimeError(' '.join(infoSpec.split()))
    return application

  def _setTimer(self, due: Optional[float]) -> None:
    """Has Qt call '_takeTurn' at a time, 0 for at once, or not at all."""
    self.__turn_due__ = due
    if due is None:
      self.__turn_timer__.stop()
      return
    wait = 0
    if due:
      wait = min(max(math.ceil((due - self.time()) * 1000), 0), LONGEST)
    self.__turn_timer__.start(wait)

  def _wake(self, due: float) -> None:
    """A callback was added for a time, 0 for the next turn: sets the timer
    where it is set to a later one, or to none. Another thread than that of
    the loop has 'call_soon_threadsafe'."""
    if self.__turn_timer__ is None or self.__turn_due__ == 0:
      return
    if self.__turn_due__ is not None and due >= self.__turn_due__:
      return
    if threading.get_ident() == self._thread_id:
      self._setTimer(due)

  def _takeTurn(self) -> None:
    """
    Runs the callbacks that are ready: Qt calls this as the timer runs out or
    a socket is ready.

    A callback may run a loop of Qt itself, and Qt calls this again from in
    there. The callbacks of the turn outside that have not run yet run in
    here then, and asyncio, which counted them before it ran the first, finds
    as many that do nothing. The task that runs that loop is put aside
    meanwhile: asyncio runs one at a time.
    """
    if self.__told_back__ or self.__turn_timer__ is None:
      return
    outside = asyncio.current_task(self)
    waiting = len(self._ready) if self.__turn_depth__ else 0
    if outside is not None:
      asyncio.tasks._leave_task(self, outside)
    self.__turn_depth__ += 1
    #  For a loop of Qt a callback runs; set anew below.
    self._setTimer(0)
    end, more = self.time() + TURN, 3
    try:
      while True:
        self.__made_task__ = False
        super()._run_once()
        if self._stopping or not self._ready:
          break
        if self.time() > end:
          #  A task just made, as those of 'asyncio.gather(a.clicked,
          #  b.clicked)', comes to its first 'await' before Qt goes on: what
          #  it waits for may be there already (the ledger's P236).
          if not self.__made_task__ or not more:
            break
          more -= 1
    finally:
      self.__turn_depth__ -= 1
      if outside is not None:
        asyncio.tasks._enter_task(self, outside)
      if len(self._ready) < waiting:
        self._ready.extend(
            [self.__nothing__] * (waiting - len(self._ready)))
    if self.__closed_own__:
      self._dropQuit()
    if self._stopping:
      self._comeBack()
    else:
      self._setTimer(self._findDue())

  def _findDue(self) -> Optional[float]:
    """Gives the time of the next callback, 0 where one is ready, or None."""
    if any(one is not self.__nothing__ for one in self._ready):
      return 0
    return self._scheduled[0]._when if self._scheduled else None

  def _comeBack(self) -> None:
    """
    Tells the loop of Qt that this one runs to end. That of the application
    ends by 'QCoreApplication.exit', which tells the program that it quits;
    it does not here, so nobody hears it. It ends every loop inside it as
    well, a dialog the user looks at among those: while one is open, the
    tasks go on, and this asks again a little later.
    """
    from ..QtCore import QCoreApplication, QThread
    if QThread.currentThread().loopLevel() > self.__own_level__:
      due, later = self._findDue(), self.time() + 0.02
      self._setTimer(later if due is None else min(due, later))
      return
    self.__told_back__ = True
    self.__turn_timer__.stop()
    if self.__inner_loop__ is not None:
      self.__inner_loop__.exit()
      return
    application = self._getApplication()
    before = application.blockSignals(True)
    try:
      QCoreApplication.exit(0)
    finally:
      application.blockSignals(before)

  def _noteLastClosed(self) -> None:
    """
    The last window was closed, and Qt posts next that the program is to
    quit. Where the coroutine did that itself, it goes on: a QEventLoopLocker
    keeps Qt from it until the turn is over, as the coroutine may call
    'processEvents'. In a dialog the coroutine opened, the user may have
    closed the window as well, and Qt posts it: it is taken back where the
    dialog has ended before Qt came to it.
    """
    from ..QtCore import QEventLoopLocker, QThread
    if self.__awaited_task__ is None or (
        asyncio.current_task(self) is not self.__awaited_task__):
      return
    self.__closed_own__ = True
    if QThread.currentThread().loopLevel() == self.__own_level__:
      self.__quit_locker__ = locker = QEventLoopLocker()
      #  The C++ one is made at the first use.
      locker.uglySide.getAddress()

  def _dropQuit(self) -> None:
    """Takes back what Qt posted to have the program quit, and has Qt quit by
    itself again from here on, but not as the QEventLoopLocker goes."""
    from ..QtCore import QCoreApplication, QEvent
    self.__closed_own__ = False
    if self.__quit_locker__ is not None:
      before = QCoreApplication.isQuitLockEnabled()
      QCoreApplication.setQuitLockEnabled(False)
      self.__quit_locker__ = None
      QCoreApplication.setQuitLockEnabled(before)
    QCoreApplication.removePostedEvents(
        self._getApplication(), QEvent.Type.Quit.value)

  def _findInner(self) -> Any:
    """Gives a new QEventLoop to run where the loop of the application cannot
    be: it runs already, or this is another thread. None where it can, which
    is best, as it alone has Qt ask the program to quit."""
    from ..QtCore import QEventLoop, QThread
    thread = QThread.currentThread()
    if self._getApplication().thread() is thread and not thread.loopLevel():
      return None
    return QEventLoop()

  def _runQt(self) -> None:
    """Runs Qt's loop until this loop is told to stop, or Qt asks the program
    or the thread to quit."""
    from ..QtCore import QEvent, QEventLoop, QObject, QThread
    inner, thread = self.__inner_loop__, QThread.currentThread()
    application = self._getApplication()
    self.__own_level__ = thread.loopLevel() + (not self.__quit_inside__)
    if inner is None:
      #  Of its own class: a QGuiApplication tells screen readers of itself.
      application.exec()
      return
    if not self.__quit_inside__:
      inner.exec()
      self.__quit_inside__ = not self.__told_back__
      return
    #  Qt starts no loop in a thread that is asked to quit, and nothing comes
    #  back where it is asked again: the event is heard here.
    asked, hearer = [], QObject()

    def hear(watched: Any, event: Any) -> bool:
      """Notes that the application is asked to quit."""
      if watched is application and event.type() is QEvent.Type.Quit:
        asked.append(event.type())
      return False

    hearer.eventFilter = hear
    if application.thread() is thread:
      application.installEventFilter(hearer)
    try:
      while not self.__told_back__ and not asked:
        inner.processEvents(QEventLoop.ProcessEventsFlag.WaitForMoreEvents)
    finally:
      application.removeEventFilter(hearer)

  def _hearSignals(self) -> Optional[int]:
    """Has the system write a signal, as Ctrl+C, to a socket Qt watches, so
    that Python comes to run what hears it. Only the main thread of Python
    may ask for that. Gives what it wrote to before."""
    if threading.current_thread() is not threading.main_thread():
      return None
    return signal.set_wakeup_fd(self._csock.fileno())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _run_once(self) -> None:
    """
    Runs Qt's loop: asyncio's 'run_forever' calls this until it is told to
    stop, and what it does itself in here runs in '_takeTurn'. Where Qt asked
    the program to quit, the coroutine 'run_until_complete' runs for is
    cancelled, and Qt's loop runs on until it has ended; 'run_forever' ends.
    """
    from ..QtCore import QTimer, Qt
    application = self._getApplication()
    #  First: a thread Qt did not start can watch nothing before it has one.
    self.__inner_loop__ = self._findInner()
    self.__told_back__ = False
    self.__turn_timer__ = timer = QTimer()
    timer.setSingleShot(True)
    timer.setTimerType(Qt.TimerType.PreciseTimer)
    timer.timeout.connect(self._takeTurn)
    self._selector.startWatching(self._takeTurn)
    #  A QCoreApplication has no windows.
    lastClosed = getattr(application, 'lastWindowClosed', None)
    if lastClosed is not None:
      lastClosed.connect(self._noteLastClosed)
    before = self._hearSignals()
    self._setTimer(0)
    try:
      self._runQt()
    finally:
      if before is not None:
        signal.set_wakeup_fd(before)
      if lastClosed is not None:
        lastClosed.disconnect(self._noteLastClosed)
      if self.__quit_locker__ is not None:
        self._dropQuit()
      self._selector.stopWatching()
      timer.stop()
      timer.timeout.disconnect(self._takeTurn)
      self.__turn_timer__ = self.__turn_due__ = self.__inner_loop__ = None
    if self.__told_back__:
      return
    if self.__awaited_task__ is None:
      self._stopping = True
    elif not self.__awaited_task__.done() and not self._endsAlready():
      self.__quit_asked__ = True
      waiter = getattr(self.__awaited_task__, '_fut_waiter', None)
      if waiter is not None and waiter.done():
        #  What it awaited is there, as 'app.aboutToQuit' (the ledger's
        #  P236): it goes on with that, and is cancelled as it awaits next.
        self.call_soon(self.__awaited_task__.cancel)
      else:
        self.__awaited_task__.cancel()

  def _endsAlready(self) -> bool:
    """Says whether this runs for tasks that were all cancelled before, as
    'asyncio.run' does with those left over, or closes what they left open:
    cancelled once more, they would not get to the end of their 'finally'."""
    if self.__shuts_down__:
      return True
    #  What 'asyncio.gather' gives has its tasks there; 'cancelling' is of
    #  Python 3.11.
    children = getattr(self.__awaited_task__, '_children', None)
    return bool(children) and all(
        one.done() or getattr(one, 'cancelling', int)() for one in children)

  def run_forever(self) -> None:
    """Runs until 'stop' is called or Qt asks the program to quit; see the
    class."""
    self.__quit_inside__ = False
    super().run_forever()

  def run_until_complete(self, future: Any) -> Any:
    """
    Runs until a coroutine or a future is done, and gives its result. None
    where Qt asked the program to quit and it was cancelled for that; see the
    class.
    """
    if self.is_running() or self.is_closed():
      return super().run_until_complete(future)
    isNew = not asyncio.isfuture(future)
    task = asyncio.ensure_future(future, loop=self)
    if isNew:
      #  As asyncio has it for a task it makes itself: where this raises, the
      #  program has no task to be told of.
      task._log_destroy_pending = False
    self.__awaited_task__, self.__quit_asked__ = task, False
    try:
      return super().run_until_complete(task)
    except asyncio.CancelledError:
      #  One 'gather' gave is done then, and not 'cancelled'.
      if self.__quit_asked__ and task.done():
        return None
      raise
    except BaseException:
      if isNew and task.done() and not task.cancelled():
        #  It is raised here, and nobody else can ask the task for it.
        task.exception()
      raise
    finally:
      self.__awaited_task__ = None

  def shutdown_asyncgens(self) -> Any:
    """Closes the asynchronous generators left open: the first thing
    'asyncio.run' asks as it closes the loop; see '_endsAlready'."""
    self.__shuts_down__ = True
    return super().shutdown_asyncgens()

  def stop(self) -> None:
    """Has the loop end once the callbacks that are ready have run."""
    super().stop()
    self._wake(0)

  def create_task(self, coroutine: Any, **kwargs) -> asyncio.Task:
    """Starts a task, and notes it for '_takeTurn'."""
    self.__made_task__ = True
    return super().create_task(coroutine, **kwargs)

  def call_soon(
      self,
      callback: Callable,
      *args: Any,
      **kwargs: Any,
  ) -> asyncio.Handle:
    """Has a function called at the next turn; also from a function Qt
    called, while nothing of asyncio runs."""
    handle = super().call_soon(callback, *args, **kwargs)
    self._hideFrame(handle)
    self._wake(0)
    return handle

  @staticmethod
  def _hideFrame(handle: asyncio.Handle) -> None:
    """In the debug mode of asyncio a callback names the line that asked for
    it: that of the program, and none in here."""
    if handle._source_traceback:
      del handle._source_traceback[-1]

  def call_at(
      self,
      when: float,
      callback: Callable,
      *args: Any,
      **kwargs: Any,
  ) -> asyncio.TimerHandle:
    """Has a function called at a time, that of 'time'."""
    handle = super().call_at(when, callback, *args, **kwargs)
    self._hideFrame(handle)
    self._wake(when)
    return handle

  def remove_signal_handler(self, sig: int) -> bool:
    """Calls a function at a signal of the system no more. asyncio lets go of
    all signals with the last one, and Ctrl+C is still to be heard."""
    out = super().remove_signal_handler(sig)
    if self.__turn_timer__ is not None:
      self._hearSignals()
    return out
