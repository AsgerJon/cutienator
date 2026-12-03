"""
TestQTimerSingleShot tests 'QTimer.singleShot' given a Python function,
as Qt's templates take a functor: alone, with a timer type, with an
object the call goes with, and with both.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _makeApp() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _runLoop(msec: int) -> None:
  """Runs Qt's loop for a time."""
  from cutienator.QtCore import QEventLoop, QTimer
  loop = QEventLoop()
  QTimer.singleShot(msec, loop.quit)
  loop.exec()


class TestQTimerSingleShot(BaseTest):
  """A function called once, later, by Qt."""

  def test_every_form(self) -> None:
    """Each form calls its function once, and lets its timer go."""
    from cutienator.QtCore import QObject, Qt, QTimer
    _makeApp()
    got = []
    context = QObject()
    QTimer.singleShot(10, lambda: got.append('alone'))
    QTimer.singleShot(10, Qt.TimerType.PreciseTimer,
                      lambda: got.append('typed'))
    QTimer.singleShot(10, context, lambda: got.append('context'))
    QTimer.singleShot(10, Qt.TimerType.CoarseTimer, context,
                      lambda: got.append('both'))
    _runLoop(200)
    self.assertEqual(sorted(got), ['alone', 'both', 'context', 'typed'])
    self.assertEqual(vars(QTimer)['__single_shots__'], {})

  def test_context_removed_first(self) -> None:
    """The function of an object Qt removes before the time is never
    called, as in Qt."""
    from cutienator.QtCore import QObject, QTimer
    _makeApp()
    got = []
    context = QObject()
    QTimer.singleShot(150, context, lambda: got.append('late'))
    QTimer.singleShot(10, context.deleteLater)
    _runLoop(300)
    self.assertEqual(got, [])
    self.assertEqual(vars(QTimer)['__single_shots__'], {})

  def test_wrong_arguments(self) -> None:
    """Something not callable in the place of the function is refused
    in Python."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QTimer
    _makeApp()
    with self.assertRaises(DispatchException):
      QTimer.singleShot(10, 'not a function', 7)
