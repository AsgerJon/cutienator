"""MainThread runs a function of Python in the thread of Qt's loop."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import itertools
import threading
import types
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Tuple


class MainThread:
  """
  Runs a function of Python in the thread Qt's loop runs in, from any
  thread, as the systems' own libraries need: an event of Windows, as a
  media session telling its song changed, comes in a thread of Windows'
  own, and a callback of macOS may too, where no widget may be touched.

    MainThread.call(label.setText, 'Now playing: %s' % title)

  The call is queued, as Qt queues a signal between threads, and runs
  the next time Qt's loop runs. From the thread of Qt's loop itself it
  is queued too, so it never runs in the middle of the caller.

  What to expect
  --------------

  - What the function raises is raised where Python is when it runs, as
    for any function a signal calls.
  - Nothing runs until Qt's loop runs: a program with no QCoreApplication
    running its loop waits for ever.
  - The calls go to the QCoreApplication there is at the time of each
    call. A call waiting when its application is removed never runs, as
    Qt removes what was queued for it with it; a program making a new
    application has its later calls run by that one.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The QObject whose signal, queued, runs the calls in the thread of Qt's
  #  loop; the method of the QCoreApplication its signal is connected to;
  #  that application; the calls waiting, by their key; the next key; and
  #  the lock guarding them, as any thread may call.
  __relay_object__ = None
  __relay_runner__ = None
  __relay_application__ = None
  __waiting_calls__ = dict()  # type: Dict[int, Tuple[Callable, tuple]]
  __next_keys__ = itertools.count(1)
  __call_lock__ = threading.Lock()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASS METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def call(cls, function: Callable, *args: Any) -> None:
    """
    Runs 'function(*args)' in the thread of Qt's loop, the next time it
    runs; see the class.

    Raises
    ------

    RuntimeError
      There is no QCoreApplication.
    """
    relay = cls._getRelay()
    with cls.__call_lock__:
      key = next(cls.__next_keys__)
      cls.__waiting_calls__[key] = (function, args)
    relay.called.emit(key)

  @classmethod
  def _getRelay(cls) -> Any:
    """
    Gives the QObject the calls are queued through, made at the first
    call, in whatever thread. Its signal is connected to a method of the
    QCoreApplication, which lives in the thread of Qt's loop: a queued
    connection runs in the thread of the object of its method, as in
    Qt, so the calls run there.

    Qt drops that connection when it removes the application. So the
    QObject is made anew at the first call that finds another
    QCoreApplication than the one it was made for, and the calls
    waiting for the one removed are let go: Qt removed their events.

    Raises
    ------

    RuntimeError
      There is no QCoreApplication.
    """
    from ..QtCore import QCoreApplication, QObject, Qt
    from ..cute import Signal
    with cls.__call_lock__:
      application = QCoreApplication.instance()
      if application is None:
        infoSpec = """'MainThread.call' needs a QCoreApplication, whose
        loop runs the calls."""
        raise RuntimeError(' '.join(infoSpec.split()))
      if application is cls.__relay_application__:
        return cls.__relay_object__
      if cls.__relay_application__ is not None:
        cls.__waiting_calls__.clear()

      class CallRelay(QObject):
        """Its signal, queued, runs the calls."""
        called = Signal(int)

      relay = CallRelay()
      #  The method is held here, and Qt holds it weakly by its object
      #  and function, both of which stay.
      runner = types.MethodType(cls._runFor, application)
      cls.__relay_runner__ = runner
      relay.called.connect(runner, Qt.ConnectionType.QueuedConnection)
      cls.__relay_object__ = relay
      cls.__relay_application__ = application
      return relay

  @staticmethod
  def _runFor(application: Any, key: int) -> None:
    """Runs the call of a key, as a method of the QCoreApplication, in
    its thread."""
    MainThread._runCall(key)

  @classmethod
  def _runCall(cls, key: int) -> None:
    """Runs the call of a key, in the thread of Qt's loop."""
    with cls.__call_lock__:
      function, args = cls.__waiting_calls__.pop(key)
    function(*args)
