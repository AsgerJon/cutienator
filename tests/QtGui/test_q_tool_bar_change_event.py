"""
TestQToolBarChangeEvent asks each function of QToolBarChangeEvent what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QToolBarChangeEvent

from tests.charon_test import CharonTest


class TestQToolBarChangeEvent(CharonTest):
  """The functions of QToolBarChangeEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QToolBarChangeEvent(True)
    self.other = QToolBarChangeEvent(False)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QToolBarChangeEvent *QToolBarChangeEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_toggle(self) -> None:
    """What 'toggle' answers."""
    one, other = self.one, self.other
    #  bool QToolBarChangeEvent::toggle() const
    self.assertAnswer(one.toggle(), True)
    self.assertAnswer(other.toggle(), False)

  def test_made(self) -> None:
    """What a new QToolBarChangeEvent answers."""
    one, other = self.one, self.other
    #  QToolBarChangeEvent::QToolBarChangeEvent(const QToolBarChangeEvent
    #      &a0)
    made = QToolBarChangeEvent(other)
    self.assertAnswer(made.toggle(), False)
    made = QToolBarChangeEvent(one)
    #  QToolBarChangeEvent::QToolBarChangeEvent(bool t)
    made = QToolBarChangeEvent(True)
    made = QToolBarChangeEvent(False)
    self.assertAnswer(made.toggle(), False)

class TestQToolBarChangeEventOfQt(TestQToolBarChangeEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
