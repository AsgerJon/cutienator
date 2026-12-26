"""
TestQOpcUaWriteResult asks each function of QOpcUaWriteResult what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaWriteResult

from tests.charon_test import CharonTest


class TestQOpcUaWriteResult(CharonTest):
  """The functions of QOpcUaWriteResult."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaWriteResult()
    self.other = QOpcUaWriteResult()

  def test_node_id(self) -> None:
    """What 'nodeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaWriteResult::nodeId() const
    self.assertAnswer(one.nodeId(), '')
    self.assertAnswer(other.nodeId(), '')

  def test_attribute(self) -> None:
    """What 'attribute' answers."""
    one, other = self.one, self.other
    #  QOpcUa::NodeAttribute QOpcUaWriteResult::attribute() const
    self.assertAnswer(one.attribute(), QOpcUa.NodeAttribute.Value)
    self.assertAnswer(other.attribute(), QOpcUa.NodeAttribute.Value)

  def test_index_range(self) -> None:
    """What 'indexRange' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaWriteResult::indexRange() const
    self.assertAnswer(one.indexRange(), '')
    self.assertAnswer(other.indexRange(), '')

  def test_status_code(self) -> None:
    """What 'statusCode' answers."""
    one, other = self.one, self.other
    #  QOpcUa::UaStatusCode QOpcUaWriteResult::statusCode() const
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Good)
    self.assertAnswer(other.statusCode(), QOpcUa.UaStatusCode.Good)

  def test_set_node_id(self) -> None:
    """What 'setNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteResult::setNodeId(const QString &nodeId)
    one.setNodeId('Hello World')
    self.assertAnswer(one.nodeId(), 'Hello World')
    other.setNodeId('abcdefgh')
    self.assertAnswer(other.nodeId(), 'abcdefgh')

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteResult::setAttribute(QOpcUa::NodeAttribute attribute)
    one.setAttribute(QOpcUa.NodeAttribute.NodeId)
    self.assertAnswer(one.attribute(), QOpcUa.NodeAttribute.NodeId)
    other.setAttribute(QOpcUa.NodeAttribute.AccessLevelEx)
    self.assertAnswer(other.attribute(), QOpcUa.NodeAttribute.AccessLevelEx)

  def test_set_index_range(self) -> None:
    """What 'setIndexRange' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteResult::setIndexRange(const QString &indexRange)
    one.setIndexRange('Hello World')
    self.assertAnswer(one.indexRange(), 'Hello World')
    other.setIndexRange('abcdefgh')
    self.assertAnswer(other.indexRange(), 'abcdefgh')

  def test_set_status_code(self) -> None:
    """What 'setStatusCode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaWriteResult::setStatusCode(QOpcUa::UaStatusCode statusCode)
    one.setStatusCode(QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Uncertain)
    other.setStatusCode(QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(
        other.statusCode(), QOpcUa.UaStatusCode.BadDataSetIdInvalid)

  def test_made(self) -> None:
    """What a new QOpcUaWriteResult answers."""
    one, other = self.one, self.other
    #  QOpcUaWriteResult::QOpcUaWriteResult()
    made = QOpcUaWriteResult()
    #  QOpcUaWriteResult::QOpcUaWriteResult(const QOpcUaWriteResult &other)
    made = QOpcUaWriteResult(other)
    made = QOpcUaWriteResult(one)
