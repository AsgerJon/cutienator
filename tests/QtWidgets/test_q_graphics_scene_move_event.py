"""
TestQGraphicsSceneMoveEvent asks each function of QGraphicsSceneMoveEvent
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF
from cutienator.QtWidgets import QApplication, QGraphicsSceneMoveEvent

from tests.charon_test import CharonTest


class TestQGraphicsSceneMoveEvent(CharonTest):
  """The functions of QGraphicsSceneMoveEvent."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsSceneMoveEvent()
    self.other = QGraphicsSceneMoveEvent()

  def test_old_pos(self) -> None:
    """What 'oldPos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneMoveEvent::oldPos() const
    self.assertAnswer(one.oldPos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.oldPos(), QPointF(0.0, 0.0))

  def test_new_pos(self) -> None:
    """What 'newPos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneMoveEvent::newPos() const
    self.assertAnswer(one.newPos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.newPos(), QPointF(0.0, 0.0))

  def test_set_old_pos(self) -> None:
    """What 'setOldPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMoveEvent::setOldPos(const QPointF &pos)
    one.setOldPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.oldPos(), QPointF(1.5, -2.0))
    other.setOldPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.oldPos(), QPointF(-0.75, 3.25))

  def test_set_new_pos(self) -> None:
    """What 'setNewPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneMoveEvent::setNewPos(const QPointF &pos)
    one.setNewPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.newPos(), QPointF(1.5, -2.0))
    other.setNewPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.newPos(), QPointF(-0.75, 3.25))

  def test_made(self) -> None:
    """What a new QGraphicsSceneMoveEvent answers."""
    #  QGraphicsSceneMoveEvent::QGraphicsSceneMoveEvent()
    made = QGraphicsSceneMoveEvent()
