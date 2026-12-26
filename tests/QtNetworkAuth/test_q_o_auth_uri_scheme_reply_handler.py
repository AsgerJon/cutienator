"""
TestQOAuthUriSchemeReplyHandler asks each function of
QOAuthUriSchemeReplyHandler what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtNetworkAuth import QOAuthUriSchemeReplyHandler

from tests.charon_test import CharonTest


class TestQOAuthUriSchemeReplyHandler(CharonTest):
  """The functions of QOAuthUriSchemeReplyHandler."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOAuthUriSchemeReplyHandler()
    self.other = QOAuthUriSchemeReplyHandler()

  def test_redirect_url(self) -> None:
    """What 'redirectUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QOAuthUriSchemeReplyHandler::redirectUrl() const
    self.assertAnswer(one.redirectUrl(), QUrl())
    self.assertAnswer(other.redirectUrl(), QUrl())

  def test_set_redirect_url(self) -> None:
    """What 'setRedirectUrl' answers."""
    one, other = self.one, self.other
    #  void QOAuthUriSchemeReplyHandler::setRedirectUrl(const QUrl &url)
    one.setRedirectUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.redirectUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setRedirectUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.redirectUrl(), QUrl('file:///home/me/notes.txt'))

  def test_made(self) -> None:
    """What a new QOAuthUriSchemeReplyHandler answers."""
    #  QOAuthUriSchemeReplyHandler::QOAuthUriSchemeReplyHandler()
    made = QOAuthUriSchemeReplyHandler()
    #  QOAuthUriSchemeReplyHandler::QOAuthUriSchemeReplyHandler(QObject
    #      *parent)
    parent3 = QObject()
    made = QOAuthUriSchemeReplyHandler(parent3)
    parent4 = QObject()
    made = QOAuthUriSchemeReplyHandler(parent4)
    #  QOAuthUriSchemeReplyHandler::QOAuthUriSchemeReplyHandler(const QUrl
    #      &redirectUrl, QObject *parent)
    parent5 = QObject()
    made = QOAuthUriSchemeReplyHandler(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'), parent5)
    self.assertAnswer(
        made.redirectUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    parent6 = QObject()
    made = QOAuthUriSchemeReplyHandler(
        QUrl('file:///home/me/notes.txt'), parent6)
    self.assertAnswer(made.redirectUrl(), QUrl('file:///home/me/notes.txt'))
    made = QOAuthUriSchemeReplyHandler(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        made.redirectUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))

  def test_redirect_url_changed(self) -> None:
    """What 'redirectUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuthUriSchemeReplyHandler::redirectUrlChanged()
    self.assertEmits(one.redirectUrlChanged, (), ())
    self.assertEmits(other.redirectUrlChanged, (), ())

class TestQOAuthUriSchemeReplyHandlerOfQt(TestQOAuthUriSchemeReplyHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
