"""
TestQXmlContentHandler asks each function of QXmlContentHandler what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore5Compat import QXmlContentHandler, QXmlDefaultHandler

from tests.charon_test import CharonTest


class TestQXmlContentHandler(CharonTest):
  """The functions of QXmlContentHandler."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlDefaultHandler()
    self.other = QXmlDefaultHandler()

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QXmlContentHandler::errorString() const
    self.assertAnswer(one.errorString(), 'error triggered by consumer')
    self.assertAnswer(other.errorString(), 'error triggered by consumer')

  def test_start_document(self) -> None:
    """What 'startDocument' answers."""
    one, other = self.one, self.other
    #  bool QXmlContentHandler::startDocument()
    self.assertAnswer(one.startDocument(), True)
    self.assertAnswer(other.startDocument(), True)

  def test_end_document(self) -> None:
    """What 'endDocument' answers."""
    one, other = self.one, self.other
    #  bool QXmlContentHandler::endDocument()
    self.assertAnswer(one.endDocument(), True)
    self.assertAnswer(other.endDocument(), True)

  def test_end_prefix_mapping(self) -> None:
    """What 'endPrefixMapping' answers."""
    one, other = self.one, self.other
    #  bool QXmlContentHandler::endPrefixMapping(const QString &prefix)
    self.assertAnswer(one.endPrefixMapping('Hello World'), True)
    self.assertAnswer(other.endPrefixMapping('abcdefgh'), True)
    self.assertAnswer(one.endPrefixMapping('x=1; y=2'), True)
    self.assertAnswer(other.endPrefixMapping('Hello World'), True)

  def test_end_element(self) -> None:
    """What 'endElement' answers."""
    one, other = self.one, self.other
    #  bool QXmlContentHandler::endElement(const QString &namespaceURI, const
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
    #  bool QXmlContentHandler::characters(const QString &ch)
    self.assertAnswer(one.characters('Hello World'), True)
    self.assertAnswer(other.characters('abcdefgh'), True)
    self.assertAnswer(one.characters('x=1; y=2'), True)
    self.assertAnswer(other.characters('Hello World'), True)

  def test_ignorable_whitespace(self) -> None:
    """What 'ignorableWhitespace' answers."""
    one, other = self.one, self.other
    #  bool QXmlContentHandler::ignorableWhitespace(const QString &ch)
    self.assertAnswer(one.ignorableWhitespace('Hello World'), True)
    self.assertAnswer(other.ignorableWhitespace('abcdefgh'), True)
    self.assertAnswer(one.ignorableWhitespace('x=1; y=2'), True)
    self.assertAnswer(other.ignorableWhitespace('Hello World'), True)

  def test_processing_instruction(self) -> None:
    """What 'processingInstruction' answers."""
    one, other = self.one, self.other
    #  bool QXmlContentHandler::processingInstruction(const QString &target,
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
    #  bool QXmlContentHandler::skippedEntity(const QString &name)
    self.assertAnswer(one.skippedEntity('Hello World'), True)
    self.assertAnswer(other.skippedEntity('abcdefgh'), True)
    self.assertAnswer(one.skippedEntity('x=1; y=2'), True)
    self.assertAnswer(other.skippedEntity('Hello World'), True)

class TestQXmlContentHandlerOfQt(TestQXmlContentHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
