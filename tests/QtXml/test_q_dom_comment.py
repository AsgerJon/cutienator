"""
TestQDomComment asks each function of QDomComment what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomComment, QDomNode

from tests.charon_test import CharonTest


class TestQDomComment(CharonTest):
  """The functions of QDomComment."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomComment()
    self.other = QDomComment()

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomComment::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.CommentNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.CommentNode)

  def test_made(self) -> None:
    """What a new QDomComment answers."""
    one, other = self.one, self.other
    #  QDomComment::QDomComment()
    made = QDomComment()
    #  QDomComment::QDomComment(const QDomComment &comment)
    made = QDomComment(other)
    made = QDomComment(one)
