"""
TestQTimerEvent asks each function of QTimerEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBasicTimer, QTimerEvent, Qt

from tests.charon_test import CharonTest


class TestQTimerEvent(CharonTest):
  """The functions of QTimerEvent."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTimerEvent(3)
    self.other = QTimerEvent(5)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QTimerEvent *QTimerEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_timer_id(self) -> None:
    """What 'timerId' answers."""
    one, other = self.one, self.other
    #  int QTimerEvent::timerId() const
    self.assertAnswer(one.timerId(), 3)
    self.assertAnswer(other.timerId(), 5)

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  Qt::TimerId QTimerEvent::id() const
    self.assertAnswer(one.id(), Qt.TimerId(3))
    self.assertAnswer(other.id(), Qt.TimerId(5))

  def test_matches(self) -> None:
    """What 'matches' answers."""
    one, other = self.one, self.other
    #  bool QTimerEvent::matches(const QBasicTimer &timer) const
    self.assertAnswer(one.matches(QBasicTimer()), False)
    self.assertAnswer(other.matches(QBasicTimer()), False)
    self.assertAnswer(one.matches(QBasicTimer()), False)
    self.assertAnswer(other.matches(QBasicTimer()), False)

  def test_made(self) -> None:
    """What a new QTimerEvent answers."""
    one, other = self.one, self.other
    #  QTimerEvent::QTimerEvent(const QTimerEvent &a0)
    made = QTimerEvent(other)
    self.assertAnswer(made.timerId(), 5)
    self.assertAnswer(made.id(), Qt.TimerId(5))
    made = QTimerEvent(one)
    #  QTimerEvent::QTimerEvent(int timerId)
    made = QTimerEvent(2)
    self.assertAnswer(made.timerId(), 2)
    self.assertAnswer(made.id(), Qt.TimerId(2))
    made = QTimerEvent(3)
    #  QTimerEvent::QTimerEvent(Qt::TimerId timerId)
    made = QTimerEvent(Qt.TimerId(3))
    made = QTimerEvent(Qt.TimerId(5))
    self.assertAnswer(made.timerId(), 5)
    self.assertAnswer(made.id(), Qt.TimerId(5))

class TestQTimerEventOfQt(TestQTimerEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
