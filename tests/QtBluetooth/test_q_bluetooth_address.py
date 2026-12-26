"""
TestQBluetoothAddress asks each function of QBluetoothAddress what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetoothAddress

from tests.charon_test import CharonTest


class TestQBluetoothAddress(CharonTest):
  """The functions of QBluetoothAddress."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBluetoothAddress(2)
    self.other = QBluetoothAddress()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QBluetoothAddress::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), True)

  def test_to_uint64(self) -> None:
    """What 'toUInt64' answers."""
    one, other = self.one, self.other
    #  quint64 QBluetoothAddress::toUInt64() const
    self.assertAnswer(one.toUInt64(), 2)
    self.assertAnswer(other.toUInt64(), 0)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QBluetoothAddress::toString() const
    self.assertAnswer(one.toString(), '00:00:00:00:00:02')
    self.assertAnswer(other.toString(), '00:00:00:00:00:00')

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QBluetoothAddress &a, const QBluetoothAddress &b)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QBluetoothAddress(2), True)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QBluetoothAddress &a, const QBluetoothAddress
    #      &b)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QBluetoothAddress(2), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QBluetoothAddress &a, const QBluetoothAddress
    #      &b)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QBluetoothAddress(2), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug d, const QBluetoothAddress &a)
    self.assertAnswer(self.debugged(one), '"00:00:00:00:00:02" ')
    self.assertAnswer(self.debugged(other), '"00:00:00:00:00:00" ')

  def test_made(self) -> None:
    """What a new QBluetoothAddress answers."""
    one, other = self.one, self.other
    #  QBluetoothAddress::QBluetoothAddress()
    made = QBluetoothAddress()
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.toUInt64(), 0)
    self.assertAnswer(made.toString(), '00:00:00:00:00:00')
    #  QBluetoothAddress::QBluetoothAddress(quint64 address)
    made = QBluetoothAddress(2)
    made = QBluetoothAddress(3)
    self.assertAnswer(made.toUInt64(), 3)
    self.assertAnswer(made.toString(), '00:00:00:00:00:03')
    #  QBluetoothAddress::QBluetoothAddress(const QString &address)
    made = QBluetoothAddress('Hello World')
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.toUInt64(), 0)
    self.assertAnswer(made.toString(), '00:00:00:00:00:00')
    made = QBluetoothAddress('abcdefgh')
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.toUInt64(), 0)
    self.assertAnswer(made.toString(), '00:00:00:00:00:00')
    #  QBluetoothAddress::QBluetoothAddress(const QBluetoothAddress &other)
    made = QBluetoothAddress(other)
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.toUInt64(), 0)
    self.assertAnswer(made.toString(), '00:00:00:00:00:00')
    made = QBluetoothAddress(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QBluetoothAddress::clear()
    one.clear()
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(one.toUInt64(), 0)
    self.assertAnswer(one.toString(), '00:00:00:00:00:00')
    other.clear()
