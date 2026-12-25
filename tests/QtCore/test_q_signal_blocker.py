"""
TestQSignalBlocker asks each function of QSignalBlocker what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QSignalBlocker

from tests.charon_test import CharonTest


class TestQSignalBlocker(CharonTest):
  """The functions of QSignalBlocker."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSignalBlocker(QObject())
    self.other = QSignalBlocker(QObject())

  def test_made(self) -> None:
    """What a new QSignalBlocker answers."""
    #  QSignalBlocker::QSignalBlocker(QObject *o)
    o3 = QObject()
    made = QSignalBlocker(o3)
    o4 = QObject()
    made = QSignalBlocker(o4)

  def test_reblock(self) -> None:
    """What 'reblock' answers."""
    one, other = self.one, self.other
    #  void QSignalBlocker::reblock()
    one.reblock()
    other.reblock()

  def test_unblock(self) -> None:
    """What 'unblock' answers."""
    one, other = self.one, self.other
    #  void QSignalBlocker::unblock()
    one.unblock()
    other.unblock()

  def test_dismiss(self) -> None:
    """What 'dismiss' answers."""
    one, other = self.one, self.other
    #  void QSignalBlocker::dismiss()
    one.dismiss()
    other.dismiss()
