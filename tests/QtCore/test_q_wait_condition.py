"""
TestQWaitCondition asks each function of QWaitCondition what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QWaitCondition

from tests.charon_test import CharonTest


class TestQWaitCondition(CharonTest):
  """The functions of QWaitCondition."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaitCondition()
    self.other = QWaitCondition()

  def test_made(self) -> None:
    """What a new QWaitCondition answers."""
    #  QWaitCondition::QWaitCondition()
    made = QWaitCondition()

  def test_wake_one(self) -> None:
    """What 'wakeOne' answers."""
    one, other = self.one, self.other
    #  void QWaitCondition::wakeOne()
    one.wakeOne()
    other.wakeOne()

  def test_wake_all(self) -> None:
    """What 'wakeAll' answers."""
    one, other = self.one, self.other
    #  void QWaitCondition::wakeAll()
    one.wakeAll()
    other.wakeAll()

  def test_notify_one(self) -> None:
    """What 'notify_one' answers."""
    one, other = self.one, self.other
    #  void QWaitCondition::notify_one()
    one.notify_one()
    other.notify_one()

  def test_notify_all(self) -> None:
    """What 'notify_all' answers."""
    one, other = self.one, self.other
    #  void QWaitCondition::notify_all()
    one.notify_all()
    other.notify_all()
