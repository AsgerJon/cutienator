"""
TestQGrpcSerializationFormat asks each function of QGrpcSerializationFormat
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArrayView
from cutienator.QtGrpc import QGrpcChannelOptions, QGrpcSerializationFormat

from tests.charon_test import CharonTest


class TestQGrpcSerializationFormat(CharonTest):
  """The functions of QGrpcSerializationFormat."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QGrpcChannelOptions()
    otherHolder = self.otherHolder = QGrpcChannelOptions()
    self.one = oneHolder.serializationFormat()
    self.other = otherHolder.serializationFormat()

  def test_suffix(self) -> None:
    """What 'suffix' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QGrpcSerializationFormat::suffix() const
    self.assertAnswer(one.suffix(), QByteArrayView(b''))
    self.assertAnswer(other.suffix(), QByteArrayView(b''))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGrpcSerializationFormat &lhs, const
    #      QGrpcSerializationFormat &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGrpcSerializationFormat(), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGrpcSerializationFormat &lhs, const
    #      QGrpcSerializationFormat &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGrpcSerializationFormat(), True)

  def test_made(self) -> None:
    """What a new QGrpcSerializationFormat answers."""
    one, other = self.one, self.other
    #  QGrpcSerializationFormat::QGrpcSerializationFormat(const
    #      QGrpcSerializationFormat &a0)
    made = QGrpcSerializationFormat(other)
    made = QGrpcSerializationFormat(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGrpcSerializationFormat::swap(QGrpcSerializationFormat &other)
    one.swap(other)
    other.swap(one)
