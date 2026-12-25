"""
TestQDomAttr asks each function of QDomAttr what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomAttr, QDomNode

from tests.charon_test import CharonTest


class TestQDomAttr(CharonTest):
  """The functions of QDomAttr."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomAttr()
    self.other = QDomAttr()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QDomAttr::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_specified(self) -> None:
    """What 'specified' answers."""
    one, other = self.one, self.other
    #  bool QDomAttr::specified() const
    self.assertAnswer(one.specified(), False)
    self.assertAnswer(other.specified(), False)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QString QDomAttr::value() const
    self.assertAnswer(one.value(), '')
    self.assertAnswer(other.value(), '')

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomAttr::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.AttributeNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.AttributeNode)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QDomAttr::setValue(const QString &value)
    one.setValue('Hello World')
    other.setValue('abcdefgh')

  def test_made(self) -> None:
    """What a new QDomAttr answers."""
    one, other = self.one, self.other
    #  QDomAttr::QDomAttr()
    made = QDomAttr()
    #  QDomAttr::QDomAttr(const QDomAttr &attr)
    made = QDomAttr(other)
    made = QDomAttr(one)
