"""
TestQWebEngineHttpRequest asks each function of QWebEngineHttpRequest what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QMap, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineHttpRequest

from tests.charon_test import CharonTest


class TestQWebEngineHttpRequest(CharonTest):
  """The functions of QWebEngineHttpRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineHttpRequest(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QWebEngineHttpRequest.Method.Post)
    self.other = QWebEngineHttpRequest()

  def test_post_request(self) -> None:
    """What 'postRequest' answers."""
    #  QWebEngineHttpRequest QWebEngineHttpRequest::postRequest(const QUrl
    #      &url, const QMap<QString, QString> &postData)
    given = QWebEngineHttpRequest.postRequest(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QMap[str, str](
            {'Hello World': 'Hello World', 'abcdefgh': 'abcdefgh'}))
    self.assertIs(type(given), QWebEngineHttpRequest)
    self.assertAnswer(given.method(), QWebEngineHttpRequest.Method.Post)
    self.assertAnswer(
        given.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        given.postData(),
        QByteArray(b'Hello%20World=Hello%20World&abcdefgh=abcdefgh'))
    self.assertAnswer(
        given.headers(), QList[QByteArray]([QByteArray(b'Content-Type')]))
    given = QWebEngineHttpRequest.postRequest(
        QUrl('file:///home/me/notes.txt'),
        QMap[str, str]({'Hello World': 'abcdefgh', 'abcdefgh': 'x=1; y=2'}))
    self.assertIs(type(given), QWebEngineHttpRequest)
    self.assertAnswer(given.method(), QWebEngineHttpRequest.Method.Post)
    self.assertAnswer(given.url(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        given.postData(),
        QByteArray(b'Hello%20World=abcdefgh&abcdefgh=x%3D1%3B%20y%3D2'))
    self.assertAnswer(
        given.headers(), QList[QByteArray]([QByteArray(b'Content-Type')]))

  def test_method(self) -> None:
    """What 'method' answers."""
    one, other = self.one, self.other
    #  Method QWebEngineHttpRequest::method() const
    self.assertAnswer(one.method(), QWebEngineHttpRequest.Method.Post)
    self.assertAnswer(other.method(), QWebEngineHttpRequest.Method.Get)

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineHttpRequest::url() const
    self.assertAnswer(
        one.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(other.url(), QUrl())

  def test_post_data(self) -> None:
    """What 'postData' answers."""
    one, other = self.one, self.other
    #  QByteArray QWebEngineHttpRequest::postData() const
    self.assertAnswer(one.postData(), QByteArray(b''))
    self.assertAnswer(other.postData(), QByteArray(b''))

  def test_has_header(self) -> None:
    """What 'hasHeader' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineHttpRequest::hasHeader(const QByteArray &headerName)
    #      const
    self.assertAnswer(one.hasHeader(QByteArray(b'Hello World')), False)
    self.assertAnswer(other.hasHeader(QByteArray(b'abcdefgh')), False)
    self.assertAnswer(one.hasHeader(QByteArray(b'x=1; y=2')), False)
    self.assertAnswer(other.hasHeader(QByteArray(b'Hello World')), False)

  def test_headers(self) -> None:
    """What 'headers' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QWebEngineHttpRequest::headers() const
    self.assertAnswer(one.headers(), QList[QByteArray]([]))
    self.assertAnswer(other.headers(), QList[QByteArray]([]))

  def test_header(self) -> None:
    """What 'header' answers."""
    one, other = self.one, self.other
    #  QByteArray QWebEngineHttpRequest::header(const QByteArray &headerName)
    #      const
    self.assertAnswer(
        one.header(QByteArray(b'Hello World')), QByteArray(b''))
    self.assertAnswer(other.header(QByteArray(b'abcdefgh')), QByteArray(b''))

  def test_set_method(self) -> None:
    """What 'setMethod' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHttpRequest::setMethod(QWebEngineHttpRequest::Method
    #      method)
    one.setMethod(QWebEngineHttpRequest.Method.Post)
    other.setMethod(QWebEngineHttpRequest.Method.Post)
    self.assertAnswer(other.method(), QWebEngineHttpRequest.Method.Post)

  def test_set_url(self) -> None:
    """What 'setUrl' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHttpRequest::setUrl(const QUrl &url)
    one.setUrl(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.url(), QUrl('file:///home/me/notes.txt'))

  def test_set_post_data(self) -> None:
    """What 'setPostData' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHttpRequest::setPostData(const QByteArray &postData)
    one.setPostData(QByteArray(b'Hello World'))
    self.assertAnswer(one.postData(), QByteArray(b'Hello World'))
    other.setPostData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.postData(), QByteArray(b'abcdefgh'))

  def test_set_header(self) -> None:
    """What 'setHeader' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHttpRequest::setHeader(const QByteArray &headerName,
    #      const QByteArray &value)
    one.setHeader(QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))
    self.assertAnswer(
        one.headers(), QList[QByteArray]([QByteArray(b'Hello World')]))
    other.setHeader(QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2'))
    self.assertAnswer(
        other.headers(), QList[QByteArray]([QByteArray(b'abcdefgh')]))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineHttpRequest::operator==(const QWebEngineHttpRequest
    #      &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QWebEngineHttpRequest(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QWebEngineHttpRequest.Method.Post),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineHttpRequest::operator!=(const QWebEngineHttpRequest
    #      &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QWebEngineHttpRequest(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QWebEngineHttpRequest.Method.Post),
        True)

  def test_made(self) -> None:
    """What a new QWebEngineHttpRequest answers."""
    one, other = self.one, self.other
    #  QWebEngineHttpRequest::QWebEngineHttpRequest(const QUrl &url, const
    #      QWebEngineHttpRequest::Method &method)
    made = QWebEngineHttpRequest(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QWebEngineHttpRequest.Method.Post)
    made = QWebEngineHttpRequest(
        QUrl('file:///home/me/notes.txt'), QWebEngineHttpRequest.Method.Post)
    self.assertAnswer(made.url(), QUrl('file:///home/me/notes.txt'))
    made = QWebEngineHttpRequest()
    self.assertAnswer(made.method(), QWebEngineHttpRequest.Method.Get)
    self.assertAnswer(made.url(), QUrl())
    made = QWebEngineHttpRequest(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(made.method(), QWebEngineHttpRequest.Method.Get)
    #  QWebEngineHttpRequest::QWebEngineHttpRequest(const
    #      QWebEngineHttpRequest &other)
    made = QWebEngineHttpRequest(other)
    self.assertAnswer(made.method(), QWebEngineHttpRequest.Method.Get)
    self.assertAnswer(made.url(), QUrl())
    made = QWebEngineHttpRequest(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHttpRequest::swap(QWebEngineHttpRequest &other)
    one.swap(other)
    self.assertAnswer(one.method(), QWebEngineHttpRequest.Method.Get)
    self.assertAnswer(one.url(), QUrl())
    other.swap(one)

  def test_unset_header(self) -> None:
    """What 'unsetHeader' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHttpRequest::unsetHeader(const QByteArray &headerName)
    one.unsetHeader(QByteArray(b'Hello World'))
    other.unsetHeader(QByteArray(b'abcdefgh'))
