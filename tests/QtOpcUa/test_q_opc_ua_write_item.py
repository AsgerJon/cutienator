"""
TestQOpcUaWriteItem asks each function of QOpcUaWriteItem what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QTime, QTimeZone, QVariant
from cutienator.QtOpcUa import QOpcUa, QOpcUaWriteItem

from tests.charon_test import CharonTest


class TestQOpcUaWriteItem(CharonTest):
  """The functions of QOpcUaWriteItem."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaWriteItem(
        'Hello World',
        QOpcUa.NodeAttribute.NodeId,
        QVariant(5),
        QOpcUa.Types.Int32,
        'abcdefgh')
    self.other = QOpcUaWriteItem()

  def test_node_id(self) -> None:
    """What 'nodeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaWriteItem::nodeId() const
    self.assertAnswer(one.nodeId(), 'Hello World')
    self.assertAnswer(other.nodeId(), '')

  def test_attribute(self) -> None:
    """What 'attribute' answers."""
    one, other = self.one, self.other
    #  QOpcUa::NodeAttribute QOpcUaWriteItem::attribute() const
    self.assertAnswer(one.attribute(), QOpcUa.NodeAttribute.NodeId)
    self.assertAnswer(other.attribute(), QOpcUa.NodeAttribute.Value)

  def test_index_range(self) -> None:
    """What 'indexRange' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaWriteItem::indexRange() const
    self.assertAnswer(one.indexRange(), 'abcdefgh')
    self.assertAnswer(other.indexRange(), '')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QOpcUaWriteItem::value() const
    self.assertAnswer(one.value(), QVariant(5))
    self.assertAnswer(other.value(), QVariant())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QOpcUa::Types QOpcUaWriteItem::type() const
    self.assertAnswer(one.type(), QOpcUa.Types.Int32)
    self.assertAnswer(other.type(), QOpcUa.Types.Undefined)

  def test_source_timestamp(self) -> None:
    """What 'sourceTimestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QOpcUaWriteItem::sourceTimestamp() const
    self.assertAnswer(one.sourceTimestamp(), QDateTime())
    self.assertAnswer(other.sourceTimestamp(), QDateTime())

  def test_server_timestamp(self) -> None:
    """What 'serverTimestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QOpcUaWriteItem::serverTimestamp() const
    self.assertAnswer(one.serverTimestamp(), QDateTime())
    self.assertAnswer(other.serverTimestamp(), QDateTime())

  def test_status_code(self) -> None:
    """What 'statusCode' answers."""
    one, other = self.one, self.other
    #  QOpcUa::UaStatusCode QOpcUaWriteItem::statusCode() const
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Good)
    self.assertAnswer(other.statusCode(), QOpcUa.UaStatusCode.Good)

  def test_has_status_code(self) -> None:
    """What 'hasStatusCode' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaWriteItem::hasStatusCode() const
    self.assertAnswer(one.hasStatusCode(), False)
    self.assertAnswer(other.hasStatusCode(), False)

  def test_set_node_id(self) -> None:
    """What 'setNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteItem::setNodeId(const QString &nodeId)
    one.setNodeId('Hello World')
    other.setNodeId('abcdefgh')
    self.assertAnswer(other.nodeId(), 'abcdefgh')

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteItem::setAttribute(QOpcUa::NodeAttribute attribute)
    one.setAttribute(QOpcUa.NodeAttribute.NodeId)
    other.setAttribute(QOpcUa.NodeAttribute.AccessLevelEx)
    self.assertAnswer(other.attribute(), QOpcUa.NodeAttribute.AccessLevelEx)

  def test_set_index_range(self) -> None:
    """What 'setIndexRange' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteItem::setIndexRange(const QString &indexRange)
    one.setIndexRange('Hello World')
    self.assertAnswer(one.indexRange(), 'Hello World')
    other.setIndexRange('abcdefgh')
    self.assertAnswer(other.indexRange(), 'abcdefgh')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteItem::setValue(const QVariant &value)
    one.setValue(QVariant(5))
    other.setValue(QVariant('12'))
    self.assertAnswer(other.value(), QVariant('12'))
    #  void QOpcUaWriteItem::setValue(const QVariant &value, QOpcUa::Types
    #      type)
    one.setValue(QVariant(5), QOpcUa.Types.Int32)
    other.setValue(QVariant('12'), QOpcUa.Types.Undefined)

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteItem::setType(QOpcUa::Types type)
    one.setType(QOpcUa.Types.Int32)
    other.setType(QOpcUa.Types.Undefined)

  def test_set_source_timestamp(self) -> None:
    """What 'setSourceTimestamp' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteItem::setSourceTimestamp(const QDateTime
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

  def test_set_server_timestamp(self) -> None:
    """What 'setServerTimestamp' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteItem::setServerTimestamp(const QDateTime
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

  def test_set_status_code(self) -> None:
    """What 'setStatusCode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteItem::setStatusCode(QOpcUa::UaStatusCode statusCode)
    one.setStatusCode(QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.hasStatusCode(), True)
    other.setStatusCode(QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(
        other.statusCode(), QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(other.hasStatusCode(), True)

  def test_made(self) -> None:
    """What a new QOpcUaWriteItem answers."""
    one, other = self.one, self.other
    #  QOpcUaWriteItem::QOpcUaWriteItem()
    made = QOpcUaWriteItem()
    self.assertAnswer(made.nodeId(), '')
    self.assertAnswer(made.attribute(), QOpcUa.NodeAttribute.Value)
    self.assertAnswer(made.indexRange(), '')
    self.assertAnswer(made.value(), QVariant())
    self.assertAnswer(made.type(), QOpcUa.Types.Undefined)
    #  QOpcUaWriteItem::QOpcUaWriteItem(const QOpcUaWriteItem &other)
    made = QOpcUaWriteItem(other)
    self.assertAnswer(made.nodeId(), '')
    self.assertAnswer(made.attribute(), QOpcUa.NodeAttribute.Value)
    self.assertAnswer(made.indexRange(), '')
    self.assertAnswer(made.value(), QVariant())
    self.assertAnswer(made.type(), QOpcUa.Types.Undefined)
    made = QOpcUaWriteItem(one)
    #  QOpcUaWriteItem::QOpcUaWriteItem(const QString &nodeId,
    #      QOpcUa::NodeAttribute attribute, const QVariant &value,
    #      QOpcUa::Types type, const QString &indexRange)
    made = QOpcUaWriteItem(
        'Hello World',
        QOpcUa.NodeAttribute.NodeId,
        QVariant(5),
        QOpcUa.Types.Int32,
        'abcdefgh')
    made = QOpcUaWriteItem(
        'abcdefgh',
        QOpcUa.NodeAttribute.AccessLevelEx,
        QVariant('12'),
        QOpcUa.Types.Undefined,
        'x=1; y=2')
    self.assertAnswer(made.nodeId(), 'abcdefgh')
    self.assertAnswer(made.attribute(), QOpcUa.NodeAttribute.AccessLevelEx)
    self.assertAnswer(made.indexRange(), 'x=1; y=2')
    self.assertAnswer(made.value(), QVariant('12'))
    self.assertAnswer(made.type(), QOpcUa.Types.Undefined)
    made = QOpcUaWriteItem(
        'Hello World', QOpcUa.NodeAttribute.NodeId, QVariant(5))
    self.assertAnswer(made.indexRange(), '')
    self.assertAnswer(made.type(), QOpcUa.Types.Undefined)
    made = QOpcUaWriteItem(
        'Hello World',
        QOpcUa.NodeAttribute.NodeId,
        QVariant(5),
        QOpcUa.Types.Int32)
    self.assertAnswer(made.indexRange(), '')
