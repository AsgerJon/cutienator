"""NativeTasks awaits what a system's library gives to be awaited."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import asyncio
import threading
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
    """Awaits beside Qt's loop, then calls 'callback' with the result,
    or 'failed' with what was raised, in the thread of Qt's loop; see
    the class."""
    future = asyncio.run_coroutine_threadsafe(
        cls._awaitIt(awaitable), cls._getLoop())

    def done(finished: Any) -> None:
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
    Awaits beside Qt's loop and gives the result, waiting for it.

    Raises
    ------

    TimeoutError
      'timeout' seconds went by first.
    """
    future = asyncio.run_coroutine_threadsafe(
        cls._awaitIt(awaitable), cls._getLoop())
    try:
      return future.result(timeout)
    except Exception as exception:
      if type(exception).__name__ == 'TimeoutError':
        future.cancel()
        raise TimeoutError('Not done within %s seconds.' % timeout)
      raise
