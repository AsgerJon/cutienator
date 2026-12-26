"""
TestQWindowStateChangeEvent asks each function of QWindowStateChangeEvent
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGui import QGuiApplication, QWindowStateChangeEvent

from tests.charon_test import CharonTest


class TestQWindowStateChangeEvent(CharonTest):
  """The functions of QWindowStateChangeEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWindowStateChangeEvent(Qt.WindowStates.WindowMinimized, True)
    self.other = QWindowStateChangeEvent(Qt.WindowStates.WindowActive)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QWindowStateChangeEvent *QWindowStateChangeEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_old_state(self) -> None:
    """What 'oldState' answers."""
    one, other = self.one, self.other
    #  Qt::WindowStates QWindowStateChangeEvent::oldState() const
    self.assertAnswer(one.oldState(), Qt.WindowStates.WindowMinimized)
    self.assertAnswer(other.oldState(), Qt.WindowStates.WindowActive)

  def test_is_override(self) -> None:
    """What 'isOverride' answers."""
    one, other = self.one, self.other
    #  bool QWindowStateChangeEvent::isOverride() const
    self.assertAnswer(one.isOverride(), True)
    self.assertAnswer(other.isOverride(), False)

  def test_made(self) -> None:
    """What a new QWindowStateChangeEvent answers."""
    one, other = self.one, self.other
    #  QWindowStateChangeEvent::QWindowStateChangeEvent(const
    #      QWindowStateChangeEvent &a0)
    made = QWindowStateChangeEvent(other)
    self.assertAnswer(made.oldState(), Qt.WindowStates.WindowActive)
    self.assertAnswer(made.isOverride(), False)
    made = QWindowStateChangeEvent(one)
    #  QWindowStateChangeEvent::QWindowStateChangeEvent(Qt::WindowStates
    #      oldState, bool isOverride)
    made = QWindowStateChangeEvent(Qt.WindowStates.WindowMinimized, True)
    made = QWindowStateChangeEvent(Qt.WindowStates.WindowActive, False)
    self.assertAnswer(made.oldState(), Qt.WindowStates.WindowActive)
    self.assertAnswer(made.isOverride(), False)
    made = QWindowStateChangeEvent(Qt.WindowStates.WindowMinimized)
    self.assertAnswer(made.isOverride(), False)

class TestQWindowStateChangeEventOfQt(TestQWindowStateChangeEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
