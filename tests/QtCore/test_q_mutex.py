"""
TestQMutex asks each function of QMutex what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMutex

from tests.charon_test import CharonTest


class TestQMutex(CharonTest):
  """The functions of QMutex."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMutex()
    self.other = QMutex()

  def test_made(self) -> None:
    """What a new QMutex answers."""
    #  QMutex::QMutex()
    made = QMutex()

  def test_try_lock(self) -> None:
    """What 'try_lock' answers."""
    one, other = self.one, self.other
    #  bool QMutex::try_lock()
    self.assertAnswer(one.try_lock(), True)
    self.assertAnswer(other.try_lock(), True)

  def test_try_lock(self) -> None:
    """What 'tryLock' answers."""
    one, other = self.one, self.other
    #  bool QMutex::tryLock(int timeout)
    self.assertAnswer(one.tryLock(2), True)
    self.assertAnswer(other.tryLock(3), True)
    self.assertAnswer(one.tryLock(5), False)
    self.assertAnswer(other.tryLock(7), False)
    #  bool QBasicMutex::tryLock()
    self.assertAnswer(one.tryLock(), False)
    self.assertAnswer(other.tryLock(), False)
