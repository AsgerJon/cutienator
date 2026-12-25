"""
TestQDomElement asks each function of QDomElement what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomAttr, QDomElement, QDomNamedNodeMap
from cutienator.QtXml import QDomNode, QDomNodeList

from tests.charon_test import CharonTest


class TestQDomElement(CharonTest):
  """The functions of QDomElement."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomElement()
    self.other = QDomElement()

  def test_attribute(self) -> None:
    """What 'attribute' answers."""
    one, other = self.one, self.other
    #  QString QDomElement::attribute(const QString &name, const QString
    #      &defValue) const
    self.assertAnswer(one.attribute('Hello World', 'abcdefgh'), 'abcdefgh')
    self.assertAnswer(other.attribute('abcdefgh', 'x=1; y=2'), 'x=1; y=2')
    self.assertAnswer(one.attribute('Hello World'), '')

  def test_elements_by_tag_name(self) -> None:
    """What 'elementsByTagName' answers."""
    one, other = self.one, self.other
    #  QDomNodeList QDomElement::elementsByTagName(const QString &tagname)
    #      const
    given = one.elementsByTagName('Hello World')
    self.assertIs(type(given), QDomNodeList)
    given = other.elementsByTagName('abcdefgh')
    self.assertIs(type(given), QDomNodeList)

  def test_has_attribute(self) -> None:
    """What 'hasAttribute' answers."""
    one, other = self.one, self.other
    #  bool QDomElement::hasAttribute(const QString &name) const
    self.assertAnswer(one.hasAttribute('Hello World'), False)
    self.assertAnswer(other.hasAttribute('abcdefgh'), False)
    self.assertAnswer(one.hasAttribute('x=1; y=2'), False)
    self.assertAnswer(other.hasAttribute('Hello World'), False)

  def test_attribute_ns(self) -> None:
    """What 'attributeNS' answers."""
    one, other = self.one, self.other
    #  QString QDomElement::attributeNS(const QString &nsURI, const QString
    #      &localName, const QString &defValue) const
    self.assertAnswer(
        one.attributeNS('Hello World', 'abcdefgh', 'x=1; y=2'), 'x=1; y=2')
    self.assertAnswer(
        other.attributeNS('abcdefgh', 'x=1; y=2', 'Hello World'),
        'Hello World')
    self.assertAnswer(one.attributeNS('Hello World', 'abcdefgh'), '')

  def test_elements_by_tag_name_ns(self) -> None:
    """What 'elementsByTagNameNS' answers."""
    one, other = self.one, self.other
    #  QDomNodeList QDomElement::elementsByTagNameNS(const QString &nsURI,
    #      const QString &localName) const
    given = one.elementsByTagNameNS('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomNodeList)
    given = other.elementsByTagNameNS('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomNodeList)

  def test_has_attribute_ns(self) -> None:
    """What 'hasAttributeNS' answers."""
    one, other = self.one, self.other
    #  bool QDomElement::hasAttributeNS(const QString &nsURI, const QString
    #      &localName) const
    self.assertAnswer(one.hasAttributeNS('Hello World', 'abcdefgh'), False)
    self.assertAnswer(other.hasAttributeNS('abcdefgh', 'x=1; y=2'), False)
    self.assertAnswer(one.hasAttributeNS('x=1; y=2', 'Hello World'), False)
    self.assertAnswer(other.hasAttributeNS('Hello World', 'abcdefgh'), False)

  def test_tag_name(self) -> None:
    """What 'tagName' answers."""
    one, other = self.one, self.other
    #  QString QDomElement::tagName() const
    self.assertAnswer(one.tagName(), '')
    self.assertAnswer(other.tagName(), '')

  def test_attributes(self) -> None:
    """What 'attributes' answers."""
    one, other = self.one, self.other
    #  QDomNamedNodeMap QDomElement::attributes() const
    given = one.attributes()
    self.assertIs(type(given), QDomNamedNodeMap)
    given = other.attributes()
    self.assertIs(type(given), QDomNamedNodeMap)

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomElement::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.ElementNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.ElementNode)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QDomElement::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QDomElement::setAttribute(const QString &name, const QString
    #      &value)
    one.setAttribute('Hello World', 'abcdefgh')
    other.setAttribute('abcdefgh', 'x=1; y=2')
    #  void QDomElement::setAttribute(const QString &name, qlonglong value)
    one.setAttribute('Hello World', 2)
    other.setAttribute('abcdefgh', 3)
    #  void QDomElement::setAttribute(const QString &name, double value)
    one.setAttribute('Hello World', 1.5)
    other.setAttribute('abcdefgh', 0.25)

  def test_set_attribute_node(self) -> None:
    """What 'setAttributeNode' answers."""
    one, other = self.one, self.other
    #  QDomAttr QDomElement::setAttributeNode(const QDomAttr &newAttr)
    given = one.setAttributeNode(QDomAttr())
    self.assertIs(type(given), QDomAttr)
    given = other.setAttributeNode(QDomAttr())
    self.assertIs(type(given), QDomAttr)

  def test_set_attribute_ns(self) -> None:
    """What 'setAttributeNS' answers."""
    one, other = self.one, self.other
    #  void QDomElement::setAttributeNS(const QString &nsURI, const QString
    #      &qName, const QString &value)
    one.setAttributeNS('Hello World', 'abcdefgh', 'x=1; y=2')
    other.setAttributeNS('abcdefgh', 'x=1; y=2', 'Hello World')
    #  void QDomElement::setAttributeNS(const QString &nsURI, const QString
    #      &qName, qlonglong value)
    one.setAttributeNS('Hello World', 'abcdefgh', 2)
    other.setAttributeNS('abcdefgh', 'x=1; y=2', 3)
    #  void QDomElement::setAttributeNS(const QString &nsURI, const QString
    #      &qName, double value)
    one.setAttributeNS('Hello World', 'abcdefgh', 1.5)
    other.setAttributeNS('abcdefgh', 'x=1; y=2', 0.25)

  def test_set_attribute_node_ns(self) -> None:
    """What 'setAttributeNodeNS' answers."""
    one, other = self.one, self.other
    #  QDomAttr QDomElement::setAttributeNodeNS(const QDomAttr &newAttr)
    given = one.setAttributeNodeNS(QDomAttr())
    self.assertIs(type(given), QDomAttr)
    given = other.setAttributeNodeNS(QDomAttr())
    self.assertIs(type(given), QDomAttr)

  def test_set_tag_name(self) -> None:
    """What 'setTagName' answers."""
    one, other = self.one, self.other
    #  void QDomElement::setTagName(const QString &name)
    one.setTagName('Hello World')
    other.setTagName('abcdefgh')

  def test_made(self) -> None:
    """What a new QDomElement answers."""
    one, other = self.one, self.other
    #  QDomElement::QDomElement()
    made = QDomElement()
    #  QDomElement::QDomElement(const QDomElement &element)
    made = QDomElement(other)
    made = QDomElement(one)

  def test_attribute_node(self) -> None:
    """What 'attributeNode' answers."""
    one, other = self.one, self.other
    #  QDomAttr QDomElement::attributeNode(const QString &name)
    given = one.attributeNode('Hello World')
    self.assertIs(type(given), QDomAttr)
    given = other.attributeNode('abcdefgh')
    self.assertIs(type(given), QDomAttr)

  def test_remove_attribute_node(self) -> None:
    """What 'removeAttributeNode' answers."""
    one, other = self.one, self.other
    #  QDomAttr QDomElement::removeAttributeNode(const QDomAttr &oldAttr)
    given = one.removeAttributeNode(QDomAttr())
    self.assertIs(type(given), QDomAttr)
    given = other.removeAttributeNode(QDomAttr())
    self.assertIs(type(given), QDomAttr)

  def test_attribute_node_ns(self) -> None:
    """What 'attributeNodeNS' answers."""
    one, other = self.one, self.other
    #  QDomAttr QDomElement::attributeNodeNS(const QString &nsURI, const
    #      QString &localName)
    given = one.attributeNodeNS('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomAttr)
    given = other.attributeNodeNS('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomAttr)
