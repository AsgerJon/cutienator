"""
TestQDomEntityReference asks each function of QDomEntityReference what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomEntityReference, QDomNode

from tests.charon_test import CharonTest


class TestQDomEntityReference(CharonTest):
  """The functions of QDomEntityReference."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomEntityReference()
    self.other = QDomEntityReference()

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomEntityReference::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.EntityReferenceNode)
    self.assertAnswer(
        other.nodeType(), QDomNode.NodeType.EntityReferenceNode)

  def test_made(self) -> None:
    """What a new QDomEntityReference answers."""
    one, other = self.one, self.other
    #  QDomEntityReference::QDomEntityReference()
    made = QDomEntityReference()
    #  QDomEntityReference::QDomEntityReference(const QDomEntityReference
    #      &entityReference)
    made = QDomEntityReference(other)
    made = QDomEntityReference(one)
