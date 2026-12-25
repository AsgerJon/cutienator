"""
TestQBluetoothHostInfo asks each function of QBluetoothHostInfo what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetoothAddress, QBluetoothHostInfo

from tests.charon_test import CharonTest


class TestQBluetoothHostInfo(CharonTest):
  """The functions of QBluetoothHostInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBluetoothHostInfo()
    self.other = QBluetoothHostInfo()

  def test_address(self) -> None:
    """What 'address' answers."""
    one, other = self.one, self.other
    #  QBluetoothAddress QBluetoothHostInfo::address() const
    self.assertAnswer(one.address(), QBluetoothAddress())
    self.assertAnswer(other.address(), QBluetoothAddress())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QBluetoothHostInfo::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_set_address(self) -> None:
    """What 'setAddress' answers."""
    one, other = self.one, self.other
    #  void QBluetoothHostInfo::setAddress(const QBluetoothAddress &address)
    one.setAddress(QBluetoothAddress(2))
    self.assertAnswer(one.address(), QBluetoothAddress('00:00:00:00:00:02'))
    other.setAddress(QBluetoothAddress())

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QBluetoothHostInfo::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QBluetoothHostInfo &a, const QBluetoothHostInfo
    #      &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QBluetoothHostInfo(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QBluetoothHostInfo &a, const QBluetoothHostInfo
    #      &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QBluetoothHostInfo(), False)

  def test_made(self) -> None:
    """What a new QBluetoothHostInfo answers."""
    one, other = self.one, self.other
    #  QBluetoothHostInfo::QBluetoothHostInfo()
    made = QBluetoothHostInfo()
    #  QBluetoothHostInfo::QBluetoothHostInfo(const QBluetoothHostInfo
    #      &other)
    made = QBluetoothHostInfo(other)
    made = QBluetoothHostInfo(one)
