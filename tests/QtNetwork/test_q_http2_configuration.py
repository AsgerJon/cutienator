"""
TestQHttp2Configuration asks each function of QHttp2Configuration what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QHttp2Configuration

from tests.charon_test import CharonTest


class TestQHttp2Configuration(CharonTest):
  """The functions of QHttp2Configuration."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttp2Configuration()
    self.other = QHttp2Configuration()

  def test_server_push_enabled(self) -> None:
    """What 'serverPushEnabled' answers."""
    one, other = self.one, self.other
    #  bool QHttp2Configuration::serverPushEnabled() const
    self.assertAnswer(one.serverPushEnabled(), False)
    self.assertAnswer(other.serverPushEnabled(), False)

  def test_huffman_compression_enabled(self) -> None:
    """What 'huffmanCompressionEnabled' answers."""
    one, other = self.one, self.other
    #  bool QHttp2Configuration::huffmanCompressionEnabled() const
    self.assertAnswer(one.huffmanCompressionEnabled(), True)
    self.assertAnswer(other.huffmanCompressionEnabled(), True)

  def test_session_receive_window_size(self) -> None:
    """What 'sessionReceiveWindowSize' answers."""
    one, other = self.one, self.other
    #  unsigned int QHttp2Configuration::sessionReceiveWindowSize() const
    self.assertAnswer(one.sessionReceiveWindowSize(), 65535)
    self.assertAnswer(other.sessionReceiveWindowSize(), 65535)

  def test_stream_receive_window_size(self) -> None:
    """What 'streamReceiveWindowSize' answers."""
    one, other = self.one, self.other
    #  unsigned int QHttp2Configuration::streamReceiveWindowSize() const
    self.assertAnswer(one.streamReceiveWindowSize(), 65535)
    self.assertAnswer(other.streamReceiveWindowSize(), 65535)

  def test_max_frame_size(self) -> None:
    """What 'maxFrameSize' answers."""
    one, other = self.one, self.other
    #  unsigned int QHttp2Configuration::maxFrameSize() const
    self.assertAnswer(one.maxFrameSize(), 16384)
    self.assertAnswer(other.maxFrameSize(), 16384)

  def test_max_concurrent_streams(self) -> None:
    """What 'maxConcurrentStreams' answers."""
    one, other = self.one, self.other
    #  unsigned int QHttp2Configuration::maxConcurrentStreams() const
    self.assertAnswer(one.maxConcurrentStreams(), 100)
    self.assertAnswer(other.maxConcurrentStreams(), 100)

  def test_set_server_push_enabled(self) -> None:
    """What 'setServerPushEnabled' answers."""
    one, other = self.one, self.other
    #  void QHttp2Configuration::setServerPushEnabled(bool enable)
    one.setServerPushEnabled(True)
    self.assertAnswer(one.serverPushEnabled(), True)
    other.setServerPushEnabled(False)

  def test_set_huffman_compression_enabled(self) -> None:
    """What 'setHuffmanCompressionEnabled' answers."""
    one, other = self.one, self.other
    #  void QHttp2Configuration::setHuffmanCompressionEnabled(bool enable)
    one.setHuffmanCompressionEnabled(True)
    other.setHuffmanCompressionEnabled(False)
    self.assertAnswer(other.huffmanCompressionEnabled(), False)

  def test_set_session_receive_window_size(self) -> None:
    """What 'setSessionReceiveWindowSize' answers."""
    one, other = self.one, self.other
    #  bool QHttp2Configuration::setSessionReceiveWindowSize(unsigned int
    #      size)
    self.assertAnswer(one.setSessionReceiveWindowSize(2), True)
    self.assertAnswer(one.sessionReceiveWindowSize(), 2)
    self.assertAnswer(other.setSessionReceiveWindowSize(3), True)
    self.assertAnswer(other.sessionReceiveWindowSize(), 3)
    self.assertAnswer(one.setSessionReceiveWindowSize(5), True)
    self.assertAnswer(one.sessionReceiveWindowSize(), 5)
    self.assertAnswer(other.setSessionReceiveWindowSize(7), True)
    self.assertAnswer(other.sessionReceiveWindowSize(), 7)

  def test_set_stream_receive_window_size(self) -> None:
    """What 'setStreamReceiveWindowSize' answers."""
    one, other = self.one, self.other
    #  bool QHttp2Configuration::setStreamReceiveWindowSize(unsigned int
    #      size)
    self.assertAnswer(one.setStreamReceiveWindowSize(2), True)
    self.assertAnswer(one.streamReceiveWindowSize(), 2)
    self.assertAnswer(other.setStreamReceiveWindowSize(3), True)
    self.assertAnswer(other.streamReceiveWindowSize(), 3)
    self.assertAnswer(one.setStreamReceiveWindowSize(5), True)
    self.assertAnswer(one.streamReceiveWindowSize(), 5)
    self.assertAnswer(other.setStreamReceiveWindowSize(7), True)
    self.assertAnswer(other.streamReceiveWindowSize(), 7)

  def test_set_max_frame_size(self) -> None:
    """What 'setMaxFrameSize' answers."""
    one, other = self.one, self.other
    #  bool QHttp2Configuration::setMaxFrameSize(unsigned int size)
    self.assertAnswer(one.setMaxFrameSize(2), False)
    self.assertAnswer(other.setMaxFrameSize(3), False)
    self.assertAnswer(one.setMaxFrameSize(5), False)
    self.assertAnswer(other.setMaxFrameSize(7), False)

  def test_set_max_concurrent_streams(self) -> None:
    """What 'setMaxConcurrentStreams' answers."""
    one, other = self.one, self.other
    #  void QHttp2Configuration::setMaxConcurrentStreams(unsigned int value)
    one.setMaxConcurrentStreams(2)
    self.assertAnswer(one.maxConcurrentStreams(), 2)
    other.setMaxConcurrentStreams(3)
    self.assertAnswer(other.maxConcurrentStreams(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QHttp2Configuration &lhs, const
    #      QHttp2Configuration &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QHttp2Configuration(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QHttp2Configuration &lhs, const
    #      QHttp2Configuration &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QHttp2Configuration(), False)

  def test_made(self) -> None:
    """What a new QHttp2Configuration answers."""
    one, other = self.one, self.other
    #  QHttp2Configuration::QHttp2Configuration()
    made = QHttp2Configuration()
    #  QHttp2Configuration::QHttp2Configuration(const QHttp2Configuration
    #      &other)
    made = QHttp2Configuration(other)
    made = QHttp2Configuration(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHttp2Configuration::swap(QHttp2Configuration &other)
    one.swap(other)
    other.swap(one)
