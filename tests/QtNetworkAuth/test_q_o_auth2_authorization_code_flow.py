"""
TestQOAuth2AuthorizationCodeFlow asks each function of
QOAuth2AuthorizationCodeFlow what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtNetworkAuth import QOAuth2AuthorizationCodeFlow

from tests.charon_test import CharonTest


class TestQOAuth2AuthorizationCodeFlow(CharonTest):
  """The functions of QOAuth2AuthorizationCodeFlow."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOAuth2AuthorizationCodeFlow()
    self.other = QOAuth2AuthorizationCodeFlow()

  def test_access_token_url(self) -> None:
    """What 'accessTokenUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QOAuth2AuthorizationCodeFlow::accessTokenUrl() const
    self.assertAnswer(one.accessTokenUrl(), QUrl())
    self.assertAnswer(other.accessTokenUrl(), QUrl())

  def test_pkce_method(self) -> None:
    """What 'pkceMethod' answers."""
    one, other = self.one, self.other
    #  PkceMethod QOAuth2AuthorizationCodeFlow::pkceMethod() const
    self.assertAnswer(
        one.pkceMethod(), QOAuth2AuthorizationCodeFlow.PkceMethod.S256)
    self.assertAnswer(
        other.pkceMethod(), QOAuth2AuthorizationCodeFlow.PkceMethod.S256)

  def test_set_access_token_url(self) -> None:
    """What 'setAccessTokenUrl' answers."""
    one, other = self.one, self.other
    #  void QOAuth2AuthorizationCodeFlow::setAccessTokenUrl(const QUrl
    #      &accessTokenUrl)
    one.setAccessTokenUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.accessTokenUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setAccessTokenUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.accessTokenUrl(), QUrl('file:///home/me/notes.txt'))

  def test_set_pkce_method(self) -> None:
    """What 'setPkceMethod' answers."""
    one, other = self.one, self.other
    #  void QOAuth2AuthorizationCodeFlow::setPkceMethod(PkceMethod method,
    #      qsizetype length)
    one.setPkceMethod(QOAuth2AuthorizationCodeFlow.PkceMethod.Plain, 2)
    other.setPkceMethod(QOAuth2AuthorizationCodeFlow.PkceMethod.NULL, 3)
    one.setPkceMethod(QOAuth2AuthorizationCodeFlow.PkceMethod.Plain)
    self.assertAnswer(
        one.pkceMethod(), QOAuth2AuthorizationCodeFlow.PkceMethod.Plain)

  def test_made(self) -> None:
    """What a new QOAuth2AuthorizationCodeFlow answers."""
    #  QOAuth2AuthorizationCodeFlow::QOAuth2AuthorizationCodeFlow(QObject
    #      *parent)
    parent = QObject()
    made = QOAuth2AuthorizationCodeFlow(parent)
    parent2 = QObject()
    made = QOAuth2AuthorizationCodeFlow(parent2)
    made = QOAuth2AuthorizationCodeFlow()

  def test_access_token_url_changed(self) -> None:
    """What 'accessTokenUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth2AuthorizationCodeFlow::accessTokenUrlChanged(const QUrl
    #      &accessTokenUrl)
    self.assertEmits(
        one.accessTokenUrlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.accessTokenUrlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

class TestQOAuth2AuthorizationCodeFlowOfQt(TestQOAuth2AuthorizationCodeFlow):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
