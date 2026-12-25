"""
TestQDomNode asks each function of QDomNode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomAttr, QDomCDATASection, QDomCharacterData
from cutienator.QtXml import QDomComment, QDomDocument, QDomDocumentFragment
from cutienator.QtXml import QDomDocumentType, QDomElement, QDomEntity
from cutienator.QtXml import QDomEntityReference, QDomNamedNodeMap, QDomNode
from cutienator.QtXml import QDomNodeList, QDomNotation
from cutienator.QtXml import QDomProcessingInstruction, QDomText

from tests.charon_test import CharonTest


class TestQDomNode(CharonTest):
  """The functions of QDomNode."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomNode()
    self.other = QDomNode()

  def test_has_child_nodes(self) -> None:
    """What 'hasChildNodes' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::hasChildNodes() const
    self.assertAnswer(one.hasChildNodes(), False)
    self.assertAnswer(other.hasChildNodes(), False)

  def test_clone_node(self) -> None:
    """What 'cloneNode' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::cloneNode(bool deep) const
    given = one.cloneNode(True)
    self.assertIs(type(given), QDomNode)
    given = other.cloneNode(False)
    self.assertIs(type(given), QDomNode)
    given = one.cloneNode()
    self.assertIs(type(given), QDomNode)

  def test_is_supported(self) -> None:
    """What 'isSupported' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isSupported(const QString &feature, const QString
    #      &version) const
    self.assertAnswer(one.isSupported('Hello World', 'abcdefgh'), False)
    self.assertAnswer(other.isSupported('abcdefgh', 'x=1; y=2'), False)
    self.assertAnswer(one.isSupported('x=1; y=2', 'Hello World'), False)
    self.assertAnswer(other.isSupported('Hello World', 'abcdefgh'), False)

  def test_node_name(self) -> None:
    """What 'nodeName' answers."""
    one, other = self.one, self.other
    #  QString QDomNode::nodeName() const
    self.assertAnswer(one.nodeName(), '')
    self.assertAnswer(other.nodeName(), '')

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  NodeType QDomNode::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.BaseNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.BaseNode)

  def test_parent_node(self) -> None:
    """What 'parentNode' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::parentNode() const
    given = one.parentNode()
    self.assertIs(type(given), QDomNode)
    given = other.parentNode()
    self.assertIs(type(given), QDomNode)

  def test_child_nodes(self) -> None:
    """What 'childNodes' answers."""
    one, other = self.one, self.other
    #  QDomNodeList QDomNode::childNodes() const
    given = one.childNodes()
    self.assertIs(type(given), QDomNodeList)
    given = other.childNodes()
    self.assertIs(type(given), QDomNodeList)

  def test_first_child(self) -> None:
    """What 'firstChild' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::firstChild() const
    given = one.firstChild()
    self.assertIs(type(given), QDomNode)
    given = other.firstChild()
    self.assertIs(type(given), QDomNode)

  def test_last_child(self) -> None:
    """What 'lastChild' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::lastChild() const
    given = one.lastChild()
    self.assertIs(type(given), QDomNode)
    given = other.lastChild()
    self.assertIs(type(given), QDomNode)

  def test_previous_sibling(self) -> None:
    """What 'previousSibling' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::previousSibling() const
    given = one.previousSibling()
    self.assertIs(type(given), QDomNode)
    given = other.previousSibling()
    self.assertIs(type(given), QDomNode)

  def test_next_sibling(self) -> None:
    """What 'nextSibling' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::nextSibling() const
    given = one.nextSibling()
    self.assertIs(type(given), QDomNode)
    given = other.nextSibling()
    self.assertIs(type(given), QDomNode)

  def test_attributes(self) -> None:
    """What 'attributes' answers."""
    one, other = self.one, self.other
    #  QDomNamedNodeMap QDomNode::attributes() const
    given = one.attributes()
    self.assertIs(type(given), QDomNamedNodeMap)
    given = other.attributes()
    self.assertIs(type(given), QDomNamedNodeMap)

  def test_owner_document(self) -> None:
    """What 'ownerDocument' answers."""
    one, other = self.one, self.other
    #  QDomDocument QDomNode::ownerDocument() const
    given = one.ownerDocument()
    self.assertIs(type(given), QDomDocument)
    given = other.ownerDocument()
    self.assertIs(type(given), QDomDocument)

  def test_namespace_uri(self) -> None:
    """What 'namespaceURI' answers."""
    one, other = self.one, self.other
    #  QString QDomNode::namespaceURI() const
    self.assertAnswer(one.namespaceURI(), '')
    self.assertAnswer(other.namespaceURI(), '')

  def test_local_name(self) -> None:
    """What 'localName' answers."""
    one, other = self.one, self.other
    #  QString QDomNode::localName() const
    self.assertAnswer(one.localName(), '')
    self.assertAnswer(other.localName(), '')

  def test_has_attributes(self) -> None:
    """What 'hasAttributes' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::hasAttributes() const
    self.assertAnswer(one.hasAttributes(), False)
    self.assertAnswer(other.hasAttributes(), False)

  def test_node_value(self) -> None:
    """What 'nodeValue' answers."""
    one, other = self.one, self.other
    #  QString QDomNode::nodeValue() const
    self.assertAnswer(one.nodeValue(), '')
    self.assertAnswer(other.nodeValue(), '')

  def test_prefix(self) -> None:
    """What 'prefix' answers."""
    one, other = self.one, self.other
    #  QString QDomNode::prefix() const
    self.assertAnswer(one.prefix(), '')
    self.assertAnswer(other.prefix(), '')

  def test_is_attr(self) -> None:
    """What 'isAttr' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isAttr() const
    self.assertAnswer(one.isAttr(), False)
    self.assertAnswer(other.isAttr(), False)

  def test_is_cdatasection(self) -> None:
    """What 'isCDATASection' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isCDATASection() const
    self.assertAnswer(one.isCDATASection(), False)
    self.assertAnswer(other.isCDATASection(), False)

  def test_is_document_fragment(self) -> None:
    """What 'isDocumentFragment' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isDocumentFragment() const
    self.assertAnswer(one.isDocumentFragment(), False)
    self.assertAnswer(other.isDocumentFragment(), False)

  def test_is_document(self) -> None:
    """What 'isDocument' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isDocument() const
    self.assertAnswer(one.isDocument(), False)
    self.assertAnswer(other.isDocument(), False)

  def test_is_document_type(self) -> None:
    """What 'isDocumentType' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isDocumentType() const
    self.assertAnswer(one.isDocumentType(), False)
    self.assertAnswer(other.isDocumentType(), False)

  def test_is_element(self) -> None:
    """What 'isElement' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isElement() const
    self.assertAnswer(one.isElement(), False)
    self.assertAnswer(other.isElement(), False)

  def test_is_entity_reference(self) -> None:
    """What 'isEntityReference' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isEntityReference() const
    self.assertAnswer(one.isEntityReference(), False)
    self.assertAnswer(other.isEntityReference(), False)

  def test_is_text(self) -> None:
    """What 'isText' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isText() const
    self.assertAnswer(one.isText(), False)
    self.assertAnswer(other.isText(), False)

  def test_is_entity(self) -> None:
    """What 'isEntity' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isEntity() const
    self.assertAnswer(one.isEntity(), False)
    self.assertAnswer(other.isEntity(), False)

  def test_is_notation(self) -> None:
    """What 'isNotation' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isNotation() const
    self.assertAnswer(one.isNotation(), False)
    self.assertAnswer(other.isNotation(), False)

  def test_is_processing_instruction(self) -> None:
    """What 'isProcessingInstruction' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isProcessingInstruction() const
    self.assertAnswer(one.isProcessingInstruction(), False)
    self.assertAnswer(other.isProcessingInstruction(), False)

  def test_is_character_data(self) -> None:
    """What 'isCharacterData' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isCharacterData() const
    self.assertAnswer(one.isCharacterData(), False)
    self.assertAnswer(other.isCharacterData(), False)

  def test_is_comment(self) -> None:
    """What 'isComment' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isComment() const
    self.assertAnswer(one.isComment(), False)
    self.assertAnswer(other.isComment(), False)

  def test_named_item(self) -> None:
    """What 'namedItem' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::namedItem(const QString &name) const
    given = one.namedItem('Hello World')
    self.assertIs(type(given), QDomNode)
    given = other.namedItem('abcdefgh')
    self.assertIs(type(given), QDomNode)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_to_attr(self) -> None:
    """What 'toAttr' answers."""
    one, other = self.one, self.other
    #  QDomAttr QDomNode::toAttr() const
    given = one.toAttr()
    self.assertIs(type(given), QDomAttr)
    given = other.toAttr()
    self.assertIs(type(given), QDomAttr)

  def test_to_cdatasection(self) -> None:
    """What 'toCDATASection' answers."""
    one, other = self.one, self.other
    #  QDomCDATASection QDomNode::toCDATASection() const
    given = one.toCDATASection()
    self.assertIs(type(given), QDomCDATASection)
    given = other.toCDATASection()
    self.assertIs(type(given), QDomCDATASection)

  def test_to_document_fragment(self) -> None:
    """What 'toDocumentFragment' answers."""
    one, other = self.one, self.other
    #  QDomDocumentFragment QDomNode::toDocumentFragment() const
    given = one.toDocumentFragment()
    self.assertIs(type(given), QDomDocumentFragment)
    given = other.toDocumentFragment()
    self.assertIs(type(given), QDomDocumentFragment)

  def test_to_document(self) -> None:
    """What 'toDocument' answers."""
    one, other = self.one, self.other
    #  QDomDocument QDomNode::toDocument() const
    given = one.toDocument()
    self.assertIs(type(given), QDomDocument)
    given = other.toDocument()
    self.assertIs(type(given), QDomDocument)

  def test_to_document_type(self) -> None:
    """What 'toDocumentType' answers."""
    one, other = self.one, self.other
    #  QDomDocumentType QDomNode::toDocumentType() const
    given = one.toDocumentType()
    self.assertIs(type(given), QDomDocumentType)
    given = other.toDocumentType()
    self.assertIs(type(given), QDomDocumentType)

  def test_to_element(self) -> None:
    """What 'toElement' answers."""
    one, other = self.one, self.other
    #  QDomElement QDomNode::toElement() const
    given = one.toElement()
    self.assertIs(type(given), QDomElement)
    given = other.toElement()
    self.assertIs(type(given), QDomElement)

  def test_to_entity_reference(self) -> None:
    """What 'toEntityReference' answers."""
    one, other = self.one, self.other
    #  QDomEntityReference QDomNode::toEntityReference() const
    given = one.toEntityReference()
    self.assertIs(type(given), QDomEntityReference)
    given = other.toEntityReference()
    self.assertIs(type(given), QDomEntityReference)

  def test_to_text(self) -> None:
    """What 'toText' answers."""
    one, other = self.one, self.other
    #  QDomText QDomNode::toText() const
    given = one.toText()
    self.assertIs(type(given), QDomText)
    given = other.toText()
    self.assertIs(type(given), QDomText)

  def test_to_entity(self) -> None:
    """What 'toEntity' answers."""
    one, other = self.one, self.other
    #  QDomEntity QDomNode::toEntity() const
    given = one.toEntity()
    self.assertIs(type(given), QDomEntity)
    given = other.toEntity()
    self.assertIs(type(given), QDomEntity)

  def test_to_notation(self) -> None:
    """What 'toNotation' answers."""
    one, other = self.one, self.other
    #  QDomNotation QDomNode::toNotation() const
    given = one.toNotation()
    self.assertIs(type(given), QDomNotation)
    given = other.toNotation()
    self.assertIs(type(given), QDomNotation)

  def test_to_processing_instruction(self) -> None:
    """What 'toProcessingInstruction' answers."""
    one, other = self.one, self.other
    #  QDomProcessingInstruction QDomNode::toProcessingInstruction() const
    given = one.toProcessingInstruction()
    self.assertIs(type(given), QDomProcessingInstruction)
    given = other.toProcessingInstruction()
    self.assertIs(type(given), QDomProcessingInstruction)

  def test_to_character_data(self) -> None:
    """What 'toCharacterData' answers."""
    one, other = self.one, self.other
    #  QDomCharacterData QDomNode::toCharacterData() const
    given = one.toCharacterData()
    self.assertIs(type(given), QDomCharacterData)
    given = other.toCharacterData()
    self.assertIs(type(given), QDomCharacterData)

  def test_to_comment(self) -> None:
    """What 'toComment' answers."""
    one, other = self.one, self.other
    #  QDomComment QDomNode::toComment() const
    given = one.toComment()
    self.assertIs(type(given), QDomComment)
    given = other.toComment()
    self.assertIs(type(given), QDomComment)

  def test_first_child_element(self) -> None:
    """What 'firstChildElement' answers."""
    one, other = self.one, self.other
    #  QDomElement QDomNode::firstChildElement(const QString &tagName, const
    #      QString &namespaceURI) const
    given = one.firstChildElement('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomElement)
    given = other.firstChildElement('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomElement)
    given = one.firstChildElement()
    self.assertIs(type(given), QDomElement)
    given = one.firstChildElement('Hello World')
    self.assertIs(type(given), QDomElement)

  def test_last_child_element(self) -> None:
    """What 'lastChildElement' answers."""
    one, other = self.one, self.other
    #  QDomElement QDomNode::lastChildElement(const QString &tagName, const
    #      QString &namespaceURI) const
    given = one.lastChildElement('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomElement)
    given = other.lastChildElement('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomElement)
    given = one.lastChildElement()
    self.assertIs(type(given), QDomElement)
    given = one.lastChildElement('Hello World')
    self.assertIs(type(given), QDomElement)

  def test_previous_sibling_element(self) -> None:
    """What 'previousSiblingElement' answers."""
    one, other = self.one, self.other
    #  QDomElement QDomNode::previousSiblingElement(const QString &tagName,
    #      const QString &namespaceURI) const
    given = one.previousSiblingElement('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomElement)
    given = other.previousSiblingElement('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomElement)
    given = one.previousSiblingElement()
    self.assertIs(type(given), QDomElement)
    given = one.previousSiblingElement('Hello World')
    self.assertIs(type(given), QDomElement)

  def test_next_sibling_element(self) -> None:
    """What 'nextSiblingElement' answers."""
    one, other = self.one, self.other
    #  QDomElement QDomNode::nextSiblingElement(const QString &taName, const
    #      QString &namespaceURI) const
    given = one.nextSiblingElement('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomElement)
    given = other.nextSiblingElement('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomElement)
    given = one.nextSiblingElement()
    self.assertIs(type(given), QDomElement)
    given = one.nextSiblingElement('Hello World')
    self.assertIs(type(given), QDomElement)

  def test_line_number(self) -> None:
    """What 'lineNumber' answers."""
    one, other = self.one, self.other
    #  int QDomNode::lineNumber() const
    self.assertAnswer(one.lineNumber(), -1)
    self.assertAnswer(other.lineNumber(), -1)

  def test_column_number(self) -> None:
    """What 'columnNumber' answers."""
    one, other = self.one, self.other
    #  int QDomNode::columnNumber() const
    self.assertAnswer(one.columnNumber(), -1)
    self.assertAnswer(other.columnNumber(), -1)

  def test_set_node_value(self) -> None:
    """What 'setNodeValue' answers."""
    one, other = self.one, self.other
    #  void QDomNode::setNodeValue(const QString &value)
    one.setNodeValue('Hello World')
    other.setNodeValue('abcdefgh')

  def test_set_prefix(self) -> None:
    """What 'setPrefix' answers."""
    one, other = self.one, self.other
    #  void QDomNode::setPrefix(const QString &pre)
    one.setPrefix('Hello World')
    other.setPrefix('abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::operator==(const QDomNode &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QDomNode(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QDomNode::operator!=(const QDomNode &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QDomNode(), False)

  def test_made(self) -> None:
    """What a new QDomNode answers."""
    one, other = self.one, self.other
    #  QDomNode::QDomNode()
    made = QDomNode()
    #  QDomNode::QDomNode(const QDomNode &node)
    made = QDomNode(other)
    made = QDomNode(one)

  def test_insert_before(self) -> None:
    """What 'insertBefore' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::insertBefore(const QDomNode &newChild, const
    #      QDomNode &refChild)
    given = one.insertBefore(other, other)
    self.assertIs(type(given), QDomNode)
    given = other.insertBefore(one, one)
    self.assertIs(type(given), QDomNode)

  def test_insert_after(self) -> None:
    """What 'insertAfter' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::insertAfter(const QDomNode &newChild, const
    #      QDomNode &refChild)
    given = one.insertAfter(other, other)
    self.assertIs(type(given), QDomNode)
    given = other.insertAfter(one, one)
    self.assertIs(type(given), QDomNode)

  def test_replace_child(self) -> None:
    """What 'replaceChild' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::replaceChild(const QDomNode &newChild, const
    #      QDomNode &oldChild)
    given = one.replaceChild(other, other)
    self.assertIs(type(given), QDomNode)
    given = other.replaceChild(one, one)
    self.assertIs(type(given), QDomNode)

  def test_remove_child(self) -> None:
    """What 'removeChild' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::removeChild(const QDomNode &oldChild)
    given = one.removeChild(other)
    self.assertIs(type(given), QDomNode)
    given = other.removeChild(one)
    self.assertIs(type(given), QDomNode)

  def test_append_child(self) -> None:
    """What 'appendChild' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNode::appendChild(const QDomNode &newChild)
    given = one.appendChild(other)
    self.assertIs(type(given), QDomNode)
    given = other.appendChild(one)
    self.assertIs(type(given), QDomNode)

  def test_normalize(self) -> None:
    """What 'normalize' answers."""
    one, other = self.one, self.other
    #  void QDomNode::normalize()
    one.normalize()
    other.normalize()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QDomNode::clear()
    one.clear()
    other.clear()
