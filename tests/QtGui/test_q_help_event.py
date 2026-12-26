"""
TestQHelpEvent asks each function of QHelpEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint
from cutienator.QtGui import QGuiApplication, QHelpEvent

from tests.charon_test import CharonTest


class TestQHelpEvent(CharonTest):
  """The functions of QHelpEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHelpEvent(QEvent.Type.ToolTip, QPoint(4, 3), QPoint(14, 13))
    self.other = QHelpEvent(
        QEvent.Type.WhatsThis, QPoint(2, 1), QPoint(12, 11))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QHelpEvent *QHelpEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  int QHelpEvent::x() const
    self.assertAnswer(one.x(), 4)
    self.assertAnswer(other.x(), 2)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  int QHelpEvent::y() const
    self.assertAnswer(one.y(), 3)
    self.assertAnswer(other.y(), 1)

  def test_global_x(self) -> None:
    """What 'globalX' answers."""
    one, other = self.one, self.other
    #  int QHelpEvent::globalX() const
    self.assertAnswer(one.globalX(), 14)
    self.assertAnswer(other.globalX(), 12)

  def test_global_y(self) -> None:
    """What 'globalY' answers."""
    one, other = self.one, self.other
    #  int QHelpEvent::globalY() const
    self.assertAnswer(one.globalY(), 13)
    self.assertAnswer(other.globalY(), 11)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  const QPoint &QHelpEvent::pos() const
    self.assertAnswer(one.pos(), QPoint(4, 3))
    self.assertAnswer(other.pos(), QPoint(2, 1))

  def test_global_pos(self) -> None:
    """What 'globalPos' answers."""
    one, other = self.one, self.other
    #  const QPoint &QHelpEvent::globalPos() const
    self.assertAnswer(one.globalPos(), QPoint(14, 13))
    self.assertAnswer(other.globalPos(), QPoint(12, 11))

  def test_made(self) -> None:
    """What a new QHelpEvent answers."""
    one, other = self.one, self.other
    #  QHelpEvent::QHelpEvent(const QHelpEvent &a0)
    made = QHelpEvent(other)
    self.assertAnswer(made.x(), 2)
    self.assertAnswer(made.y(), 1)
    self.assertAnswer(made.globalX(), 12)
    self.assertAnswer(made.globalY(), 11)
    self.assertAnswer(made.pos(), QPoint(2, 1))
    self.assertAnswer(made.globalPos(), QPoint(12, 11))
    self.assertAnswer(made.type(), QEvent.Type.WhatsThis)
    made = QHelpEvent(one)
    #  QHelpEvent::QHelpEvent(Type type, const QPoint &pos, const QPoint
    #      &globalPos)
    made = QHelpEvent(QEvent.Type.Timer, QPoint(3, -4), QPoint(-7, 5))
    self.assertAnswer(made.x(), 3)
    self.assertAnswer(made.y(), -4)
    self.assertAnswer(made.globalX(), -7)
    self.assertAnswer(made.globalY(), 5)
    self.assertAnswer(made.pos(), QPoint(3, -4))
    self.assertAnswer(made.globalPos(), QPoint(-7, 5))
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QHelpEvent(QEvent.Type.MaxUser, QPoint(-7, 5), QPoint(12, 9))
    self.assertAnswer(made.x(), -7)
    self.assertAnswer(made.y(), 5)
    self.assertAnswer(made.globalX(), 12)
    self.assertAnswer(made.globalY(), 9)
    self.assertAnswer(made.pos(), QPoint(-7, 5))
    self.assertAnswer(made.globalPos(), QPoint(12, 9))
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)

class TestQHelpEventOfQt(TestQHelpEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
