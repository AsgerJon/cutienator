"""
TestQCoapMessage asks each function of QCoapMessage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCoap import QCoapMessage, QCoapOption
from cutienator.QtCore import QByteArray, QList

from tests.charon_test import CharonTest


class TestQCoapMessage(CharonTest):
  """The functions of QCoapMessage."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCoapMessage()
    self.other = QCoapMessage()

  def test_version(self) -> None:
    """What 'version' answers."""
    one, other = self.one, self.other
    #  quint8 QCoapMessage::version() const
    self.assertAnswer(one.version(), 1)
    self.assertAnswer(other.version(), 1)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QCoapMessage::type() const
    self.assertAnswer(one.type(), QCoapMessage.Type.NonConfirmable)
    self.assertAnswer(other.type(), QCoapMessage.Type.NonConfirmable)

  def test_token(self) -> None:
    """What 'token' answers."""
    one, other = self.one, self.other
    #  QByteArray QCoapMessage::token() const
    self.assertAnswer(one.token(), QByteArray(b''))
    self.assertAnswer(other.token(), QByteArray(b''))

  def test_token_length(self) -> None:
    """What 'tokenLength' answers."""
    one, other = self.one, self.other
    #  quint8 QCoapMessage::tokenLength() const
    self.assertAnswer(one.tokenLength(), 0)
    self.assertAnswer(other.tokenLength(), 0)

  def test_message_id(self) -> None:
    """What 'messageId' answers."""
    one, other = self.one, self.other
    #  quint16 QCoapMessage::messageId() const
    self.assertAnswer(one.messageId(), 0)
    self.assertAnswer(other.messageId(), 0)

  def test_payload(self) -> None:
    """What 'payload' answers."""
    one, other = self.one, self.other
    #  QByteArray QCoapMessage::payload() const
    self.assertAnswer(one.payload(), QByteArray(b''))
    self.assertAnswer(other.payload(), QByteArray(b''))

  def test_option(self) -> None:
    """What 'option' answers."""
    one, other = self.one, self.other
    #  QCoapOption QCoapMessage::option(QCoapOption::OptionName name) const
    given = one.option(QCoapOption.OptionName.IfMatch)
    self.assertIs(type(given), QCoapOption)
    given = other.option(QCoapOption.OptionName.Size1)
    self.assertIs(type(given), QCoapOption)

  def test_has_option(self) -> None:
    """What 'hasOption' answers."""
    one, other = self.one, self.other
    #  bool QCoapMessage::hasOption(QCoapOption::OptionName name) const
    self.assertAnswer(one.hasOption(QCoapOption.OptionName.IfMatch), False)
    self.assertAnswer(other.hasOption(QCoapOption.OptionName.Size1), False)
    self.assertAnswer(one.hasOption(QCoapOption.OptionName.MaxAge), False)
    self.assertAnswer(
        other.hasOption(QCoapOption.OptionName.LocationPath), False)

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  const QList<QCoapOption> &QCoapMessage::options() const
    self.assertEqual(len(one.options()), 0)
    self.assertEqual(len(other.options()), 0)
    #  QList<QCoapOption> QCoapMessage::options(QCoapOption::OptionName name)
    #      const
    self.assertEqual(len(one.options(QCoapOption.OptionName.IfMatch)), 0)
    self.assertEqual(len(other.options(QCoapOption.OptionName.Size1)), 0)

  def test_option_count(self) -> None:
    """What 'optionCount' answers."""
    one, other = self.one, self.other
    #  int QCoapMessage::optionCount() const
    self.assertAnswer(one.optionCount(), 0)
    self.assertAnswer(other.optionCount(), 0)

  def test_set_version(self) -> None:
    """What 'setVersion' answers."""
    one, other = self.one, self.other
    #  void QCoapMessage::setVersion(quint8 version)
    one.setVersion(2)
    self.assertAnswer(one.version(), 2)
    other.setVersion(3)
    self.assertAnswer(other.version(), 3)

  def test_set_token(self) -> None:
    """What 'setToken' answers."""
    one, other = self.one, self.other
    #  void QCoapMessage::setToken(const QByteArray &token)
    one.setToken(QByteArray(b'Hello World'))
    self.assertAnswer(one.token(), QByteArray(b'Hello World'))
    self.assertAnswer(one.tokenLength(), 11)
    other.setToken(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.token(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.tokenLength(), 8)

  def test_set_message_id(self) -> None:
    """What 'setMessageId' answers."""
    one, other = self.one, self.other
    #  void QCoapMessage::setMessageId(quint16 a0)
    one.setMessageId(2)
    self.assertAnswer(one.messageId(), 2)
    other.setMessageId(3)
    self.assertAnswer(other.messageId(), 3)

  def test_set_payload(self) -> None:
    """What 'setPayload' answers."""
    one, other = self.one, self.other
    #  void QCoapMessage::setPayload(const QByteArray &payload)
    one.setPayload(QByteArray(b'Hello World'))
    self.assertAnswer(one.payload(), QByteArray(b'Hello World'))
    other.setPayload(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.payload(), QByteArray(b'abcdefgh'))

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QCoapMessage::setOptions(const QList<QCoapOption> &options)
    one.setOptions(
        QList[QCoapOption](
            [
                QCoapOption(
                    QCoapOption.OptionName.IfMatch,
                    QByteArray(b'Hello World')),
                QCoapOption(),
                QCoapOption(
                    QCoapOption.OptionName.IfMatch,
                    QByteArray(b'Hello World'))]))
    self.assertEqual(len(one.options()), 3)
    self.assertAnswer(one.optionCount(), 3)
    other.setOptions(
        QList[QCoapOption](
            [
                QCoapOption(),
                QCoapOption(
                    QCoapOption.OptionName.IfMatch,
                    QByteArray(b'Hello World')),
                QCoapOption()]))
    self.assertEqual(len(other.options()), 3)
    self.assertAnswer(other.optionCount(), 3)

  def test_made(self) -> None:
    """What a new QCoapMessage answers."""
    one, other = self.one, self.other
    #  QCoapMessage::QCoapMessage()
    made = QCoapMessage()
    #  QCoapMessage::QCoapMessage(const QCoapMessage &other)
    made = QCoapMessage(other)
    made = QCoapMessage(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCoapMessage::swap(QCoapMessage &other)
    one.swap(other)
    other.swap(one)

  def test_add_option(self) -> None:
    """What 'addOption' answers."""
    one, other = self.one, self.other
    #  void QCoapMessage::addOption(QCoapOption::OptionName name, const
    #      QByteArray &value)
    one.addOption(QCoapOption.OptionName.IfMatch, QByteArray(b'Hello World'))
    self.assertEqual(len(one.options()), 1)
    self.assertAnswer(one.optionCount(), 1)
    other.addOption(QCoapOption.OptionName.Size1, QByteArray(b'abcdefgh'))
    self.assertEqual(len(other.options()), 1)
    self.assertAnswer(other.optionCount(), 1)
    one.addOption(QCoapOption.OptionName.IfMatch)
    self.assertEqual(len(one.options()), 2)
    self.assertAnswer(one.optionCount(), 2)
    #  void QCoapMessage::addOption(const QCoapOption &option)
    one.addOption(
        QCoapOption(
            QCoapOption.OptionName.IfMatch, QByteArray(b'Hello World')))
    self.assertEqual(len(one.options()), 3)
    self.assertAnswer(one.optionCount(), 3)
    other.addOption(QCoapOption())
    self.assertEqual(len(other.options()), 2)
    self.assertAnswer(other.optionCount(), 2)

  def test_remove_option(self) -> None:
    """What 'removeOption' answers."""
    one, other = self.one, self.other
    #  void QCoapMessage::removeOption(const QCoapOption &option)
    one.removeOption(
        QCoapOption(
            QCoapOption.OptionName.IfMatch, QByteArray(b'Hello World')))
    other.removeOption(QCoapOption())
    #  void QCoapMessage::removeOption(QCoapOption::OptionName name)
    one.removeOption(QCoapOption.OptionName.IfMatch)
    other.removeOption(QCoapOption.OptionName.Size1)

  def test_clear_options(self) -> None:
    """What 'clearOptions' answers."""
    one, other = self.one, self.other
    #  void QCoapMessage::clearOptions()
    one.clearOptions()
    other.clearOptions()

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QCoapMessage::setType(const Type &type)
    one.setType(QCoapMessage.Type.NonConfirmable)
    other.setType(QCoapMessage.Type.Reset)
    self.assertAnswer(other.type(), QCoapMessage.Type.Reset)
