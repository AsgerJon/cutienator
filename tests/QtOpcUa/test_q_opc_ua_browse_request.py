"""
TestQOpcUaBrowseRequest asks each function of QOpcUaBrowseRequest what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaBrowseRequest

from tests.charon_test import CharonTest


class TestQOpcUaBrowseRequest(CharonTest):
  """The functions of QOpcUaBrowseRequest."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaBrowseRequest()
    self.other = QOpcUaBrowseRequest()

  def test_browse_direction(self) -> None:
    """What 'browseDirection' answers."""
    one, other = self.one, self.other
    #  QOpcUaBrowseRequest::BrowseDirection
    #      QOpcUaBrowseRequest::browseDirection() const
    self.assertAnswer(
        one.browseDirection(), QOpcUaBrowseRequest.BrowseDirection.Forward)
    self.assertAnswer(
        other.browseDirection(), QOpcUaBrowseRequest.BrowseDirection.Forward)

  def test_reference_type_id(self) -> None:
    """What 'referenceTypeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaBrowseRequest::referenceTypeId() const
    self.assertAnswer(one.referenceTypeId(), '')
    self.assertAnswer(other.referenceTypeId(), '')

  def test_include_subtypes(self) -> None:
    """What 'includeSubtypes' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaBrowseRequest::includeSubtypes() const
    self.assertAnswer(one.includeSubtypes(), False)
    self.assertAnswer(other.includeSubtypes(), False)

  def test_node_class_mask(self) -> None:
    """What 'nodeClassMask' answers."""
    one, other = self.one, self.other
    #  QOpcUa::NodeClasses QOpcUaBrowseRequest::nodeClassMask() const
    self.assertAnswer(one.nodeClassMask(), QOpcUa.NodeClasses.Undefined)
    self.assertAnswer(other.nodeClassMask(), QOpcUa.NodeClasses.Undefined)

  def test_set_reference_type_id(self) -> None:
    """What 'setReferenceTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaBrowseRequest::setReferenceTypeId(const QString
    #      &referenceTypeId)
    one.setReferenceTypeId('Hello World')
    self.assertAnswer(one.referenceTypeId(), 'Hello World')
    other.setReferenceTypeId('abcdefgh')
    self.assertAnswer(other.referenceTypeId(), 'abcdefgh')
    #  void QOpcUaBrowseRequest::setReferenceTypeId(QOpcUa::ReferenceTypeId
    #      referenceTypeId)
    one.setReferenceTypeId(QOpcUa.ReferenceTypeId.References)
    self.assertAnswer(one.referenceTypeId(), 'ns=0;i=31')
    other.setReferenceTypeId(QOpcUa.ReferenceTypeId.HasReferenceDescription)
    self.assertAnswer(other.referenceTypeId(), 'ns=0;i=32679')

  def test_set_include_subtypes(self) -> None:
    """What 'setIncludeSubtypes' answers."""
    one, other = self.one, self.other
    #  void QOpcUaBrowseRequest::setIncludeSubtypes(bool includeSubtypes)
    one.setIncludeSubtypes(True)
    self.assertAnswer(one.includeSubtypes(), True)
    other.setIncludeSubtypes(False)

  def test_made(self) -> None:
    """What a new QOpcUaBrowseRequest answers."""
    one, other = self.one, self.other
    #  QOpcUaBrowseRequest::QOpcUaBrowseRequest()
    made = QOpcUaBrowseRequest()
    #  QOpcUaBrowseRequest::QOpcUaBrowseRequest(const QOpcUaBrowseRequest
    #      &other)
    made = QOpcUaBrowseRequest(other)
    made = QOpcUaBrowseRequest(one)

  def test_set_browse_direction(self) -> None:
    """What 'setBrowseDirection' answers."""
    one, other = self.one, self.other
    #  void QOpcUaBrowseRequest::setBrowseDirection(const
    #      QOpcUaBrowseRequest::BrowseDirection &browseDirection)
    one.setBrowseDirection(QOpcUaBrowseRequest.BrowseDirection.Inverse)
    self.assertAnswer(
        one.browseDirection(), QOpcUaBrowseRequest.BrowseDirection.Inverse)
    other.setBrowseDirection(QOpcUaBrowseRequest.BrowseDirection.Both)
    self.assertAnswer(
        other.browseDirection(), QOpcUaBrowseRequest.BrowseDirection.Both)

  def test_set_node_class_mask(self) -> None:
    """What 'setNodeClassMask' answers."""
    one, other = self.one, self.other
    #  void QOpcUaBrowseRequest::setNodeClassMask(const QOpcUa::NodeClasses
    #      &nodeClassMask)
    one.setNodeClassMask(QOpcUa.NodeClasses.Object)
    self.assertAnswer(one.nodeClassMask(), QOpcUa.NodeClasses.Object)
    other.setNodeClassMask(QOpcUa.NodeClasses.View)
    self.assertAnswer(other.nodeClassMask(), QOpcUa.NodeClasses.View)
