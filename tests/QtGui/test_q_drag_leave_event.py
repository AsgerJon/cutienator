"""
TestQDragLeaveEvent asks each function of QDragLeaveEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QDragLeaveEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQDragLeaveEvent(CharonTest):
  """The functions of QDragLeaveEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDragLeaveEvent()
    self.other = QDragLeaveEvent()

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QDragLeaveEvent *QDragLeaveEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_made(self) -> None:
    """What a new QDragLeaveEvent answers."""
    one, other = self.one, self.other
    #  QDragLeaveEvent::QDragLeaveEvent(const QDragLeaveEvent &a0)
    made = QDragLeaveEvent(other)
    made = QDragLeaveEvent(one)
    #  QDragLeaveEvent::QDragLeaveEvent()
    made = QDragLeaveEvent()

class TestQDragLeaveEventOfQt(TestQDragLeaveEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
