"""
TestQOAuthHttpServerReplyHandler asks each function of
QOAuthHttpServerReplyHandler what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtNetwork import QHostAddress
from cutienator.QtNetworkAuth import QOAuthHttpServerReplyHandler

from tests.charon_test import CharonTest


class TestQOAuthHttpServerReplyHandler(CharonTest):
  """The functions of QOAuthHttpServerReplyHandler."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOAuthHttpServerReplyHandler()
    self.other = QOAuthHttpServerReplyHandler()

  def test_callback_path(self) -> None:
    """What 'callbackPath' answers."""
    one, other = self.one, self.other
    #  QString QOAuthHttpServerReplyHandler::callbackPath() const
    self.assertAnswer(one.callbackPath(), '/')
    self.assertAnswer(other.callbackPath(), '/')

  def test_callback_host(self) -> None:
    """What 'callbackHost' answers."""
    one, other = self.one, self.other
    #  QString QOAuthHttpServerReplyHandler::callbackHost() const
    self.assertAnswer(one.callbackHost(), '127.0.0.1')
    self.assertAnswer(other.callbackHost(), '127.0.0.1')

  def test_callback_text(self) -> None:
    """What 'callbackText' answers."""
    one, other = self.one, self.other
    #  QString QOAuthHttpServerReplyHandler::callbackText() const
    self.assertAnswer(
        one.callbackText(),
        'Callback received. Feel free to close this page.')
    self.assertAnswer(
        other.callbackText(),
        'Callback received. Feel free to close this page.')

  def test_set_callback_path(self) -> None:
    """What 'setCallbackPath' answers."""
    one, other = self.one, self.other
    #  void QOAuthHttpServerReplyHandler::setCallbackPath(const QString
    #      &path)
    one.setCallbackPath('Hello World')
    self.assertAnswer(one.callbackPath(), 'Hello%20World')
    other.setCallbackPath('abcdefgh')
    self.assertAnswer(other.callbackPath(), 'abcdefgh')

  def test_set_callback_host(self) -> None:
    """What 'setCallbackHost' answers."""
    one, other = self.one, self.other
    #  void QOAuthHttpServerReplyHandler::setCallbackHost(const QString
    #      &path)
    one.setCallbackHost('Hello World')
    self.assertAnswer(one.callbackHost(), 'Hello World')
    other.setCallbackHost('abcdefgh')
    self.assertAnswer(other.callbackHost(), 'abcdefgh')

  def test_set_callback_text(self) -> None:
    """What 'setCallbackText' answers."""
    one, other = self.one, self.other
    #  void QOAuthHttpServerReplyHandler::setCallbackText(const QString
    #      &text)
    one.setCallbackText('Hello World')
    self.assertAnswer(one.callbackText(), 'Hello World')
    other.setCallbackText('abcdefgh')
    self.assertAnswer(other.callbackText(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QOAuthHttpServerReplyHandler answers."""
    #  QOAuthHttpServerReplyHandler::QOAuthHttpServerReplyHandler(QObject
    #      *parent)
    parent = QObject()
    made = QOAuthHttpServerReplyHandler(parent)
    parent2 = QObject()
    made = QOAuthHttpServerReplyHandler(parent2)
    made = QOAuthHttpServerReplyHandler()
    #  QOAuthHttpServerReplyHandler::QOAuthHttpServerReplyHandler(quint16
    #      port, QObject *parent)
    parent3 = QObject()
    made = QOAuthHttpServerReplyHandler(2, parent3)
    parent4 = QObject()
    made = QOAuthHttpServerReplyHandler(3, parent4)
    made = QOAuthHttpServerReplyHandler(2)
    #  QOAuthHttpServerReplyHandler::QOAuthHttpServerReplyHandler(const
    #      QHostAddress &address, quint16 port, QObject *parent)
    parent5 = QObject()
    made = QOAuthHttpServerReplyHandler(QHostAddress(2), 2, parent5)
    self.assertAnswer(made.callbackHost(), '')
    parent6 = QObject()
    made = QOAuthHttpServerReplyHandler(QHostAddress(), 3, parent6)
    made = QOAuthHttpServerReplyHandler(QHostAddress(2), 2)
    self.assertAnswer(made.callbackHost(), '')

class TestQOAuthHttpServerReplyHandlerOfQt(TestQOAuthHttpServerReplyHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
