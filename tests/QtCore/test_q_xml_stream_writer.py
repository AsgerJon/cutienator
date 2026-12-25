"""
TestQXmlStreamWriter asks each function of QXmlStreamWriter what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QXmlStreamAttribute, QXmlStreamWriter

from tests.charon_test import CharonTest


class TestQXmlStreamWriter(CharonTest):
  """The functions of QXmlStreamWriter."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlStreamWriter()
    self.other = QXmlStreamWriter()

  def test_auto_formatting(self) -> None:
    """What 'autoFormatting' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamWriter::autoFormatting() const
    self.assertAnswer(one.autoFormatting(), False)
    self.assertAnswer(other.autoFormatting(), False)

  def test_auto_formatting_indent(self) -> None:
    """What 'autoFormattingIndent' answers."""
    one, other = self.one, self.other
    #  int QXmlStreamWriter::autoFormattingIndent() const
    self.assertAnswer(one.autoFormattingIndent(), 4)
    self.assertAnswer(other.autoFormattingIndent(), 4)

  def test_stop_writing_on_error(self) -> None:
    """What 'stopWritingOnError' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamWriter::stopWritingOnError() const
    self.assertAnswer(one.stopWritingOnError(), False)
    self.assertAnswer(other.stopWritingOnError(), False)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QXmlStreamWriter::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QXmlStreamWriter::error() const
    self.assertAnswer(one.error(), QXmlStreamWriter.Error.NULL)
    self.assertAnswer(other.error(), QXmlStreamWriter.Error.NULL)

  def test_has_error(self) -> None:
    """What 'hasError' answers."""
    one, other = self.one, self.other
    #  bool QXmlStreamWriter::hasError() const
    self.assertAnswer(one.hasError(), False)
    self.assertAnswer(other.hasError(), False)

  def test_set_auto_formatting(self) -> None:
    """What 'setAutoFormatting' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::setAutoFormatting(bool a0)
    one.setAutoFormatting(True)
    other.setAutoFormatting(False)

  def test_set_auto_formatting_indent(self) -> None:
    """What 'setAutoFormattingIndent' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::setAutoFormattingIndent(int spacesOrTabs)
    one.setAutoFormattingIndent(2)
    other.setAutoFormattingIndent(3)

  def test_set_stop_writing_on_error(self) -> None:
    """What 'setStopWritingOnError' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::setStopWritingOnError(bool stop)
    one.setStopWritingOnError(True)
    other.setStopWritingOnError(False)

  def test_made(self) -> None:
    """What a new QXmlStreamWriter answers."""
    #  QXmlStreamWriter::QXmlStreamWriter()
    made = QXmlStreamWriter()

  def test_write_attribute(self) -> None:
    """What 'writeAttribute' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeAttribute(QAnyStringView qualifiedName,
    #      QAnyStringView value)
    one.writeAttribute('Hello World', 'abcdefgh')
    other.writeAttribute('abcdefgh', 'x=1; y=2')
    #  void QXmlStreamWriter::writeAttribute(QAnyStringView namespaceUri,
    #      QAnyStringView name, QAnyStringView value)
    one.writeAttribute('Hello World', 'abcdefgh', 'x=1; y=2')
    other.writeAttribute('abcdefgh', 'x=1; y=2', 'Hello World')
    #  void QXmlStreamWriter::writeAttribute(const QXmlStreamAttribute
    #      &attribute)
    one.writeAttribute(QXmlStreamAttribute('a', 'one'))
    other.writeAttribute(QXmlStreamAttribute('b', 'two'))

  def test_write_cdata(self) -> None:
    """What 'writeCDATA' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeCDATA(QAnyStringView text)
    one.writeCDATA('Hello World')
    other.writeCDATA('abcdefgh')

  def test_write_characters(self) -> None:
    """What 'writeCharacters' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeCharacters(QAnyStringView text)
    one.writeCharacters('Hello World')
    other.writeCharacters('abcdefgh')

  def test_write_comment(self) -> None:
    """What 'writeComment' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeComment(QAnyStringView text)
    one.writeComment('Hello World')
    other.writeComment('abcdefgh')

  def test_write_dtd(self) -> None:
    """What 'writeDTD' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeDTD(QAnyStringView dtd)
    one.writeDTD('Hello World')
    other.writeDTD('abcdefgh')

  def test_write_empty_element(self) -> None:
    """What 'writeEmptyElement' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeEmptyElement(QAnyStringView qualifiedName)
    one.writeEmptyElement('Hello World')
    other.writeEmptyElement('abcdefgh')
    #  void QXmlStreamWriter::writeEmptyElement(QAnyStringView namespaceUri,
    #      QAnyStringView name)
    one.writeEmptyElement('Hello World', 'abcdefgh')
    other.writeEmptyElement('abcdefgh', 'x=1; y=2')

  def test_write_text_element(self) -> None:
    """What 'writeTextElement' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeTextElement(QAnyStringView qualifiedName,
    #      QAnyStringView text)
    one.writeTextElement('Hello World', 'abcdefgh')
    other.writeTextElement('abcdefgh', 'x=1; y=2')
    #  void QXmlStreamWriter::writeTextElement(QAnyStringView namespaceUri,
    #      QAnyStringView name, QAnyStringView text)
    one.writeTextElement('Hello World', 'abcdefgh', 'x=1; y=2')
    other.writeTextElement('abcdefgh', 'x=1; y=2', 'Hello World')

  def test_write_end_document(self) -> None:
    """What 'writeEndDocument' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeEndDocument()
    one.writeEndDocument()
    other.writeEndDocument()

  def test_write_end_element(self) -> None:
    """What 'writeEndElement' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeEndElement()
    one.writeEndElement()
    other.writeEndElement()

  def test_write_entity_reference(self) -> None:
    """What 'writeEntityReference' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeEntityReference(QAnyStringView name)
    one.writeEntityReference('Hello World')
    other.writeEntityReference('abcdefgh')

  def test_write_namespace(self) -> None:
    """What 'writeNamespace' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeNamespace(QAnyStringView namespaceUri,
    #      QAnyStringView prefix)
    one.writeNamespace('Hello World', 'abcdefgh')
    other.writeNamespace('abcdefgh', 'x=1; y=2')
    one.writeNamespace('Hello World')

  def test_write_default_namespace(self) -> None:
    """What 'writeDefaultNamespace' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeDefaultNamespace(QAnyStringView
    #      namespaceUri)
    one.writeDefaultNamespace('Hello World')
    other.writeDefaultNamespace('abcdefgh')

  def test_write_processing_instruction(self) -> None:
    """What 'writeProcessingInstruction' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeProcessingInstruction(QAnyStringView
    #      target, QAnyStringView data)
    one.writeProcessingInstruction('Hello World', 'abcdefgh')
    other.writeProcessingInstruction('abcdefgh', 'x=1; y=2')
    one.writeProcessingInstruction('Hello World')

  def test_write_start_document(self) -> None:
    """What 'writeStartDocument' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeStartDocument()
    one.writeStartDocument()
    other.writeStartDocument()
    #  void QXmlStreamWriter::writeStartDocument(QAnyStringView version)
    one.writeStartDocument('Hello World')
    other.writeStartDocument('abcdefgh')
    #  void QXmlStreamWriter::writeStartDocument(QAnyStringView version, bool
    #      standalone)
    one.writeStartDocument('Hello World', True)
    other.writeStartDocument('abcdefgh', False)

  def test_write_start_element(self) -> None:
    """What 'writeStartElement' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeStartElement(QAnyStringView qualifiedName)
    one.writeStartElement('Hello World')
    other.writeStartElement('abcdefgh')
    #  void QXmlStreamWriter::writeStartElement(QAnyStringView namespaceUri,
    #      QAnyStringView name)
    one.writeStartElement('Hello World', 'abcdefgh')
    other.writeStartElement('abcdefgh', 'x=1; y=2')

  def test_raise_error(self) -> None:
    """What 'raiseError' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::raiseError(QAnyStringView message)
    one.raiseError('Hello World')
    other.raiseError('abcdefgh')
