"""
TestQTcpSocketWrapper asks each function of QTcpSocketWrapper what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtTaskTree import QTcpSocketWrapper

from tests.charon_test import CharonTest


class TestQTcpSocketWrapper(CharonTest):
  """The functions of QTcpSocketWrapper."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTcpSocketWrapper()
    self.other = QTcpSocketWrapper()

  def test_made(self) -> None:
    """What a new QTcpSocketWrapper answers."""
    #  QtTaskTree::QTcpSocketWrapper::QTcpSocketWrapper()
    made = QTcpSocketWrapper()
    #  QtTaskTree::QTcpSocketWrapper::QTcpSocketWrapper(QObject *parent)
    parent3 = QObject()
    made = QTcpSocketWrapper(parent3)
    parent4 = QObject()
    made = QTcpSocketWrapper(parent4)

  def test_started(self) -> None:
    """What 'started' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QTcpSocketWrapper::started()
    self.assertEmits(one.started, (), ())
    self.assertEmits(other.started, (), ())

class TestQTcpSocketWrapperOfQt(TestQTcpSocketWrapper):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
