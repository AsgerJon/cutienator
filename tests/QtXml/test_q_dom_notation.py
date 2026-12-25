"""
TestQDomNotation asks each function of QDomNotation what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomNode, QDomNotation

from tests.charon_test import CharonTest


class TestQDomNotation(CharonTest):
  """The functions of QDomNotation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomNotation()
    self.other = QDomNotation()

  def test_public_id(self) -> None:
    """What 'publicId' answers."""
    one, other = self.one, self.other
    #  QString QDomNotation::publicId() const
    self.assertAnswer(one.publicId(), '')
    self.assertAnswer(other.publicId(), '')

  def test_system_id(self) -> None:
    """What 'systemId' answers."""
    one, other = self.one, self.other
    #  QString QDomNotation::systemId() const
    self.assertAnswer(one.systemId(), '')
    self.assertAnswer(other.systemId(), '')

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomNotation::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.NotationNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.NotationNode)

  def test_made(self) -> None:
    """What a new QDomNotation answers."""
    one, other = self.one, self.other
    #  QDomNotation::QDomNotation()
    made = QDomNotation()
    #  QDomNotation::QDomNotation(const QDomNotation &notation)
    made = QDomNotation(other)
    made = QDomNotation(one)
