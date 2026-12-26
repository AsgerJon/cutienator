"""
TestQSslServer asks each function of QSslServer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QSslConfiguration, QSslServer

from tests.charon_test import CharonTest


class TestQSslServer(CharonTest):
  """The functions of QSslServer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslServer()
    self.other = QSslServer()

  def test_ssl_configuration(self) -> None:
    """What 'sslConfiguration' answers."""
    one, other = self.one, self.other
    #  QSslConfiguration QSslServer::sslConfiguration() const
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

  def test_handshake_timeout(self) -> None:
    """What 'handshakeTimeout' answers."""
    one, other = self.one, self.other
    #  int QSslServer::handshakeTimeout() const
    self.assertAnswer(one.handshakeTimeout(), 5000)
    self.assertAnswer(other.handshakeTimeout(), 5000)

  def test_set_ssl_configuration(self) -> None:
    """What 'setSslConfiguration' answers."""
    one, other = self.one, self.other
    #  void QSslServer::setSslConfiguration(const QSslConfiguration
    #      &sslConfiguration)
    one.setSslConfiguration(QSslConfiguration())
    other.setSslConfiguration(QSslConfiguration())

  def test_set_handshake_timeout(self) -> None:
    """What 'setHandshakeTimeout' answers."""
    one, other = self.one, self.other
    #  void QSslServer::setHandshakeTimeout(int timeout)
    one.setHandshakeTimeout(2)
    self.assertAnswer(one.handshakeTimeout(), 2)
    other.setHandshakeTimeout(3)
    self.assertAnswer(other.handshakeTimeout(), 3)

  def test_made(self) -> None:
    """What a new QSslServer answers."""
    #  QSslServer::QSslServer(QObject *parent)
    parent = QObject()
    made = QSslServer(parent)
    parent2 = QObject()
    made = QSslServer(parent2)
    made = QSslServer()

class TestQSslServerOfQt(TestQSslServer):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
