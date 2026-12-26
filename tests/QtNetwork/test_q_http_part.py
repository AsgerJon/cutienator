"""
TestQHttpPart asks each function of QHttpPart what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QVariant
from cutienator.QtNetwork import QHttpPart, QNetworkRequest

from tests.charon_test import CharonTest


class TestQHttpPart(CharonTest):
  """The functions of QHttpPart."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttpPart()
    self.other = QHttpPart()

  def test_set_header(self) -> None:
    """What 'setHeader' answers."""
    one, other = self.one, self.other
    #  void QHttpPart::setHeader(QNetworkRequest::KnownHeaders header, const
    #      QVariant &value)
    one.setHeader(
        QNetworkRequest.KnownHeaders.ContentLengthHeader, QVariant(5))
    other.setHeader(
        QNetworkRequest.KnownHeaders.IfNoneMatchHeader, QVariant('12'))

  def test_set_raw_header(self) -> None:
    """What 'setRawHeader' answers."""
    one, other = self.one, self.other
    #  void QHttpPart::setRawHeader(const QByteArray &headerName, const
    #      QByteArray &headerValue)
    one.setRawHeader(QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))
    other.setRawHeader(QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2'))

  def test_set_body(self) -> None:
    """What 'setBody' answers."""
    one, other = self.one, self.other
    #  void QHttpPart::setBody(const QByteArray &body)
    one.setBody(QByteArray(b'Hello World'))
    other.setBody(QByteArray(b'abcdefgh'))

  def test_set_body_device(self) -> None:
    """What 'setBodyDevice' answers."""
    one, other = self.one, self.other
    #  void QHttpPart::setBodyDevice(QIODevice *device)
    device = QBuffer()
    one.setBodyDevice(device)
    device2 = QBuffer()
    other.setBodyDevice(device2)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QHttpPart::operator==(const QHttpPart &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QHttpPart(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QHttpPart::operator!=(const QHttpPart &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QHttpPart(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QHttpPart &httpPart)
    self.assertAnswer(
        self.debugged(one),
        'QHttpPart(headers = [QHash()], http headers = [QHttpHeaders()], si'
        'ze of body = 0 bytes) ')
    self.assertAnswer(
        self.debugged(other),
        'QHttpPart(headers = [QHash()], http headers = [QHttpHeaders()], si'
        'ze of body = 0 bytes) ')

  def test_made(self) -> None:
    """What a new QHttpPart answers."""
    one, other = self.one, self.other
    #  QHttpPart::QHttpPart()
    made = QHttpPart()
    #  QHttpPart::QHttpPart(const QHttpPart &other)
    made = QHttpPart(other)
    made = QHttpPart(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHttpPart::swap(QHttpPart &other)
    one.swap(other)
    other.swap(one)
