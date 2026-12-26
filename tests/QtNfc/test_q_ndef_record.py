"""
TestQNdefRecord asks each function of QNdefRecord what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtNfc import QNdefRecord

from tests.charon_test import CharonTest


class TestQNdefRecord(CharonTest):
  """The functions of QNdefRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNdefRecord(
        QNdefRecord.TypeNameFormat.NfcRtd, QByteArray(b'Hello World'))
    self.other = QNdefRecord()

  def test_type_name_format(self) -> None:
    """What 'typeNameFormat' answers."""
    one, other = self.one, self.other
    #  TypeNameFormat QNdefRecord::typeNameFormat() const
    self.assertAnswer(
        one.typeNameFormat(), QNdefRecord.TypeNameFormat.NfcRtd)
    self.assertAnswer(
        other.typeNameFormat(), QNdefRecord.TypeNameFormat.Empty)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QByteArray QNdefRecord::type() const
    self.assertAnswer(one.type(), QByteArray(b'Hello World'))
    self.assertAnswer(other.type(), QByteArray(b''))

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  QByteArray QNdefRecord::id() const
    self.assertAnswer(one.id(), QByteArray(b''))
    self.assertAnswer(other.id(), QByteArray(b''))

  def test_payload(self) -> None:
    """What 'payload' answers."""
    one, other = self.one, self.other
    #  QByteArray QNdefRecord::payload() const
    self.assertAnswer(one.payload(), QByteArray(b''))
    self.assertAnswer(other.payload(), QByteArray(b''))

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QNdefRecord::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_set_type_name_format(self) -> None:
    """What 'setTypeNameFormat' answers."""
    one, other = self.one, self.other
    #  void QNdefRecord::setTypeNameFormat(TypeNameFormat typeNameFormat)
    one.setTypeNameFormat(QNdefRecord.TypeNameFormat.NfcRtd)
    other.setTypeNameFormat(QNdefRecord.TypeNameFormat.Unknown)
    self.assertAnswer(
        other.typeNameFormat(), QNdefRecord.TypeNameFormat.Unknown)

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QNdefRecord::setType(const QByteArray &type)
    one.setType(QByteArray(b'Hello World'))
    other.setType(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.type(), QByteArray(b'abcdefgh'))

  def test_set_id(self) -> None:
    """What 'setId' answers."""
    one, other = self.one, self.other
    #  void QNdefRecord::setId(const QByteArray &id)
    one.setId(QByteArray(b'Hello World'))
    self.assertAnswer(one.id(), QByteArray(b'Hello World'))
    other.setId(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.id(), QByteArray(b'abcdefgh'))

  def test_set_payload(self) -> None:
    """What 'setPayload' answers."""
    one, other = self.one, self.other
    #  void QNdefRecord::setPayload(const QByteArray &payload)
    one.setPayload(QByteArray(b'Hello World'))
    self.assertAnswer(one.payload(), QByteArray(b'Hello World'))
    self.assertAnswer(one.isEmpty(), False)
    other.setPayload(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.payload(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.isEmpty(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QNdefRecord::operator==(const QNdefRecord &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QNdefRecord(
            QNdefRecord.TypeNameFormat.NfcRtd, QByteArray(b'Hello World')),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QNdefRecord::operator!=(const QNdefRecord &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QNdefRecord(
            QNdefRecord.TypeNameFormat.NfcRtd, QByteArray(b'Hello World')),
        True)

  def test_made(self) -> None:
    """What a new QNdefRecord answers."""
    one, other = self.one, self.other
    #  QNdefRecord::QNdefRecord()
    made = QNdefRecord()
    self.assertAnswer(
        made.typeNameFormat(), QNdefRecord.TypeNameFormat.Empty)
    self.assertAnswer(made.type(), QByteArray(b''))
    #  QNdefRecord::QNdefRecord(const QNdefRecord &other)
    made = QNdefRecord(other)
    self.assertAnswer(
        made.typeNameFormat(), QNdefRecord.TypeNameFormat.Empty)
    self.assertAnswer(made.type(), QByteArray(b''))
    made = QNdefRecord(one)
    #  QNdefRecord::QNdefRecord(const QNdefRecord &other, TypeNameFormat
    #      typeNameFormat, const QByteArray &type)
    made = QNdefRecord(
        one, QNdefRecord.TypeNameFormat.Unknown, QByteArray(b'abcdefgh'))
    self.assertAnswer(
        made.typeNameFormat(), QNdefRecord.TypeNameFormat.Unknown)
    self.assertAnswer(made.type(), QByteArray(b'abcdefgh'))
    #  QNdefRecord::QNdefRecord(const QNdefRecord &other, TypeNameFormat
    #      typeNameFormat)
    made = QNdefRecord(one, QNdefRecord.TypeNameFormat.Unknown)
    self.assertAnswer(
        made.typeNameFormat(), QNdefRecord.TypeNameFormat.Unknown)
    self.assertAnswer(made.type(), QByteArray(b''))
    #  QNdefRecord::QNdefRecord(TypeNameFormat typeNameFormat, const
    #      QByteArray &type)
    made = QNdefRecord(
        QNdefRecord.TypeNameFormat.NfcRtd, QByteArray(b'Hello World'))
    made = QNdefRecord(
        QNdefRecord.TypeNameFormat.Unknown, QByteArray(b'abcdefgh'))
    self.assertAnswer(
        made.typeNameFormat(), QNdefRecord.TypeNameFormat.Unknown)
    self.assertAnswer(made.type(), QByteArray(b'abcdefgh'))

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QNdefRecord::clear()
    one.clear()
    self.assertAnswer(one.typeNameFormat(), QNdefRecord.TypeNameFormat.Empty)
    self.assertAnswer(one.type(), QByteArray(b''))
    other.clear()
