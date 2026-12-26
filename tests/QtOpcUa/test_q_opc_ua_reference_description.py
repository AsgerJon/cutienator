"""
TestQOpcUaReferenceDescription asks each function of
QOpcUaReferenceDescription what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaExpandedNodeId
from cutienator.QtOpcUa import QOpcUaLocalizedText, QOpcUaQualifiedName
from cutienator.QtOpcUa import QOpcUaReferenceDescription

from tests.charon_test import CharonTest


class TestQOpcUaReferenceDescription(CharonTest):
  """The functions of QOpcUaReferenceDescription."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaReferenceDescription()
    self.other = QOpcUaReferenceDescription()

  def test_ref_type_id(self) -> None:
    """What 'refTypeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaReferenceDescription::refTypeId() const
    self.assertAnswer(one.refTypeId(), '')
    self.assertAnswer(other.refTypeId(), '')

  def test_target_node_id(self) -> None:
    """What 'targetNodeId' answers."""
    one, other = self.one, self.other
    #  QOpcUaExpandedNodeId QOpcUaReferenceDescription::targetNodeId() const
    given = one.targetNodeId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)
    given = other.targetNodeId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)

  def test_browse_name(self) -> None:
    """What 'browseName' answers."""
    one, other = self.one, self.other
    #  QOpcUaQualifiedName QOpcUaReferenceDescription::browseName() const
    given = one.browseName()
    self.assertIs(type(given), QOpcUaQualifiedName)
    given = other.browseName()
    self.assertIs(type(given), QOpcUaQualifiedName)

  def test_display_name(self) -> None:
    """What 'displayName' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaReferenceDescription::displayName() const
    given = one.displayName()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.displayName()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_node_class(self) -> None:
    """What 'nodeClass' answers."""
    one, other = self.one, self.other
    #  QOpcUa::NodeClass QOpcUaReferenceDescription::nodeClass() const
    self.assertAnswer(one.nodeClass(), QOpcUa.NodeClass.Object)
    self.assertAnswer(other.nodeClass(), QOpcUa.NodeClass.Object)

  def test_is_forward_reference(self) -> None:
    """What 'isForwardReference' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaReferenceDescription::isForwardReference() const
    self.assertAnswer(one.isForwardReference(), True)
    self.assertAnswer(other.isForwardReference(), True)

  def test_type_definition(self) -> None:
    """What 'typeDefinition' answers."""
    one, other = self.one, self.other
    #  QOpcUaExpandedNodeId QOpcUaReferenceDescription::typeDefinition()
    #      const
    given = one.typeDefinition()
    self.assertIs(type(given), QOpcUaExpandedNodeId)
    given = other.typeDefinition()
    self.assertIs(type(given), QOpcUaExpandedNodeId)

  def test_set_ref_type_id(self) -> None:
    """What 'setRefTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReferenceDescription::setRefTypeId(const QString
    #      &refTypeId)
    one.setRefTypeId('Hello World')
    self.assertAnswer(one.refTypeId(), 'Hello World')
    other.setRefTypeId('abcdefgh')
    self.assertAnswer(other.refTypeId(), 'abcdefgh')

  def test_set_target_node_id(self) -> None:
    """What 'setTargetNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReferenceDescription::setTargetNodeId(const
    #      QOpcUaExpandedNodeId &targetNodeId)
    one.setTargetNodeId(QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2))
    other.setTargetNodeId(QOpcUaExpandedNodeId())

  def test_set_browse_name(self) -> None:
    """What 'setBrowseName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReferenceDescription::setBrowseName(const
    #      QOpcUaQualifiedName &browseName)
    one.setBrowseName(QOpcUaQualifiedName(2, 'Hello World'))
    other.setBrowseName(QOpcUaQualifiedName())

  def test_set_display_name(self) -> None:
    """What 'setDisplayName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReferenceDescription::setDisplayName(const
    #      QOpcUaLocalizedText &displayName)
    one.setDisplayName(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    other.setDisplayName(QOpcUaLocalizedText())

  def test_set_node_class(self) -> None:
    """What 'setNodeClass' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReferenceDescription::setNodeClass(QOpcUa::NodeClass
    #      nodeClass)
    one.setNodeClass(QOpcUa.NodeClass.Object)
    other.setNodeClass(QOpcUa.NodeClass.View)
    self.assertAnswer(other.nodeClass(), QOpcUa.NodeClass.View)

  def test_set_is_forward_reference(self) -> None:
    """What 'setIsForwardReference' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReferenceDescription::setIsForwardReference(bool
    #      isForwardReference)
    one.setIsForwardReference(True)
    other.setIsForwardReference(False)
    self.assertAnswer(other.isForwardReference(), False)

  def test_set_type_definition(self) -> None:
    """What 'setTypeDefinition' answers."""
    one, other = self.one, self.other
    #  void QOpcUaReferenceDescription::setTypeDefinition(const
    #      QOpcUaExpandedNodeId &typeDefinition)
    one.setTypeDefinition(QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2))
    other.setTypeDefinition(QOpcUaExpandedNodeId())

  def test_made(self) -> None:
    """What a new QOpcUaReferenceDescription answers."""
    one, other = self.one, self.other
    #  QOpcUaReferenceDescription::QOpcUaReferenceDescription()
    made = QOpcUaReferenceDescription()
    #  QOpcUaReferenceDescription::QOpcUaReferenceDescription(const
    #      QOpcUaReferenceDescription &other)
    made = QOpcUaReferenceDescription(other)
    made = QOpcUaReferenceDescription(one)
