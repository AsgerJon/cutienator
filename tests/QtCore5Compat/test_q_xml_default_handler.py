"""
TestQXmlDefaultHandler asks each function of QXmlDefaultHandler what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore5Compat import QXmlDefaultHandler, QXmlParseException

from tests.charon_test import CharonTest


class TestQXmlDefaultHandler(CharonTest):
  """The functions of QXmlDefaultHandler."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlDefaultHandler()
    self.other = QXmlDefaultHandler()

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QXmlDefaultHandler::errorString() const
    self.assertAnswer(one.errorString(), 'error triggered by consumer')
    self.assertAnswer(other.errorString(), 'error triggered by consumer')

  def test_made(self) -> None:
    """What a new QXmlDefaultHandler answers."""
    #  QXmlDefaultHandler::QXmlDefaultHandler()
    made = QXmlDefaultHandler()

  def test_start_document(self) -> None:
    """What 'startDocument' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::startDocument()
    self.assertAnswer(one.startDocument(), True)
    self.assertAnswer(other.startDocument(), True)

  def test_end_document(self) -> None:
    """What 'endDocument' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::endDocument()
    self.assertAnswer(one.endDocument(), True)
    self.assertAnswer(other.endDocument(), True)

  def test_end_prefix_mapping(self) -> None:
    """What 'endPrefixMapping' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::endPrefixMapping(const QString &prefix)
    self.assertAnswer(one.endPrefixMapping('Hello World'), True)
    self.assertAnswer(other.endPrefixMapping('abcdefgh'), True)
    self.assertAnswer(one.endPrefixMapping('x=1; y=2'), True)
    self.assertAnswer(other.endPrefixMapping('Hello World'), True)

  def test_end_element(self) -> None:
    """What 'endElement' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::endElement(const QString &namespaceURI, const
    #      QString &localName, const QString &qName)
    self.assertAnswer(
        one.endElement('Hello World', 'abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(
        other.endElement('abcdefgh', 'x=1; y=2', 'Hello World'), True)
    self.assertAnswer(
        one.endElement('x=1; y=2', 'Hello World', 'abcdefgh'), True)
    self.assertAnswer(
        other.endElement('Hello World', 'abcdefgh', 'x=1; y=2'), True)

  def test_characters(self) -> None:
    """What 'characters' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::characters(const QString &ch)
    self.assertAnswer(one.characters('Hello World'), True)
    self.assertAnswer(other.characters('abcdefgh'), True)
    self.assertAnswer(one.characters('x=1; y=2'), True)
    self.assertAnswer(other.characters('Hello World'), True)

  def test_ignorable_whitespace(self) -> None:
    """What 'ignorableWhitespace' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::ignorableWhitespace(const QString &ch)
    self.assertAnswer(one.ignorableWhitespace('Hello World'), True)
    self.assertAnswer(other.ignorableWhitespace('abcdefgh'), True)
    self.assertAnswer(one.ignorableWhitespace('x=1; y=2'), True)
    self.assertAnswer(other.ignorableWhitespace('Hello World'), True)

  def test_processing_instruction(self) -> None:
    """What 'processingInstruction' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::processingInstruction(const QString &target,
    #      const QString &data)
    self.assertAnswer(
        one.processingInstruction('Hello World', 'abcdefgh'), True)
    self.assertAnswer(
        other.processingInstruction('abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(
        one.processingInstruction('x=1; y=2', 'Hello World'), True)
    self.assertAnswer(
        other.processingInstruction('Hello World', 'abcdefgh'), True)

  def test_skipped_entity(self) -> None:
    """What 'skippedEntity' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::skippedEntity(const QString &name)
    self.assertAnswer(one.skippedEntity('Hello World'), True)
    self.assertAnswer(other.skippedEntity('abcdefgh'), True)
    self.assertAnswer(one.skippedEntity('x=1; y=2'), True)
    self.assertAnswer(other.skippedEntity('Hello World'), True)

  def test_warning(self) -> None:
    """What 'warning' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::warning(const QXmlParseException &exception)
    self.assertAnswer(
        one.warning(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.warning(QXmlParseException()), True)
    self.assertAnswer(
        one.warning(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.warning(QXmlParseException()), True)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::error(const QXmlParseException &exception)
    self.assertAnswer(
        one.error(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.error(QXmlParseException()), True)
    self.assertAnswer(
        one.error(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.error(QXmlParseException()), True)

  def test_fatal_error(self) -> None:
    """What 'fatalError' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::fatalError(const QXmlParseException
    #      &exception)
    self.assertAnswer(
        one.fatalError(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.fatalError(QXmlParseException()), True)
    self.assertAnswer(
        one.fatalError(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.fatalError(QXmlParseException()), True)

  def test_notation_decl(self) -> None:
    """What 'notationDecl' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::notationDecl(const QString &name, const
    #      QString &publicId, const QString &systemId)
    self.assertAnswer(
        one.notationDecl('Hello World', 'abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(
        other.notationDecl('abcdefgh', 'x=1; y=2', 'Hello World'), True)
    self.assertAnswer(
        one.notationDecl('x=1; y=2', 'Hello World', 'abcdefgh'), True)
    self.assertAnswer(
        other.notationDecl('Hello World', 'abcdefgh', 'x=1; y=2'), True)

  def test_unparsed_entity_decl(self) -> None:
    """What 'unparsedEntityDecl' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::unparsedEntityDecl(const QString &name, const
    #      QString &publicId, const QString &systemId, const QString
    #      &notationName)
    self.assertAnswer(
        one.unparsedEntityDecl(
            'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World'),
        True)
    self.assertAnswer(
        other.unparsedEntityDecl(
            'abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh'),
        True)
    self.assertAnswer(
        one.unparsedEntityDecl(
            'x=1; y=2', 'Hello World', 'abcdefgh', 'x=1; y=2'),
        True)
    self.assertAnswer(
        other.unparsedEntityDecl(
            'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World'),
        True)

  def test_end_dtd(self) -> None:
    """What 'endDTD' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::endDTD()
    self.assertAnswer(one.endDTD(), True)
    self.assertAnswer(other.endDTD(), True)

  def test_end_entity(self) -> None:
    """What 'endEntity' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::endEntity(const QString &name)
    self.assertAnswer(one.endEntity('Hello World'), True)
    self.assertAnswer(other.endEntity('abcdefgh'), True)
    self.assertAnswer(one.endEntity('x=1; y=2'), True)
    self.assertAnswer(other.endEntity('Hello World'), True)

  def test_start_cdata(self) -> None:
    """What 'startCDATA' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::startCDATA()
    self.assertAnswer(one.startCDATA(), True)
    self.assertAnswer(other.startCDATA(), True)

  def test_end_cdata(self) -> None:
    """What 'endCDATA' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::endCDATA()
    self.assertAnswer(one.endCDATA(), True)
    self.assertAnswer(other.endCDATA(), True)

  def test_comment(self) -> None:
    """What 'comment' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::comment(const QString &ch)
    self.assertAnswer(one.comment('Hello World'), True)
    self.assertAnswer(other.comment('abcdefgh'), True)
    self.assertAnswer(one.comment('x=1; y=2'), True)
    self.assertAnswer(other.comment('Hello World'), True)

  def test_attribute_decl(self) -> None:
    """What 'attributeDecl' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::attributeDecl(const QString &eName, const
    #      QString &aName, const QString &type, const QString &valueDefault,
    #      const QString &value)
    self.assertAnswer(
        one.attributeDecl(
            'Hello World',
            'abcdefgh',
            'x=1; y=2',
            'Hello World',
            'abcdefgh'),
        True)
    self.assertAnswer(
        other.attributeDecl(
            'abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh', 'x=1; y=2'),
        True)
    self.assertAnswer(
        one.attributeDecl(
            'x=1; y=2',
            'Hello World',
            'abcdefgh',
            'x=1; y=2',
            'Hello World'),
        True)
    self.assertAnswer(
        other.attributeDecl(
            'Hello World',
            'abcdefgh',
            'x=1; y=2',
            'Hello World',
            'abcdefgh'),
        True)

  def test_internal_entity_decl(self) -> None:
    """What 'internalEntityDecl' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::internalEntityDecl(const QString &name, const
    #      QString &value)
    self.assertAnswer(
        one.internalEntityDecl('Hello World', 'abcdefgh'), True)
    self.assertAnswer(other.internalEntityDecl('abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(
        one.internalEntityDecl('x=1; y=2', 'Hello World'), True)
    self.assertAnswer(
        other.internalEntityDecl('Hello World', 'abcdefgh'), True)

  def test_external_entity_decl(self) -> None:
    """What 'externalEntityDecl' answers."""
    one, other = self.one, self.other
    #  bool QXmlDefaultHandler::externalEntityDecl(const QString &name, const
    #      QString &publicId, const QString &systemId)
    self.assertAnswer(
        one.externalEntityDecl('Hello World', 'abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(
        other.externalEntityDecl('abcdefgh', 'x=1; y=2', 'Hello World'),
        True)
    self.assertAnswer(
        one.externalEntityDecl('x=1; y=2', 'Hello World', 'abcdefgh'), True)
    self.assertAnswer(
        other.externalEntityDecl('Hello World', 'abcdefgh', 'x=1; y=2'),
        True)

class TestQXmlDefaultHandlerOfQt(TestQXmlDefaultHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
