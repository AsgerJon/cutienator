"""
TestQOpcUaReadItem asks each function of QOpcUaReadItem what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaReadItem

from tests.charon_test import CharonTest


class TestQOpcUaReadItem(CharonTest):
  """The functions of QOpcUaReadItem."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaReadItem(
        'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh')
    self.other = QOpcUaReadItem()

  def test_node_id(self) -> None:
    """What 'nodeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaReadItem::nodeId() const
    self.assertAnswer(one.nodeId(), 'Hello World')
    self.assertAnswer(other.nodeId(), '')

  def test_attribute(self) -> None:
    """What 'attribute' answers."""
    one, other = self.one, self.other
    #  QOpcUa::NodeAttribute QOpcUaReadItem::attribute() const
    self.assertAnswer(one.attribute(), QOpcUa.NodeAttribute.NodeId)
    self.assertAnswer(other.attribute(), QOpcUa.NodeAttribute.Value)

  def test_index_range(self) -> None:
    """What 'indexRange' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaReadItem::indexRange() const
    self.assertAnswer(one.indexRange(), 'abcdefgh')
    self.assertAnswer(other.indexRange(), '')

  def test_set_node_id(self) -> None:
    """What 'setNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReadItem::setNodeId(const QString &nodeId)
    one.setNodeId('Hello World')
    other.setNodeId('abcdefgh')
    self.assertAnswer(other.nodeId(), 'abcdefgh')

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReadItem::setAttribute(QOpcUa::NodeAttribute attribute)
    one.setAttribute(QOpcUa.NodeAttribute.NodeId)
    other.setAttribute(QOpcUa.NodeAttribute.AccessLevelEx)
    self.assertAnswer(other.attribute(), QOpcUa.NodeAttribute.AccessLevelEx)

  def test_set_index_range(self) -> None:
    """What 'setIndexRange' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReadItem::setIndexRange(const QString &indexRange)
    one.setIndexRange('Hello World')
    self.assertAnswer(one.indexRange(), 'Hello World')
    other.setIndexRange('abcdefgh')
    self.assertAnswer(other.indexRange(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaReadItem &lhs, const QOpcUaReadItem &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QOpcUaReadItem(
            'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaReadItem &lhs, const QOpcUaReadItem &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QOpcUaReadItem(
            'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh'),
        True)

  def test_made(self) -> None:
    """What a new QOpcUaReadItem answers."""
    one, other = self.one, self.other
    #  QOpcUaReadItem::QOpcUaReadItem()
    made = QOpcUaReadItem()
    self.assertAnswer(made.nodeId(), '')
    self.assertAnswer(made.attribute(), QOpcUa.NodeAttribute.Value)
    self.assertAnswer(made.indexRange(), '')
    #  QOpcUaReadItem::QOpcUaReadItem(const QOpcUaReadItem &other)
    made = QOpcUaReadItem(other)
    self.assertAnswer(made.nodeId(), '')
    self.assertAnswer(made.attribute(), QOpcUa.NodeAttribute.Value)
    self.assertAnswer(made.indexRange(), '')
    made = QOpcUaReadItem(one)
    #  QOpcUaReadItem::QOpcUaReadItem(const QString &nodeId,
    #      QOpcUa::NodeAttribute attr, const QString &indexRange)
    made = QOpcUaReadItem(
        'Hello World', QOpcUa.NodeAttribute.NodeId, 'abcdefgh')
    made = QOpcUaReadItem(
        'abcdefgh', QOpcUa.NodeAttribute.AccessLevelEx, 'x=1; y=2')
    self.assertAnswer(made.nodeId(), 'abcdefgh')
    self.assertAnswer(made.attribute(), QOpcUa.NodeAttribute.AccessLevelEx)
    self.assertAnswer(made.indexRange(), 'x=1; y=2')
    made = QOpcUaReadItem('Hello World')
    self.assertAnswer(made.attribute(), QOpcUa.NodeAttribute.Value)
    self.assertAnswer(made.indexRange(), '')
    made = QOpcUaReadItem('Hello World', QOpcUa.NodeAttribute.NodeId)
    self.assertAnswer(made.indexRange(), '')
