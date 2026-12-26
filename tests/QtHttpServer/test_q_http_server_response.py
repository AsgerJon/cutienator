"""
TestQHttpServerResponse asks each function of QHttpServerResponse what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QJsonDocument
from cutienator.QtHttpServer import QHttpServerResponder, QHttpServerResponse
from cutienator.QtNetwork import QHttpHeaders

from tests.charon_test import CharonTest


class TestQHttpServerResponse(CharonTest):
  """The functions of QHttpServerResponse."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttpServerResponse(
        QByteArray(b'Hello World'),
        QByteArray(b'abcdefgh'),
        QHttpServerResponder.StatusCode.Continue)
    self.other = QHttpServerResponse(
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QByteArray QHttpServerResponse::data() const
    self.assertAnswer(one.data(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.data(), QByteArray(b''))

  def test_mime_type(self) -> None:
    """What 'mimeType' answers."""
    one, other = self.one, self.other
    #  QByteArray QHttpServerResponse::mimeType() const
    self.assertAnswer(one.mimeType(), QByteArray(b'Hello World'))
    self.assertAnswer(other.mimeType(), QByteArray(b'application/x-empty'))

  def test_status_code(self) -> None:
    """What 'statusCode' answers."""
    one, other = self.one, self.other
    #  StatusCode QHttpServerResponse::statusCode() const
    self.assertAnswer(
        one.statusCode(), QHttpServerResponder.StatusCode.Continue)
    self.assertAnswer(
        other.statusCode(),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)

  def test_headers(self) -> None:
    """What 'headers' answers."""
    one, other = self.one, self.other
    #  QHttpHeaders QHttpServerResponse::headers() const
    given = one.headers()
    self.assertIs(type(given), QHttpHeaders)
    self.assertAnswer(given.size(), 1)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(
        given.toListOfPairs(),
        [(QByteArray(b'content-type'), QByteArray(b'Hello World'))])
    given = other.headers()
    self.assertIs(type(given), QHttpHeaders)
    self.assertAnswer(given.size(), 1)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(
        given.toListOfPairs(),
        [(QByteArray(b'content-type'), QByteArray(b'application/x-empty'))])

  def test_set_headers(self) -> None:
    """What 'setHeaders' answers."""
    one, other = self.one, self.other
    #  void QHttpServerResponse::setHeaders(const QHttpHeaders &newHeaders)
    one.setHeaders(QHttpHeaders())
    self.assertAnswer(one.mimeType(), QByteArray(b'text/html'))
    other.setHeaders(QHttpHeaders())
    self.assertAnswer(other.mimeType(), QByteArray(b'text/html'))

  def test_made(self) -> None:
    """What a new QHttpServerResponse answers."""
    #  QHttpServerResponse::QHttpServerResponse(StatusCode statusCode)
    made = QHttpServerResponse(QHttpServerResponder.StatusCode.Continue)
    self.assertAnswer(made.data(), QByteArray(b''))
    self.assertAnswer(made.mimeType(), QByteArray(b'application/x-empty'))
    made = QHttpServerResponse(
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    self.assertAnswer(made.data(), QByteArray(b''))
    self.assertAnswer(made.mimeType(), QByteArray(b'application/x-empty'))
    self.assertAnswer(
        made.statusCode(),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    #  QHttpServerResponse::QHttpServerResponse(const char *data, StatusCode
    #      status)
    made = QHttpServerResponse(
        'Hello World', QHttpServerResponder.StatusCode.Continue)
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    self.assertAnswer(made.mimeType(), QByteArray(b'text/plain'))
    made = QHttpServerResponse(
        'abcdefgh',
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    self.assertAnswer(made.mimeType(), QByteArray(b'text/plain'))
    self.assertAnswer(
        made.statusCode(),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    made = QHttpServerResponse('Hello World')
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    self.assertAnswer(made.mimeType(), QByteArray(b'text/plain'))
    self.assertAnswer(made.statusCode(), QHttpServerResponder.StatusCode.Ok)
    #  QHttpServerResponse::QHttpServerResponse(const QByteArray &data,
    #      StatusCode status)
    made = QHttpServerResponse(
        QByteArray(b'Hello World'), QHttpServerResponder.StatusCode.Continue)
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    self.assertAnswer(made.mimeType(), QByteArray(b'text/plain'))
    made = QHttpServerResponse(
        QByteArray(b'abcdefgh'),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    self.assertAnswer(made.mimeType(), QByteArray(b'text/plain'))
    self.assertAnswer(
        made.statusCode(),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    made = QHttpServerResponse(QByteArray(b'Hello World'))
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    self.assertAnswer(made.mimeType(), QByteArray(b'text/plain'))
    self.assertAnswer(made.statusCode(), QHttpServerResponder.StatusCode.Ok)
    #  QHttpServerResponse::QHttpServerResponse(const QJsonObject &data,
    #      StatusCode status)
    made = QHttpServerResponse(
        QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object(),
        QHttpServerResponder.StatusCode.Continue)
    self.assertAnswer(made.data(), QByteArray(b'{"abcdefgh":1,"b":"c"}'))
    self.assertAnswer(made.mimeType(), QByteArray(b'application/json'))
    made = QHttpServerResponse(
        QJsonDocument.fromJson(b'{"Hello World": [1], "d": 2.5}').object(),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    self.assertAnswer(
        made.data(), QByteArray(b'{"Hello World":[1],"d":2.5}'))
    self.assertAnswer(made.mimeType(), QByteArray(b'application/json'))
    self.assertAnswer(
        made.statusCode(),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    made = QHttpServerResponse(
        QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object())
    self.assertAnswer(made.data(), QByteArray(b'{"abcdefgh":1,"b":"c"}'))
    self.assertAnswer(made.mimeType(), QByteArray(b'application/json'))
    self.assertAnswer(made.statusCode(), QHttpServerResponder.StatusCode.Ok)
    #  QHttpServerResponse::QHttpServerResponse(const QJsonArray &data,
    #      StatusCode status)
    made = QHttpServerResponse(
        QJsonDocument.fromJson(b'[1, "b", true, 4, 5, 6, 7, 8]').array(),
        QHttpServerResponder.StatusCode.Continue)
    self.assertAnswer(made.data(), QByteArray(b'[1,"b",true,4,5,6,7,8]'))
    self.assertAnswer(made.mimeType(), QByteArray(b'application/json'))
    made = QHttpServerResponse(
        QJsonDocument.fromJson(b'[8, 7, 6, 5, "d", 3, 2, 1]').array(),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    self.assertAnswer(made.data(), QByteArray(b'[8,7,6,5,"d",3,2,1]'))
    self.assertAnswer(made.mimeType(), QByteArray(b'application/json'))
    self.assertAnswer(
        made.statusCode(),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    made = QHttpServerResponse(
        QJsonDocument.fromJson(b'[1, "b", true, 4, 5, 6, 7, 8]').array())
    self.assertAnswer(made.data(), QByteArray(b'[1,"b",true,4,5,6,7,8]'))
    self.assertAnswer(made.mimeType(), QByteArray(b'application/json'))
    self.assertAnswer(made.statusCode(), QHttpServerResponder.StatusCode.Ok)
    #  QHttpServerResponse::QHttpServerResponse(const QByteArray &mimeType,
    #      const QByteArray &data, StatusCode status)
    made = QHttpServerResponse(
        QByteArray(b'Hello World'),
        QByteArray(b'abcdefgh'),
        QHttpServerResponder.StatusCode.Continue)
    made = QHttpServerResponse(
        QByteArray(b'abcdefgh'),
        QByteArray(b'x=1; y=2'),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    self.assertAnswer(made.data(), QByteArray(b'x=1; y=2'))
    self.assertAnswer(made.mimeType(), QByteArray(b'abcdefgh'))
    self.assertAnswer(
        made.statusCode(),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    made = QHttpServerResponse(
        QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.statusCode(), QHttpServerResponder.StatusCode.Ok)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHttpServerResponse::swap(QHttpServerResponse &other)
    one.swap(other)
    self.assertAnswer(one.data(), QByteArray(b''))
    self.assertAnswer(one.mimeType(), QByteArray(b'application/x-empty'))
    self.assertAnswer(
        one.statusCode(),
        QHttpServerResponder.StatusCode.NetworkConnectTimeoutError)
    other.swap(one)

  def test_from_file(self) -> None:
    """What 'fromFile' answers."""
    #  QHttpServerResponse QHttpServerResponse::fromFile(const QString
    #      &fileName)
    given = QHttpServerResponse.fromFile('Hello World')
    self.assertIs(type(given), QHttpServerResponse)
    self.assertAnswer(given.data(), QByteArray(b''))
    self.assertAnswer(given.mimeType(), QByteArray(b'application/x-empty'))
    self.assertAnswer(
        given.statusCode(), QHttpServerResponder.StatusCode.NotFound)
    given = QHttpServerResponse.fromFile('abcdefgh')
    self.assertIs(type(given), QHttpServerResponse)
    self.assertAnswer(given.data(), QByteArray(b''))
    self.assertAnswer(given.mimeType(), QByteArray(b'application/x-empty'))
    self.assertAnswer(
        given.statusCode(), QHttpServerResponder.StatusCode.NotFound)
