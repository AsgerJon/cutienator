"""
TestQOpcUaHistoryReadEventRequest asks each function of
QOpcUaHistoryReadEventRequest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QList, QTime, QTimeZone
from cutienator.QtOpcUa import QOpcUa, QOpcUaHistoryReadEventRequest
from cutienator.QtOpcUa import QOpcUaReadItem

from tests.charon_test import CharonTest


class TestQOpcUaHistoryReadEventRequest(CharonTest):
  """The functions of QOpcUaHistoryReadEventRequest."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaHistoryReadEventRequest()
    self.other = QOpcUaHistoryReadEventRequest()

  def test_start_timestamp(self) -> None:
    """What 'startTimestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QOpcUaHistoryReadEventRequest::startTimestamp() const
    self.assertAnswer(one.startTimestamp(), QDateTime())
    self.assertAnswer(other.startTimestamp(), QDateTime())

  def test_end_timestamp(self) -> None:
    """What 'endTimestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QOpcUaHistoryReadEventRequest::endTimestamp() const
    self.assertAnswer(one.endTimestamp(), QDateTime())
    self.assertAnswer(other.endTimestamp(), QDateTime())

  def test_num_values_per_node(self) -> None:
    """What 'numValuesPerNode' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaHistoryReadEventRequest::numValuesPerNode() const
    self.assertAnswer(one.numValuesPerNode(), 0)
    self.assertAnswer(other.numValuesPerNode(), 0)

  def test_nodes_to_read(self) -> None:
    """What 'nodesToRead' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaReadItem> QOpcUaHistoryReadEventRequest::nodesToRead()
    #      const
    self.assertEqual(len(one.nodesToRead()), 0)
    self.assertEqual(len(other.nodesToRead()), 0)

  def test_set_start_timestamp(self) -> None:
    """What 'setStartTimestamp' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadEventRequest::setStartTimestamp(const QDateTime
    #      &startTimestamp)
    one.setStartTimestamp(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.startTimestamp(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setStartTimestamp(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.startTimestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_end_timestamp(self) -> None:
    """What 'setEndTimestamp' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadEventRequest::setEndTimestamp(const QDateTime
    #      &endTimestamp)
    one.setEndTimestamp(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.endTimestamp(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setEndTimestamp(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.endTimestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_num_values_per_node(self) -> None:
    """What 'setNumValuesPerNode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadEventRequest::setNumValuesPerNode(quint32
    #      numValuesPerNode)
    one.setNumValuesPerNode(2)
    self.assertAnswer(one.numValuesPerNode(), 2)
    other.setNumValuesPerNode(3)
    self.assertAnswer(other.numValuesPerNode(), 3)

  def test_set_nodes_to_read(self) -> None:
    """What 'setNodesToRead' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadEventRequest::setNodesToRead(const
    #      QList<QOpcUaReadItem> &nodesToRead)
    one.setNodesToRead(
        QList[QOpcUaReadItem](
            [
                QOpcUaReadItem(
                    'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'),
                QOpcUaReadItem(),
                QOpcUaReadItem(
                    'Hello World',
                    QOpcUa.NodeAttribute.NodeId,
                    'abcdefgh')]))
    self.assertEqual(len(one.nodesToRead()), 3)
    other.setNodesToRead(
        QList[QOpcUaReadItem](
            [
                QOpcUaReadItem(),
                QOpcUaReadItem(
                    'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'),
                QOpcUaReadItem()]))
    self.assertEqual(len(other.nodesToRead()), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaHistoryReadEventRequest &lhs, const
    #      QOpcUaHistoryReadEventRequest &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaHistoryReadEventRequest(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaHistoryReadEventRequest &lhs, const
    #      QOpcUaHistoryReadEventRequest &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaHistoryReadEventRequest(), False)

  def test_made(self) -> None:
    """What a new QOpcUaHistoryReadEventRequest answers."""
    one, other = self.one, self.other
    #  QOpcUaHistoryReadEventRequest::QOpcUaHistoryReadEventRequest()
    made = QOpcUaHistoryReadEventRequest()
    #  QOpcUaHistoryReadEventRequest::QOpcUaHistoryReadEventRequest(const
    #      QOpcUaHistoryReadEventRequest &other)
    made = QOpcUaHistoryReadEventRequest(other)
    made = QOpcUaHistoryReadEventRequest(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadEventRequest::swap(QOpcUaHistoryReadEventRequest
    #      &other)
    one.swap(other)
    other.swap(one)

  def test_add_node_to_read(self) -> None:
    """What 'addNodeToRead' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadEventRequest::addNodeToRead(const QOpcUaReadItem
    #      &nodeToRead)
    one.addNodeToRead(
        QOpcUaReadItem(
            'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'))
    self.assertEqual(len(one.nodesToRead()), 1)
    other.addNodeToRead(QOpcUaReadItem())
    self.assertEqual(len(other.nodesToRead()), 1)
