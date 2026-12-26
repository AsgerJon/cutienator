"""
TestQHideEvent asks each function of QHideEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QHideEvent

from tests.charon_test import CharonTest


class TestQHideEvent(CharonTest):
  """The functions of QHideEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHideEvent()
    self.other = QHideEvent()

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QHideEvent *QHideEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_made(self) -> None:
    """What a new QHideEvent answers."""
    one, other = self.one, self.other
    #  QHideEvent::QHideEvent(const QHideEvent &a0)
    made = QHideEvent(other)
    made = QHideEvent(one)
    #  QHideEvent::QHideEvent()
    made = QHideEvent()

class TestQHideEventOfQt(TestQHideEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
