"""
TestQOpcUaDeleteReferenceItem asks each function of QOpcUaDeleteReferenceItem
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaDeleteReferenceItem
from cutienator.QtOpcUa import QOpcUaExpandedNodeId

from tests.charon_test import CharonTest


class TestQOpcUaDeleteReferenceItem(CharonTest):
  """The functions of QOpcUaDeleteReferenceItem."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaDeleteReferenceItem()
    self.other = QOpcUaDeleteReferenceItem()

  def test_source_node_id(self) -> None:
    """What 'sourceNodeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaDeleteReferenceItem::sourceNodeId() const
    self.assertAnswer(one.sourceNodeId(), '')
    self.assertAnswer(other.sourceNodeId(), '')

  def test_reference_type_id(self) -> None:
    """What 'referenceTypeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaDeleteReferenceItem::referenceTypeId() const
    self.assertAnswer(one.referenceTypeId(), '')
    self.assertAnswer(other.referenceTypeId(), '')

  def test_is_forward_reference(self) -> None:
    """What 'isForwardReference' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaDeleteReferenceItem::isForwardReference() const
    self.assertAnswer(one.isForwardReference(), True)
    self.assertAnswer(other.isForwardReference(), True)

  def test_target_node_id(self) -> None:
    """What 'targetNodeId' answers."""
    one, other = self.one, self.other
    #  QOpcUaExpandedNodeId QOpcUaDeleteReferenceItem::targetNodeId() const
    given = one.targetNodeId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)
    given = other.targetNodeId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)

  def test_delete_bidirectional(self) -> None:
    """What 'deleteBidirectional' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaDeleteReferenceItem::deleteBidirectional() const
    self.assertAnswer(one.deleteBidirectional(), True)
    self.assertAnswer(other.deleteBidirectional(), True)

  def test_set_source_node_id(self) -> None:
    """What 'setSourceNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDeleteReferenceItem::setSourceNodeId(const QString
    #      &sourceNodeId)
    one.setSourceNodeId('Hello World')
    self.assertAnswer(one.sourceNodeId(), 'Hello World')
    other.setSourceNodeId('abcdefgh')
    self.assertAnswer(other.sourceNodeId(), 'abcdefgh')

  def test_set_reference_type_id(self) -> None:
    """What 'setReferenceTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDeleteReferenceItem::setReferenceTypeId(const QString
    #      &referenceTypeId)
    one.setReferenceTypeId('Hello World')
    self.assertAnswer(one.referenceTypeId(), 'Hello World')
    other.setReferenceTypeId('abcdefgh')
    self.assertAnswer(other.referenceTypeId(), 'abcdefgh')

  def test_set_is_forward_reference(self) -> None:
    """What 'setIsForwardReference' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDeleteReferenceItem::setIsForwardReference(bool
    #      isForwardReference)
    one.setIsForwardReference(True)
    other.setIsForwardReference(False)
    self.assertAnswer(other.isForwardReference(), False)

  def test_set_target_node_id(self) -> None:
    """What 'setTargetNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDeleteReferenceItem::setTargetNodeId(const
    #      QOpcUaExpandedNodeId &targetNodeId)
    one.setTargetNodeId(QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2))
    other.setTargetNodeId(QOpcUaExpandedNodeId())

  def test_set_delete_bidirectional(self) -> None:
    """What 'setDeleteBidirectional' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDeleteReferenceItem::setDeleteBidirectional(bool
    #      deleteBidirectional)
    one.setDeleteBidirectional(True)
    other.setDeleteBidirectional(False)
    self.assertAnswer(other.deleteBidirectional(), False)

  def test_made(self) -> None:
    """What a new QOpcUaDeleteReferenceItem answers."""
    one, other = self.one, self.other
    #  QOpcUaDeleteReferenceItem::QOpcUaDeleteReferenceItem()
    made = QOpcUaDeleteReferenceItem()
    #  QOpcUaDeleteReferenceItem::QOpcUaDeleteReferenceItem(const
    #      QOpcUaDeleteReferenceItem &other)
    made = QOpcUaDeleteReferenceItem(other)
    made = QOpcUaDeleteReferenceItem(one)
