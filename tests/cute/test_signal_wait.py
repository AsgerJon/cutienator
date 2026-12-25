"""
TestSignalWait tests how the wait of a coroutine for a signal ends where it
does not come: the wait is broken off, Qt removes the object, or the loop is
closed. The everyday use is in 'test_ledger_p236_awaited_signals'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import asyncio
import threading
import warnings
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.QtCore import QObject
from cutienator.cute import Signal
from cutienator.cute._signal_wait import SignalWait

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class _Sender:
  """Stands for an object another thread may remove at any time."""

  def __init__(self, *answers: bool) -> None:
    """Takes what it answers, in turn, when asked whether it is gone."""
    self.answers = [*answers]

  @property
  def uglySide(self) -> _Sender:
    """Itself."""
    return self

  def isGone(self) -> bool:
    """The next answer."""
    return self.answers.pop(0)


class _Refusing:
  """Stands for its signal."""

  @staticmethod
  def disconnect(connection: Any) -> None:
    """Finds no object."""
    raise RuntimeError('Qt has removed it')


class Told(QObject):
  """An object with a signal."""
  told = Signal(int)


class TestSignalWait(BaseTest):
  """Tests of 'SignalWait'."""

  def test_broken_off(self) -> None:
    """A wait broken off hears nothing more, also one for 'destroyed'."""
    one = Told()

    async def wait(signal: Any) -> None:
      """Waits for a short while."""
      await asyncio.wait_for(signal, 0.01)

    with warnings.catch_warnings():
      warnings.simplefilter('ignore', RuntimeWarning)
      for signal in (one.told, one.destroyed):
        with self.subTest(signal=signal.getFieldName()):
          with self.assertRaises(asyncio.TimeoutError):
            asyncio.run(wait(signal))
    self.assertEqual(Signal.__sender_records__.get(
        (one._addressAs('QObject'), 'destroyed'), {}), {})
    self.assertEqual(Signal.__sender_records__.get(
        (one._addressAs('QObject'), 'told'), {}), {})

  def test_removed_as_the_wait_ends(self) -> None:
    """Another thread may remove the object between two steps: that is no
    fault; any other is raised."""
    end = SignalWait._endHearing
    self.assertIsNone(end(_Refusing, _Sender(True), None, None))
    self.assertIsNone(end(_Refusing, _Sender(False, True), None, None))
    with self.assertRaises(RuntimeError) as caught:
      end(_Refusing, _Sender(False, False), None, None)
    self.assertEqual(str(caught.exception), 'Qt has removed it')

  def test_loop_closed_before(self) -> None:
    """A signal another thread emits after the loop was closed is heard by
    nobody, and is no fault: one emitted here, and one of an object that
    lives there."""
    one, seen, others = Told(), [], []
    made, closed = threading.Event(), threading.Event()
    loop = asyncio.new_event_loop()

    def live() -> None:
      """Has an object of its own, and emits its signal."""
      other = Told()
      others.append(other)
      made.set()
      closed.wait(20)
      other.told.emit(6)
      others.append('emitted')

    async def wait(signal: Any) -> None:
      """Waits for good."""
      seen.append(await signal)

    with warnings.catch_warnings():
      warnings.simplefilter('ignore')
      loop.set_exception_handler(lambda *_: None)
      thread = threading.Thread(target=live)
      thread.start()
      made.wait(20)
      tasks = [
          loop.create_task(wait(each.told)) for each in (one, others[0])]
      loop.run_until_complete(asyncio.sleep(0.01))
      self.assertFalse(any(task.done() for task in tasks))
      loop.close()
      other = threading.Thread(target=one.told.emit, args=(5,))
      other.start()
      other.join()
      closed.set()
      thread.join(20)
      self.assertEqual(others[1:], ['emitted'])
      self.assertEqual(seen, [])
      self.assertFalse(any(task.done() for task in tasks))
      for task in tasks:
        task.get_coro().close()
      del task
