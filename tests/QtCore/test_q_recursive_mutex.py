"""
TestQRecursiveMutex asks each function of QRecursiveMutex what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDeadlineTimer, QRecursiveMutex

from tests.charon_test import CharonTest


class TestQRecursiveMutex(CharonTest):
  """The functions of QRecursiveMutex."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRecursiveMutex()
    self.other = QRecursiveMutex()

  def test_made(self) -> None:
    """What a new QRecursiveMutex answers."""
    #  QRecursiveMutex::QRecursiveMutex()
    made = QRecursiveMutex()

  def test_lock(self) -> None:
    """What 'lock' answers."""
    one, other = self.one, self.other
    #  void QRecursiveMutex::lock()
    one.lock()
    other.lock()

  def test_try_lock(self) -> None:
    """What 'tryLock' answers."""
    one, other = self.one, self.other
    #  bool QRecursiveMutex::tryLock(int timeout)
    self.assertAnswer(one.tryLock(2), True)
    self.assertAnswer(other.tryLock(3), True)
    self.assertAnswer(one.tryLock(5), True)
    self.assertAnswer(other.tryLock(7), True)
    #  bool QRecursiveMutex::tryLock(QDeadlineTimer timer)
    self.assertAnswer(
        one.tryLock(QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)),
        True)
    self.assertAnswer(
        other.tryLock(
            QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)),
        True)
    self.assertAnswer(
        one.tryLock(QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)),
        True)
    self.assertAnswer(
        other.tryLock(
            QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)),
        True)
    self.assertAnswer(one.tryLock(), True)

  def test_unlock(self) -> None:
    """What 'unlock' answers."""
    one, other = self.one, self.other
    #  void QRecursiveMutex::unlock()
    one.unlock()
    other.unlock()

  def test_try_lock(self) -> None:
    """What 'try_lock' answers."""
    one, other = self.one, self.other
    #  bool QRecursiveMutex::try_lock()
    self.assertAnswer(one.try_lock(), True)
    self.assertAnswer(other.try_lock(), True)
