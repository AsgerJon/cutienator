"""
TestQDomDocumentFragment asks each function of QDomDocumentFragment what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomDocumentFragment, QDomNode

from tests.charon_test import CharonTest


class TestQDomDocumentFragment(CharonTest):
  """The functions of QDomDocumentFragment."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomDocumentFragment()
    self.other = QDomDocumentFragment()

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomDocumentFragment::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.DocumentFragmentNode)
    self.assertAnswer(
        other.nodeType(), QDomNode.NodeType.DocumentFragmentNode)

  def test_made(self) -> None:
    """What a new QDomDocumentFragment answers."""
    one, other = self.one, self.other
    #  QDomDocumentFragment::QDomDocumentFragment()
    made = QDomDocumentFragment()
    #  QDomDocumentFragment::QDomDocumentFragment(const QDomDocumentFragment
    #      &documentFragment)
    made = QDomDocumentFragment(other)
    made = QDomDocumentFragment(one)
