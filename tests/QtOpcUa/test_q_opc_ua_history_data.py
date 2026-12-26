"""
TestQOpcUaHistoryData asks each function of QOpcUaHistoryData what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaDataValue, QOpcUaHistoryData

from tests.charon_test import CharonTest


class TestQOpcUaHistoryData(CharonTest):
  """The functions of QOpcUaHistoryData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaHistoryData('Hello World')
    self.other = QOpcUaHistoryData()

  def test_status_code(self) -> None:
    """What 'statusCode' answers."""
    one, other = self.one, self.other
    #  QOpcUa::UaStatusCode QOpcUaHistoryData::statusCode() const
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Good)
    self.assertAnswer(other.statusCode(), QOpcUa.UaStatusCode.Good)

  def test_result(self) -> None:
    """What 'result' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaDataValue> QOpcUaHistoryData::result() const
    self.assertEqual(len(one.result()), 0)
    self.assertEqual(len(other.result()), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QOpcUaHistoryData::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_node_id(self) -> None:
    """What 'nodeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaHistoryData::nodeId() const
    self.assertAnswer(one.nodeId(), 'Hello World')
    self.assertAnswer(other.nodeId(), '')

  def test_set_status_code(self) -> None:
    """What 'setStatusCode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryData::setStatusCode(QOpcUa::UaStatusCode statusCode)
    one.setStatusCode(QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Uncertain)
    other.setStatusCode(QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(
        other.statusCode(), QOpcUa.UaStatusCode.BadDataSetIdInvalid)

  def test_set_node_id(self) -> None:
    """What 'setNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryData::setNodeId(const QString &nodeId)
    one.setNodeId('Hello World')
    other.setNodeId('abcdefgh')
    self.assertAnswer(other.nodeId(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QOpcUaHistoryData answers."""
    one, other = self.one, self.other
    #  QOpcUaHistoryData::QOpcUaHistoryData()
    made = QOpcUaHistoryData()
    self.assertAnswer(made.nodeId(), '')
    #  QOpcUaHistoryData::QOpcUaHistoryData(const QString &nodeId)
    made = QOpcUaHistoryData('Hello World')
    made = QOpcUaHistoryData('abcdefgh')
    self.assertAnswer(made.nodeId(), 'abcdefgh')
    #  QOpcUaHistoryData::QOpcUaHistoryData(const QOpcUaHistoryData &other)
    made = QOpcUaHistoryData(other)
    self.assertAnswer(made.nodeId(), '')
    made = QOpcUaHistoryData(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryData::swap(QOpcUaHistoryData &other)
    one.swap(other)
    self.assertAnswer(one.nodeId(), '')
    other.swap(one)

  def test_add_value(self) -> None:
    """What 'addValue' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryData::addValue(const QOpcUaDataValue &value)
    one.addValue(QOpcUaDataValue())
    self.assertEqual(len(one.result()), 1)
    self.assertAnswer(one.count(), 1)
    other.addValue(QOpcUaDataValue())
    self.assertEqual(len(other.result()), 1)
    self.assertAnswer(other.count(), 1)
