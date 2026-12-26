"""
TestQDBusPendingReplyBase asks each function of QDBusPendingReplyBase what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtDBus import QDBusMessage, QDBusPendingReplyBase

from tests.charon_test import CharonTest


class TestQDBusPendingReplyBase(CharonTest):
  """The functions of QDBusPendingReplyBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusPendingReplyBase()
    self.other = QDBusPendingReplyBase()

  def test_argument_at(self) -> None:
    """What 'argumentAt' answers."""
    one, other = self.one, self.other
    #  QVariant QDBusPendingReplyBase::argumentAt(int index) const
    self.assertAnswer(one.argumentAt(2), QVariant())
    self.assertAnswer(other.argumentAt(3), QVariant())

  def test_made(self) -> None:
    """What a new QDBusPendingReplyBase answers."""
    one, other = self.one, self.other
    #  QDBusPendingReplyBase::QDBusPendingReplyBase()
    made = QDBusPendingReplyBase()
    #  QDBusPendingReplyBase::QDBusPendingReplyBase(const
    #      QDBusPendingReplyBase &a0)
    made = QDBusPendingReplyBase(other)
    made = QDBusPendingReplyBase(one)

  def test_assign(self) -> None:
    """What 'assign' answers."""
    one, other = self.one, self.other
    #  void QDBusPendingReplyBase::assign(const QDBusMessage &message)
    one.assign(QDBusMessage())
    self.assertAnswer(one.isFinished(), False)
    self.assertAnswer(one.isError(), False)
    other.assign(QDBusMessage())
    self.assertAnswer(other.isFinished(), False)
    self.assertAnswer(other.isError(), False)
