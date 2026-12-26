"""
TestQNdefMessage asks each function of QNdefMessage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList
from cutienator.QtNfc import QNdefMessage, QNdefRecord

from tests.charon_test import CharonTest


class TestQNdefMessage(CharonTest):
  """The functions of QNdefMessage."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNdefMessage()
    self.other = QNdefMessage()

  def test_from_byte_array(self) -> None:
    """What 'fromByteArray' answers."""
    #  QNdefMessage QNdefMessage::fromByteArray(const QByteArray &message)
    given = QNdefMessage.fromByteArray(QByteArray(b'Hello World'))
    self.assertIs(type(given), QNdefMessage)
    given = QNdefMessage.fromByteArray(QByteArray(b'abcdefgh'))
    self.assertIs(type(given), QNdefMessage)

  def test_to_byte_array(self) -> None:
    """What 'toByteArray' answers."""
    one, other = self.one, self.other
    #  QByteArray QNdefMessage::toByteArray() const
    self.assertAnswer(one.toByteArray(), QByteArray(b'\xd0\x00\x00'))
    self.assertAnswer(other.toByteArray(), QByteArray(b'\xd0\x00\x00'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QNdefMessage::operator==(const QNdefMessage &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QNdefMessage(), True)

  def test_made(self) -> None:
    """What a new QNdefMessage answers."""
    one, other = self.one, self.other
    #  QNdefMessage::QNdefMessage()
    made = QNdefMessage()
    #  QNdefMessage::QNdefMessage(const QNdefRecord &record)
    made = QNdefMessage(
        QNdefRecord(
            QNdefRecord.TypeNameFormat.NfcRtd, QByteArray(b'Hello World')))
    self.assertAnswer(
        made.toByteArray(), QByteArray(b'\xd1\x0b\x00Hello World'))
    made = QNdefMessage(QNdefRecord())
    #  QNdefMessage::QNdefMessage(const QNdefMessage &message)
    made = QNdefMessage(other)
    made = QNdefMessage(one)
    #  QNdefMessage::QNdefMessage(const QList<QNdefRecord> &records)
    made = QNdefMessage(
        QList[QNdefRecord](
            [
                QNdefRecord(
                    QNdefRecord.TypeNameFormat.NfcRtd,
                    QByteArray(b'Hello World')),
                QNdefRecord(),
                QNdefRecord(
                    QNdefRecord.TypeNameFormat.NfcRtd,
                    QByteArray(b'Hello World'))]))
    self.assertAnswer(
        made.toByteArray(),
        QByteArray(
            b'\x91\x0b\x00Hello World\x10\x00\x00Q\x0b\x00Hello World'))
    made = QNdefMessage(
        QList[QNdefRecord](
            [
                QNdefRecord(),
                QNdefRecord(
                    QNdefRecord.TypeNameFormat.NfcRtd,
                    QByteArray(b'Hello World')),
                QNdefRecord()]))
    self.assertAnswer(
        made.toByteArray(),
        QByteArray(b'\x90\x00\x00\x11\x0b\x00Hello WorldP\x00\x00'))
