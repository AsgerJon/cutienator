"""
TestQDomDocument asks each function of QDomDocument what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray
from cutienator.QtXml import QDomAttr, QDomCDATASection, QDomComment
from cutienator.QtXml import QDomDocument, QDomDocumentFragment
from cutienator.QtXml import QDomDocumentType, QDomElement
from cutienator.QtXml import QDomEntityReference, QDomImplementation
from cutienator.QtXml import QDomNode, QDomNodeList
from cutienator.QtXml import QDomProcessingInstruction, QDomText

from tests.charon_test import CharonTest


class TestQDomDocument(CharonTest):
  """The functions of QDomDocument."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomDocument()
    self.other = QDomDocument()

  def test_elements_by_tag_name(self) -> None:
    """What 'elementsByTagName' answers."""
    one, other = self.one, self.other
    #  QDomNodeList QDomDocument::elementsByTagName(const QString &tagname)
    #      const
    given = one.elementsByTagName('Hello World')
    self.assertIs(type(given), QDomNodeList)
    given = other.elementsByTagName('abcdefgh')
    self.assertIs(type(given), QDomNodeList)

  def test_doctype(self) -> None:
    """What 'doctype' answers."""
    one, other = self.one, self.other
    #  QDomDocumentType QDomDocument::doctype() const
    given = one.doctype()
    self.assertIs(type(given), QDomDocumentType)
    given = other.doctype()
    self.assertIs(type(given), QDomDocumentType)

  def test_implementation(self) -> None:
    """What 'implementation' answers."""
    one, other = self.one, self.other
    #  QDomImplementation QDomDocument::implementation() const
    given = one.implementation()
    self.assertIs(type(given), QDomImplementation)
    given = other.implementation()
    self.assertIs(type(given), QDomImplementation)

  def test_document_element(self) -> None:
    """What 'documentElement' answers."""
    one, other = self.one, self.other
    #  QDomElement QDomDocument::documentElement() const
    given = one.documentElement()
    self.assertIs(type(given), QDomElement)
    given = other.documentElement()
    self.assertIs(type(given), QDomElement)

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomDocument::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.DocumentNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.DocumentNode)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QDomDocument::toString(int indent) const
    self.assertAnswer(one.toString(2), '')
    self.assertAnswer(other.toString(3), '')
    self.assertAnswer(one.toString(), '')

  def test_to_byte_array(self) -> None:
    """What 'toByteArray' answers."""
    one, other = self.one, self.other
    #  QByteArray QDomDocument::toByteArray(int indent) const
    self.assertAnswer(one.toByteArray(2), QByteArray(b''))
    self.assertAnswer(other.toByteArray(3), QByteArray(b''))
    self.assertAnswer(one.toByteArray(), QByteArray(b''))

  def test_set_content(self) -> None:
    """What 'setContent' answers."""
    one, other = self.one, self.other
    #  ParseResult QDomDocument::setContent(QAnyStringView data, ParseOptions
    #      options)
    one.setContent(
        'Hello World', QDomDocument.ParseOptions.UseNamespaceProcessing)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    other.setContent(
        'abcdefgh', QDomDocument.ParseOptions.PreserveSpacingOnlyNodes)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)
    one.setContent('Hello World')
    #  ParseResult QDomDocument::setContent(QIODevice *device, ParseOptions
    #      options)
    device = QBuffer()
    one.setContent(device, QDomDocument.ParseOptions.UseNamespaceProcessing)
    device2 = QBuffer()
    other.setContent(
        device2, QDomDocument.ParseOptions.PreserveSpacingOnlyNodes)
    device3 = QBuffer()
    one.setContent(device3)

  def test_made(self) -> None:
    """What a new QDomDocument answers."""
    one, other = self.one, self.other
    #  QDomDocument::QDomDocument()
    made = QDomDocument()
    #  QDomDocument::QDomDocument(const QString &name)
    made = QDomDocument('Hello World')
    self.assertAnswer(made.nodeName(), '#document')
    self.assertAnswer(made.isDocument(), True)
    self.assertAnswer(made.isNull(), False)
    made = QDomDocument('abcdefgh')
    self.assertAnswer(made.nodeName(), '#document')
    self.assertAnswer(made.isDocument(), True)
    self.assertAnswer(made.isNull(), False)
    #  QDomDocument::QDomDocument(const QDomDocument &document)
    made = QDomDocument(other)
    made = QDomDocument(one)

  def test_create_element(self) -> None:
    """What 'createElement' answers."""
    one, other = self.one, self.other
    #  QDomElement QDomDocument::createElement(const QString &tagName)
    given = one.createElement('Hello World')
    self.assertIs(type(given), QDomElement)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    given = other.createElement('abcdefgh')
    self.assertIs(type(given), QDomElement)
    self.assertAnswer(given.tagName(), 'abcdefgh')
    self.assertAnswer(given.nodeName(), 'abcdefgh')
    self.assertAnswer(given.isElement(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)

  def test_create_document_fragment(self) -> None:
    """What 'createDocumentFragment' answers."""
    one, other = self.one, self.other
    #  QDomDocumentFragment QDomDocument::createDocumentFragment()
    given = one.createDocumentFragment()
    self.assertIs(type(given), QDomDocumentFragment)
    self.assertAnswer(given.nodeName(), '#document-fragment')
    self.assertAnswer(given.isDocumentFragment(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    given = other.createDocumentFragment()
    self.assertIs(type(given), QDomDocumentFragment)
    self.assertAnswer(given.nodeName(), '#document-fragment')
    self.assertAnswer(given.isDocumentFragment(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)

  def test_create_text_node(self) -> None:
    """What 'createTextNode' answers."""
    one, other = self.one, self.other
    #  QDomText QDomDocument::createTextNode(const QString &data)
    given = one.createTextNode('Hello World')
    self.assertIs(type(given), QDomText)
    self.assertAnswer(given.length(), 11)
    self.assertAnswer(given.data(), 'Hello World')
    self.assertAnswer(given.nodeName(), '#text')
    self.assertAnswer(given.nodeValue(), 'Hello World')
    self.assertAnswer(given.isText(), True)
    self.assertAnswer(given.isCharacterData(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    given = other.createTextNode('abcdefgh')
    self.assertIs(type(given), QDomText)
    self.assertAnswer(given.length(), 8)
    self.assertAnswer(given.data(), 'abcdefgh')
    self.assertAnswer(given.nodeName(), '#text')
    self.assertAnswer(given.nodeValue(), 'abcdefgh')
    self.assertAnswer(given.isText(), True)
    self.assertAnswer(given.isCharacterData(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)

  def test_create_comment(self) -> None:
    """What 'createComment' answers."""
    one, other = self.one, self.other
    #  QDomComment QDomDocument::createComment(const QString &data)
    given = one.createComment('Hello World')
    self.assertIs(type(given), QDomComment)
    self.assertAnswer(given.length(), 11)
    self.assertAnswer(given.data(), 'Hello World')
    self.assertAnswer(given.nodeName(), '#comment')
    self.assertAnswer(given.nodeValue(), 'Hello World')
    self.assertAnswer(given.isCharacterData(), True)
    self.assertAnswer(given.isComment(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    given = other.createComment('abcdefgh')
    self.assertIs(type(given), QDomComment)
    self.assertAnswer(given.length(), 8)
    self.assertAnswer(given.data(), 'abcdefgh')
    self.assertAnswer(given.nodeName(), '#comment')
    self.assertAnswer(given.nodeValue(), 'abcdefgh')
    self.assertAnswer(given.isCharacterData(), True)
    self.assertAnswer(given.isComment(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)

  def test_create_cdatasection(self) -> None:
    """What 'createCDATASection' answers."""
    one, other = self.one, self.other
    #  QDomCDATASection QDomDocument::createCDATASection(const QString &data)
    given = one.createCDATASection('Hello World')
    self.assertIs(type(given), QDomCDATASection)
    self.assertAnswer(given.length(), 11)
    self.assertAnswer(given.data(), 'Hello World')
    self.assertAnswer(given.nodeName(), '#cdata-section')
    self.assertAnswer(given.nodeValue(), 'Hello World')
    self.assertAnswer(given.isCDATASection(), True)
    self.assertAnswer(given.isText(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    given = other.createCDATASection('abcdefgh')
    self.assertIs(type(given), QDomCDATASection)
    self.assertAnswer(given.length(), 8)
    self.assertAnswer(given.data(), 'abcdefgh')
    self.assertAnswer(given.nodeName(), '#cdata-section')
    self.assertAnswer(given.nodeValue(), 'abcdefgh')
    self.assertAnswer(given.isCDATASection(), True)
    self.assertAnswer(given.isText(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)

  def test_create_processing_instruction(self) -> None:
    """What 'createProcessingInstruction' answers."""
    one, other = self.one, self.other
    #  QDomProcessingInstruction
    #      QDomDocument::createProcessingInstruction(const QString &target,
    #      const QString &data)
    given = one.createProcessingInstruction('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomProcessingInstruction)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    given = other.createProcessingInstruction('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomProcessingInstruction)
    self.assertAnswer(given.target(), 'abcdefgh')
    self.assertAnswer(given.data(), 'x=1; y=2')
    self.assertAnswer(given.nodeName(), 'abcdefgh')
    self.assertAnswer(given.nodeValue(), 'x=1; y=2')
    self.assertAnswer(given.isProcessingInstruction(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)

  def test_create_attribute(self) -> None:
    """What 'createAttribute' answers."""
    one, other = self.one, self.other
    #  QDomAttr QDomDocument::createAttribute(const QString &name)
    given = one.createAttribute('Hello World')
    self.assertIs(type(given), QDomAttr)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    given = other.createAttribute('abcdefgh')
    self.assertIs(type(given), QDomAttr)
    self.assertAnswer(given.name(), 'abcdefgh')
    self.assertAnswer(given.nodeName(), 'abcdefgh')
    self.assertAnswer(given.isAttr(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)

  def test_create_entity_reference(self) -> None:
    """What 'createEntityReference' answers."""
    one, other = self.one, self.other
    #  QDomEntityReference QDomDocument::createEntityReference(const QString
    #      &name)
    given = one.createEntityReference('Hello World')
    self.assertIs(type(given), QDomEntityReference)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    given = other.createEntityReference('abcdefgh')
    self.assertIs(type(given), QDomEntityReference)
    self.assertAnswer(given.nodeName(), 'abcdefgh')
    self.assertAnswer(given.isEntityReference(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)

  def test_create_element_ns(self) -> None:
    """What 'createElementNS' answers."""
    one, other = self.one, self.other
    #  QDomElement QDomDocument::createElementNS(const QString &nsURI, const
    #      QString &qName)
    given = one.createElementNS('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomElement)
    self.assertAnswer(given.tagName(), 'abcdefgh')
    self.assertAnswer(given.nodeName(), 'abcdefgh')
    self.assertAnswer(given.namespaceURI(), 'Hello World')
    self.assertAnswer(given.localName(), 'abcdefgh')
    self.assertAnswer(given.isElement(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    given = other.createElementNS('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomElement)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)

  def test_create_attribute_ns(self) -> None:
    """What 'createAttributeNS' answers."""
    one, other = self.one, self.other
    #  QDomAttr QDomDocument::createAttributeNS(const QString &nsURI, const
    #      QString &qName)
    given = one.createAttributeNS('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomAttr)
    self.assertAnswer(given.name(), 'abcdefgh')
    self.assertAnswer(given.nodeName(), 'abcdefgh')
    self.assertAnswer(given.namespaceURI(), 'Hello World')
    self.assertAnswer(given.localName(), 'abcdefgh')
    self.assertAnswer(given.isAttr(), True)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(one.nodeName(), '#document')
    self.assertAnswer(one.isDocument(), True)
    self.assertAnswer(one.isNull(), False)
    given = other.createAttributeNS('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomAttr)
    self.assertAnswer(other.nodeName(), '#document')
    self.assertAnswer(other.isDocument(), True)
    self.assertAnswer(other.isNull(), False)

  def test_elements_by_tag_name_ns(self) -> None:
    """What 'elementsByTagNameNS' answers."""
    one, other = self.one, self.other
    #  QDomNodeList QDomDocument::elementsByTagNameNS(const QString &nsURI,
    #      const QString &localName)
    given = one.elementsByTagNameNS('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomNodeList)
    given = other.elementsByTagNameNS('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomNodeList)

  def test_element_by_id(self) -> None:
    """What 'elementById' answers."""
    one, other = self.one, self.other
    #  QDomElement QDomDocument::elementById(const QString &elementId)
    given = one.elementById('Hello World')
    self.assertIs(type(given), QDomElement)
    given = other.elementById('abcdefgh')
    self.assertIs(type(given), QDomElement)
