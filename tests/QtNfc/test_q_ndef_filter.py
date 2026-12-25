"""
TestQNdefFilter asks each function of QNdefFilter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtNfc import QNdefFilter, QNdefMessage, QNdefRecord

from tests.charon_test import CharonTest


class TestQNdefFilter(CharonTest):
  """The functions of QNdefFilter."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNdefFilter()
    self.other = QNdefFilter()

  def test_order_match(self) -> None:
    """What 'orderMatch' answers."""
    one, other = self.one, self.other
    #  bool QNdefFilter::orderMatch() const
    self.assertAnswer(one.orderMatch(), False)
    self.assertAnswer(other.orderMatch(), False)

  def test_record_count(self) -> None:
    """What 'recordCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QNdefFilter::recordCount() const
    self.assertAnswer(one.recordCount(), 0)
    self.assertAnswer(other.recordCount(), 0)

  def test_match(self) -> None:
    """What 'match' answers."""
    one, other = self.one, self.other
    #  bool QNdefFilter::match(const QNdefMessage &message) const
    self.assertAnswer(one.match(QNdefMessage()), True)
    self.assertAnswer(other.match(QNdefMessage()), True)
    self.assertAnswer(one.match(QNdefMessage()), True)
    self.assertAnswer(other.match(QNdefMessage()), True)

  def test_set_order_match(self) -> None:
    """What 'setOrderMatch' answers."""
    one, other = self.one, self.other
    #  void QNdefFilter::setOrderMatch(bool on)
    one.setOrderMatch(True)
    self.assertAnswer(one.orderMatch(), True)
    other.setOrderMatch(False)

  def test_made(self) -> None:
    """What a new QNdefFilter answers."""
    one, other = self.one, self.other
    #  QNdefFilter::QNdefFilter()
    made = QNdefFilter()
    #  QNdefFilter::QNdefFilter(const QNdefFilter &other)
    made = QNdefFilter(other)
    made = QNdefFilter(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QNdefFilter::clear()
    one.clear()
    other.clear()

  def test_append_record(self) -> None:
    """What 'appendRecord' answers."""
    one, other = self.one, self.other
    #  bool QNdefFilter::appendRecord(QNdefRecord::TypeNameFormat
    #      typeNameFormat, const QByteArray &type, unsigned int min, unsigned
    #      int max)
    self.assertAnswer(
        one.appendRecord(
            QNdefRecord.TypeNameFormat.NfcRtd,
            QByteArray(b'Hello World'),
            2,
            3),
        True)
    self.assertAnswer(one.recordCount(), 1)
    self.assertAnswer(
        other.appendRecord(
            QNdefRecord.TypeNameFormat.Unknown,
            QByteArray(b'abcdefgh'),
            3,
            5),
        True)
    self.assertAnswer(other.recordCount(), 1)
    self.assertAnswer(
        one.appendRecord(
            QNdefRecord.TypeNameFormat.Uri, QByteArray(b'x=1; y=2'), 5, 7),
        True)
    self.assertAnswer(one.recordCount(), 2)
    self.assertAnswer(
        other.appendRecord(
            QNdefRecord.TypeNameFormat.Mime,
            QByteArray(b'Hello World'),
            7,
            2),
        False)
    self.assertAnswer(
        one.appendRecord(
            QNdefRecord.TypeNameFormat.NfcRtd, QByteArray(b'Hello World')),
        True)
    self.assertAnswer(one.recordCount(), 3)
    self.assertAnswer(
        one.appendRecord(
            QNdefRecord.TypeNameFormat.NfcRtd,
            QByteArray(b'Hello World'),
            2),
        False)
