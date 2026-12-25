"""
TestQBasicMutex asks each function of QBasicMutex what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBasicMutex

from tests.charon_test import CharonTest


class TestQBasicMutex(CharonTest):
  """The functions of QBasicMutex."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBasicMutex()
    self.other = QBasicMutex()

  def test_made(self) -> None:
    """What a new QBasicMutex answers."""
    #  QBasicMutex::QBasicMutex()
    made = QBasicMutex()

  def test_lock(self) -> None:
    """What 'lock' answers."""
    one, other = self.one, self.other
    #  void QBasicMutex::lock()
    one.lock()
    other.lock()

  def test_try_lock(self) -> None:
    """What 'tryLock' answers."""
    one, other = self.one, self.other
    #  bool QBasicMutex::tryLock()
    self.assertAnswer(one.tryLock(), True)
    self.assertAnswer(other.tryLock(), True)

  def test_try_lock(self) -> None:
    """What 'try_lock' answers."""
    one, other = self.one, self.other
    #  bool QBasicMutex::try_lock()
    self.assertAnswer(one.try_lock(), True)
    self.assertAnswer(other.try_lock(), True)
