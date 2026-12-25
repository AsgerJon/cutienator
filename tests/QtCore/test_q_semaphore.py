"""
TestQSemaphore asks each function of QSemaphore what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSemaphore

from tests.charon_test import CharonTest


class TestQSemaphore(CharonTest):
  """The functions of QSemaphore."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSemaphore(2)
    self.other = QSemaphore()

  def test_available(self) -> None:
    """What 'available' answers."""
    one, other = self.one, self.other
    #  int QSemaphore::available() const
    self.assertAnswer(one.available(), 2)
    self.assertAnswer(other.available(), 0)

  def test_made(self) -> None:
    """What a new QSemaphore answers."""
    #  QSemaphore::QSemaphore(int n)
    made = QSemaphore(2)
    made = QSemaphore(3)
    self.assertAnswer(made.available(), 3)
    made = QSemaphore()
    self.assertAnswer(made.available(), 0)

  def test_try_acquire(self) -> None:
    """What 'tryAcquire' answers."""
    one, other = self.one, self.other
    #  bool QSemaphore::tryAcquire(int n)
    self.assertAnswer(one.tryAcquire(2), True)
    self.assertAnswer(one.available(), 0)
    self.assertAnswer(other.tryAcquire(3), False)
    self.assertAnswer(one.tryAcquire(5), False)
    self.assertAnswer(other.tryAcquire(7), False)
    self.assertAnswer(one.tryAcquire(), False)
    #  bool QSemaphore::tryAcquire(int n, int timeout)
    self.assertAnswer(one.tryAcquire(2, 3), False)
    self.assertAnswer(other.tryAcquire(3, 5), False)
    self.assertAnswer(one.tryAcquire(5, 7), False)
    self.assertAnswer(other.tryAcquire(7, 2), False)

  def test_release(self) -> None:
    """What 'release' answers."""
    one, other = self.one, self.other
    #  void QSemaphore::release(int n)
    one.release(2)
    self.assertAnswer(one.available(), 4)
    other.release(3)
    self.assertAnswer(other.available(), 3)
    one.release()
    self.assertAnswer(one.available(), 5)

  def test_try_acquire(self) -> None:
    """What 'try_acquire' answers."""
    one, other = self.one, self.other
    #  bool QSemaphore::try_acquire()
    self.assertAnswer(one.try_acquire(), True)
    self.assertAnswer(one.available(), 1)
    self.assertAnswer(other.try_acquire(), False)
