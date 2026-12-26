"""
TestQOpcUaReadResult asks each function of QOpcUaReadResult what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QTime, QTimeZone, QVariant
from cutienator.QtOpcUa import QOpcUa, QOpcUaReadResult

from tests.charon_test import CharonTest


class TestQOpcUaReadResult(CharonTest):
  """The functions of QOpcUaReadResult."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaReadResult()
    self.other = QOpcUaReadResult()

  def test_server_timestamp(self) -> None:
    """What 'serverTimestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QOpcUaReadResult::serverTimestamp() const
    self.assertAnswer(one.serverTimestamp(), QDateTime())
    self.assertAnswer(other.serverTimestamp(), QDateTime())

  def test_source_timestamp(self) -> None:
    """What 'sourceTimestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QOpcUaReadResult::sourceTimestamp() const
    self.assertAnswer(one.sourceTimestamp(), QDateTime())
    self.assertAnswer(other.sourceTimestamp(), QDateTime())

  def test_status_code(self) -> None:
    """What 'statusCode' answers."""
    one, other = self.one, self.other
    #  QOpcUa::UaStatusCode QOpcUaReadResult::statusCode() const
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Good)
    self.assertAnswer(other.statusCode(), QOpcUa.UaStatusCode.Good)

  def test_node_id(self) -> None:
    """What 'nodeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaReadResult::nodeId() const
    self.assertAnswer(one.nodeId(), '')
    self.assertAnswer(other.nodeId(), '')

  def test_attribute(self) -> None:
    """What 'attribute' answers."""
    one, other = self.one, self.other
    #  QOpcUa::NodeAttribute QOpcUaReadResult::attribute() const
    self.assertAnswer(one.attribute(), QOpcUa.NodeAttribute.Value)
    self.assertAnswer(other.attribute(), QOpcUa.NodeAttribute.Value)

  def test_index_range(self) -> None:
    """What 'indexRange' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaReadResult::indexRange() const
    self.assertAnswer(one.indexRange(), '')
    self.assertAnswer(other.indexRange(), '')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QOpcUaReadResult::value() const
    self.assertAnswer(one.value(), QVariant())
    self.assertAnswer(other.value(), QVariant())

  def test_set_server_timestamp(self) -> None:
    """What 'setServerTimestamp' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReadResult::setServerTimestamp(const QDateTime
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

  def test_set_source_timestamp(self) -> None:
    """What 'setSourceTimestamp' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReadResult::setSourceTimestamp(const QDateTime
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

  def test_set_status_code(self) -> None:
    """What 'setStatusCode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReadResult::setStatusCode(QOpcUa::UaStatusCode statusCode)
    one.setStatusCode(QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Uncertain)
    other.setStatusCode(QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(
        other.statusCode(), QOpcUa.UaStatusCode.BadDataSetIdInvalid)

  def test_set_node_id(self) -> None:
    """What 'setNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReadResult::setNodeId(const QString &nodeId)
    one.setNodeId('Hello World')
    self.assertAnswer(one.nodeId(), 'Hello World')
    other.setNodeId('abcdefgh')
    self.assertAnswer(other.nodeId(), 'abcdefgh')

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReadResult::setAttribute(QOpcUa::NodeAttribute attribute)
    one.setAttribute(QOpcUa.NodeAttribute.NodeId)
    self.assertAnswer(one.attribute(), QOpcUa.NodeAttribute.NodeId)
    other.setAttribute(QOpcUa.NodeAttribute.AccessLevelEx)
    self.assertAnswer(other.attribute(), QOpcUa.NodeAttribute.AccessLevelEx)

  def test_set_index_range(self) -> None:
    """What 'setIndexRange' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReadResult::setIndexRange(const QString &indexRange)
    one.setIndexRange('Hello World')
    self.assertAnswer(one.indexRange(), 'Hello World')
    other.setIndexRange('abcdefgh')
    self.assertAnswer(other.indexRange(), 'abcdefgh')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReadResult::setValue(const QVariant &value)
    one.setValue(QVariant(5))
    self.assertAnswer(one.value(), QVariant(5))
    other.setValue(QVariant('12'))
    self.assertAnswer(other.value(), QVariant('12'))

  def test_made(self) -> None:
    """What a new QOpcUaReadResult answers."""
    one, other = self.one, self.other
    #  QOpcUaReadResult::QOpcUaReadResult()
    made = QOpcUaReadResult()
    #  QOpcUaReadResult::QOpcUaReadResult(const QOpcUaReadResult &other)
    made = QOpcUaReadResult(other)
    made = QOpcUaReadResult(one)
