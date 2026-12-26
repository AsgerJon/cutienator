"""
TestAskedAsQtDoes calls what a machine calls of a state and of a way from
one to another, the way it goes for those Qt made itself: Python asks C++,
and C++ asks the object. By hand: Charon has no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QEvent, QTimerEvent
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts, written

if 'QtStateMachine' not in Rituals.getInstalledParts():
  raise SkipTest('QtStateMachine is not installed here')

from cutienator.QtStateMachine import QAbstractState, QAbstractTransition

KIND = QEvent.Type


class TestAskedAsQtDoes(AskedThroughCpp):
  """QAbstractState and QAbstractTransition."""

  @classmethod
  def setUpClass(cls) -> None:
    """Events need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_state(self) -> None:
    """It is entered and left, each by an event."""
    self.asked(QAbstractState, 'onEntry', QEvent(KIND.User))
    self.asked(QAbstractState, 'onExit', QEvent(KIND.Show))
    self.asked(QAbstractState, 'onEntry', None)
    self.asked(QAbstractState, 'event', QEvent(KIND.Show), answer=True)

  def test_transition(self) -> None:
    """It is asked whether an event is its own, and told that it is."""
    for answer in (True, False):
      self.asked(
          QAbstractTransition, 'eventTest', QEvent(KIND.User), answer=answer)
    self.asked(QAbstractTransition, 'onTransition', QEvent(KIND.User))
    self.asked(QAbstractTransition, 'event', QEvent(KIND.Show), answer=True)

  def test_events_of_qt(self) -> None:
    """QObject knows the event of a timer, and none of a window."""
    for base in (QAbstractState, QAbstractTransition):
      with self.subTest(base=base.__name__):
        with asQts(written(base)()) as one:
          self.assertIs(base.event(one, QTimerEvent(5)), True)
          self.assertIs(base.event(one, QEvent(KIND.Show)), False)
