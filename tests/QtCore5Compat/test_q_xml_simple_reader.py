"""
TestQXmlSimpleReader asks each function of QXmlSimpleReader what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore5Compat import QXmlInputSource, QXmlSimpleReader

from tests.charon_test import CharonTest


class TestQXmlSimpleReader(CharonTest):
  """The functions of QXmlSimpleReader."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlSimpleReader()
    self.other = QXmlSimpleReader()

  def test_feature(self) -> None:
    """What 'feature' answers."""
    one, other = self.one, self.other
    #  bool QXmlSimpleReader::feature(const QString &name, bool *ok) const
    self.assertAnswer(one.feature('Hello World'), (False, False))
    self.assertAnswer(other.feature('abcdefgh'), (False, False))
    self.assertAnswer(one.feature('x=1; y=2'), (False, False))
    self.assertAnswer(other.feature('Hello World'), (False, False))

  def test_has_feature(self) -> None:
    """What 'hasFeature' answers."""
    one, other = self.one, self.other
    #  bool QXmlSimpleReader::hasFeature(const QString &name) const
    self.assertAnswer(one.hasFeature('Hello World'), False)
    self.assertAnswer(other.hasFeature('abcdefgh'), False)
    self.assertAnswer(one.hasFeature('x=1; y=2'), False)
    self.assertAnswer(other.hasFeature('Hello World'), False)

  def test_has_property(self) -> None:
    """What 'hasProperty' answers."""
    one, other = self.one, self.other
    #  bool QXmlSimpleReader::hasProperty(const QString &name) const
    self.assertAnswer(one.hasProperty('Hello World'), False)
    self.assertAnswer(other.hasProperty('abcdefgh'), False)
    self.assertAnswer(one.hasProperty('x=1; y=2'), False)
    self.assertAnswer(other.hasProperty('Hello World'), False)

  def test_entity_resolver(self) -> None:
    """What 'entityResolver' answers."""
    one, other = self.one, self.other
    #  QXmlEntityResolver *QXmlSimpleReader::entityResolver() const
    self.assertIsNone(one.entityResolver())
    self.assertIsNone(other.entityResolver())

  def test_dtdhandler(self) -> None:
    """What 'DTDHandler' answers."""
    one, other = self.one, self.other
    #  QXmlDTDHandler *QXmlSimpleReader::DTDHandler() const
    self.assertIsNone(one.DTDHandler())
    self.assertIsNone(other.DTDHandler())

  def test_content_handler(self) -> None:
    """What 'contentHandler' answers."""
    one, other = self.one, self.other
    #  QXmlContentHandler *QXmlSimpleReader::contentHandler() const
    self.assertIsNone(one.contentHandler())
    self.assertIsNone(other.contentHandler())

  def test_error_handler(self) -> None:
    """What 'errorHandler' answers."""
    one, other = self.one, self.other
    #  QXmlErrorHandler *QXmlSimpleReader::errorHandler() const
    self.assertIsNone(one.errorHandler())
    self.assertIsNone(other.errorHandler())

  def test_lexical_handler(self) -> None:
    """What 'lexicalHandler' answers."""
    one, other = self.one, self.other
    #  QXmlLexicalHandler *QXmlSimpleReader::lexicalHandler() const
    self.assertIsNone(one.lexicalHandler())
    self.assertIsNone(other.lexicalHandler())

  def test_decl_handler(self) -> None:
    """What 'declHandler' answers."""
    one, other = self.one, self.other
    #  QXmlDeclHandler *QXmlSimpleReader::declHandler() const
    self.assertIsNone(one.declHandler())
    self.assertIsNone(other.declHandler())

  def test_set_feature(self) -> None:
    """What 'setFeature' answers."""
    one, other = self.one, self.other
    #  void QXmlSimpleReader::setFeature(const QString &name, bool value)
    one.setFeature('Hello World', True)
    other.setFeature('abcdefgh', False)

  def test_made(self) -> None:
    """What a new QXmlSimpleReader answers."""
    #  QXmlSimpleReader::QXmlSimpleReader()
    made = QXmlSimpleReader()

  def test_parse(self) -> None:
    """What 'parse' answers."""
    one, other = self.one, self.other
    #  bool QXmlSimpleReader::parse(const QXmlInputSource &input)
    self.assertAnswer(one.parse(QXmlInputSource()), False)
    self.assertAnswer(other.parse(QXmlInputSource()), False)
    self.assertAnswer(one.parse(QXmlInputSource()), False)
    self.assertAnswer(other.parse(QXmlInputSource()), False)

  def test_parse_continue(self) -> None:
    """What 'parseContinue' answers."""
    one, other = self.one, self.other
    #  bool QXmlSimpleReader::parseContinue()
    self.assertAnswer(one.parseContinue(), False)
    self.assertAnswer(other.parseContinue(), False)

class TestQXmlSimpleReaderOfQt(TestQXmlSimpleReader):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
