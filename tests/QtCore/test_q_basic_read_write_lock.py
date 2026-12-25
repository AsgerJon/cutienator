"""
TestQBasicReadWriteLock asks each function of QBasicReadWriteLock what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBasicReadWriteLock, QDeadlineTimer

from tests.charon_test import CharonTest


class TestQBasicReadWriteLock(CharonTest):
  """The functions of QBasicReadWriteLock."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBasicReadWriteLock()
    self.other = QBasicReadWriteLock()

  def test_made(self) -> None:
    """What a new QBasicReadWriteLock answers."""
    #  QBasicReadWriteLock::QBasicReadWriteLock()
    made = QBasicReadWriteLock()

  def test_lock_for_read(self) -> None:
    """What 'lockForRead' answers."""
    one, other = self.one, self.other
    #  void QBasicReadWriteLock::lockForRead()
    one.lockForRead()
    other.lockForRead()

  def test_try_lock_for_read(self) -> None:
    """What 'tryLockForRead' answers."""
    one, other = self.one, self.other
    #  bool QBasicReadWriteLock::tryLockForRead()
    self.assertAnswer(one.tryLockForRead(), True)
    self.assertAnswer(other.tryLockForRead(), True)
    #  bool QBasicReadWriteLock::tryLockForRead(QDeadlineTimer timeout)
    self.assertAnswer(
        one.tryLockForRead(
            QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)),
        True)
    self.assertAnswer(
        other.tryLockForRead(
            QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)),
        True)
    self.assertAnswer(
        one.tryLockForRead(
            QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)),
        True)
    self.assertAnswer(
        other.tryLockForRead(
            QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)),
        True)

  def test_lock_for_write(self) -> None:
    """What 'lockForWrite' answers."""
    one, other = self.one, self.other
    #  void QBasicReadWriteLock::lockForWrite()
    one.lockForWrite()
    other.lockForWrite()

  def test_try_lock_for_write(self) -> None:
    """What 'tryLockForWrite' answers."""
    one, other = self.one, self.other
    #  bool QBasicReadWriteLock::tryLockForWrite()
    self.assertAnswer(one.tryLockForWrite(), True)
    self.assertAnswer(other.tryLockForWrite(), True)

  def test_lock(self) -> None:
    """What 'lock' answers."""
    one, other = self.one, self.other
    #  void QBasicReadWriteLock::lock()
    one.lock()
    other.lock()

  def test_lock_shared(self) -> None:
    """What 'lock_shared' answers."""
    one, other = self.one, self.other
    #  void QBasicReadWriteLock::lock_shared()
    one.lock_shared()
    other.lock_shared()

  def test_try_lock(self) -> None:
    """What 'try_lock' answers."""
    one, other = self.one, self.other
    #  bool QBasicReadWriteLock::try_lock()
    self.assertAnswer(one.try_lock(), True)
    self.assertAnswer(other.try_lock(), True)

  def test_try_lock_shared(self) -> None:
    """What 'try_lock_shared' answers."""
    one, other = self.one, self.other
    #  bool QBasicReadWriteLock::try_lock_shared()
    self.assertAnswer(one.try_lock_shared(), True)
    self.assertAnswer(other.try_lock_shared(), True)

  def test_try_lock_for_read_internal(self) -> None:
    """What 'tryLockForReadInternal' answers."""
    one, other = self.one, self.other
    #  bool QBasicReadWriteLock::tryLockForReadInternal(QDeadlineTimer
    #      timeout, unsigned int tsanFlags)
    self.assertAnswer(
        one.tryLockForReadInternal(
            QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever), 2),
        True)
    self.assertAnswer(
        other.tryLockForReadInternal(
            QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever), 3),
        True)
    self.assertAnswer(
        one.tryLockForReadInternal(
            QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever), 5),
        True)
    self.assertAnswer(
        other.tryLockForReadInternal(
            QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever), 7),
        True)
