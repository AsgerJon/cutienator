"""
TestQOpcUaAddNodeItem asks each function of QOpcUaAddNodeItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaAddNodeItem
from cutienator.QtOpcUa import QOpcUaExpandedNodeId
from cutienator.QtOpcUa import QOpcUaNodeCreationAttributes
from cutienator.QtOpcUa import QOpcUaQualifiedName

from tests.charon_test import CharonTest


class TestQOpcUaAddNodeItem(CharonTest):
  """The functions of QOpcUaAddNodeItem."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaAddNodeItem()
    self.other = QOpcUaAddNodeItem()

  def test_parent_node_id(self) -> None:
    """What 'parentNodeId' answers."""
    one, other = self.one, self.other
    #  QOpcUaExpandedNodeId QOpcUaAddNodeItem::parentNodeId() const
    given = one.parentNodeId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)
    given = other.parentNodeId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)

  def test_reference_type_id(self) -> None:
    """What 'referenceTypeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaAddNodeItem::referenceTypeId() const
    self.assertAnswer(one.referenceTypeId(), '')
    self.assertAnswer(other.referenceTypeId(), '')

  def test_requested_new_node_id(self) -> None:
    """What 'requestedNewNodeId' answers."""
    one, other = self.one, self.other
    #  QOpcUaExpandedNodeId QOpcUaAddNodeItem::requestedNewNodeId() const
    given = one.requestedNewNodeId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)
    given = other.requestedNewNodeId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)

  def test_browse_name(self) -> None:
    """What 'browseName' answers."""
    one, other = self.one, self.other
    #  QOpcUaQualifiedName QOpcUaAddNodeItem::browseName() const
    given = one.browseName()
    self.assertIs(type(given), QOpcUaQualifiedName)
    given = other.browseName()
    self.assertIs(type(given), QOpcUaQualifiedName)

  def test_node_class(self) -> None:
    """What 'nodeClass' answers."""
    one, other = self.one, self.other
    #  QOpcUa::NodeClass QOpcUaAddNodeItem::nodeClass() const
    self.assertAnswer(one.nodeClass(), QOpcUa.NodeClass.Object)
    self.assertAnswer(other.nodeClass(), QOpcUa.NodeClass.Object)

  def test_node_attributes(self) -> None:
    """What 'nodeAttributes' answers."""
    one, other = self.one, self.other
    #  QOpcUaNodeCreationAttributes QOpcUaAddNodeItem::nodeAttributes() const
    given = one.nodeAttributes()
    self.assertIs(type(given), QOpcUaNodeCreationAttributes)
    given = other.nodeAttributes()
    self.assertIs(type(given), QOpcUaNodeCreationAttributes)

  def test_type_definition(self) -> None:
    """What 'typeDefinition' answers."""
    one, other = self.one, self.other
    #  QOpcUaExpandedNodeId QOpcUaAddNodeItem::typeDefinition() const
    given = one.typeDefinition()
    self.assertIs(type(given), QOpcUaExpandedNodeId)
    given = other.typeDefinition()
    self.assertIs(type(given), QOpcUaExpandedNodeId)

  def test_set_parent_node_id(self) -> None:
    """What 'setParentNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddNodeItem::setParentNodeId(const QOpcUaExpandedNodeId
    #      &parentNodeId)
    one.setParentNodeId(QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2))
    other.setParentNodeId(QOpcUaExpandedNodeId())

  def test_set_reference_type_id(self) -> None:
    """What 'setReferenceTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddNodeItem::setReferenceTypeId(const QString
    #      &referenceTypeId)
    one.setReferenceTypeId('Hello World')
    self.assertAnswer(one.referenceTypeId(), 'Hello World')
    other.setReferenceTypeId('abcdefgh')
    self.assertAnswer(other.referenceTypeId(), 'abcdefgh')

  def test_set_requested_new_node_id(self) -> None:
    """What 'setRequestedNewNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddNodeItem::setRequestedNewNodeId(const
    #      QOpcUaExpandedNodeId &requestedNewNodeId)
    one.setRequestedNewNodeId(
        QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2))
    other.setRequestedNewNodeId(QOpcUaExpandedNodeId())

  def test_set_browse_name(self) -> None:
    """What 'setBrowseName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddNodeItem::setBrowseName(const QOpcUaQualifiedName
    #      &browseName)
    one.setBrowseName(QOpcUaQualifiedName(2, 'Hello World'))
    other.setBrowseName(QOpcUaQualifiedName())

  def test_set_node_attributes(self) -> None:
    """What 'setNodeAttributes' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddNodeItem::setNodeAttributes(const
    #      QOpcUaNodeCreationAttributes &nodeAttributes)
    one.setNodeAttributes(QOpcUaNodeCreationAttributes())
    other.setNodeAttributes(QOpcUaNodeCreationAttributes())

  def test_set_type_definition(self) -> None:
    """What 'setTypeDefinition' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddNodeItem::setTypeDefinition(const QOpcUaExpandedNodeId
    #      &typeDefinition)
    one.setTypeDefinition(QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2))
    other.setTypeDefinition(QOpcUaExpandedNodeId())

  def test_made(self) -> None:
    """What a new QOpcUaAddNodeItem answers."""
    one, other = self.one, self.other
    #  QOpcUaAddNodeItem::QOpcUaAddNodeItem()
    made = QOpcUaAddNodeItem()
    #  QOpcUaAddNodeItem::QOpcUaAddNodeItem(const QOpcUaAddNodeItem &a0)
    made = QOpcUaAddNodeItem(other)
    made = QOpcUaAddNodeItem(one)

  def test_node_attributes_ref(self) -> None:
    """What 'nodeAttributesRef' answers."""
    one, other = self.one, self.other
    #  QOpcUaNodeCreationAttributes &QOpcUaAddNodeItem::nodeAttributesRef()
    given = one.nodeAttributesRef()
    self.assertIs(type(given), QOpcUaNodeCreationAttributes)
    given = other.nodeAttributesRef()
    self.assertIs(type(given), QOpcUaNodeCreationAttributes)

  def test_set_node_class(self) -> None:
    """What 'setNodeClass' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddNodeItem::setNodeClass(const QOpcUa::NodeClass
    #      &nodeClass)
    one.setNodeClass(QOpcUa.NodeClass.Object)
    other.setNodeClass(QOpcUa.NodeClass.View)
    self.assertAnswer(other.nodeClass(), QOpcUa.NodeClass.View)
