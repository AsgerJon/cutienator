"""
TestQDomEntity asks each function of QDomEntity what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomEntity, QDomNode

from tests.charon_test import CharonTest


class TestQDomEntity(CharonTest):
  """The functions of QDomEntity."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomEntity()
    self.other = QDomEntity()

  def test_public_id(self) -> None:
    """What 'publicId' answers."""
    one, other = self.one, self.other
    #  QString QDomEntity::publicId() const
    self.assertAnswer(one.publicId(), '')
    self.assertAnswer(other.publicId(), '')

  def test_system_id(self) -> None:
    """What 'systemId' answers."""
    one, other = self.one, self.other
    #  QString QDomEntity::systemId() const
    self.assertAnswer(one.systemId(), '')
    self.assertAnswer(other.systemId(), '')

  def test_notation_name(self) -> None:
    """What 'notationName' answers."""
    one, other = self.one, self.other
    #  QString QDomEntity::notationName() const
    self.assertAnswer(one.notationName(), '')
    self.assertAnswer(other.notationName(), '')

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomEntity::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.EntityNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.EntityNode)

  def test_made(self) -> None:
    """What a new QDomEntity answers."""
    one, other = self.one, self.other
    #  QDomEntity::QDomEntity()
    made = QDomEntity()
    #  QDomEntity::QDomEntity(const QDomEntity &entity)
    made = QDomEntity(other)
    made = QDomEntity(one)
