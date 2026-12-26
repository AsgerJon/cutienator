"""
TestQMoveEvent asks each function of QMoveEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint
from cutienator.QtGui import QGuiApplication, QMoveEvent

from tests.charon_test import CharonTest


class TestQMoveEvent(CharonTest):
  """The functions of QMoveEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMoveEvent(QPoint(4, 3), QPoint(2, 1))
    self.other = QMoveEvent(QPoint(25, 15), QPoint(4, 3))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QMoveEvent *QMoveEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  const QPoint &QMoveEvent::pos() const
    self.assertAnswer(one.pos(), QPoint(4, 3))
    self.assertAnswer(other.pos(), QPoint(25, 15))

  def test_old_pos(self) -> None:
    """What 'oldPos' answers."""
    one, other = self.one, self.other
    #  const QPoint &QMoveEvent::oldPos() const
    self.assertAnswer(one.oldPos(), QPoint(2, 1))
    self.assertAnswer(other.oldPos(), QPoint(4, 3))

  def test_made(self) -> None:
    """What a new QMoveEvent answers."""
    one, other = self.one, self.other
    #  QMoveEvent::QMoveEvent(const QMoveEvent &a0)
    made = QMoveEvent(other)
    self.assertAnswer(made.pos(), QPoint(25, 15))
    self.assertAnswer(made.oldPos(), QPoint(4, 3))
    made = QMoveEvent(one)
    #  QMoveEvent::QMoveEvent(const QPoint &pos, const QPoint &oldPos)
    made = QMoveEvent(QPoint(3, -4), QPoint(-7, 5))
    self.assertAnswer(made.pos(), QPoint(3, -4))
    self.assertAnswer(made.oldPos(), QPoint(-7, 5))
    made = QMoveEvent(QPoint(-7, 5), QPoint(12, 9))
    self.assertAnswer(made.pos(), QPoint(-7, 5))
    self.assertAnswer(made.oldPos(), QPoint(12, 9))

class TestQMoveEventOfQt(TestQMoveEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
