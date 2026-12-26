"""
TestQShowEvent asks each function of QShowEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QShowEvent

from tests.charon_test import CharonTest


class TestQShowEvent(CharonTest):
  """The functions of QShowEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShowEvent()
    self.other = QShowEvent()

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QShowEvent *QShowEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_made(self) -> None:
    """What a new QShowEvent answers."""
    one, other = self.one, self.other
    #  QShowEvent::QShowEvent(const QShowEvent &a0)
    made = QShowEvent(other)
    made = QShowEvent(one)
    #  QShowEvent::QShowEvent()
    made = QShowEvent()

class TestQShowEventOfQt(TestQShowEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
