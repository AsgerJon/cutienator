"""
TestRpcDescriptor asks each function of RpcDescriptor what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGrpc import RpcDescriptor

from tests.charon_test import CharonTest


class TestRpcDescriptor(CharonTest):
  """The functions of RpcDescriptor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = RpcDescriptor()
    self.other = RpcDescriptor()

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    self.assertAnswer(one == RpcDescriptor(), True)
    self.assertAnswer(other == RpcDescriptor(), True)
    self.assertAnswer(one == RpcDescriptor(), True)
    self.assertAnswer(other == RpcDescriptor(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    self.assertAnswer(one != RpcDescriptor(), False)
    self.assertAnswer(other != RpcDescriptor(), False)
    self.assertAnswer(one != RpcDescriptor(), False)
    self.assertAnswer(other != RpcDescriptor(), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    self.assertAnswer(one < RpcDescriptor(), False)
    self.assertAnswer(other < RpcDescriptor(), False)
    self.assertAnswer(one < RpcDescriptor(), False)
    self.assertAnswer(other < RpcDescriptor(), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    self.assertAnswer(one > RpcDescriptor(), False)
    self.assertAnswer(other > RpcDescriptor(), False)
    self.assertAnswer(one > RpcDescriptor(), False)
    self.assertAnswer(other > RpcDescriptor(), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    self.assertAnswer(one <= RpcDescriptor(), True)
    self.assertAnswer(other <= RpcDescriptor(), True)
    self.assertAnswer(one <= RpcDescriptor(), True)
    self.assertAnswer(other <= RpcDescriptor(), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
    self.assertAnswer(one >= RpcDescriptor(), True)
    self.assertAnswer(other >= RpcDescriptor(), True)
    self.assertAnswer(one >= RpcDescriptor(), True)
    self.assertAnswer(other >= RpcDescriptor(), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const RpcDescriptor &description)
    self.assertAnswer(
        self.debugged(one),
        'QtGrpc::RpcDescriptor( service: "", method: "", type: QtGrpc::RpcT'
        'ype::UnaryCall ) ')
    self.assertAnswer(
        self.debugged(other),
        'QtGrpc::RpcDescriptor( service: "", method: "", type: QtGrpc::RpcT'
        'ype::UnaryCall ) ')

  def test_made(self) -> None:
    """What a new RpcDescriptor answers."""
    one, other = self.one, self.other
    #  QtGrpc::RpcDescriptor::RpcDescriptor()
    made = RpcDescriptor()
    #  QtGrpc::RpcDescriptor::RpcDescriptor(const QtGrpc::RpcDescriptor
    #      &other)
    made = RpcDescriptor(other)
    made = RpcDescriptor(one)
