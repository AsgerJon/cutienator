"""
TestQEventLoopLocker asks each function of QEventLoopLocker what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEventLoop, QEventLoopLocker

from tests.charon_test import CharonTest


class TestQEventLoopLocker(CharonTest):
  """The functions of QEventLoopLocker."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEventLoopLocker(QEventLoop())
    self.other = QEventLoopLocker()

  def test_made(self) -> None:
    """What a new QEventLoopLocker answers."""
    #  QEventLoopLocker::QEventLoopLocker()
    made = QEventLoopLocker()
    #  QEventLoopLocker::QEventLoopLocker(QEventLoop *loop)
    loop3 = QEventLoop()
    made = QEventLoopLocker(loop3)
    loop4 = QEventLoop()
    made = QEventLoopLocker(loop4)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QEventLoopLocker::swap(QEventLoopLocker &other)
    one.swap(other)
    other.swap(one)
