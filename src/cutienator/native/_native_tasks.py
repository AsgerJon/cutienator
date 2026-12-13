"""NativeTasks awaits what a system's library gives to be awaited."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import asyncio
import threading
from concurrent import futures
from typing import TYPE_CHECKING

from ._main_thread import MainThread

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Awaitable, Callable, Optional


class NativeTasks:
  """
  Awaits what a system's library gives to be awaited, as an operation of
  Windows that PyWinRT gives, beside Qt's loop, which is not one of
  asyncio's:

    manager = GlobalSystemMediaTransportControlsSessionManager
    NativeTasks.later(manager.request_async(), onManager)
    manager = NativeTasks.wait(manager.request_async())

  'later' gives back at once and calls 'callback' with the result in the
  thread of Qt's loop, through 'MainThread', or 'failed' with what was
  raised; with no 'failed' it is raised there. 'wait' waits for the
  result and gives it, as a function of C++ that blocks.

  What to expect
  --------------

  - The awaiting runs in one thread of asyncio's beside Qt's loop, made
    at the first use and kept as long as the program runs.
  - 'wait' with a 'timeout' in seconds raises TimeoutError past it.
  - An awaitable that ends cancelled gives concurrent.futures'
    CancelledError: 'wait' raises it, 'later' passes it to 'failed'.
  - 'later' needs a QCoreApplication when it is called. One removed
    before the awaiting ends, with none made in its place, leaves
    nothing to run 'callback': the RuntimeError of 'MainThread.call' is
    then only logged, by concurrent.futures in the thread of asyncio.
    Where a new application was made meanwhile, its loop runs
    'callback'.
  - Any awaitable is taken: a coroutine, or an object with
    '__await__', as PyWinRT's operations have.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The loop of asyncio the awaiting runs in, its thread, and the lock
  #  guarding their making.
  __task_loop__ = None
  __task_thread__ = None
  __loop_lock__ = threading.Lock()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASS METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _getLoop(cls) -> asyncio.AbstractEventLoop:
    """Gives the loop of asyncio the awaiting runs in, made and started
    in a thread of its own at the first use."""
    with cls.__loop_lock__:
      if cls.__task_loop__ is None:
        loop = asyncio.new_event_loop()
        thread = threading.Thread(
            target=loop.run_forever, name='cutienator native tasks',
            daemon=True)
        thread.start()
        cls.__task_loop__, cls.__task_thread__ = loop, thread
      return cls.__task_loop__

  @staticmethod
  async def _awaitIt(awaitable: Awaitable) -> Any:
    """Awaits anything awaitable, so asyncio takes it as a coroutine."""
    return await awaitable

  @classmethod
  def later(cls, awaitable: Awaitable, callback: Callable,
            failed: Optional[Callable] = None) -> None:
    """
    Awaits beside Qt's loop, then calls 'callback' with the result, or
    'failed' with what was raised, in the thread of Qt's loop; see the
    class.

    Raises
    ------

    RuntimeError
      There is no QCoreApplication, whose loop runs 'callback' and
      'failed'. Asked here, in the thread of the caller: raised in the
      thread of asyncio, the error would only be logged.
    """
    from ..QtCore import QCoreApplication
    if QCoreApplication.instance() is None:
      infoSpec = """'NativeTasks.later' needs a QCoreApplication, whose
      loop runs 'callback' and 'failed'."""
      raise RuntimeError(' '.join(infoSpec.split()))
    future = asyncio.run_coroutine_threadsafe(
        cls._awaitIt(awaitable), cls._getLoop())

    def done(finished: Any) -> None:
      #  'exception' of a cancelled future raises, here in the thread of
      #  asyncio, where only a line of the log shows it: the error is
      #  made instead, the one 'wait' raises.
      if finished.cancelled():
        error = futures.CancelledError('The awaitable was cancelled.')
      else:
        error = finished.exception()
      if error is None:
        MainThread.call(callback, finished.result())
      elif failed is not None:
        MainThread.call(failed, error)
      else:
        MainThread.call(cls._raise, error)

    future.add_done_callback(done)

  @staticmethod
  def _raise(error: BaseException) -> None:
    """Raises an error in the thread of Qt's loop."""
    raise error

  @classmethod
  def wait(cls, awaitable: Awaitable,
           timeout: Optional[float] = None) -> Any:
    """
    Awaits beside Qt's loop and gives the result, waiting for it. What
    the awaitable raises is raised as it is, a TimeoutError of its own
    too.

    Raises
    ------

    TimeoutError
      'timeout' seconds went by first.

    concurrent.futures.CancelledError
      The awaitable was cancelled.
    """
    future = asyncio.run_coroutine_threadsafe(
        cls._awaitIt(awaitable), cls._getLoop())
    #  Waited for apart from 'result', which raises the same error when
    #  it times out as when the awaitable raised a TimeoutError itself.
    finished, _ = futures.wait((future,), timeout)
    if not finished:
      future.cancel()
      raise TimeoutError('Not done within %s seconds.' % timeout)
    return future.result()
