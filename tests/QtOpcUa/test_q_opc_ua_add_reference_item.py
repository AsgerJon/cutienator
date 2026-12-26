"""
TestQOpcUaAddReferenceItem asks each function of QOpcUaAddReferenceItem what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaAddReferenceItem
from cutienator.QtOpcUa import QOpcUaExpandedNodeId

from tests.charon_test import CharonTest


class TestQOpcUaAddReferenceItem(CharonTest):
  """The functions of QOpcUaAddReferenceItem."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaAddReferenceItem()
    self.other = QOpcUaAddReferenceItem()

  def test_source_node_id(self) -> None:
    """What 'sourceNodeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaAddReferenceItem::sourceNodeId() const
    self.assertAnswer(one.sourceNodeId(), '')
    self.assertAnswer(other.sourceNodeId(), '')

  def test_reference_type_id(self) -> None:
    """What 'referenceTypeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaAddReferenceItem::referenceTypeId() const
    self.assertAnswer(one.referenceTypeId(), '')
    self.assertAnswer(other.referenceTypeId(), '')

  def test_is_forward_reference(self) -> None:
    """What 'isForwardReference' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaAddReferenceItem::isForwardReference() const
    self.assertAnswer(one.isForwardReference(), True)
    self.assertAnswer(other.isForwardReference(), True)

  def test_target_node_id(self) -> None:
    """What 'targetNodeId' answers."""
    one, other = self.one, self.other
    #  QOpcUaExpandedNodeId QOpcUaAddReferenceItem::targetNodeId() const
    given = one.targetNodeId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)
    given = other.targetNodeId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)

  def test_target_node_class(self) -> None:
    """What 'targetNodeClass' answers."""
    one, other = self.one, self.other
    #  QOpcUa::NodeClass QOpcUaAddReferenceItem::targetNodeClass() const
    self.assertAnswer(one.targetNodeClass(), QOpcUa.NodeClass.Undefined)
    self.assertAnswer(other.targetNodeClass(), QOpcUa.NodeClass.Undefined)

  def test_target_server_uri(self) -> None:
    """What 'targetServerUri' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaAddReferenceItem::targetServerUri() const
    self.assertAnswer(one.targetServerUri(), '')
    self.assertAnswer(other.targetServerUri(), '')

  def test_set_source_node_id(self) -> None:
    """What 'setSourceNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddReferenceItem::setSourceNodeId(const QString
    #      &sourceNodeId)
    one.setSourceNodeId('Hello World')
    self.assertAnswer(one.sourceNodeId(), 'Hello World')
    other.setSourceNodeId('abcdefgh')
    self.assertAnswer(other.sourceNodeId(), 'abcdefgh')

  def test_set_reference_type_id(self) -> None:
    """What 'setReferenceTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddReferenceItem::setReferenceTypeId(const QString
    #      &referenceTypeId)
    one.setReferenceTypeId('Hello World')
    self.assertAnswer(one.referenceTypeId(), 'Hello World')
    other.setReferenceTypeId('abcdefgh')
    self.assertAnswer(other.referenceTypeId(), 'abcdefgh')

  def test_set_is_forward_reference(self) -> None:
    """What 'setIsForwardReference' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddReferenceItem::setIsForwardReference(bool
    #      isForwardReference)
    one.setIsForwardReference(True)
    other.setIsForwardReference(False)
    self.assertAnswer(other.isForwardReference(), False)

  def test_set_target_node_id(self) -> None:
    """What 'setTargetNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddReferenceItem::setTargetNodeId(const
    #      QOpcUaExpandedNodeId &targetNodeId)
    one.setTargetNodeId(QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2))
    other.setTargetNodeId(QOpcUaExpandedNodeId())

  def test_set_target_node_class(self) -> None:
    """What 'setTargetNodeClass' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddReferenceItem::setTargetNodeClass(QOpcUa::NodeClass
    #      targetNodeClass)
    one.setTargetNodeClass(QOpcUa.NodeClass.Object)
    self.assertAnswer(one.targetNodeClass(), QOpcUa.NodeClass.Object)
    other.setTargetNodeClass(QOpcUa.NodeClass.View)
    self.assertAnswer(other.targetNodeClass(), QOpcUa.NodeClass.View)

  def test_set_target_server_uri(self) -> None:
    """What 'setTargetServerUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAddReferenceItem::setTargetServerUri(const QString
    #      &targetServerUri)
    one.setTargetServerUri('Hello World')
    self.assertAnswer(one.targetServerUri(), 'Hello World')
    other.setTargetServerUri('abcdefgh')
    self.assertAnswer(other.targetServerUri(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QOpcUaAddReferenceItem answers."""
    one, other = self.one, self.other
    #  QOpcUaAddReferenceItem::QOpcUaAddReferenceItem()
    made = QOpcUaAddReferenceItem()
    #  QOpcUaAddReferenceItem::QOpcUaAddReferenceItem(const
    #      QOpcUaAddReferenceItem &other)
    made = QOpcUaAddReferenceItem(other)
    made = QOpcUaAddReferenceItem(one)
