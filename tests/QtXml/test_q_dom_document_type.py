"""
TestQDomDocumentType asks each function of QDomDocumentType what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomDocumentType, QDomNamedNodeMap, QDomNode

from tests.charon_test import CharonTest


class TestQDomDocumentType(CharonTest):
  """The functions of QDomDocumentType."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomDocumentType()
    self.other = QDomDocumentType()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QDomDocumentType::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_entities(self) -> None:
    """What 'entities' answers."""
    one, other = self.one, self.other
    #  QDomNamedNodeMap QDomDocumentType::entities() const
    given = one.entities()
    self.assertIs(type(given), QDomNamedNodeMap)
    given = other.entities()
    self.assertIs(type(given), QDomNamedNodeMap)

  def test_notations(self) -> None:
    """What 'notations' answers."""
    one, other = self.one, self.other
    #  QDomNamedNodeMap QDomDocumentType::notations() const
    given = one.notations()
    self.assertIs(type(given), QDomNamedNodeMap)
    given = other.notations()
    self.assertIs(type(given), QDomNamedNodeMap)

  def test_public_id(self) -> None:
    """What 'publicId' answers."""
    one, other = self.one, self.other
    #  QString QDomDocumentType::publicId() const
    self.assertAnswer(one.publicId(), '')
    self.assertAnswer(other.publicId(), '')

  def test_system_id(self) -> None:
    """What 'systemId' answers."""
    one, other = self.one, self.other
    #  QString QDomDocumentType::systemId() const
    self.assertAnswer(one.systemId(), '')
    self.assertAnswer(other.systemId(), '')

  def test_internal_subset(self) -> None:
    """What 'internalSubset' answers."""
    one, other = self.one, self.other
    #  QString QDomDocumentType::internalSubset() const
    self.assertAnswer(one.internalSubset(), '')
    self.assertAnswer(other.internalSubset(), '')

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomDocumentType::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.DocumentTypeNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.DocumentTypeNode)

  def test_made(self) -> None:
    """What a new QDomDocumentType answers."""
    one, other = self.one, self.other
    #  QDomDocumentType::QDomDocumentType()
    made = QDomDocumentType()
    #  QDomDocumentType::QDomDocumentType(const QDomDocumentType
    #      &documentType)
    made = QDomDocumentType(other)
    made = QDomDocumentType(one)
