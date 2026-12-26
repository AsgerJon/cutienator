"""
TestQDnsLookup asks each function of QDnsLookup what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QDnsLookup, QHostAddress, QSslConfiguration

from tests.charon_test import CharonTest


class TestQDnsLookup(CharonTest):
  """The functions of QDnsLookup."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDnsLookup()
    self.other = QDnsLookup()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QDnsLookup::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QDnsLookup::type() const
    self.assertAnswer(one.type(), QDnsLookup.Type.A)
    self.assertAnswer(other.type(), QDnsLookup.Type.A)

  def test_nameserver(self) -> None:
    """What 'nameserver' answers."""
    one, other = self.one, self.other
    #  QHostAddress QDnsLookup::nameserver() const
    self.assertAnswer(one.nameserver(), QHostAddress())
    self.assertAnswer(other.nameserver(), QHostAddress())

  def test_nameserver_port(self) -> None:
    """What 'nameserverPort' answers."""
    one, other = self.one, self.other
    #  quint16 QDnsLookup::nameserverPort() const
    self.assertAnswer(one.nameserverPort(), 0)
    self.assertAnswer(other.nameserverPort(), 0)

  def test_nameserver_protocol(self) -> None:
    """What 'nameserverProtocol' answers."""
    one, other = self.one, self.other
    #  Protocol QDnsLookup::nameserverProtocol() const
    self.assertAnswer(one.nameserverProtocol(), QDnsLookup.Protocol.Standard)
    self.assertAnswer(
        other.nameserverProtocol(), QDnsLookup.Protocol.Standard)

  def test_ssl_configuration(self) -> None:
    """What 'sslConfiguration' answers."""
    one, other = self.one, self.other
    #  QSslConfiguration QDnsLookup::sslConfiguration() const
    given = one.sslConfiguration()
    self.assertIs(type(given), QSslConfiguration)
    self.assertAnswer(given.isNull(), False)
    self.assertEqual(len(given.ciphers()), 60)
    self.assertEqual(len(given.caCertificates()), 226)
    given = other.sslConfiguration()
    self.assertIs(type(given), QSslConfiguration)
    self.assertAnswer(given.isNull(), False)
    self.assertEqual(len(given.ciphers()), 60)
    self.assertEqual(len(given.caCertificates()), 226)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::setType(QDnsLookup::Type a0)
    one.setType(QDnsLookup.Type.A)
    other.setType(QDnsLookup.Type.TXT)
    self.assertAnswer(other.type(), QDnsLookup.Type.TXT)

  def test_set_nameserver(self) -> None:
    """What 'setNameserver' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::setNameserver(const QHostAddress &nameserver)
    one.setNameserver(QHostAddress(2))
    self.assertAnswer(one.nameserver(), QHostAddress('0.0.0.2'))
    other.setNameserver(QHostAddress())
    #  void QDnsLookup::setNameserver(Protocol protocol, const QHostAddress
    #      &nameserver, quint16 port)
    one.setNameserver(QDnsLookup.Protocol.DnsOverTls, QHostAddress(2), 2)
    self.assertAnswer(one.nameserverPort(), 2)
    self.assertAnswer(
        one.nameserverProtocol(), QDnsLookup.Protocol.DnsOverTls)
    other.setNameserver(QDnsLookup.Protocol.DnsOverTls, QHostAddress(), 3)
    self.assertAnswer(other.nameserverPort(), 3)
    self.assertAnswer(
        other.nameserverProtocol(), QDnsLookup.Protocol.DnsOverTls)
    one.setNameserver(QDnsLookup.Protocol.DnsOverTls, QHostAddress(2))
    self.assertAnswer(one.nameserverPort(), 0)
    #  void QDnsLookup::setNameserver(const QHostAddress &nameserver, quint16
    #      port)
    one.setNameserver(QHostAddress(2), 2)
    self.assertAnswer(one.nameserverPort(), 2)
    self.assertAnswer(one.nameserverProtocol(), QDnsLookup.Protocol.Standard)
    other.setNameserver(QHostAddress(), 3)
    self.assertAnswer(
        other.nameserverProtocol(), QDnsLookup.Protocol.Standard)

  def test_set_nameserver_port(self) -> None:
    """What 'setNameserverPort' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::setNameserverPort(quint16 port)
    one.setNameserverPort(2)
    self.assertAnswer(one.nameserverPort(), 2)
    other.setNameserverPort(3)
    self.assertAnswer(other.nameserverPort(), 3)

  def test_set_nameserver_protocol(self) -> None:
    """What 'setNameserverProtocol' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::setNameserverProtocol(Protocol protocol)
    one.setNameserverProtocol(QDnsLookup.Protocol.DnsOverTls)
    self.assertAnswer(
        one.nameserverProtocol(), QDnsLookup.Protocol.DnsOverTls)
    other.setNameserverProtocol(QDnsLookup.Protocol.DnsOverTls)
    self.assertAnswer(
        other.nameserverProtocol(), QDnsLookup.Protocol.DnsOverTls)

  def test_set_ssl_configuration(self) -> None:
    """What 'setSslConfiguration' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::setSslConfiguration(const QSslConfiguration
    #      &sslConfiguration)
    one.setSslConfiguration(QSslConfiguration())
    other.setSslConfiguration(QSslConfiguration())

  def test_made(self) -> None:
    """What a new QDnsLookup answers."""
    #  QDnsLookup::QDnsLookup(QObject *parent)
    parent = QObject()
    made = QDnsLookup(parent)
    parent2 = QObject()
    made = QDnsLookup(parent2)
    made = QDnsLookup()
    #  QDnsLookup::QDnsLookup(Type type, const QString &name, QObject
    #      *parent)
    parent3 = QObject()
    made = QDnsLookup(QDnsLookup.Type.A, 'Hello World', parent3)
    self.assertAnswer(made.name(), 'Hello World')
    parent4 = QObject()
    made = QDnsLookup(QDnsLookup.Type.TXT, 'abcdefgh', parent4)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.type(), QDnsLookup.Type.TXT)
    made = QDnsLookup(QDnsLookup.Type.A, 'Hello World')
    self.assertAnswer(made.name(), 'Hello World')
    #  QDnsLookup::QDnsLookup(Type type, const QString &name, const
    #      QHostAddress &nameserver, QObject *parent)
    parent5 = QObject()
    made = QDnsLookup(
        QDnsLookup.Type.A, 'Hello World', QHostAddress(2), parent5)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.nameserver(), QHostAddress('0.0.0.2'))
    parent6 = QObject()
    made = QDnsLookup(
        QDnsLookup.Type.TXT, 'abcdefgh', QHostAddress(), parent6)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.type(), QDnsLookup.Type.TXT)
    made = QDnsLookup(QDnsLookup.Type.A, 'Hello World', QHostAddress(2))
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.nameserver(), QHostAddress('0.0.0.2'))
    #  QDnsLookup::QDnsLookup(Type type, const QString &name, const
    #      QHostAddress &nameserver, quint16 port, QObject *parent)
    parent7 = QObject()
    made = QDnsLookup(
        QDnsLookup.Type.A, 'Hello World', QHostAddress(2), 2, parent7)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.nameserver(), QHostAddress('0.0.0.2'))
    self.assertAnswer(made.nameserverPort(), 2)
    parent8 = QObject()
    made = QDnsLookup(
        QDnsLookup.Type.TXT, 'abcdefgh', QHostAddress(), 3, parent8)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.type(), QDnsLookup.Type.TXT)
    self.assertAnswer(made.nameserverPort(), 3)
    made = QDnsLookup(QDnsLookup.Type.A, 'Hello World', QHostAddress(2), 2)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.nameserver(), QHostAddress('0.0.0.2'))
    self.assertAnswer(made.nameserverPort(), 2)
    #  QDnsLookup::QDnsLookup(Type type, const QString &name, Protocol
    #      protocol, const QHostAddress &nameserver, quint16 port, QObject
    #      *parent)
    parent9 = QObject()
    made = QDnsLookup(
        QDnsLookup.Type.A,
        'Hello World',
        QDnsLookup.Protocol.DnsOverTls,
        QHostAddress(2),
        2,
        parent9)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.nameserver(), QHostAddress('0.0.0.2'))
    self.assertAnswer(made.nameserverPort(), 2)
    self.assertAnswer(
        made.nameserverProtocol(), QDnsLookup.Protocol.DnsOverTls)
    parent10 = QObject()
    made = QDnsLookup(
        QDnsLookup.Type.TXT,
        'abcdefgh',
        QDnsLookup.Protocol.DnsOverTls,
        QHostAddress(),
        3,
        parent10)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.type(), QDnsLookup.Type.TXT)
    self.assertAnswer(made.nameserverPort(), 3)
    self.assertAnswer(
        made.nameserverProtocol(), QDnsLookup.Protocol.DnsOverTls)
    made = QDnsLookup(
        QDnsLookup.Type.A,
        'Hello World',
        QDnsLookup.Protocol.DnsOverTls,
        QHostAddress(2))
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.nameserver(), QHostAddress('0.0.0.2'))
    self.assertAnswer(
        made.nameserverProtocol(), QDnsLookup.Protocol.DnsOverTls)
    made = QDnsLookup(
        QDnsLookup.Type.A,
        'Hello World',
        QDnsLookup.Protocol.DnsOverTls,
        QHostAddress(2),
        2)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.nameserver(), QHostAddress('0.0.0.2'))
    self.assertAnswer(made.nameserverPort(), 2)
    self.assertAnswer(
        made.nameserverProtocol(), QDnsLookup.Protocol.DnsOverTls)

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::finished()
    self.assertEmits(one.finished, (), ())
    self.assertEmits(other.finished, (), ())

  def test_name_changed(self) -> None:
    """What 'nameChanged' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::nameChanged(const QString &name)
    self.assertEmits(one.nameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.nameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_type_changed(self) -> None:
    """What 'typeChanged' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::typeChanged(QDnsLookup::Type type)
    self.assertEmits(
        one.typeChanged, (QDnsLookup.Type.A,), (QDnsLookup.Type.A,))
    self.assertEmits(
        other.typeChanged, (QDnsLookup.Type.TXT,), (QDnsLookup.Type.TXT,))

  def test_nameserver_changed(self) -> None:
    """What 'nameserverChanged' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::nameserverChanged(const QHostAddress &nameserver)
    self.assertEmits(
        one.nameserverChanged,
        (QHostAddress(2),),
        (QHostAddress('0.0.0.2'),))
    self.assertEmits(
        other.nameserverChanged, (QHostAddress(),), (QHostAddress(),))

  def test_nameserver_port_changed(self) -> None:
    """What 'nameserverPortChanged' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::nameserverPortChanged(quint16 port)
    self.assertEmits(one.nameserverPortChanged, (2,), (2,))
    self.assertEmits(other.nameserverPortChanged, (3,), (3,))

  def test_nameserver_protocol_changed(self) -> None:
    """What 'nameserverProtocolChanged' answers."""
    one, other = self.one, self.other
    #  void QDnsLookup::nameserverProtocolChanged(QDnsLookup::Protocol
    #      protocol)
    self.assertEmits(
        one.nameserverProtocolChanged,
        (QDnsLookup.Protocol.DnsOverTls,),
        (QDnsLookup.Protocol.DnsOverTls,))
    self.assertEmits(
        other.nameserverProtocolChanged,
        (QDnsLookup.Protocol.DnsOverTls,),
        (QDnsLookup.Protocol.DnsOverTls,))
