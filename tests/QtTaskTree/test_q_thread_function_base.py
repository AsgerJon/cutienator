"""
TestQThreadFunctionBase asks each function of QThreadFunctionBase what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import QThreadFunctionBase

from tests.charon_test import CharonTest


class TestQThreadFunctionBase(CharonTest):
  """The functions of QThreadFunctionBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QThreadFunctionBase()
    self.other = QThreadFunctionBase()

  def test_thread_pool(self) -> None:
    """What 'threadPool' answers."""
    one, other = self.one, self.other
    #  QThreadPool *QtTaskTree::QThreadFunctionBase::threadPool() const
    self.assertIsNone(one.threadPool())
    self.assertIsNone(other.threadPool())

  def test_is_auto_delayed_sync(self) -> None:
    """What 'isAutoDelayedSync' answers."""
    one, other = self.one, self.other
    #  bool QtTaskTree::QThreadFunctionBase::isAutoDelayedSync() const
    self.assertAnswer(one.isAutoDelayedSync(), True)
    self.assertAnswer(other.isAutoDelayedSync(), True)

  def test_is_sync_skipped(self) -> None:
    """What 'isSyncSkipped' answers."""
    one, other = self.one, self.other
    #  bool QtTaskTree::QThreadFunctionBase::isSyncSkipped() const
    self.assertAnswer(one.isSyncSkipped(), False)
    self.assertAnswer(other.isSyncSkipped(), False)

  def test_set_auto_delayed_sync(self) -> None:
    """What 'setAutoDelayedSync' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QThreadFunctionBase::setAutoDelayedSync(bool on)
    one.setAutoDelayedSync(True)
    other.setAutoDelayedSync(False)
    self.assertAnswer(other.isAutoDelayedSync(), False)

  def test_set_sync_skipped(self) -> None:
    """What 'setSyncSkipped' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QThreadFunctionBase::setSyncSkipped(bool on)
    one.setSyncSkipped(True)
    self.assertAnswer(one.isSyncSkipped(), True)
    other.setSyncSkipped(False)

  def test_made(self) -> None:
    """What a new QThreadFunctionBase answers."""
    #  QtTaskTree::QThreadFunctionBase::QThreadFunctionBase()
    made = QThreadFunctionBase()
