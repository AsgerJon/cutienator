"""
TestQGrpcInterceptorChain asks each function of QGrpcInterceptorChain what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGrpc import QGrpcInterceptorChain

from tests.charon_test import CharonTest


class TestQGrpcInterceptorChain(CharonTest):
  """The functions of QGrpcInterceptorChain."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGrpcInterceptorChain()
    self.other = QGrpcInterceptorChain()

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qsizetype QGrpcInterceptorChain::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QGrpcInterceptorChain::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_empty(self) -> None:
    """What 'empty' answers."""
    one, other = self.one, self.other
    #  bool QGrpcInterceptorChain::empty() const
    self.assertAnswer(one.empty(), True)
    self.assertAnswer(other.empty(), True)

  def test_made(self) -> None:
    """What a new QGrpcInterceptorChain answers."""
    #  QGrpcInterceptorChain::QGrpcInterceptorChain()
    made = QGrpcInterceptorChain()

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGrpcInterceptorChain::swap(QGrpcInterceptorChain &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QGrpcInterceptorChain::clear()
    one.clear()
    other.clear()
