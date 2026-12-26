"""
TestQNdefNfcIconRecord asks each function of QNdefNfcIconRecord what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtNfc import QNdefNfcIconRecord, QNdefRecord

from tests.charon_test import CharonTest


class TestQNdefNfcIconRecord(CharonTest):
  """The functions of QNdefNfcIconRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNdefNfcIconRecord()
    self.other = QNdefNfcIconRecord()

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QByteArray QNdefNfcIconRecord::data() const
    self.assertAnswer(one.data(), QByteArray(b''))
    self.assertAnswer(other.data(), QByteArray(b''))

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcIconRecord::setData(const QByteArray &data)
    one.setData(QByteArray(b'Hello World'))
    self.assertAnswer(one.data(), QByteArray(b'Hello World'))
    self.assertAnswer(one.payload(), QByteArray(b'Hello World'))
    self.assertAnswer(one.isEmpty(), False)
    other.setData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.data(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.payload(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.isEmpty(), False)

  def test_made(self) -> None:
    """What a new QNdefNfcIconRecord answers."""
    one, other = self.one, self.other
    #  QNdefNfcIconRecord::QNdefNfcIconRecord()
    made = QNdefNfcIconRecord()
    #  QNdefNfcIconRecord::QNdefNfcIconRecord(const QNdefNfcIconRecord
    #      &other)
    made = QNdefNfcIconRecord(other)
    made = QNdefNfcIconRecord(one)
    #  QNdefNfcIconRecord::QNdefNfcIconRecord(const QNdefRecord &other)
    made = QNdefNfcIconRecord(
        QNdefRecord(
            QNdefRecord.TypeNameFormat.NfcRtd, QByteArray(b'Hello World')))
