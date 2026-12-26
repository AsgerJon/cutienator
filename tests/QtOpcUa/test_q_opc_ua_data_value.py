"""
TestQOpcUaDataValue asks each function of QOpcUaDataValue what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QTime, QTimeZone, QVariant
from cutienator.QtOpcUa import QOpcUa, QOpcUaDataValue

from tests.charon_test import CharonTest


class TestQOpcUaDataValue(CharonTest):
  """The functions of QOpcUaDataValue."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaDataValue()
    self.other = QOpcUaDataValue()

  def test_server_timestamp(self) -> None:
    """What 'serverTimestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QOpcUaDataValue::serverTimestamp() const
    self.assertAnswer(one.serverTimestamp(), QDateTime())
    self.assertAnswer(other.serverTimestamp(), QDateTime())

  def test_server_picoseconds(self) -> None:
    """What 'serverPicoseconds' answers."""
    one, other = self.one, self.other
    #  quint16 QOpcUaDataValue::serverPicoseconds() const
    self.assertAnswer(one.serverPicoseconds(), 0)
    self.assertAnswer(other.serverPicoseconds(), 0)

  def test_source_timestamp(self) -> None:
    """What 'sourceTimestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QOpcUaDataValue::sourceTimestamp() const
    self.assertAnswer(one.sourceTimestamp(), QDateTime())
    self.assertAnswer(other.sourceTimestamp(), QDateTime())

  def test_source_picoseconds(self) -> None:
    """What 'sourcePicoseconds' answers."""
    one, other = self.one, self.other
    #  quint16 QOpcUaDataValue::sourcePicoseconds() const
    self.assertAnswer(one.sourcePicoseconds(), 0)
    self.assertAnswer(other.sourcePicoseconds(), 0)

  def test_status_code(self) -> None:
    """What 'statusCode' answers."""
    one, other = self.one, self.other
    #  QOpcUa::UaStatusCode QOpcUaDataValue::statusCode() const
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Good)
    self.assertAnswer(other.statusCode(), QOpcUa.UaStatusCode.Good)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QOpcUaDataValue::value() const
    self.assertAnswer(one.value(), QVariant())
    self.assertAnswer(other.value(), QVariant())

  def test_set_server_timestamp(self) -> None:
    """What 'setServerTimestamp' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDataValue::setServerTimestamp(const QDateTime
    #      &serverTimestamp)
    one.setServerTimestamp(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.serverTimestamp(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setServerTimestamp(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.serverTimestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_server_picoseconds(self) -> None:
    """What 'setServerPicoseconds' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDataValue::setServerPicoseconds(quint16 serverPicoseconds)
    one.setServerPicoseconds(2)
    self.assertAnswer(one.serverPicoseconds(), 2)
    other.setServerPicoseconds(3)
    self.assertAnswer(other.serverPicoseconds(), 3)

  def test_set_source_timestamp(self) -> None:
    """What 'setSourceTimestamp' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDataValue::setSourceTimestamp(const QDateTime
    #      &sourceTimestamp)
    one.setSourceTimestamp(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.sourceTimestamp(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setSourceTimestamp(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.sourceTimestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_source_picoseconds(self) -> None:
    """What 'setSourcePicoseconds' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDataValue::setSourcePicoseconds(quint16 sourcePicoseconds)
    one.setSourcePicoseconds(2)
    self.assertAnswer(one.sourcePicoseconds(), 2)
    other.setSourcePicoseconds(3)
    self.assertAnswer(other.sourcePicoseconds(), 3)

  def test_set_status_code(self) -> None:
    """What 'setStatusCode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDataValue::setStatusCode(QOpcUa::UaStatusCode statusCode)
    one.setStatusCode(QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Uncertain)
    other.setStatusCode(QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(
        other.statusCode(), QOpcUa.UaStatusCode.BadDataSetIdInvalid)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDataValue::setValue(const QVariant &value)
    one.setValue(QVariant(5))
    self.assertAnswer(one.value(), QVariant(5))
    other.setValue(QVariant('12'))
    self.assertAnswer(other.value(), QVariant('12'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaDataValue &lhs, const QOpcUaDataValue
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaDataValue(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaDataValue &lhs, const QOpcUaDataValue
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaDataValue(), False)

  def test_made(self) -> None:
    """What a new QOpcUaDataValue answers."""
    one, other = self.one, self.other
    #  QOpcUaDataValue::QOpcUaDataValue()
    made = QOpcUaDataValue()
    #  QOpcUaDataValue::QOpcUaDataValue(const QOpcUaDataValue &other)
    made = QOpcUaDataValue(other)
    made = QOpcUaDataValue(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDataValue::swap(QOpcUaDataValue &other)
    one.swap(other)
    other.swap(one)
