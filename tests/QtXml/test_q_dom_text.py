"""
TestQDomText asks each function of QDomText what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomNode, QDomText

from tests.charon_test import CharonTest


class TestQDomText(CharonTest):
  """The functions of QDomText."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomText()
    self.other = QDomText()

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomText::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.TextNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.TextNode)

  def test_made(self) -> None:
    """What a new QDomText answers."""
    one, other = self.one, self.other
    #  QDomText::QDomText()
    made = QDomText()
    #  QDomText::QDomText(const QDomText &text)
    made = QDomText(other)
    made = QDomText(one)

  def test_split_text(self) -> None:
    """What 'splitText' answers."""
    one, other = self.one, self.other
    #  QDomText QDomText::splitText(int offset)
    given = one.splitText(2)
    self.assertIs(type(given), QDomText)
    given = other.splitText(3)
    self.assertIs(type(given), QDomText)
