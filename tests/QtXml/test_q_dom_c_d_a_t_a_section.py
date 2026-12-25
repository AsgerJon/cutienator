"""
TestQDomCDATASection asks each function of QDomCDATASection what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomCDATASection, QDomNode

from tests.charon_test import CharonTest


class TestQDomCDATASection(CharonTest):
  """The functions of QDomCDATASection."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomCDATASection()
    self.other = QDomCDATASection()

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomCDATASection::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.CDATASectionNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.CDATASectionNode)

  def test_made(self) -> None:
    """What a new QDomCDATASection answers."""
    one, other = self.one, self.other
    #  QDomCDATASection::QDomCDATASection()
    made = QDomCDATASection()
    #  QDomCDATASection::QDomCDATASection(const QDomCDATASection
    #      &cdataSection)
    made = QDomCDATASection(other)
    made = QDomCDATASection(one)
