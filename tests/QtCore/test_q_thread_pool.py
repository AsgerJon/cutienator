"""
TestQThreadPool asks each function of QThreadPool what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QThread, QThreadPool

from tests.charon_test import CharonTest


class TestQThreadPool(CharonTest):
  """The functions of QThreadPool."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QThreadPool()
    self.other = QThreadPool()

  def test_expiry_timeout(self) -> None:
    """What 'expiryTimeout' answers."""
    one, other = self.one, self.other
    #  int QThreadPool::expiryTimeout() const
    self.assertAnswer(one.expiryTimeout(), 30000)
    self.assertAnswer(other.expiryTimeout(), 30000)

  def test_max_thread_count(self) -> None:
    """What 'maxThreadCount' answers."""
    one, other = self.one, self.other
    #  int QThreadPool::maxThreadCount() const
    self.assertAnswer(one.maxThreadCount(), 32)
    self.assertAnswer(other.maxThreadCount(), 32)

  def test_stack_size(self) -> None:
    """What 'stackSize' answers."""
    one, other = self.one, self.other
    #  uint QThreadPool::stackSize() const
    self.assertAnswer(one.stackSize(), 0)
    self.assertAnswer(other.stackSize(), 0)

  def test_thread_priority(self) -> None:
    """What 'threadPriority' answers."""
    one, other = self.one, self.other
    #  QThread::Priority QThreadPool::threadPriority() const
    self.assertAnswer(one.threadPriority(), QThread.Priority.InheritPriority)
    self.assertAnswer(
        other.threadPriority(), QThread.Priority.InheritPriority)

  def test_service_level(self) -> None:
    """What 'serviceLevel' answers."""
    one, other = self.one, self.other
    #  QThread::QualityOfService QThreadPool::serviceLevel() const
    self.assertAnswer(one.serviceLevel(), QThread.QualityOfService.Auto)
    self.assertAnswer(other.serviceLevel(), QThread.QualityOfService.Auto)

  def test_set_expiry_timeout(self) -> None:
    """What 'setExpiryTimeout' answers."""
    one, other = self.one, self.other
    #  void QThreadPool::setExpiryTimeout(int expiryTimeout)
    one.setExpiryTimeout(2)
    self.assertAnswer(one.expiryTimeout(), 2)
    other.setExpiryTimeout(3)
    self.assertAnswer(other.expiryTimeout(), 3)

  def test_set_max_thread_count(self) -> None:
    """What 'setMaxThreadCount' answers."""
    one, other = self.one, self.other
    #  void QThreadPool::setMaxThreadCount(int maxThreadCount)
    one.setMaxThreadCount(2)
    self.assertAnswer(one.maxThreadCount(), 2)
    other.setMaxThreadCount(3)
    self.assertAnswer(other.maxThreadCount(), 3)

  def test_set_stack_size(self) -> None:
    """What 'setStackSize' answers."""
    one, other = self.one, self.other
    #  void QThreadPool::setStackSize(uint stackSize)
    one.setStackSize(2)
    self.assertAnswer(one.stackSize(), 2)
    other.setStackSize(3)
    self.assertAnswer(other.stackSize(), 3)

  def test_set_thread_priority(self) -> None:
    """What 'setThreadPriority' answers."""
    one, other = self.one, self.other
    #  void QThreadPool::setThreadPriority(QThread::Priority priority)
    one.setThreadPriority(QThread.Priority.LowestPriority)
    self.assertAnswer(one.threadPriority(), QThread.Priority.LowestPriority)
    other.setThreadPriority(QThread.Priority.InheritPriority)

  def test_set_service_level(self) -> None:
    """What 'setServiceLevel' answers."""
    one, other = self.one, self.other
    #  void QThreadPool::setServiceLevel(QThread::QualityOfService
    #      serviceLevel)
    one.setServiceLevel(QThread.QualityOfService.High)
    self.assertAnswer(one.serviceLevel(), QThread.QualityOfService.High)
    other.setServiceLevel(QThread.QualityOfService.Eco)
    self.assertAnswer(other.serviceLevel(), QThread.QualityOfService.Eco)

  def test_made(self) -> None:
    """What a new QThreadPool answers."""
    #  QThreadPool::QThreadPool(QObject *parent)
    parent = QObject()
    made = QThreadPool(parent)
    parent2 = QObject()
    made = QThreadPool(parent2)
    made = QThreadPool()
