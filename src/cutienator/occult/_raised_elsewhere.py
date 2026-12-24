"""
RaisedElsewhere is an exception a function of the program raised in a thread
that Qt runs itself, on its way to the thread that raises it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-24, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import ctypes
import itertools
import sys
import threading
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional


class RaisedElsewhere:
  """
  A function of the program that Qt calls in a thread of its own, as that of
  'QThread.create', a task of a QThreadPool or a slot of a worker, raises
  where no line of Python called Qt: nobody is there to catch it. It is
  raised elsewhere, and by one thread alone:

  1. By the one that waits for that very thread, as in 'thread.wait()',
     'pool.waitForDone()' or 'future.waitForFinished()'.
  2. Else by the thread of the application, or Python's first where there is
     none: out of its loop, as 'app.exec()', which hears of it as of a queued
     signal, so that no slot of it is cut short; and where no loop runs, out
     of the next call that comes back from Qt.
  3. A thread Qt made for itself, as the one a window of QML is drawn in, no
     program can wait for: the call of Qt the thread of the application is in
     at that moment raises it, as 'window.grabWindow()', which waits for it.

  No other thread has anything to do with it, and no function of the program
  is passed over for it: neither there nor in the thread it was raised in.

  Until 2026-12-24 whichever thread came back from Qt first raised it, were
  it a worker with work of its own, and until then no slot of any thread was
  called: a signal sent to one meanwhile was heard by nobody. Written by hand
  on that day (the ledger's P278).
  """

  #  Those on their way, in the order they were raised, by the number each is
  #  known by; held while 'Rituals.__kept_lock__' is.
  __on_their_way__ = dict()  # type: Dict[int, RaisedElsewhere]
  __next_keys__ = itertools.count(1)
  #  The function of C the thread of the application hears by.
  __hears_call__ = None  # type: Optional[Any]
  #  The rituals of QtCore this class calls; see 'cute_loops.cpp'.
  __needed_rituals__ = (
      'ritual_cute_raise_elsewhere', 'ritual_cute_raise_heard_by',
      'ritual_cute_loops_here', 'ritual_cute_application_thread',
      'ritual_cute_thread_number', 'ritual_cute_thread_here',
      'ritual_cute_thread_is_made', 'ritual_cute_thread_is_pooled',
  )
  #  The rituals that wait for one thread, and for the tasks of a pool.
  __thread_waits__ = frozenset((
      'ritual_ZN7QThread4waitE14QDeadlineTimer',
      'ritual_ZN7QThread4waitEm',
  ))
  __pool_waits__ = frozenset((
      'ritual_ZN11QThreadPool11waitForDoneEi',
      'ritual_ZN11QThreadPool11waitForDoneE14QDeadlineTimer',
  ))
  __future_waits__ = frozenset((
      'ritual_cute_future_wait_for_finished',
      'ritual_ZN18QFutureWatcherBase15waitForFinishedEv',
      'ritual_ZN20QFutureInterfaceBase13waitForResultEi',
      'ritual_ZN20QFutureInterfaceBase15waitForFinishedEv',
      'ritual_ZN20QFutureInterfaceBase17waitForNextResultEv',
  ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, exception: BaseException) -> None:
    """Notes the exception, and the thread it was raised in: this one."""
    self.exception = exception
    self.key = next(RaisedElsewhere.__next_keys__)
    self.thread = threading.get_ident()
    self.number = self._ask('ritual_cute_thread_number')
    self.qtThread = self._ask('ritual_cute_thread_here')
    self.isPooled = self._ask('ritual_cute_thread_is_pooled', None)
    self.isMade = self._ask('ritual_cute_thread_is_made')
    #  What the loops of Qt know it by; see 'Rituals._tellGoes'.
    self.raised = None  # type: Optional[int]
    #  The call of Qt that is to raise it, by the frame of 'Rituals._runIn',
    #  the thread it runs in, and whether that waits for it.
    self.frame = None  # type: Optional[Any]
    self.waiter = None  # type: Optional[int]
    self.isWaited = False
    #  Whether the loop of the application could not take it.
    self.isFree = False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _ask(ritualName: str, *args: Any) -> Any:
    """Runs a ritual of QtCore straight from its target file: 'callFrom'
    would raise what is kept."""
    from . import Rituals
    return getattr(Rituals.getOpened('QtCore'), ritualName)(*args)

  @staticmethod
  def _callOf(frame: Optional[Any]) -> Optional[Any]:
    """Gives the frame of 'Rituals._runIn' where a thread whose innermost
    frame this is, is inside of a ritual now, or None."""
    from . import Rituals
    if frame is None:
      return None
    if frame.f_code is Rituals._callWithText.__func__.__code__:
      frame = frame.f_back
    if frame.f_code is Rituals._runIn.__func__.__code__:
      return frame
    return None

  @classmethod
  def isMain(cls) -> bool:
    """Says whether this is the thread of the application, or Python's first
    where there is none."""
    loops = cls._ask('ritual_cute_loops_here')
    if loops == -2:
      return threading.current_thread() is threading.main_thread()
    return loops >= 0

  @classmethod
  def keep(cls, exception: BaseException) -> None:
    """
    Keeps one that was raised in this thread, which Qt runs itself, for the
    thread that raises it. A second one of the same thread is let go of while
    the first is on its way.

    Parameters
    ----------

    exception : BaseException
      What the function of the program raised.
    """
    from . import Rituals
    one, onTheirWay = cls(exception), cls.__on_their_way__
    if cls.__hears_call__ is None:
      call = ctypes.CFUNCTYPE(None, ctypes.c_ulonglong)(cls._hear)
      cls.__hears_call__ = call
      cls._ask('ritual_cute_raise_heard_by',
               ctypes.cast(call, ctypes.c_void_p).value)
    with Rituals.__kept_lock__:
      if any(each.number == one.number for each in onTheirWay.values()):
        return
      onTheirWay[one.key] = one
    #  Whoever comes back from Qt from here on sees it.
    one._findCall()
    raised = cls._ask('ritual_cute_raise_elsewhere', one.key)
    with Rituals.__kept_lock__:
      if one.key in onTheirWay:
        one.raised = raised
        return
    #  Another thread has raised it already.
    Rituals._tellGoes(raised, False)

  def _findCall(self) -> None:
    """Finds the call of Qt that raises it: one that waits for this thread,
    in whichever thread, or, for a thread Qt made for itself, the one the
    application's is in."""
    number = self._ask('ritual_cute_application_thread')
    main = number or threading.main_thread().ident
    for ident, frame in sys._current_frames().items():
      call = None if ident == self.thread else self._callOf(frame)
      if call is None:
        continue
      isWaited = self._isWaitedBy(call)
      if isWaited or ident == main and not self.isMade:
        self.frame, self.waiter, self.isWaited = call, ident, isWaited
      if isWaited:
        return

  def _isWaitedBy(self, call: Any) -> bool:
    """Says whether a call of Qt, by the frame of 'Rituals._runIn', waits for
    the thread it was raised in, which asks here."""
    name, args = call.f_locals['ritualName'], call.f_locals['args']
    if name in self.__thread_waits__:
      return True if args[0] == self.qtThread else False
    if not self.isPooled:
      return False
    if name in self.__pool_waits__:
      return self._ask('ritual_cute_thread_is_pooled', args[0])
    return True if name in self.__future_waits__ else False

  def _isStillWaited(self) -> bool:
    """Says whether the thread that waits for it is in that call still."""
    if not self.isWaited:
      return False
    frame = sys._current_frames().get(self.waiter, None)
    return True if self._callOf(frame) is self.frame else False

  def _isFor(self, call: Optional[Any]) -> bool:
    """Says whether a call of Qt that has come back in this thread raises it,
    by the frame of 'Rituals._runIn'; None takes whatever there is."""
    if call is None or call is self.frame:
      return True
    loops = self._ask('ritual_cute_loops_here')
    isMain = loops >= 0 or loops == -2 and self.isMain()
    name = call.f_locals.get('ritualName', None)
    if name in self.__thread_waits__:
      #  It was raised before the wait began.
      if call.f_locals['args'][0] == self.qtThread:
        return True
    if not isMain or self._isStillWaited():
      return False
    if self.isPooled:
      if name in self.__pool_waits__ or name in self.__future_waits__:
        return True
    return True if loops <= 0 or self.isFree else False

  @classmethod
  def take(cls, call: Optional[Any]) -> Optional[BaseException]:
    """
    Gives the exception that a call of Qt which has come back in this thread
    raises, or None, and keeps it no more. Of several it is the first, and
    the next call raises the next; but of the tasks of a pool that were
    waited for together, the others are let go of.

    Parameters
    ----------

    call : Optional[Any]
      The frame of 'Rituals._runIn' the call was made in, or None for
      whatever there is, as Python ends.
    """
    name = None if call is None else call.f_locals.get('ritualName', None)
    together = name in cls.__pool_waits__ or name in cls.__future_waits__
    first = None  # type: Optional[RaisedElsewhere]
    for one in list(cls.__on_their_way__.values()):
      if first is not None and not (together and one.isPooled):
        #  The loop may have heard of it while it was waited for.
        one.isFree = one.isFree or one.frame is call
        continue
      if one._isFor(call) and one._takeOut() and first is None:
        first = one
    return None if first is None else first.exception

  def _takeOut(self) -> bool:
    """Keeps it no more, and tells the loops of Qt; False where another
    thread was first."""
    from . import Rituals
    with Rituals.__kept_lock__:
      if self.__on_their_way__.pop(self.key, None) is None:
        return False
    if self.raised is not None:
      Rituals._tellGoes(self.raised, False)
    return True

  @classmethod
  def _hear(cls, key: int) -> None:
    """Qt's loop tells the thread of the application, by the number of one,
    that nobody has raised it: it is raised there from here on, as if the
    function had been called there. One that a thread waits for is left to
    that one."""
    from . import Rituals
    try:
      one = cls.__on_their_way__.get(key, None)
      if one is None or one._isStillWaited():
        return
      if Rituals.hasKeptException():
        one.isFree = True
        return
      if one._takeOut():
        Rituals.keepException(one.exception)
    except BaseException as exception:
      Rituals.keepException(exception)

  @classmethod
  def stopHearing(cls) -> None:
    """Python ends: takes the function back from C++."""
    if cls.__hears_call__ is not None:
      cls._ask('ritual_cute_raise_heard_by', None)
