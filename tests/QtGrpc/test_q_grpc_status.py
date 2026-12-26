"""
TestQGrpcStatus asks each function of QGrpcStatus what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGrpc import QGrpcStatus

from tests.charon_test import CharonTest


class TestQGrpcStatus(CharonTest):
  """The functions of QGrpcStatus."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGrpcStatus()
    self.other = QGrpcStatus()

  def test_is_ok(self) -> None:
    """What 'isOk' answers."""
    one, other = self.one, self.other
    #  bool QGrpcStatus::isOk() const
    self.assertAnswer(one.isOk(), True)
    self.assertAnswer(other.isOk(), True)

  def test_message(self) -> None:
    """What 'message' answers."""
    one, other = self.one, self.other
    #  const QString &QGrpcStatus::message() const
    self.assertAnswer(one.message(), '')
    self.assertAnswer(other.message(), '')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGrpcStatus &lhs, const QGrpcStatus &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGrpcStatus(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGrpcStatus &lhs, const QGrpcStatus &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGrpcStatus(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QGrpcStatus &status)
    self.assertAnswer(
        self.debugged(one),
        'QGrpcStatus( code: QtGrpc::StatusCode::Ok, message: "" ) ')
    self.assertAnswer(
        self.debugged(other),
        'QGrpcStatus( code: QtGrpc::StatusCode::Ok, message: "" ) ')
    #  QDataStream &operator<<(QDataStream &out, const QGrpcStatus &status)
    self.assertAnswer(self.written(one), QByteArray(b'\x00\xff\xff\xff\xff'))
    self.assertAnswer(
        self.written(other), QByteArray(b'\x00\xff\xff\xff\xff'))

  def test_made(self) -> None:
    """What a new QGrpcStatus answers."""
    one, other = self.one, self.other
    #  QGrpcStatus::QGrpcStatus(const QGrpcStatus &other)
    made = QGrpcStatus(other)
    made = QGrpcStatus(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGrpcStatus::swap(QGrpcStatus &other)
    one.swap(other)
    other.swap(one)
