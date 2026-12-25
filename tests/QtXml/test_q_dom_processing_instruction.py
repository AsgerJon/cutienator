"""
TestQDomProcessingInstruction asks each function of QDomProcessingInstruction
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomNode, QDomProcessingInstruction

from tests.charon_test import CharonTest


class TestQDomProcessingInstruction(CharonTest):
  """The functions of QDomProcessingInstruction."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomProcessingInstruction()
    self.other = QDomProcessingInstruction()

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  QString QDomProcessingInstruction::target() const
    self.assertAnswer(one.target(), '')
    self.assertAnswer(other.target(), '')

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QString QDomProcessingInstruction::data() const
    self.assertAnswer(one.data(), '')
    self.assertAnswer(other.data(), '')

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomProcessingInstruction::nodeType() const
    self.assertAnswer(
        one.nodeType(), QDomNode.NodeType.ProcessingInstructionNode)
    self.assertAnswer(
        other.nodeType(), QDomNode.NodeType.ProcessingInstructionNode)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QDomProcessingInstruction::setData(const QString &data)
    one.setData('Hello World')
    other.setData('abcdefgh')

  def test_made(self) -> None:
    """What a new QDomProcessingInstruction answers."""
    one, other = self.one, self.other
    #  QDomProcessingInstruction::QDomProcessingInstruction()
    made = QDomProcessingInstruction()
    #  QDomProcessingInstruction::QDomProcessingInstruction(const
    #      QDomProcessingInstruction &processingInstruction)
    made = QDomProcessingInstruction(other)
    made = QDomProcessingInstruction(one)
