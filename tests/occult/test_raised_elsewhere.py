"""
TestRaisedElsewhere tests which call of Qt raises what a function of a
program raised in a thread of Qt's own: the looks one after the other, with
stand-ins for the calls. What happens with real threads is in
'test_ledger_p278_nothing_is_lost' and its like.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from types import SimpleNamespace
from typing import TYPE_CHECKING
from unittest.mock import patch

from worktoy.work_test import BaseTest

from cutienator.QtCore import QObject
from cutienator.occult import Rituals
from cutienator.occult._raised_elsewhere import RaisedElsewhere

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

THREAD = 'ritual_ZN7QThread4waitE14QDeadlineTimer'
POOL = 'ritual_ZN11QThreadPool11waitForDoneEi'
FUTURE = 'ritual_cute_future_wait_for_finished'


def _call(name: str, *args: Any) -> Any:
  """Stands for the frame of a call of a ritual."""
  return SimpleNamespace(f_locals={'ritualName': name, 'args': args})


class TestRaisedElsewhere(BaseTest):
  """Tests of 'RaisedElsewhere'."""

  def _one(self, loops: int = 0, **about: Any) -> Any:
    """Gives one that was raised, about which this is known."""
    one = RaisedElsewhere(ValueError('there'))
    one.qtThread, one.isPooled, one.isWaited = 7, False, False
    one.frame = one.raised = None
    vars(one).update(about)

    def ask(name: str, *args: Any) -> Any:
      """Answers for Qt: how many loops run here, or that the thread is of
      the pool 9."""
      return loops if name == 'ritual_cute_loops_here' else args == (9,)

    held = patch.object(RaisedElsewhere, '_ask', side_effect=ask)
    held.start()
    self.addCleanup(held.stop)
    return one

  def test_who_waits(self) -> None:
    """A 'wait' waits for its own thread; one for a pool or for a future
    waits for a thread of a pool."""
    self.assertIsNone(RaisedElsewhere._callOf(None))
    one = self._one()
    self.assertIs(one._isWaitedBy(_call(THREAD, 7)), True)
    self.assertIs(one._isWaitedBy(_call(THREAD, 8)), False)
    self.assertIs(one._isWaitedBy(_call(POOL, 9)), False)
    pooled = self._one(isPooled=True)
    self.assertIs(pooled._isWaitedBy(_call(POOL, 9)), True)
    self.assertIs(pooled._isWaitedBy(_call(POOL, 8)), False)
    self.assertIs(pooled._isWaitedBy(_call(FUTURE, 1)), True)
    self.assertIs(pooled._isWaitedBy(_call('ritual_other', 1)), False)

  def test_whose_call_raises_it(self) -> None:
    """The call it was found for; else in the thread of the application the
    one that waited for its thread or its pool, or, where no loop runs, the
    next."""
    call = _call('ritual_other')
    one = self._one(0, frame=call)
    self.assertIs(one._isFor(None), True)
    self.assertIs(one._isFor(call), True)
    self.assertIs(one._isFor(_call('ritual_other')), True)
    self.assertIs(one._isFor(_call(THREAD, 7)), True)
    self.assertIs(one._isFor(_call(THREAD, 8)), True)
    busy = self._one(1)
    self.assertIs(busy._isFor(_call(THREAD, 7)), True)
    self.assertIs(busy._isFor(_call(THREAD, 8)), False)
    self.assertIs(busy._isFor(_call(POOL, 9)), False)
    pooled = self._one(1, isPooled=True)
    self.assertIs(pooled._isFor(_call(POOL, 9)), True)
    self.assertIs(pooled._isFor(_call(FUTURE, 1)), True)
    self.assertIs(pooled._isFor(_call('ritual_other')), False)
    pooled.isFree = True
    self.assertIs(pooled._isFor(_call('ritual_other')), True)
    other = self._one(-1)
    self.assertIs(other._isFor(_call('ritual_other')), False)

  def test_taken_once(self) -> None:
    """Of two threads that come for it, the first has it."""
    one = self._one()
    RaisedElsewhere.__on_their_way__[one.key] = one
    self.assertIs(one._takeOut(), True)
    self.assertIs(one._takeOut(), False)

  def test_heard_by_a_loop(self) -> None:
    """The loop raises it, but where another thread took it first; what goes
    wrong meanwhile is raised too."""
    one, way = self._one(), RaisedElsewhere.__on_their_way__
    way[one.key] = one
    with patch.object(RaisedElsewhere, '_takeOut', return_value=False):
      self.assertIsNone(RaisedElsewhere._hear(one.key))
    self.assertIs(Rituals.hasKeptException(), False)
    with patch.object(
        RaisedElsewhere, '_takeOut', side_effect=KeyError('wrong')):
      RaisedElsewhere._hear(one.key)
    with self.assertRaises(KeyError):
      QObject().objectName()
    RaisedElsewhere._hear(one.key)
    self.assertNotIn(one.key, way)
    with self.assertRaises(ValueError) as caught:
      QObject().objectName()
    self.assertIs(caught.exception, one.exception)
    self.assertIsNone(RaisedElsewhere._hear(one.key))
