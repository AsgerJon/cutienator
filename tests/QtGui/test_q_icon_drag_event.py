"""
TestQIconDragEvent asks each function of QIconDragEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QIconDragEvent

from tests.charon_test import CharonTest


class TestQIconDragEvent(CharonTest):
  """The functions of QIconDragEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QIconDragEvent()
    self.other = QIconDragEvent()

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QIconDragEvent *QIconDragEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_made(self) -> None:
    """What a new QIconDragEvent answers."""
    one, other = self.one, self.other
    #  QIconDragEvent::QIconDragEvent(const QIconDragEvent &a0)
    made = QIconDragEvent(other)
    made = QIconDragEvent(one)
    #  QIconDragEvent::QIconDragEvent()
    made = QIconDragEvent()

class TestQIconDragEventOfQt(TestQIconDragEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
