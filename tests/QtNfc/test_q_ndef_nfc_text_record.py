"""
TestQNdefNfcTextRecord asks each function of QNdefNfcTextRecord what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtNfc import QNdefNfcTextRecord, QNdefRecord

from tests.charon_test import CharonTest


class TestQNdefNfcTextRecord(CharonTest):
  """The functions of QNdefNfcTextRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNdefNfcTextRecord()
    self.other = QNdefNfcTextRecord()

  def test_locale(self) -> None:
    """What 'locale' answers."""
    one, other = self.one, self.other
    #  QString QNdefNfcTextRecord::locale() const
    self.assertAnswer(one.locale(), '')
    self.assertAnswer(other.locale(), '')

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QNdefNfcTextRecord::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_encoding(self) -> None:
    """What 'encoding' answers."""
    one, other = self.one, self.other
    #  Encoding QNdefNfcTextRecord::encoding() const
    self.assertAnswer(one.encoding(), QNdefNfcTextRecord.Encoding.Utf8)
    self.assertAnswer(other.encoding(), QNdefNfcTextRecord.Encoding.Utf8)

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcTextRecord::setLocale(const QString &locale)
    one.setLocale('Hello World')
    self.assertAnswer(one.locale(), 'Hello World')
    self.assertAnswer(one.payload(), QByteArray(b'\x0bHello World'))
    other.setLocale('abcdefgh')
    self.assertAnswer(other.locale(), 'abcdefgh')
    self.assertAnswer(other.payload(), QByteArray(b'\x08abcdefgh'))

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcTextRecord::setText(const QString text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.payload(), QByteArray(b'\x00Hello World'))
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.payload(), QByteArray(b'\x00abcdefgh'))

  def test_set_encoding(self) -> None:
    """What 'setEncoding' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcTextRecord::setEncoding(Encoding encoding)
    one.setEncoding(QNdefNfcTextRecord.Encoding.Utf16)
    self.assertAnswer(one.encoding(), QNdefNfcTextRecord.Encoding.Utf16)
    self.assertAnswer(one.payload(), QByteArray(b'\x80\xfe\xff'))
    other.setEncoding(QNdefNfcTextRecord.Encoding.Utf16)
    self.assertAnswer(other.encoding(), QNdefNfcTextRecord.Encoding.Utf16)
    self.assertAnswer(other.payload(), QByteArray(b'\x80\xfe\xff'))

  def test_made(self) -> None:
    """What a new QNdefNfcTextRecord answers."""
    one, other = self.one, self.other
    #  QNdefNfcTextRecord::QNdefNfcTextRecord()
    made = QNdefNfcTextRecord()
    #  QNdefNfcTextRecord::QNdefNfcTextRecord(const QNdefNfcTextRecord
    #      &other)
    made = QNdefNfcTextRecord(other)
    made = QNdefNfcTextRecord(one)
    #  QNdefNfcTextRecord::QNdefNfcTextRecord(const QNdefRecord &other)
    made = QNdefNfcTextRecord(
        QNdefRecord(
            QNdefRecord.TypeNameFormat.NfcRtd, QByteArray(b'Hello World')))
    self.assertAnswer(made.payload(), QByteArray(b''))
    self.assertAnswer(made.isEmpty(), True)
