"""
TestQDBusMessage asks each function of QDBusMessage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QVariant
from cutienator.QtDBus import QDBusError, QDBusMessage

from tests.charon_test import CharonTest


class TestQDBusMessage(CharonTest):
  """The functions of QDBusMessage."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusMessage()
    self.other = QDBusMessage()

  def test_create_signal(self) -> None:
    """What 'createSignal' answers."""
    #  QDBusMessage QDBusMessage::createSignal(const QString &path, const
    #      QString &interface, const QString &name)
    given = QDBusMessage.createSignal('Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.path(), 'Hello World')
    self.assertAnswer(given.interface(), 'abcdefgh')
    self.assertAnswer(given.member(), 'x=1; y=2')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.SignalMessage)
    given = QDBusMessage.createSignal('abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.path(), 'abcdefgh')
    self.assertAnswer(given.interface(), 'x=1; y=2')
    self.assertAnswer(given.member(), 'Hello World')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.SignalMessage)

  def test_create_targeted_signal(self) -> None:
    """What 'createTargetedSignal' answers."""
    #  QDBusMessage QDBusMessage::createTargetedSignal(const QString
    #      &service, const QString &path, const QString &interface, const
    #      QString &name)
    given = QDBusMessage.createTargetedSignal(
        'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.service(), 'Hello World')
    self.assertAnswer(given.path(), 'abcdefgh')
    self.assertAnswer(given.interface(), 'x=1; y=2')
    self.assertAnswer(given.member(), 'Hello World')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.SignalMessage)
    given = QDBusMessage.createTargetedSignal(
        'abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.service(), 'abcdefgh')
    self.assertAnswer(given.path(), 'x=1; y=2')
    self.assertAnswer(given.interface(), 'Hello World')
    self.assertAnswer(given.member(), 'abcdefgh')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.SignalMessage)

  def test_create_method_call(self) -> None:
    """What 'createMethodCall' answers."""
    #  QDBusMessage QDBusMessage::createMethodCall(const QString
    #      &destination, const QString &path, const QString &interface, const
    #      QString &method)
    given = QDBusMessage.createMethodCall(
        'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.service(), 'Hello World')
    self.assertAnswer(given.path(), 'abcdefgh')
    self.assertAnswer(given.interface(), 'x=1; y=2')
    self.assertAnswer(given.member(), 'Hello World')
    self.assertAnswer(
        given.type(), QDBusMessage.MessageType.MethodCallMessage)
    self.assertAnswer(given.isReplyRequired(), True)
    given = QDBusMessage.createMethodCall(
        'abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.service(), 'abcdefgh')
    self.assertAnswer(given.path(), 'x=1; y=2')
    self.assertAnswer(given.interface(), 'Hello World')
    self.assertAnswer(given.member(), 'abcdefgh')
    self.assertAnswer(
        given.type(), QDBusMessage.MessageType.MethodCallMessage)
    self.assertAnswer(given.isReplyRequired(), True)

  def test_create_error(self) -> None:
    """What 'createError' answers."""
    #  QDBusMessage QDBusMessage::createError(const QString &name, const
    #      QString &msg)
    given = QDBusMessage.createError('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.errorName(), 'Hello World')
    self.assertAnswer(given.errorMessage(), 'abcdefgh')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    given = QDBusMessage.createError('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.errorName(), 'abcdefgh')
    self.assertAnswer(given.errorMessage(), 'x=1; y=2')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    #  QDBusMessage QDBusMessage::createError(const QDBusError &err)
    given = QDBusMessage.createError(
        QDBusError(QDBusError.ErrorType.Other, 'Hello World'))
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.errorName(), 'other')
    self.assertAnswer(given.errorMessage(), 'Hello World')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    given = QDBusMessage.createError(QDBusError())
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    #  QDBusMessage QDBusMessage::createError(QDBusError::ErrorType type,
    #      const QString &msg)
    given = QDBusMessage.createError(
        QDBusError.ErrorType.Other, 'Hello World')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.errorName(), 'other')
    self.assertAnswer(given.errorMessage(), 'Hello World')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    given = QDBusMessage.createError(
        QDBusError.ErrorType.InvalidMember, 'abcdefgh')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(
        given.errorName(), 'org.qtproject.QtDBus.Error.InvalidMember')
    self.assertAnswer(given.errorMessage(), 'abcdefgh')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)

  def test_create_reply(self) -> None:
    """What 'createReply' answers."""
    one, other = self.one, self.other
    #  QDBusMessage QDBusMessage::createReply(const QList<QVariant>
    #      &arguments) const
    given = one.createReply(
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ReplyMessage)
    self.assertAnswer(
        given.arguments(),
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    given = other.createReply(
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ReplyMessage)
    self.assertAnswer(
        given.arguments(),
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))
    given = one.createReply()
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ReplyMessage)
    #  QDBusMessage QDBusMessage::createReply(const QVariant &argument) const
    given = one.createReply(QVariant(5))
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ReplyMessage)
    self.assertAnswer(given.arguments(), QList[QVariant]([QVariant(5)]))
    given = other.createReply(QVariant('12'))
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ReplyMessage)
    self.assertAnswer(given.arguments(), QList[QVariant]([QVariant('12')]))

  def test_create_error_reply(self) -> None:
    """What 'createErrorReply' answers."""
    one, other = self.one, self.other
    #  QDBusMessage QDBusMessage::createErrorReply(const QString &name, const
    #      QString &msg) const
    given = one.createErrorReply('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.errorName(), 'Hello World')
    self.assertAnswer(given.errorMessage(), 'abcdefgh')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    given = other.createErrorReply('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.errorName(), 'abcdefgh')
    self.assertAnswer(given.errorMessage(), 'x=1; y=2')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    #  QDBusMessage QDBusMessage::createErrorReply(const QDBusError &err)
    #      const
    given = one.createErrorReply(
        QDBusError(QDBusError.ErrorType.Other, 'Hello World'))
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.errorName(), 'other')
    self.assertAnswer(given.errorMessage(), 'Hello World')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    given = other.createErrorReply(QDBusError())
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    #  QDBusMessage QDBusMessage::createErrorReply(QDBusError::ErrorType
    #      type, const QString &msg) const
    given = one.createErrorReply(QDBusError.ErrorType.Other, 'Hello World')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.errorName(), 'other')
    self.assertAnswer(given.errorMessage(), 'Hello World')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    given = other.createErrorReply(
        QDBusError.ErrorType.InvalidMember, 'abcdefgh')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(
        given.errorName(), 'org.qtproject.QtDBus.Error.InvalidMember')
    self.assertAnswer(given.errorMessage(), 'abcdefgh')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)

  def test_service(self) -> None:
    """What 'service' answers."""
    one, other = self.one, self.other
    #  QString QDBusMessage::service() const
    self.assertAnswer(one.service(), '')
    self.assertAnswer(other.service(), '')

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  QString QDBusMessage::path() const
    self.assertAnswer(one.path(), '')
    self.assertAnswer(other.path(), '')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    one, other = self.one, self.other
    #  QString QDBusMessage::interface() const
    self.assertAnswer(one.interface(), '')
    self.assertAnswer(other.interface(), '')

  def test_member(self) -> None:
    """What 'member' answers."""
    one, other = self.one, self.other
    #  QString QDBusMessage::member() const
    self.assertAnswer(one.member(), '')
    self.assertAnswer(other.member(), '')

  def test_error_name(self) -> None:
    """What 'errorName' answers."""
    one, other = self.one, self.other
    #  QString QDBusMessage::errorName() const
    self.assertAnswer(one.errorName(), '')
    self.assertAnswer(other.errorName(), '')

  def test_error_message(self) -> None:
    """What 'errorMessage' answers."""
    one, other = self.one, self.other
    #  QString QDBusMessage::errorMessage() const
    self.assertAnswer(one.errorMessage(), '')
    self.assertAnswer(other.errorMessage(), '')

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  MessageType QDBusMessage::type() const
    self.assertAnswer(one.type(), QDBusMessage.MessageType.InvalidMessage)
    self.assertAnswer(other.type(), QDBusMessage.MessageType.InvalidMessage)

  def test_signature(self) -> None:
    """What 'signature' answers."""
    one, other = self.one, self.other
    #  QString QDBusMessage::signature() const
    self.assertAnswer(one.signature(), '')
    self.assertAnswer(other.signature(), '')

  def test_is_reply_required(self) -> None:
    """What 'isReplyRequired' answers."""
    one, other = self.one, self.other
    #  bool QDBusMessage::isReplyRequired() const
    self.assertAnswer(one.isReplyRequired(), False)
    self.assertAnswer(other.isReplyRequired(), False)

  def test_is_delayed_reply(self) -> None:
    """What 'isDelayedReply' answers."""
    one, other = self.one, self.other
    #  bool QDBusMessage::isDelayedReply() const
    self.assertAnswer(one.isDelayedReply(), False)
    self.assertAnswer(other.isDelayedReply(), False)

  def test_auto_start_service(self) -> None:
    """What 'autoStartService' answers."""
    one, other = self.one, self.other
    #  bool QDBusMessage::autoStartService() const
    self.assertAnswer(one.autoStartService(), True)
    self.assertAnswer(other.autoStartService(), True)

  def test_is_interactive_authorization_allowed(self) -> None:
    """What 'isInteractiveAuthorizationAllowed' answers."""
    one, other = self.one, self.other
    #  bool QDBusMessage::isInteractiveAuthorizationAllowed() const
    self.assertAnswer(one.isInteractiveAuthorizationAllowed(), False)
    self.assertAnswer(other.isInteractiveAuthorizationAllowed(), False)

  def test_arguments(self) -> None:
    """What 'arguments' answers."""
    one, other = self.one, self.other
    #  QList<QVariant> QDBusMessage::arguments() const
    self.assertAnswer(one.arguments(), QList[QVariant]([]))
    self.assertAnswer(other.arguments(), QList[QVariant]([]))

  def test_set_delayed_reply(self) -> None:
    """What 'setDelayedReply' answers."""
    one, other = self.one, self.other
    #  void QDBusMessage::setDelayedReply(bool enable) const
    one.setDelayedReply(True)
    other.setDelayedReply(False)

  def test_set_auto_start_service(self) -> None:
    """What 'setAutoStartService' answers."""
    one, other = self.one, self.other
    #  void QDBusMessage::setAutoStartService(bool enable)
    one.setAutoStartService(True)
    other.setAutoStartService(False)
    self.assertAnswer(other.autoStartService(), False)

  def test_set_interactive_authorization_allowed(self) -> None:
    """What 'setInteractiveAuthorizationAllowed' answers."""
    one, other = self.one, self.other
    #  void QDBusMessage::setInteractiveAuthorizationAllowed(bool enable)
    one.setInteractiveAuthorizationAllowed(True)
    self.assertAnswer(one.isInteractiveAuthorizationAllowed(), True)
    other.setInteractiveAuthorizationAllowed(False)

  def test_set_arguments(self) -> None:
    """What 'setArguments' answers."""
    one, other = self.one, self.other
    #  void QDBusMessage::setArguments(const QList<QVariant> &arguments)
    one.setArguments(
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    self.assertAnswer(
        one.arguments(),
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    other.setArguments(
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))
    self.assertAnswer(
        other.arguments(),
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDBusMessage &QDBusMessage::operator<<(const QVariant &arg)
    given = one << QVariant(5)
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.arguments(), QList[QVariant]([QVariant(5)]))
    self.assertAnswer(one.arguments(), QList[QVariant]([QVariant(5)]))
    given = other << QVariant('12')
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(given.arguments(), QList[QVariant]([QVariant('12')]))
    self.assertAnswer(other.arguments(), QList[QVariant]([QVariant('12')]))

  def test_made(self) -> None:
    """What a new QDBusMessage answers."""
    one, other = self.one, self.other
    #  QDBusMessage::QDBusMessage()
    made = QDBusMessage()
    #  QDBusMessage::QDBusMessage(const QDBusMessage &other)
    made = QDBusMessage(other)
    made = QDBusMessage(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDBusMessage::swap(QDBusMessage &other)
    one.swap(other)
    other.swap(one)
