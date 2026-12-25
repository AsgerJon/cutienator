"""
TestQReadWriteLock asks each function of QReadWriteLock what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QReadWriteLock

from tests.charon_test import CharonTest


class TestQReadWriteLock(CharonTest):
  """The functions of QReadWriteLock."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QReadWriteLock(QReadWriteLock.RecursionMode.Recursive)
    self.other = QReadWriteLock()

  def test_made(self) -> None:
    """What a new QReadWriteLock answers."""
    #  QReadWriteLock::QReadWriteLock(RecursionMode recursionMode)
    made = QReadWriteLock(QReadWriteLock.RecursionMode.Recursive)
    made = QReadWriteLock(QReadWriteLock.RecursionMode.Recursive)
    made = QReadWriteLock()

  def test_try_lock_for_read(self) -> None:
    """What 'tryLockForRead' answers."""
    one, other = self.one, self.other
    #  bool QReadWriteLock::tryLockForRead(int timeout)
    self.assertAnswer(one.tryLockForRead(2), True)
    self.assertAnswer(other.tryLockForRead(3), True)
    self.assertAnswer(one.tryLockForRead(5), True)
    self.assertAnswer(other.tryLockForRead(7), True)

  def test_try_lock_for_write(self) -> None:
    """What 'tryLockForWrite' answers."""
    one, other = self.one, self.other
    #  bool QReadWriteLock::tryLockForWrite(int timeout)
    self.assertAnswer(one.tryLockForWrite(2), True)
    self.assertAnswer(other.tryLockForWrite(3), True)
    self.assertAnswer(one.tryLockForWrite(5), True)
    self.assertAnswer(other.tryLockForWrite(7), False)
