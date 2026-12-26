"""
TestQOpcUaHistoryReadRawRequest asks each function of
QOpcUaHistoryReadRawRequest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QList, QTime, QTimeZone
from cutienator.QtOpcUa import QOpcUa, QOpcUaHistoryReadRawRequest
from cutienator.QtOpcUa import QOpcUaReadItem

from tests.charon_test import CharonTest


class TestQOpcUaHistoryReadRawRequest(CharonTest):
  """The functions of QOpcUaHistoryReadRawRequest."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaHistoryReadRawRequest()
    self.other = QOpcUaHistoryReadRawRequest()

  def test_start_timestamp(self) -> None:
    """What 'startTimestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QOpcUaHistoryReadRawRequest::startTimestamp() const
    self.assertAnswer(one.startTimestamp(), QDateTime())
    self.assertAnswer(other.startTimestamp(), QDateTime())

  def test_end_timestamp(self) -> None:
    """What 'endTimestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QOpcUaHistoryReadRawRequest::endTimestamp() const
    self.assertAnswer(one.endTimestamp(), QDateTime())
    self.assertAnswer(other.endTimestamp(), QDateTime())

  def test_num_values_per_node(self) -> None:
    """What 'numValuesPerNode' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaHistoryReadRawRequest::numValuesPerNode() const
    self.assertAnswer(one.numValuesPerNode(), 0)
    self.assertAnswer(other.numValuesPerNode(), 0)

  def test_return_bounds(self) -> None:
    """What 'returnBounds' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaHistoryReadRawRequest::returnBounds() const
    self.assertAnswer(one.returnBounds(), False)
    self.assertAnswer(other.returnBounds(), False)

  def test_timestamps_to_return(self) -> None:
    """What 'timestampsToReturn' answers."""
    one, other = self.one, self.other
    #  QOpcUa::TimestampsToReturn
    #      QOpcUaHistoryReadRawRequest::timestampsToReturn() const
    self.assertAnswer(
        one.timestampsToReturn(), QOpcUa.TimestampsToReturn.Both)
    self.assertAnswer(
        other.timestampsToReturn(), QOpcUa.TimestampsToReturn.Both)

  def test_nodes_to_read(self) -> None:
    """What 'nodesToRead' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaReadItem> QOpcUaHistoryReadRawRequest::nodesToRead() const
    self.assertEqual(len(one.nodesToRead()), 0)
    self.assertEqual(len(other.nodesToRead()), 0)

  def test_set_start_timestamp(self) -> None:
    """What 'setStartTimestamp' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadRawRequest::setStartTimestamp(const QDateTime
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
    #  void QOpcUaHistoryReadRawRequest::setEndTimestamp(const QDateTime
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
    #  void QOpcUaHistoryReadRawRequest::setNumValuesPerNode(quint32
    #      numValuesPerNode)
    one.setNumValuesPerNode(2)
    self.assertAnswer(one.numValuesPerNode(), 2)
    other.setNumValuesPerNode(3)
    self.assertAnswer(other.numValuesPerNode(), 3)

  def test_set_return_bounds(self) -> None:
    """What 'setReturnBounds' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadRawRequest::setReturnBounds(bool returnBounds)
    one.setReturnBounds(True)
    self.assertAnswer(one.returnBounds(), True)
    other.setReturnBounds(False)

  def test_set_timestamps_to_return(self) -> None:
    """What 'setTimestampsToReturn' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadRawRequest::setTimestampsToReturn(QOpcUa::Timest
    #      ampsToReturn timestampsToReturn)
    one.setTimestampsToReturn(QOpcUa.TimestampsToReturn.Server)
    self.assertAnswer(
        one.timestampsToReturn(), QOpcUa.TimestampsToReturn.Server)
    other.setTimestampsToReturn(QOpcUa.TimestampsToReturn.Invalid)
    self.assertAnswer(
        other.timestampsToReturn(), QOpcUa.TimestampsToReturn.Invalid)

  def test_set_nodes_to_read(self) -> None:
    """What 'setNodesToRead' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadRawRequest::setNodesToRead(const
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
    #  bool operator==(const QOpcUaHistoryReadRawRequest &lhs, const
    #      QOpcUaHistoryReadRawRequest &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaHistoryReadRawRequest(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaHistoryReadRawRequest &lhs, const
    #      QOpcUaHistoryReadRawRequest &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaHistoryReadRawRequest(), False)

  def test_made(self) -> None:
    """What a new QOpcUaHistoryReadRawRequest answers."""
    one, other = self.one, self.other
    #  QOpcUaHistoryReadRawRequest::QOpcUaHistoryReadRawRequest()
    made = QOpcUaHistoryReadRawRequest()
    #  QOpcUaHistoryReadRawRequest::QOpcUaHistoryReadRawRequest(const
    #      QList<QOpcUaReadItem> &nodesToRead, const QDateTime
    #      &startTimestamp, const QDateTime &endTimestamp, quint32
    #      numValuesPerNode, bool returnBounds)
    made = QOpcUaHistoryReadRawRequest(
        QList[QOpcUaReadItem](
            [
                QOpcUaReadItem(
                    'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'),
                QOpcUaReadItem(),
                QOpcUaReadItem(
                    'Hello World',
                    QOpcUa.NodeAttribute.NodeId,
                    'abcdefgh')]),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        2,
        True)
    self.assertAnswer(
        made.startTimestamp(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.endTimestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(made.numValuesPerNode(), 2)
    self.assertAnswer(made.returnBounds(), True)
    self.assertEqual(len(made.nodesToRead()), 3)
    made = QOpcUaHistoryReadRawRequest(
        QList[QOpcUaReadItem](
            [
                QOpcUaReadItem(),
                QOpcUaReadItem(
                    'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'),
                QOpcUaReadItem()]),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        QDateTime(
            QDate(2026, 7, 4),
            QTime(23, 59, 58, 7),
            QTimeZone(QTimeZone.Initialization.UTC)),
        3,
        False)
    self.assertAnswer(
        made.startTimestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        made.endTimestamp(),
        QDateTime(
            QDate(2026, 7, 4),
            QTime(23, 59, 58, 7),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(made.numValuesPerNode(), 3)
    self.assertEqual(len(made.nodesToRead()), 3)
    made = QOpcUaHistoryReadRawRequest(
        QList[QOpcUaReadItem](
            [
                QOpcUaReadItem(
                    'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'),
                QOpcUaReadItem(),
                QOpcUaReadItem(
                    'Hello World',
                    QOpcUa.NodeAttribute.NodeId,
                    'abcdefgh')]),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        made.startTimestamp(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.endTimestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertEqual(len(made.nodesToRead()), 3)
    made = QOpcUaHistoryReadRawRequest(
        QList[QOpcUaReadItem](
            [
                QOpcUaReadItem(
                    'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'),
                QOpcUaReadItem(),
                QOpcUaReadItem(
                    'Hello World',
                    QOpcUa.NodeAttribute.NodeId,
                    'abcdefgh')]),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        2)
    self.assertAnswer(
        made.startTimestamp(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.endTimestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(made.numValuesPerNode(), 2)
    self.assertEqual(len(made.nodesToRead()), 3)
    #  QOpcUaHistoryReadRawRequest::QOpcUaHistoryReadRawRequest(const
    #      QList<QOpcUaReadItem> &nodesToRead, const QDateTime
    #      &startTimestamp, const QDateTime &endTimestamp,
    #      QOpcUa::TimestampsToReturn timestampsToReturn)
    made = QOpcUaHistoryReadRawRequest(
        QList[QOpcUaReadItem](
            [
                QOpcUaReadItem(
                    'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'),
                QOpcUaReadItem(),
                QOpcUaReadItem(
                    'Hello World',
                    QOpcUa.NodeAttribute.NodeId,
                    'abcdefgh')]),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        QOpcUa.TimestampsToReturn.Server)
    self.assertAnswer(
        made.startTimestamp(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.endTimestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        made.timestampsToReturn(), QOpcUa.TimestampsToReturn.Server)
    self.assertEqual(len(made.nodesToRead()), 3)
    made = QOpcUaHistoryReadRawRequest(
        QList[QOpcUaReadItem](
            [
                QOpcUaReadItem(),
                QOpcUaReadItem(
                    'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'),
                QOpcUaReadItem()]),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        QDateTime(
            QDate(2026, 7, 4),
            QTime(23, 59, 58, 7),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QOpcUa.TimestampsToReturn.Invalid)
    self.assertAnswer(
        made.startTimestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        made.endTimestamp(),
        QDateTime(
            QDate(2026, 7, 4),
            QTime(23, 59, 58, 7),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.timestampsToReturn(), QOpcUa.TimestampsToReturn.Invalid)
    self.assertEqual(len(made.nodesToRead()), 3)
    #  QOpcUaHistoryReadRawRequest::QOpcUaHistoryReadRawRequest(const
    #      QOpcUaHistoryReadRawRequest &other)
    made = QOpcUaHistoryReadRawRequest(other)
    made = QOpcUaHistoryReadRawRequest(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadRawRequest::swap(QOpcUaHistoryReadRawRequest
    #      &other)
    one.swap(other)
    other.swap(one)

  def test_add_node_to_read(self) -> None:
    """What 'addNodeToRead' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryReadRawRequest::addNodeToRead(const QOpcUaReadItem
    #      &nodeToRead)
    one.addNodeToRead(
        QOpcUaReadItem(
            'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'))
    self.assertEqual(len(one.nodesToRead()), 1)
    other.addNodeToRead(QOpcUaReadItem())
    self.assertEqual(len(other.nodesToRead()), 1)
