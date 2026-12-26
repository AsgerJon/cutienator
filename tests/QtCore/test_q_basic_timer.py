"""
TestQBasicTimer asks each function of QBasicTimer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBasicTimer, QObject, Qt

from tests.charon_test import CharonTest


class TestQBasicTimer(CharonTest):
  """The functions of QBasicTimer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBasicTimer()
    self.other = QBasicTimer()

  def test_is_active(self) -> None:
    """What 'isActive' answers."""
    one, other = self.one, self.other
    #  bool QBasicTimer::isActive() const
    self.assertAnswer(one.isActive(), False)
    self.assertAnswer(other.isActive(), False)

  def test_timer_id(self) -> None:
    """What 'timerId' answers."""
    one, other = self.one, self.other
    #  int QBasicTimer::timerId() const
    self.assertAnswer(one.timerId(), 0)
    self.assertAnswer(other.timerId(), 0)

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  Qt::TimerId QBasicTimer::id() const
    self.assertAnswer(one.id(), Qt.TimerId.Invalid)
    self.assertAnswer(other.id(), Qt.TimerId.Invalid)

  def test_made(self) -> None:
    """What a new QBasicTimer answers."""
    #  QBasicTimer::QBasicTimer()
    made = QBasicTimer()

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QBasicTimer::swap(QBasicTimer &other)
    one.swap(other)
    other.swap(one)

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QBasicTimer::start(int msec, QObject *obj)
    obj = QObject()
    one.start(2, obj)
    obj2 = QObject()
    other.start(3, obj2)
    #  void QBasicTimer::start(int msec, Qt::TimerType timerType, QObject
    #      *obj)
    obj3 = QObject()
    one.start(2, Qt.TimerType.CoarseTimer, obj3)
    obj4 = QObject()
    other.start(3, Qt.TimerType.VeryCoarseTimer, obj4)

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QBasicTimer::stop()
    one.stop()
    other.stop()
