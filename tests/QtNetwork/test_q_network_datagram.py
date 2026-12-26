"""
TestQNetworkDatagram asks each function of QNetworkDatagram what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtNetwork import QHostAddress, QNetworkDatagram

from tests.charon_test import CharonTest


class TestQNetworkDatagram(CharonTest):
  """The functions of QNetworkDatagram."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkDatagram()
    self.other = QNetworkDatagram()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QNetworkDatagram::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QNetworkDatagram::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_interface_index(self) -> None:
    """What 'interfaceIndex' answers."""
    one, other = self.one, self.other
    #  uint QNetworkDatagram::interfaceIndex() const
    self.assertAnswer(one.interfaceIndex(), 0)
    self.assertAnswer(other.interfaceIndex(), 0)

  def test_sender_address(self) -> None:
    """What 'senderAddress' answers."""
    one, other = self.one, self.other
    #  QHostAddress QNetworkDatagram::senderAddress() const
    self.assertAnswer(one.senderAddress(), QHostAddress())
    self.assertAnswer(other.senderAddress(), QHostAddress())

  def test_destination_address(self) -> None:
    """What 'destinationAddress' answers."""
    one, other = self.one, self.other
    #  QHostAddress QNetworkDatagram::destinationAddress() const
    self.assertAnswer(one.destinationAddress(), QHostAddress())
    self.assertAnswer(other.destinationAddress(), QHostAddress())

  def test_sender_port(self) -> None:
    """What 'senderPort' answers."""
    one, other = self.one, self.other
    #  int QNetworkDatagram::senderPort() const
    self.assertAnswer(one.senderPort(), -1)
    self.assertAnswer(other.senderPort(), -1)

  def test_destination_port(self) -> None:
    """What 'destinationPort' answers."""
    one, other = self.one, self.other
    #  int QNetworkDatagram::destinationPort() const
    self.assertAnswer(one.destinationPort(), -1)
    self.assertAnswer(other.destinationPort(), -1)

  def test_hop_limit(self) -> None:
    """What 'hopLimit' answers."""
    one, other = self.one, self.other
    #  int QNetworkDatagram::hopLimit() const
    self.assertAnswer(one.hopLimit(), -1)
    self.assertAnswer(other.hopLimit(), -1)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QByteArray QNetworkDatagram::data() const
    self.assertAnswer(one.data(), QByteArray(b''))
    self.assertAnswer(other.data(), QByteArray(b''))

  def test_make_reply(self) -> None:
    """What 'makeReply' answers."""
    one, other = self.one, self.other
    #  QNetworkDatagram QNetworkDatagram::makeReply(const QByteArray
    #      &payload) const
    given = one.makeReply(QByteArray(b'Hello World'))
    self.assertIs(type(given), QNetworkDatagram)
    self.assertAnswer(given.data(), QByteArray(b'Hello World'))
    given = other.makeReply(QByteArray(b'abcdefgh'))
    self.assertIs(type(given), QNetworkDatagram)
    self.assertAnswer(given.data(), QByteArray(b'abcdefgh'))

  def test_set_interface_index(self) -> None:
    """What 'setInterfaceIndex' answers."""
    one, other = self.one, self.other
    #  void QNetworkDatagram::setInterfaceIndex(uint index)
    one.setInterfaceIndex(2)
    self.assertAnswer(one.interfaceIndex(), 2)
    other.setInterfaceIndex(3)
    self.assertAnswer(other.interfaceIndex(), 3)

  def test_set_sender(self) -> None:
    """What 'setSender' answers."""
    one, other = self.one, self.other
    #  void QNetworkDatagram::setSender(const QHostAddress &address, quint16
    #      port)
    one.setSender(QHostAddress(2), 2)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(one.senderAddress(), QHostAddress('0.0.0.2'))
    self.assertAnswer(one.senderPort(), 2)
    other.setSender(QHostAddress(), 3)
    one.setSender(QHostAddress(2))
    self.assertAnswer(one.senderPort(), 0)

  def test_set_destination(self) -> None:
    """What 'setDestination' answers."""
    one, other = self.one, self.other
    #  void QNetworkDatagram::setDestination(const QHostAddress &address,
    #      quint16 port)
    one.setDestination(QHostAddress(2), 2)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(one.destinationAddress(), QHostAddress('0.0.0.2'))
    self.assertAnswer(one.destinationPort(), 2)
    other.setDestination(QHostAddress(), 3)

  def test_set_hop_limit(self) -> None:
    """What 'setHopLimit' answers."""
    one, other = self.one, self.other
    #  void QNetworkDatagram::setHopLimit(int count)
    one.setHopLimit(2)
    self.assertAnswer(one.hopLimit(), 2)
    other.setHopLimit(3)
    self.assertAnswer(other.hopLimit(), 3)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QNetworkDatagram::setData(const QByteArray &data)
    one.setData(QByteArray(b'Hello World'))
    self.assertAnswer(one.data(), QByteArray(b'Hello World'))
    other.setData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.data(), QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QNetworkDatagram answers."""
    one, other = self.one, self.other
    #  QNetworkDatagram::QNetworkDatagram()
    made = QNetworkDatagram()
    #  QNetworkDatagram::QNetworkDatagram(const QByteArray &data, const
    #      QHostAddress &destinationAddress, quint16 port)
    made = QNetworkDatagram(QByteArray(b'Hello World'), QHostAddress(2), 2)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.isNull(), False)
    self.assertAnswer(made.destinationAddress(), QHostAddress('0.0.0.2'))
    self.assertAnswer(made.destinationPort(), 2)
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    made = QNetworkDatagram(QByteArray(b'abcdefgh'), QHostAddress(), 3)
    self.assertAnswer(made.data(), QByteArray(b'abcdefgh'))
    made = QNetworkDatagram(QByteArray(b'Hello World'))
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    made = QNetworkDatagram(QByteArray(b'Hello World'), QHostAddress(2))
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.isNull(), False)
    self.assertAnswer(made.destinationAddress(), QHostAddress('0.0.0.2'))
    self.assertAnswer(made.destinationPort(), 0)
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    #  QNetworkDatagram::QNetworkDatagram(const QNetworkDatagram &other)
    made = QNetworkDatagram(other)
    made = QNetworkDatagram(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QNetworkDatagram::swap(QNetworkDatagram &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QNetworkDatagram::clear()
    one.clear()
    other.clear()
