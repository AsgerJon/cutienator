"""
TestQOpcUaAttributeOperand asks each function of QOpcUaAttributeOperand what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtOpcUa import QOpcUa, QOpcUaAttributeOperand
from cutienator.QtOpcUa import QOpcUaRelativePathElement

from tests.charon_test import CharonTest


class TestQOpcUaAttributeOperand(CharonTest):
  """The functions of QOpcUaAttributeOperand."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaAttributeOperand()
    self.other = QOpcUaAttributeOperand()

  def test_node_id(self) -> None:
    """What 'nodeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaAttributeOperand::nodeId() const
    self.assertAnswer(one.nodeId(), '')
    self.assertAnswer(other.nodeId(), '')

  def test_alias(self) -> None:
    """What 'alias' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaAttributeOperand::alias() const
    self.assertAnswer(one.alias(), '')
    self.assertAnswer(other.alias(), '')

  def test_browse_path(self) -> None:
    """What 'browsePath' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaRelativePathElement> QOpcUaAttributeOperand::browsePath()
    #      const
    self.assertEqual(len(one.browsePath()), 0)
    self.assertEqual(len(other.browsePath()), 0)

  def test_attribute_id(self) -> None:
    """What 'attributeId' answers."""
    one, other = self.one, self.other
    #  QOpcUa::NodeAttribute QOpcUaAttributeOperand::attributeId() const
    self.assertAnswer(one.attributeId(), QOpcUa.NodeAttribute.Value)
    self.assertAnswer(other.attributeId(), QOpcUa.NodeAttribute.Value)

  def test_index_range(self) -> None:
    """What 'indexRange' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaAttributeOperand::indexRange() const
    self.assertAnswer(one.indexRange(), '')
    self.assertAnswer(other.indexRange(), '')

  def test_set_node_id(self) -> None:
    """What 'setNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAttributeOperand::setNodeId(const QString &nodeId)
    one.setNodeId('Hello World')
    self.assertAnswer(one.nodeId(), 'Hello World')
    other.setNodeId('abcdefgh')
    self.assertAnswer(other.nodeId(), 'abcdefgh')

  def test_set_alias(self) -> None:
    """What 'setAlias' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAttributeOperand::setAlias(const QString &alias)
    one.setAlias('Hello World')
    self.assertAnswer(one.alias(), 'Hello World')
    other.setAlias('abcdefgh')
    self.assertAnswer(other.alias(), 'abcdefgh')

  def test_set_browse_path(self) -> None:
    """What 'setBrowsePath' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAttributeOperand::setBrowsePath(const
    #      QList<QOpcUaRelativePathElement> &browsePath)
    one.setBrowsePath(
        QList[QOpcUaRelativePathElement](
            [
                QOpcUaRelativePathElement(),
                QOpcUaRelativePathElement(),
                QOpcUaRelativePathElement()]))
    self.assertEqual(len(one.browsePath()), 3)
    other.setBrowsePath(
        QList[QOpcUaRelativePathElement](
            [
                QOpcUaRelativePathElement(),
                QOpcUaRelativePathElement(),
                QOpcUaRelativePathElement()]))
    self.assertEqual(len(other.browsePath()), 3)

  def test_set_attribute_id(self) -> None:
    """What 'setAttributeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAttributeOperand::setAttributeId(QOpcUa::NodeAttribute
    #      attributeId)
    one.setAttributeId(QOpcUa.NodeAttribute.NodeId)
    self.assertAnswer(one.attributeId(), QOpcUa.NodeAttribute.NodeId)
    other.setAttributeId(QOpcUa.NodeAttribute.AccessLevelEx)
    self.assertAnswer(
        other.attributeId(), QOpcUa.NodeAttribute.AccessLevelEx)

  def test_set_index_range(self) -> None:
    """What 'setIndexRange' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAttributeOperand::setIndexRange(const QString &indexRange)
    one.setIndexRange('Hello World')
    self.assertAnswer(one.indexRange(), 'Hello World')
    other.setIndexRange('abcdefgh')
    self.assertAnswer(other.indexRange(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaAttributeOperand &lhs, const
    #      QOpcUaAttributeOperand &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaAttributeOperand(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaAttributeOperand &lhs, const
    #      QOpcUaAttributeOperand &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaAttributeOperand(), False)

  def test_made(self) -> None:
    """What a new QOpcUaAttributeOperand answers."""
    one, other = self.one, self.other
    #  QOpcUaAttributeOperand::QOpcUaAttributeOperand()
    made = QOpcUaAttributeOperand()
    #  QOpcUaAttributeOperand::QOpcUaAttributeOperand(const
    #      QOpcUaAttributeOperand &a0)
    made = QOpcUaAttributeOperand(other)
    made = QOpcUaAttributeOperand(one)

  def test_browse_path_ref(self) -> None:
    """What 'browsePathRef' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaRelativePathElement>
    #      &QOpcUaAttributeOperand::browsePathRef()
    self.assertEqual(len(one.browsePathRef()), 0)
    self.assertEqual(len(other.browsePathRef()), 0)
