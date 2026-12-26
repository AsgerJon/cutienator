"""
TestQAbstractOAuthReplyHandler asks each function of
QAbstractOAuthReplyHandler what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QMap, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtNetworkAuth import QAbstractOAuth
from cutienator.QtNetworkAuth import QAbstractOAuthReplyHandler
from cutienator.QtNetworkAuth import QOAuthOobReplyHandler

from tests.charon_test import CharonTest


class TestQAbstractOAuthReplyHandler(CharonTest):
  """The functions of QAbstractOAuthReplyHandler."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOAuthOobReplyHandler()
    self.other = QOAuthOobReplyHandler()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractOAuthReplyHandler::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAbstractOAuthReplyHandler.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractOAuthReplyHandler.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractOAuthReplyHandler.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractOAuthReplyHandler.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractOAuthReplyHandler::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_callback(self) -> None:
    """What 'callback' answers."""
    one, other = self.one, self.other
    #  QString QAbstractOAuthReplyHandler::callback() const
    self.assertAnswer(one.callback(), 'oob')
    self.assertAnswer(other.callback(), 'oob')

  def test_callback_received(self) -> None:
    """What 'callbackReceived' answers."""
    one, other = self.one, self.other
    #  void QAbstractOAuthReplyHandler::callbackReceived(const QVariantMap
    #      &values)
    self.assertEmits(
        one.callbackReceived,
        (
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}),),
        (
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}),))
    self.assertEmits(
        other.callbackReceived,
        (
            QMap[str, QVariant](
                {
                    'Hello World': QVariant('12'),
                    'abcdefgh': QVariant(2.5)}),),
        (
            QMap[str, QVariant](
                {
                    'Hello World': QVariant('12'),
                    'abcdefgh': QVariant(2.5)}),))

  def test_tokens_received(self) -> None:
    """What 'tokensReceived' answers."""
    one, other = self.one, self.other
    #  void QAbstractOAuthReplyHandler::tokensReceived(const QVariantMap
    #      &tokens)
    self.assertEmits(
        one.tokensReceived,
        (
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}),),
        (
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}),))
    self.assertEmits(
        other.tokensReceived,
        (
            QMap[str, QVariant](
                {
                    'Hello World': QVariant('12'),
                    'abcdefgh': QVariant(2.5)}),),
        (
            QMap[str, QVariant](
                {
                    'Hello World': QVariant('12'),
                    'abcdefgh': QVariant(2.5)}),))

  def test_token_request_error_occurred(self) -> None:
    """What 'tokenRequestErrorOccurred' answers."""
    one, other = self.one, self.other
    #  void QAbstractOAuthReplyHandler::tokenRequestErrorOccurred(
    #      QAbstractOAuth::Error error, const QString &errorString)
    self.assertEmits(
        one.tokenRequestErrorOccurred,
        (QAbstractOAuth.Error.NetworkError, 'Hello World'),
        (QAbstractOAuth.Error.NetworkError, 'Hello World'))
    self.assertEmits(
        other.tokenRequestErrorOccurred,
        (QAbstractOAuth.Error.ExpiredError, 'abcdefgh'),
        (QAbstractOAuth.Error.ExpiredError, 'abcdefgh'))

  def test_reply_data_received(self) -> None:
    """What 'replyDataReceived' answers."""
    one, other = self.one, self.other
    #  void QAbstractOAuthReplyHandler::replyDataReceived(const QByteArray
    #      &data)
    self.assertEmits(
        one.replyDataReceived,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.replyDataReceived,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_callback_data_received(self) -> None:
    """What 'callbackDataReceived' answers."""
    one, other = self.one, self.other
    #  void QAbstractOAuthReplyHandler::callbackDataReceived(const QByteArray
    #      &data)
    self.assertEmits(
        one.callbackDataReceived,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.callbackDataReceived,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

class TestQAbstractOAuthReplyHandlerOfQt(TestQAbstractOAuthReplyHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
