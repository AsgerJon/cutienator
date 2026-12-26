"""
TestQCloseEvent asks each function of QCloseEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QCloseEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQCloseEvent(CharonTest):
  """The functions of QCloseEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCloseEvent()
    self.other = QCloseEvent()

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QCloseEvent *QCloseEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_made(self) -> None:
    """What a new QCloseEvent answers."""
    one, other = self.one, self.other
    #  QCloseEvent::QCloseEvent(const QCloseEvent &a0)
    made = QCloseEvent(other)
    made = QCloseEvent(one)
    #  QCloseEvent::QCloseEvent()
    made = QCloseEvent()

class TestQCloseEventOfQt(TestQCloseEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
