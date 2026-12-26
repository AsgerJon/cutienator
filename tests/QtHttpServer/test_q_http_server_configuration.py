"""
TestQHttpServerConfiguration asks each function of QHttpServerConfiguration
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtHttpServer import QHttpServerConfiguration

from tests.charon_test import CharonTest


class TestQHttpServerConfiguration(CharonTest):
  """The functions of QHttpServerConfiguration."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttpServerConfiguration()
    self.other = QHttpServerConfiguration()

  def test_rate_limit_per_second(self) -> None:
    """What 'rateLimitPerSecond' answers."""
    one, other = self.one, self.other
    #  quint32 QHttpServerConfiguration::rateLimitPerSecond() const
    self.assertAnswer(one.rateLimitPerSecond(), 0)
    self.assertAnswer(other.rateLimitPerSecond(), 0)

  def test_maximum_connections_per_host(self) -> None:
    """What 'maximumConnectionsPerHost' answers."""
    one, other = self.one, self.other
    #  quint32 QHttpServerConfiguration::maximumConnectionsPerHost() const
    self.assertAnswer(one.maximumConnectionsPerHost(), 0)
    self.assertAnswer(other.maximumConnectionsPerHost(), 0)

  def test_maximum_connections(self) -> None:
    """What 'maximumConnections' answers."""
    one, other = self.one, self.other
    #  quint32 QHttpServerConfiguration::maximumConnections() const
    self.assertAnswer(one.maximumConnections(), 0)
    self.assertAnswer(other.maximumConnections(), 0)

  def test_keep_alive_timeout(self) -> None:
    """What 'keepAliveTimeout' answers."""
    one, other = self.one, self.other
    #  std::chrono::seconds QHttpServerConfiguration::keepAliveTimeout()
    #      const
    self.assertAnswer(one.keepAliveTimeout(), 15)
    self.assertAnswer(other.keepAliveTimeout(), 15)

  def test_maximum_url_size(self) -> None:
    """What 'maximumUrlSize' answers."""
    one, other = self.one, self.other
    #  qint64 QHttpServerConfiguration::maximumUrlSize() const
    self.assertAnswer(one.maximumUrlSize(), 65536)
    self.assertAnswer(other.maximumUrlSize(), 65536)

  def test_maximum_total_header_size(self) -> None:
    """What 'maximumTotalHeaderSize' answers."""
    one, other = self.one, self.other
    #  qint64 QHttpServerConfiguration::maximumTotalHeaderSize() const
    self.assertAnswer(one.maximumTotalHeaderSize(), 65536)
    self.assertAnswer(other.maximumTotalHeaderSize(), 65536)

  def test_maximum_header_field_size(self) -> None:
    """What 'maximumHeaderFieldSize' answers."""
    one, other = self.one, self.other
    #  qint64 QHttpServerConfiguration::maximumHeaderFieldSize() const
    self.assertAnswer(one.maximumHeaderFieldSize(), 49152)
    self.assertAnswer(other.maximumHeaderFieldSize(), 49152)

  def test_maximum_header_field_count(self) -> None:
    """What 'maximumHeaderFieldCount' answers."""
    one, other = self.one, self.other
    #  qint64 QHttpServerConfiguration::maximumHeaderFieldCount() const
    self.assertAnswer(one.maximumHeaderFieldCount(), 128)
    self.assertAnswer(other.maximumHeaderFieldCount(), 128)

  def test_maximum_body_size(self) -> None:
    """What 'maximumBodySize' answers."""
    one, other = self.one, self.other
    #  qint64 QHttpServerConfiguration::maximumBodySize() const
    self.assertAnswer(one.maximumBodySize(), 33554432)
    self.assertAnswer(other.maximumBodySize(), 33554432)

  def test_set_rate_limit_per_second(self) -> None:
    """What 'setRateLimitPerSecond' answers."""
    one, other = self.one, self.other
    #  void QHttpServerConfiguration::setRateLimitPerSecond(quint32
    #      maxRequests)
    one.setRateLimitPerSecond(2)
    self.assertAnswer(one.rateLimitPerSecond(), 2)
    other.setRateLimitPerSecond(3)
    self.assertAnswer(other.rateLimitPerSecond(), 3)

  def test_set_maximum_connections_per_host(self) -> None:
    """What 'setMaximumConnectionsPerHost' answers."""
    one, other = self.one, self.other
    #  void QHttpServerConfiguration::setMaximumConnectionsPerHost(quint32
    #      maxPerHost)
    one.setMaximumConnectionsPerHost(2)
    self.assertAnswer(one.maximumConnectionsPerHost(), 2)
    other.setMaximumConnectionsPerHost(3)
    self.assertAnswer(other.maximumConnectionsPerHost(), 3)

  def test_set_maximum_connections(self) -> None:
    """What 'setMaximumConnections' answers."""
    one, other = self.one, self.other
    #  void QHttpServerConfiguration::setMaximumConnections(quint32
    #      maxConnections)
    one.setMaximumConnections(2)
    self.assertAnswer(one.maximumConnections(), 2)
    other.setMaximumConnections(3)
    self.assertAnswer(other.maximumConnections(), 3)

  def test_set_keep_alive_timeout(self) -> None:
    """What 'setKeepAliveTimeout' answers."""
    one, other = self.one, self.other
    #  void
    #      QHttpServerConfiguration::setKeepAliveTimeout(std::chrono::seconds
    #      timeout)
    one.setKeepAliveTimeout(2)
    self.assertAnswer(one.keepAliveTimeout(), 2)
    other.setKeepAliveTimeout(3)
    self.assertAnswer(other.keepAliveTimeout(), 3)

  def test_set_maximum_url_size(self) -> None:
    """What 'setMaximumUrlSize' answers."""
    one, other = self.one, self.other
    #  void QHttpServerConfiguration::setMaximumUrlSize(qint64 maxUrlSize)
    one.setMaximumUrlSize(2)
    self.assertAnswer(one.maximumUrlSize(), 2)
    other.setMaximumUrlSize(3)
    self.assertAnswer(other.maximumUrlSize(), 3)

  def test_set_maximum_total_header_size(self) -> None:
    """What 'setMaximumTotalHeaderSize' answers."""
    one, other = self.one, self.other
    #  void QHttpServerConfiguration::setMaximumTotalHeaderSize(qint64
    #      maxTotalHeadersSize)
    one.setMaximumTotalHeaderSize(2)
    self.assertAnswer(one.maximumTotalHeaderSize(), 2)
    other.setMaximumTotalHeaderSize(3)
    self.assertAnswer(other.maximumTotalHeaderSize(), 3)

  def test_set_maximum_header_field_size(self) -> None:
    """What 'setMaximumHeaderFieldSize' answers."""
    one, other = self.one, self.other
    #  void QHttpServerConfiguration::setMaximumHeaderFieldSize(qint64
    #      maxSingleHeaderSize)
    one.setMaximumHeaderFieldSize(2)
    self.assertAnswer(one.maximumHeaderFieldSize(), 2)
    other.setMaximumHeaderFieldSize(3)
    self.assertAnswer(other.maximumHeaderFieldSize(), 3)

  def test_set_maximum_header_field_count(self) -> None:
    """What 'setMaximumHeaderFieldCount' answers."""
    one, other = self.one, self.other
    #  void QHttpServerConfiguration::setMaximumHeaderFieldCount(qint64
    #      maxNumberOfHeaders)
    one.setMaximumHeaderFieldCount(2)
    self.assertAnswer(one.maximumHeaderFieldCount(), 2)
    other.setMaximumHeaderFieldCount(3)
    self.assertAnswer(other.maximumHeaderFieldCount(), 3)

  def test_set_maximum_body_size(self) -> None:
    """What 'setMaximumBodySize' answers."""
    one, other = self.one, self.other
    #  void QHttpServerConfiguration::setMaximumBodySize(qint64 maxBodySize)
    one.setMaximumBodySize(2)
    self.assertAnswer(one.maximumBodySize(), 2)
    other.setMaximumBodySize(3)
    self.assertAnswer(other.maximumBodySize(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QHttpServerConfiguration &lhs, const
    #      QHttpServerConfiguration &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QHttpServerConfiguration(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QHttpServerConfiguration &lhs, const
    #      QHttpServerConfiguration &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QHttpServerConfiguration(), False)

  def test_made(self) -> None:
    """What a new QHttpServerConfiguration answers."""
    one, other = self.one, self.other
    #  QHttpServerConfiguration::QHttpServerConfiguration()
    made = QHttpServerConfiguration()
    #  QHttpServerConfiguration::QHttpServerConfiguration(const
    #      QHttpServerConfiguration &other)
    made = QHttpServerConfiguration(other)
    made = QHttpServerConfiguration(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHttpServerConfiguration::swap(QHttpServerConfiguration &other)
    one.swap(other)
    other.swap(one)
