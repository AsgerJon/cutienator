"""
TestAskedAsQtDoes calls what a thread calls of an engine of QtConcurrent,
the way it goes for one Qt made itself: Python asks C++, and C++ asks the
object. By hand: Charon has no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import SkipTest

from cutienator.QtCore import QThreadPool
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts, written

if 'QtConcurrent' not in Rituals.getInstalledParts():
  raise SkipTest('QtConcurrent is not installed here')

from cutienator import QtConcurrent

ENGINE = QtConcurrent.ThreadEngineBase
RESULT = QtConcurrent.ThreadFunctionResult


class TestAskedAsQtDoes(AskedThroughCpp):
  """ThreadEngineBase."""

  def test_asked(self) -> None:
    """Each answer of the program comes back."""
    pool = QThreadPool()
    self.asked(ENGINE, 'start', make=(pool,))
    self.asked(ENGINE, 'finish', make=(pool,))
    for answer in (RESULT.ThrottleThread, RESULT.ThreadFinished):
      self.asked(ENGINE, 'threadFunction', answer=answer, make=(pool,))
    for name in ('shouldStartThread', 'shouldThrottleThread'):
      for answer in (True, False):
        self.asked(ENGINE, name, answer=answer, make=(pool,))

  def test_answers_of_qt(self) -> None:
    """What Qt says for a program that says nothing."""
    with asQts(written(ENGINE)(QThreadPool())) as one:
      self.assertIsNone(one.start())
      self.assertIsNone(one.finish())
      self.assertEqual(ENGINE.threadFunction(one), RESULT.ThreadFinished)
      #  It may begin one as long as none is to wait.
      self.assertIs(one.shouldStartThread(), True)
      self.assertIs(one.shouldThrottleThread(), False)
