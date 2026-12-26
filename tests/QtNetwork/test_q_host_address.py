"""
TestQHostAddress asks each function of QHostAddress what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QAbstractSocket, QHostAddress

from tests.charon_test import CharonTest


class TestQHostAddress(CharonTest):
  """The functions of QHostAddress."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHostAddress(2)
    self.other = QHostAddress()

  def test_protocol(self) -> None:
    """What 'protocol' answers."""
    one, other = self.one, self.other
    #  NetworkLayerProtocol QHostAddress::protocol() const
    self.assertAnswer(
        one.protocol(), QAbstractSocket.NetworkLayerProtocol.IPv4Protocol)
    self.assertAnswer(
        other.protocol(),
        QAbstractSocket.NetworkLayerProtocol.UnknownNetworkLayerProtocol)

  def test_to_ipv4_address(self) -> None:
    """What 'toIPv4Address' answers."""
    one, other = self.one, self.other
    #  quint32 QHostAddress::toIPv4Address(bool *ok) const
    self.assertAnswer(one.toIPv4Address(), (2, True))
    self.assertAnswer(other.toIPv4Address(), (0, False))

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QHostAddress::toString() const
    self.assertAnswer(one.toString(), '0.0.0.2')
    self.assertAnswer(other.toString(), '')

  def test_scope_id(self) -> None:
    """What 'scopeId' answers."""
    one, other = self.one, self.other
    #  QString QHostAddress::scopeId() const
    self.assertAnswer(one.scopeId(), '')
    self.assertAnswer(other.scopeId(), '')

  def test_is_equal(self) -> None:
    """What 'isEqual' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isEqual(const QHostAddress &address, ConversionMode
    #      mode) const
    self.assertAnswer(
        one.isEqual(
            other, QHostAddress.ConversionMode.ConvertV4MappedToIPv4),
        False)
    self.assertAnswer(
        other.isEqual(one, QHostAddress.ConversionMode.TolerantConversion),
        False)
    self.assertAnswer(
        one.isEqual(
            one, QHostAddress.ConversionMode.ConvertUnspecifiedAddress),
        True)
    self.assertAnswer(
        other.isEqual(
            QHostAddress(2),
            QHostAddress.ConversionMode.ConvertV4CompatToIPv4),
        False)
    self.assertAnswer(one.isEqual(other), False)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), True)

  def test_is_in_subnet(self) -> None:
    """What 'isInSubnet' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isInSubnet(const QHostAddress &subnet, int netmask)
    #      const
    self.assertAnswer(one.isInSubnet(other, 2), False)
    self.assertAnswer(other.isInSubnet(one, 3), False)
    self.assertAnswer(one.isInSubnet(one, 5), True)
    self.assertAnswer(other.isInSubnet(QHostAddress(2), 7), False)

  def test_is_loopback(self) -> None:
    """What 'isLoopback' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isLoopback() const
    self.assertAnswer(one.isLoopback(), False)
    self.assertAnswer(other.isLoopback(), False)

  def test_is_global(self) -> None:
    """What 'isGlobal' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isGlobal() const
    self.assertAnswer(one.isGlobal(), False)
    self.assertAnswer(other.isGlobal(), False)

  def test_is_link_local(self) -> None:
    """What 'isLinkLocal' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isLinkLocal() const
    self.assertAnswer(one.isLinkLocal(), False)
    self.assertAnswer(other.isLinkLocal(), False)

  def test_is_site_local(self) -> None:
    """What 'isSiteLocal' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isSiteLocal() const
    self.assertAnswer(one.isSiteLocal(), False)
    self.assertAnswer(other.isSiteLocal(), False)

  def test_is_unique_local_unicast(self) -> None:
    """What 'isUniqueLocalUnicast' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isUniqueLocalUnicast() const
    self.assertAnswer(one.isUniqueLocalUnicast(), False)
    self.assertAnswer(other.isUniqueLocalUnicast(), False)

  def test_is_multicast(self) -> None:
    """What 'isMulticast' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isMulticast() const
    self.assertAnswer(one.isMulticast(), False)
    self.assertAnswer(other.isMulticast(), False)

  def test_is_broadcast(self) -> None:
    """What 'isBroadcast' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isBroadcast() const
    self.assertAnswer(one.isBroadcast(), False)
    self.assertAnswer(other.isBroadcast(), False)

  def test_is_private_use(self) -> None:
    """What 'isPrivateUse' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::isPrivateUse() const
    self.assertAnswer(one.isPrivateUse(), False)
    self.assertAnswer(other.isPrivateUse(), False)

  def test_set_address(self) -> None:
    """What 'setAddress' answers."""
    one, other = self.one, self.other
    #  void QHostAddress::setAddress(quint32 ip4Addr)
    one.setAddress(2)
    other.setAddress(3)
    self.assertAnswer(
        other.protocol(), QAbstractSocket.NetworkLayerProtocol.IPv4Protocol)
    self.assertAnswer(other.toString(), '0.0.0.3')
    self.assertAnswer(other.isNull(), False)
    #  bool QHostAddress::setAddress(const QString &address)
    self.assertAnswer(one.setAddress('Hello World'), False)
    self.assertAnswer(
        one.protocol(),
        QAbstractSocket.NetworkLayerProtocol.UnknownNetworkLayerProtocol)
    self.assertAnswer(one.toString(), '')
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.setAddress('abcdefgh'), False)
    self.assertAnswer(
        other.protocol(),
        QAbstractSocket.NetworkLayerProtocol.UnknownNetworkLayerProtocol)
    self.assertAnswer(other.toString(), '')
    self.assertAnswer(other.isNull(), True)
    self.assertAnswer(one.setAddress('x=1; y=2'), False)
    self.assertAnswer(other.setAddress('Hello World'), False)
    #  void QHostAddress::setAddress(SpecialAddress address)
    one.setAddress(QHostAddress.SpecialAddress.Broadcast)
    self.assertAnswer(
        one.protocol(), QAbstractSocket.NetworkLayerProtocol.IPv4Protocol)
    self.assertAnswer(one.toString(), '255.255.255.255')
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(one.isBroadcast(), True)
    other.setAddress(QHostAddress.SpecialAddress.AnyIPv4)
    self.assertAnswer(
        other.protocol(), QAbstractSocket.NetworkLayerProtocol.IPv4Protocol)
    self.assertAnswer(other.toString(), '0.0.0.0')
    self.assertAnswer(other.isNull(), False)

  def test_set_scope_id(self) -> None:
    """What 'setScopeId' answers."""
    one, other = self.one, self.other
    #  void QHostAddress::setScopeId(const QString &id)
    one.setScopeId('Hello World')
    other.setScopeId('abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::operator==(const QHostAddress &address) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QHostAddress(2), False)
    #  bool QHostAddress::operator==(SpecialAddress address) const
    self.assertAnswer(one == QHostAddress.SpecialAddress.Broadcast, False)
    self.assertAnswer(other == QHostAddress.SpecialAddress.AnyIPv4, False)
    self.assertAnswer(one == QHostAddress.SpecialAddress.Any, False)
    self.assertAnswer(
        other == QHostAddress.SpecialAddress.LocalHostIPv6, False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QHostAddress::operator!=(const QHostAddress &address) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QHostAddress(2), True)
    #  bool QHostAddress::operator!=(SpecialAddress address) const
    self.assertAnswer(one != QHostAddress.SpecialAddress.Broadcast, True)
    self.assertAnswer(other != QHostAddress.SpecialAddress.AnyIPv4, True)
    self.assertAnswer(one != QHostAddress.SpecialAddress.Any, True)
    self.assertAnswer(
        other != QHostAddress.SpecialAddress.LocalHostIPv6, True)

  def test_made(self) -> None:
    """What a new QHostAddress answers."""
    one, other = self.one, self.other
    #  QHostAddress::QHostAddress()
    made = QHostAddress()
    self.assertAnswer(
        made.protocol(),
        QAbstractSocket.NetworkLayerProtocol.UnknownNetworkLayerProtocol)
    self.assertAnswer(made.toString(), '')
    self.assertAnswer(made.isNull(), True)
    #  QHostAddress::QHostAddress(quint32 ip4Addr)
    made = QHostAddress(2)
    made = QHostAddress(3)
    self.assertAnswer(made.toString(), '0.0.0.3')
    #  QHostAddress::QHostAddress(const QString &address)
    made = QHostAddress('Hello World')
    self.assertAnswer(
        made.protocol(),
        QAbstractSocket.NetworkLayerProtocol.UnknownNetworkLayerProtocol)
    self.assertAnswer(made.toString(), '')
    self.assertAnswer(made.isNull(), True)
    made = QHostAddress('abcdefgh')
    self.assertAnswer(
        made.protocol(),
        QAbstractSocket.NetworkLayerProtocol.UnknownNetworkLayerProtocol)
    self.assertAnswer(made.toString(), '')
    self.assertAnswer(made.isNull(), True)
    #  QHostAddress::QHostAddress(const QHostAddress &copy)
    made = QHostAddress(other)
    self.assertAnswer(
        made.protocol(),
        QAbstractSocket.NetworkLayerProtocol.UnknownNetworkLayerProtocol)
    self.assertAnswer(made.toString(), '')
    self.assertAnswer(made.isNull(), True)
    made = QHostAddress(one)
    #  QHostAddress::QHostAddress(SpecialAddress address)
    made = QHostAddress(QHostAddress.SpecialAddress.Broadcast)
    self.assertAnswer(made.toString(), '255.255.255.255')
    self.assertAnswer(made.isBroadcast(), True)
    made = QHostAddress(QHostAddress.SpecialAddress.AnyIPv4)
    self.assertAnswer(made.toString(), '0.0.0.0')

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHostAddress::swap(QHostAddress &other)
    one.swap(other)
    self.assertAnswer(
        one.protocol(),
        QAbstractSocket.NetworkLayerProtocol.UnknownNetworkLayerProtocol)
    self.assertAnswer(one.toString(), '')
    self.assertAnswer(one.isNull(), True)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QHostAddress::clear()
    one.clear()
    self.assertAnswer(
        one.protocol(),
        QAbstractSocket.NetworkLayerProtocol.UnknownNetworkLayerProtocol)
    self.assertAnswer(one.toString(), '')
    self.assertAnswer(one.isNull(), True)
    other.clear()

  def test_parse_subnet(self) -> None:
    """What 'parseSubnet' answers."""
    #  std::pair<QHostAddress, int> QHostAddress::parseSubnet(const QString
    #      &subnet)
    self.assertAnswer(
        QHostAddress.parseSubnet('Hello World'), (QHostAddress(), -1))
    self.assertAnswer(
        QHostAddress.parseSubnet('abcdefgh'), (QHostAddress(), -1))
