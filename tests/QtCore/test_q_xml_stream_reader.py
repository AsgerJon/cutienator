"""
TestQXmlStreamReader asks each function of QXmlStreamReader what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QList, QXmlStreamAttributes
from cutienator.QtCore import QXmlStreamNamespaceDeclaration
from cutienator.QtCore import QXmlStreamReader

from tests.charon_test import CharonTest


class TestQXmlStreamReader(CharonTest):
  """The functions of QXmlStreamReader."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlStreamReader('Hello World')
    self.other = QXmlStreamReader()

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QIODevice *QXmlStreamReader::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_at_end(self) -> None:
    """What 'atEnd' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::atEnd() const
    self.assertAnswer(one.atEnd(), False)
    self.assertAnswer(other.atEnd(), False)

  def test_token_type(self) -> None:
    """What 'tokenType' answers."""
    one, other = self.one, self.other
    #  TokenType QXmlStreamReader::tokenType() const
    self.assertAnswer(one.tokenType(), QXmlStreamReader.TokenType.NoToken)
    self.assertAnswer(other.tokenType(), QXmlStreamReader.TokenType.NoToken)

  def test_token_string(self) -> None:
    """What 'tokenString' answers."""
    one, other = self.one, self.other
    #  QString QXmlStreamReader::tokenString() const
    self.assertAnswer(one.tokenString(), 'NoToken')
    self.assertAnswer(other.tokenString(), 'NoToken')

  def test_namespace_processing(self) -> None:
    """What 'namespaceProcessing' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::namespaceProcessing() const
    self.assertAnswer(one.namespaceProcessing(), True)
    self.assertAnswer(other.namespaceProcessing(), True)

  def test_is_start_document(self) -> None:
    """What 'isStartDocument' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isStartDocument() const
    self.assertAnswer(one.isStartDocument(), False)
    self.assertAnswer(other.isStartDocument(), False)

  def test_is_end_document(self) -> None:
    """What 'isEndDocument' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isEndDocument() const
    self.assertAnswer(one.isEndDocument(), False)
    self.assertAnswer(other.isEndDocument(), False)

  def test_is_start_element(self) -> None:
    """What 'isStartElement' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isStartElement() const
    self.assertAnswer(one.isStartElement(), False)
    self.assertAnswer(other.isStartElement(), False)

  def test_is_end_element(self) -> None:
    """What 'isEndElement' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isEndElement() const
    self.assertAnswer(one.isEndElement(), False)
    self.assertAnswer(other.isEndElement(), False)

  def test_is_characters(self) -> None:
    """What 'isCharacters' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isCharacters() const
    self.assertAnswer(one.isCharacters(), False)
    self.assertAnswer(other.isCharacters(), False)

  def test_is_whitespace(self) -> None:
    """What 'isWhitespace' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isWhitespace() const
    self.assertAnswer(one.isWhitespace(), False)
    self.assertAnswer(other.isWhitespace(), False)

  def test_is_cdata(self) -> None:
    """What 'isCDATA' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isCDATA() const
    self.assertAnswer(one.isCDATA(), False)
    self.assertAnswer(other.isCDATA(), False)

  def test_is_comment(self) -> None:
    """What 'isComment' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isComment() const
    self.assertAnswer(one.isComment(), False)
    self.assertAnswer(other.isComment(), False)

  def test_is_dtd(self) -> None:
    """What 'isDTD' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isDTD() const
    self.assertAnswer(one.isDTD(), False)
    self.assertAnswer(other.isDTD(), False)

  def test_is_entity_reference(self) -> None:
    """What 'isEntityReference' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isEntityReference() const
    self.assertAnswer(one.isEntityReference(), False)
    self.assertAnswer(other.isEntityReference(), False)

  def test_is_processing_instruction(self) -> None:
    """What 'isProcessingInstruction' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isProcessingInstruction() const
    self.assertAnswer(one.isProcessingInstruction(), False)
    self.assertAnswer(other.isProcessingInstruction(), False)

  def test_is_standalone_document(self) -> None:
    """What 'isStandaloneDocument' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::isStandaloneDocument() const
    self.assertAnswer(one.isStandaloneDocument(), False)
    self.assertAnswer(other.isStandaloneDocument(), False)

  def test_has_standalone_declaration(self) -> None:
    """What 'hasStandaloneDeclaration' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::hasStandaloneDeclaration() const
    self.assertAnswer(one.hasStandaloneDeclaration(), False)
    self.assertAnswer(other.hasStandaloneDeclaration(), False)

  def test_document_version(self) -> None:
    """What 'documentVersion' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::documentVersion() const
    self.assertAnswer(one.documentVersion(), '')
    self.assertAnswer(other.documentVersion(), '')

  def test_document_encoding(self) -> None:
    """What 'documentEncoding' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::documentEncoding() const
    self.assertAnswer(one.documentEncoding(), '')
    self.assertAnswer(other.documentEncoding(), '')

  def test_line_number(self) -> None:
    """What 'lineNumber' answers."""
    one, other = self.one, self.other
    #  qint64 QXmlStreamReader::lineNumber() const
    self.assertAnswer(one.lineNumber(), 1)
    self.assertAnswer(other.lineNumber(), 1)

  def test_column_number(self) -> None:
    """What 'columnNumber' answers."""
    one, other = self.one, self.other
    #  qint64 QXmlStreamReader::columnNumber() const
    self.assertAnswer(one.columnNumber(), 0)
    self.assertAnswer(other.columnNumber(), 0)

  def test_character_offset(self) -> None:
    """What 'characterOffset' answers."""
    one, other = self.one, self.other
    #  qint64 QXmlStreamReader::characterOffset() const
    self.assertAnswer(one.characterOffset(), 0)
    self.assertAnswer(other.characterOffset(), 0)

  def test_attributes(self) -> None:
    """What 'attributes' answers."""
    one, other = self.one, self.other
    #  QXmlStreamAttributes QXmlStreamReader::attributes() const
    given = one.attributes()
    self.assertIs(type(given), QXmlStreamAttributes)
    given = other.attributes()
    self.assertIs(type(given), QXmlStreamAttributes)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_namespace_uri(self) -> None:
    """What 'namespaceUri' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::namespaceUri() const
    self.assertAnswer(one.namespaceUri(), '')
    self.assertAnswer(other.namespaceUri(), '')

  def test_qualified_name(self) -> None:
    """What 'qualifiedName' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::qualifiedName() const
    self.assertAnswer(one.qualifiedName(), '')
    self.assertAnswer(other.qualifiedName(), '')

  def test_prefix(self) -> None:
    """What 'prefix' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::prefix() const
    self.assertAnswer(one.prefix(), '')
    self.assertAnswer(other.prefix(), '')

  def test_processing_instruction_target(self) -> None:
    """What 'processingInstructionTarget' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::processingInstructionTarget() const
    self.assertAnswer(one.processingInstructionTarget(), '')
    self.assertAnswer(other.processingInstructionTarget(), '')

  def test_processing_instruction_data(self) -> None:
    """What 'processingInstructionData' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::processingInstructionData() const
    self.assertAnswer(one.processingInstructionData(), '')
    self.assertAnswer(other.processingInstructionData(), '')

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_namespace_declarations(self) -> None:
    """What 'namespaceDeclarations' answers."""
    one, other = self.one, self.other
    #  QXmlStreamNamespaceDeclarations
    #      QXmlStreamReader::namespaceDeclarations() const
    self.assertEqual(len(one.namespaceDeclarations()), 0)
    self.assertEqual(len(other.namespaceDeclarations()), 0)

  def test_notation_declarations(self) -> None:
    """What 'notationDeclarations' answers."""
    one, other = self.one, self.other
    #  QXmlStreamNotationDeclarations
    #      QXmlStreamReader::notationDeclarations() const
    self.assertEqual(len(one.notationDeclarations()), 0)
    self.assertEqual(len(other.notationDeclarations()), 0)

  def test_entity_declarations(self) -> None:
    """What 'entityDeclarations' answers."""
    one, other = self.one, self.other
    #  QXmlStreamEntityDeclarations QXmlStreamReader::entityDeclarations()
    #      const
    self.assertEqual(len(one.entityDeclarations()), 0)
    self.assertEqual(len(other.entityDeclarations()), 0)

  def test_dtd_name(self) -> None:
    """What 'dtdName' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::dtdName() const
    self.assertAnswer(one.dtdName(), '')
    self.assertAnswer(other.dtdName(), '')

  def test_dtd_public_id(self) -> None:
    """What 'dtdPublicId' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::dtdPublicId() const
    self.assertAnswer(one.dtdPublicId(), '')
    self.assertAnswer(other.dtdPublicId(), '')

  def test_dtd_system_id(self) -> None:
    """What 'dtdSystemId' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamReader::dtdSystemId() const
    self.assertAnswer(one.dtdSystemId(), '')
    self.assertAnswer(other.dtdSystemId(), '')

  def test_entity_expansion_limit(self) -> None:
    """What 'entityExpansionLimit' answers."""
    one, other = self.one, self.other
    #  int QXmlStreamReader::entityExpansionLimit() const
    self.assertAnswer(one.entityExpansionLimit(), 4096)
    self.assertAnswer(other.entityExpansionLimit(), 4096)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QXmlStreamReader::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QXmlStreamReader::error() const
    self.assertAnswer(one.error(), QXmlStreamReader.Error.NoError)
    self.assertAnswer(other.error(), QXmlStreamReader.Error.NoError)

  def test_has_error(self) -> None:
    """What 'hasError' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::hasError() const
    self.assertAnswer(one.hasError(), False)
    self.assertAnswer(other.hasError(), False)

  def test_entity_resolver(self) -> None:
    """What 'entityResolver' answers."""
    one, other = self.one, self.other
    #  QXmlStreamEntityResolver *QXmlStreamReader::entityResolver() const
    self.assertIsNone(one.entityResolver())
    self.assertIsNone(other.entityResolver())

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamReader::setDevice(QIODevice *device)
    device = QBuffer()
    one.setDevice(device)
    device2 = QBuffer()
    other.setDevice(device2)

  def test_set_namespace_processing(self) -> None:
    """What 'setNamespaceProcessing' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamReader::setNamespaceProcessing(bool a0)
    one.setNamespaceProcessing(True)
    other.setNamespaceProcessing(False)
    self.assertAnswer(other.namespaceProcessing(), False)

  def test_set_entity_expansion_limit(self) -> None:
    """What 'setEntityExpansionLimit' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamReader::setEntityExpansionLimit(int limit)
    one.setEntityExpansionLimit(2)
    self.assertAnswer(one.entityExpansionLimit(), 2)
    other.setEntityExpansionLimit(3)
    self.assertAnswer(other.entityExpansionLimit(), 3)

  def test_made(self) -> None:
    """What a new QXmlStreamReader answers."""
    #  QXmlStreamReader::QXmlStreamReader()
    made = QXmlStreamReader()
    #  QXmlStreamReader::QXmlStreamReader(QIODevice *device)
    device3 = QBuffer()
    made = QXmlStreamReader(device3)
    device4 = QBuffer()
    made = QXmlStreamReader(device4)
    #  QXmlStreamReader::QXmlStreamReader(QAnyStringView data)
    made = QXmlStreamReader('Hello World')
    made = QXmlStreamReader('abcdefgh')

  def test_add_data(self) -> None:
    """What 'addData' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamReader::addData(QAnyStringView data)
    one.addData('Hello World')
    other.addData('abcdefgh')

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamReader::clear()
    one.clear()
    other.clear()

  def test_read_next(self) -> None:
    """What 'readNext' answers."""
    one, other = self.one, self.other
    #  TokenType QXmlStreamReader::readNext()
    self.assertAnswer(
        one.readNext(), QXmlStreamReader.TokenType.StartDocument)
    self.assertAnswer(
        one.tokenType(), QXmlStreamReader.TokenType.StartDocument)
    self.assertAnswer(one.tokenString(), 'StartDocument')
    self.assertAnswer(one.isStartDocument(), True)
    self.assertAnswer(one.columnNumber(), 1)
    self.assertAnswer(one.characterOffset(), 1)
    self.assertAnswer(other.readNext(), QXmlStreamReader.TokenType.Invalid)
    self.assertAnswer(other.atEnd(), True)
    self.assertAnswer(other.tokenType(), QXmlStreamReader.TokenType.Invalid)
    self.assertAnswer(other.tokenString(), 'Invalid')
    self.assertAnswer(other.errorString(), 'Premature end of document.')
    self.assertAnswer(
        other.error(), QXmlStreamReader.Error.PrematureEndOfDocumentError)
    self.assertAnswer(other.hasError(), True)

  def test_read_next_start_element(self) -> None:
    """What 'readNextStartElement' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamReader::readNextStartElement()
    self.assertAnswer(one.readNextStartElement(), False)
    self.assertAnswer(one.atEnd(), True)
    self.assertAnswer(one.tokenType(), QXmlStreamReader.TokenType.Invalid)
    self.assertAnswer(one.tokenString(), 'Invalid')
    self.assertAnswer(one.columnNumber(), 1)
    self.assertAnswer(one.characterOffset(), 1)
    self.assertAnswer(one.errorString(), 'Start tag expected.')
    self.assertAnswer(one.error(), QXmlStreamReader.Error.NotWellFormedError)
    self.assertAnswer(one.hasError(), True)
    self.assertAnswer(other.readNextStartElement(), False)
    self.assertAnswer(other.atEnd(), True)
    self.assertAnswer(other.tokenType(), QXmlStreamReader.TokenType.Invalid)
    self.assertAnswer(other.tokenString(), 'Invalid')
    self.assertAnswer(other.errorString(), 'Premature end of document.')
    self.assertAnswer(
        other.error(), QXmlStreamReader.Error.PrematureEndOfDocumentError)
    self.assertAnswer(other.hasError(), True)

  def test_skip_current_element(self) -> None:
    """What 'skipCurrentElement' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamReader::skipCurrentElement()
    one.skipCurrentElement()
    self.assertAnswer(one.atEnd(), True)
    self.assertAnswer(one.tokenType(), QXmlStreamReader.TokenType.Invalid)
    self.assertAnswer(one.tokenString(), 'Invalid')
    self.assertAnswer(one.columnNumber(), 1)
    self.assertAnswer(one.characterOffset(), 1)
    self.assertAnswer(one.errorString(), 'Start tag expected.')
    self.assertAnswer(one.error(), QXmlStreamReader.Error.NotWellFormedError)
    self.assertAnswer(one.hasError(), True)
    other.skipCurrentElement()
    self.assertAnswer(other.atEnd(), True)
    self.assertAnswer(other.tokenType(), QXmlStreamReader.TokenType.Invalid)
    self.assertAnswer(other.tokenString(), 'Invalid')
    self.assertAnswer(other.errorString(), 'Premature end of document.')
    self.assertAnswer(
        other.error(), QXmlStreamReader.Error.PrematureEndOfDocumentError)
    self.assertAnswer(other.hasError(), True)

  def test_read_raw_inner_data(self) -> None:
    """What 'readRawInnerData' answers."""
    one, other = self.one, self.other
    #  QString QXmlStreamReader::readRawInnerData()
    self.assertAnswer(one.readRawInnerData(), '')
    self.assertAnswer(other.readRawInnerData(), '')

  def test_read_element_text(self) -> None:
    """What 'readElementText' answers."""
    one, other = self.one, self.other
    #  QString QXmlStreamReader::readElementText(ReadElementTextBehaviour
    #      behaviour)
    self.assertAnswer(
        one.readElementText(
            QXmlStreamReader.ReadElementTextBehaviour.IncludeChildElements),
        '')
    self.assertAnswer(
        other.readElementText(
            QXmlStreamReader.ReadElementTextBehaviour.SkipChildElements),
        '')
    self.assertAnswer(one.readElementText(), '')

  def test_add_extra_namespace_declaration(self) -> None:
    """What 'addExtraNamespaceDeclaration' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamReader::addExtraNamespaceDeclaration(const
    #      QXmlStreamNamespaceDeclaration &extraNamespaceDeclaraction)
    one.addExtraNamespaceDeclaration(
        QXmlStreamNamespaceDeclaration('Hello World', 'abcdefgh'))
    other.addExtraNamespaceDeclaration(QXmlStreamNamespaceDeclaration())

  def test_add_extra_namespace_declarations(self) -> None:
    """What 'addExtraNamespaceDeclarations' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamReader::addExtraNamespaceDeclarations(const
    #      QXmlStreamNamespaceDeclarations &extraNamespaceDeclaractions)
    one.addExtraNamespaceDeclarations(
        QList[QXmlStreamNamespaceDeclaration](
            [
                QXmlStreamNamespaceDeclaration('Hello World', 'abcdefgh'),
                QXmlStreamNamespaceDeclaration(),
                QXmlStreamNamespaceDeclaration('Hello World', 'abcdefgh')]))
    other.addExtraNamespaceDeclarations(
        QList[QXmlStreamNamespaceDeclaration](
            [
                QXmlStreamNamespaceDeclaration(),
                QXmlStreamNamespaceDeclaration('Hello World', 'abcdefgh'),
                QXmlStreamNamespaceDeclaration()]))

  def test_raise_error(self) -> None:
    """What 'raiseError' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamReader::raiseError(const QString &message)
    one.raiseError('Hello World')
    self.assertAnswer(one.atEnd(), True)
    self.assertAnswer(one.tokenType(), QXmlStreamReader.TokenType.Invalid)
    self.assertAnswer(one.tokenString(), 'Invalid')
    self.assertAnswer(one.errorString(), 'Hello World')
    self.assertAnswer(one.error(), QXmlStreamReader.Error.CustomError)
    self.assertAnswer(one.hasError(), True)
    other.raiseError('abcdefgh')
    self.assertAnswer(other.atEnd(), True)
    self.assertAnswer(other.tokenType(), QXmlStreamReader.TokenType.Invalid)
    self.assertAnswer(other.tokenString(), 'Invalid')
    self.assertAnswer(other.errorString(), 'abcdefgh')
    self.assertAnswer(other.error(), QXmlStreamReader.Error.CustomError)
    self.assertAnswer(other.hasError(), True)
    one.raiseError()
    self.assertAnswer(one.errorString(), 'Invalid document.')
