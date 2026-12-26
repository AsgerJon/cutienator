"""
TestQCoapRequest asks each function of QCoapRequest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCoap import QCoapMessage, QCoapRequest
from cutienator.QtCore import QUrl

from tests.charon_test import CharonTest


class TestQCoapRequest(CharonTest):
  """The functions of QCoapRequest."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCoapRequest(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QCoapMessage.Type.NonConfirmable,
        QUrl('file:///home/me/notes.txt'))
    self.other = QCoapRequest()

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QCoapRequest::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_proxy_url(self) -> None:
    """What 'proxyUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QCoapRequest::proxyUrl() const
    self.assertAnswer(one.proxyUrl(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.proxyUrl(), QUrl())

  def test_is_observe(self) -> None:
    """What 'isObserve' answers."""
    one, other = self.one, self.other
    #  bool QCoapRequest::isObserve() const
    self.assertAnswer(one.isObserve(), False)
    self.assertAnswer(other.isObserve(), False)

  def test_set_url(self) -> None:
    """What 'setUrl' answers."""
    one, other = self.one, self.other
    #  void QCoapRequest::setUrl(const QUrl &url)
    one.setUrl(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setUrl(QUrl('file:///home/me/notes.txt'))

  def test_set_proxy_url(self) -> None:
    """What 'setProxyUrl' answers."""
    one, other = self.one, self.other
    #  void QCoapRequest::setProxyUrl(const QUrl &proxyUrl)
    one.setProxyUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.proxyUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setProxyUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.proxyUrl(), QUrl('file:///home/me/notes.txt'))

  def test_made(self) -> None:
    """What a new QCoapRequest answers."""
    one, other = self.one, self.other
    #  QCoapRequest::QCoapRequest(const QUrl &url, Type type, const QUrl
    #      &proxyUrl)
    made = QCoapRequest(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QCoapMessage.Type.NonConfirmable,
        QUrl('file:///home/me/notes.txt'))
    made = QCoapRequest(
        QUrl('file:///home/me/notes.txt'),
        QCoapMessage.Type.Reset,
        QUrl('http://example.com/'))
    self.assertAnswer(made.proxyUrl(), QUrl('http://example.com/'))
    self.assertAnswer(made.type(), QCoapMessage.Type.Reset)
    made = QCoapRequest()
    self.assertAnswer(made.proxyUrl(), QUrl())
    made = QCoapRequest(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(made.proxyUrl(), QUrl())
    made = QCoapRequest(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QCoapMessage.Type.NonConfirmable)
    self.assertAnswer(made.proxyUrl(), QUrl())
    #  QCoapRequest::QCoapRequest(const char *url, Type type)
    made = QCoapRequest('Hello World', QCoapMessage.Type.NonConfirmable)
    self.assertAnswer(made.url(), QUrl('Hello%20World'))
    self.assertAnswer(made.proxyUrl(), QUrl())
    made = QCoapRequest('abcdefgh', QCoapMessage.Type.Reset)
    self.assertAnswer(made.url(), QUrl('abcdefgh'))
    self.assertAnswer(made.proxyUrl(), QUrl())
    self.assertAnswer(made.type(), QCoapMessage.Type.Reset)
    made = QCoapRequest('Hello World')
    self.assertAnswer(made.url(), QUrl('Hello%20World'))
    self.assertAnswer(made.proxyUrl(), QUrl())
    #  QCoapRequest::QCoapRequest(const QCoapRequest &other)
    made = QCoapRequest(other)
    self.assertAnswer(made.proxyUrl(), QUrl())
    made = QCoapRequest(one)

  def test_enable_observe(self) -> None:
    """What 'enableObserve' answers."""
    one, other = self.one, self.other
    #  void QCoapRequest::enableObserve()
    one.enableObserve()
    self.assertAnswer(one.isObserve(), True)
    self.assertEqual(len(one.options()), 1)
    self.assertAnswer(one.optionCount(), 1)
    other.enableObserve()
    self.assertAnswer(other.isObserve(), True)
    self.assertEqual(len(other.options()), 1)
    self.assertAnswer(other.optionCount(), 1)
