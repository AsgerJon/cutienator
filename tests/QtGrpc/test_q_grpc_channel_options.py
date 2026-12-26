"""
TestQGrpcChannelOptions asks each function of QGrpcChannelOptions what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayView, QHash
from cutienator.QtGrpc import QGrpcChannelOptions, QGrpcSerializationFormat
from cutienator.QtNetwork import QSslConfiguration

from tests.charon_test import CharonTest


class TestQGrpcChannelOptions(CharonTest):
  """The functions of QGrpcChannelOptions."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGrpcChannelOptions()
    self.other = QGrpcChannelOptions()

  def test_deadline_timeout(self) -> None:
    """What 'deadlineTimeout' answers."""
    one, other = self.one, self.other
    #  std::optional<std::chrono::milliseconds>
    #      QGrpcChannelOptions::deadlineTimeout() const
    one.deadlineTimeout()
    other.deadlineTimeout()

  def test_metadata(self) -> None:
    """What 'metadata' answers."""
    one, other = self.one, self.other
    #  const QHash<QByteArray, QByteArray> &QGrpcChannelOptions::metadata()
    #      const
    self.assertAnswer(one.metadata(), QHash[QByteArray, QByteArray]({}))
    self.assertAnswer(other.metadata(), QHash[QByteArray, QByteArray]({}))

  def test_filter_server_metadata(self) -> None:
    """What 'filterServerMetadata' answers."""
    one, other = self.one, self.other
    #  std::optional<bool> QGrpcChannelOptions::filterServerMetadata() const
    one.filterServerMetadata()
    other.filterServerMetadata()

  def test_maximum_receive_message_size(self) -> None:
    """What 'maximumReceiveMessageSize' answers."""
    one, other = self.one, self.other
    #  std::optional<quint64>
    #      QGrpcChannelOptions::maximumReceiveMessageSize() const
    one.maximumReceiveMessageSize()
    other.maximumReceiveMessageSize()

  def test_request_compression(self) -> None:
    """What 'requestCompression' answers."""
    one, other = self.one, self.other
    #  std::optional<QtGrpc::CompressionAlgorithm>
    #      QGrpcChannelOptions::requestCompression() const
    one.requestCompression()
    other.requestCompression()

  def test_serialization_format(self) -> None:
    """What 'serializationFormat' answers."""
    one, other = self.one, self.other
    #  QGrpcSerializationFormat QGrpcChannelOptions::serializationFormat()
    #      const
    given = one.serializationFormat()
    self.assertIs(type(given), QGrpcSerializationFormat)
    given = other.serializationFormat()
    self.assertIs(type(given), QGrpcSerializationFormat)

  def test_set_deadline_timeout(self) -> None:
    """What 'setDeadlineTimeout' answers."""
    one, other = self.one, self.other
    #  QGrpcChannelOptions
    #      &QGrpcChannelOptions::setDeadlineTimeout(std::chrono::milliseconds
    #      timeout)
    one.setDeadlineTimeout(2)
    self.assertAnswer(one.deadlineTimeout(), 2)
    other.setDeadlineTimeout(3)
    self.assertAnswer(other.deadlineTimeout(), 3)

  def test_set_metadata(self) -> None:
    """What 'setMetadata' answers."""
    one, other = self.one, self.other
    #  QGrpcChannelOptions &QGrpcChannelOptions::setMetadata(const
    #      QHash<QByteArray, QByteArray> &metadata)
    one.setMetadata(
        QHash[QByteArray, QByteArray](
            {
                b'Hello World': QByteArray(b'Hello World'),
                b'abcdefgh': QByteArray(b'abcdefgh')}))
    self.assertAnswer(
        one.metadata(),
        QHash[QByteArray, QByteArray](
            {
                b'Hello World': QByteArray(b'Hello World'),
                b'abcdefgh': QByteArray(b'abcdefgh')}))
    other.setMetadata(
        QHash[QByteArray, QByteArray](
            {
                b'Hello World': QByteArray(b'abcdefgh'),
                b'abcdefgh': QByteArray(b'x=1; y=2')}))
    self.assertAnswer(
        other.metadata(),
        QHash[QByteArray, QByteArray](
            {
                b'Hello World': QByteArray(b'abcdefgh'),
                b'abcdefgh': QByteArray(b'x=1; y=2')}))

  def test_set_filter_server_metadata(self) -> None:
    """What 'setFilterServerMetadata' answers."""
    one, other = self.one, self.other
    #  QGrpcChannelOptions &QGrpcChannelOptions::setFilterServerMetadata(bool
    #      value)
    one.setFilterServerMetadata(True)
    self.assertAnswer(one.filterServerMetadata(), True)
    other.setFilterServerMetadata(False)
    self.assertAnswer(other.filterServerMetadata(), False)

  def test_set_maximum_receive_message_size(self) -> None:
    """What 'setMaximumReceiveMessageSize' answers."""
    one, other = self.one, self.other
    #  QGrpcChannelOptions
    #      &QGrpcChannelOptions::setMaximumReceiveMessageSize(quint64 size)
    one.setMaximumReceiveMessageSize(2)
    self.assertAnswer(one.maximumReceiveMessageSize(), 2)
    other.setMaximumReceiveMessageSize(3)
    self.assertAnswer(other.maximumReceiveMessageSize(), 3)

  def test_set_ssl_configuration(self) -> None:
    """What 'setSslConfiguration' answers."""
    one, other = self.one, self.other
    #  QGrpcChannelOptions &QGrpcChannelOptions::setSslConfiguration(const
    #      QSslConfiguration &sslConfiguration)
    one.setSslConfiguration(QSslConfiguration())
    other.setSslConfiguration(QSslConfiguration())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGrpcChannelOptions &lhs, const
    #      QGrpcChannelOptions &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGrpcChannelOptions(), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGrpcChannelOptions &lhs, const
    #      QGrpcChannelOptions &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGrpcChannelOptions(), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QGrpcChannelOptions &chOpts)
    self.assertAnswer(
        self.debugged(one),
        'QGrpcChannelOptions(acceptedCompressionAlgorithms: QFlags<QtGrpc::'
        'CompressionAlgorithm>(Identity|Deflate|Gzip), deadline: nullopt, m'
        'etadata: QMultiHash(), filterServerMetadata: nullopt, maximumRecei'
        'veMessageSize: nullopt, requestCompression: nullopt, serialization'
        'Format: , sslConfiguration: nullopt) ')
    self.assertAnswer(
        self.debugged(other),
        'QGrpcChannelOptions(acceptedCompressionAlgorithms: QFlags<QtGrpc::'
        'CompressionAlgorithm>(Identity|Deflate|Gzip), deadline: nullopt, m'
        'etadata: QMultiHash(), filterServerMetadata: nullopt, maximumRecei'
        'veMessageSize: nullopt, requestCompression: nullopt, serialization'
        'Format: , sslConfiguration: nullopt) ')

  def test_made(self) -> None:
    """What a new QGrpcChannelOptions answers."""
    one, other = self.one, self.other
    #  QGrpcChannelOptions::QGrpcChannelOptions()
    made = QGrpcChannelOptions()
    #  QGrpcChannelOptions::QGrpcChannelOptions(const QGrpcChannelOptions
    #      &other)
    made = QGrpcChannelOptions(other)
    made = QGrpcChannelOptions(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGrpcChannelOptions::swap(QGrpcChannelOptions &other)
    one.swap(other)
    other.swap(one)

  def test_add_metadata(self) -> None:
    """What 'addMetadata' answers."""
    one, other = self.one, self.other
    #  QGrpcChannelOptions &QGrpcChannelOptions::addMetadata(QByteArrayView
    #      key, QByteArrayView value)
    one.addMetadata(
        QByteArrayView(b'Hello World'), QByteArrayView(b'abcdefgh'))
    self.assertAnswer(
        one.metadata(),
        QHash[QByteArray, QByteArray](
            {b'Hello World': QByteArray(b'abcdefgh')}))
    other.addMetadata(
        QByteArrayView(b'abcdefgh'), QByteArrayView(b'x=1; y=2'))
    self.assertAnswer(
        other.metadata(),
        QHash[QByteArray, QByteArray](
            {b'abcdefgh': QByteArray(b'x=1; y=2')}))
