"""
TestQXmlStreamWriter asks each function of QXmlStreamWriter what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QXmlStreamAttribute
from cutienator.QtCore import QXmlStreamAttributes, QXmlStreamReader
from cutienator.QtCore import QXmlStreamWriter

from tests.charon_test import CharonTest


class TestQXmlStreamWriter(CharonTest):
  """The functions of QXmlStreamWriter."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlStreamWriter()
    self.other = QXmlStreamWriter()

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QIODevice *QXmlStreamWriter::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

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

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::setDevice(QIODevice *device)
    device = QBuffer()
    one.setDevice(device)
    device2 = QBuffer()
    other.setDevice(device2)

  def test_set_auto_formatting(self) -> None:
    """What 'setAutoFormatting' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::setAutoFormatting(bool a0)
    one.setAutoFormatting(True)
    self.assertAnswer(one.autoFormatting(), True)
    other.setAutoFormatting(False)

  def test_set_auto_formatting_indent(self) -> None:
    """What 'setAutoFormattingIndent' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::setAutoFormattingIndent(int spacesOrTabs)
    one.setAutoFormattingIndent(2)
    self.assertAnswer(one.autoFormattingIndent(), 2)
    other.setAutoFormattingIndent(3)
    self.assertAnswer(other.autoFormattingIndent(), 3)

  def test_set_stop_writing_on_error(self) -> None:
    """What 'setStopWritingOnError' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::setStopWritingOnError(bool stop)
    one.setStopWritingOnError(True)
    self.assertAnswer(one.stopWritingOnError(), True)
    other.setStopWritingOnError(False)

  def test_made(self) -> None:
    """What a new QXmlStreamWriter answers."""
    #  QXmlStreamWriter::QXmlStreamWriter()
    made = QXmlStreamWriter()
    #  QXmlStreamWriter::QXmlStreamWriter(QIODevice *device)
    device3 = QBuffer()
    made = QXmlStreamWriter(device3)
    device4 = QBuffer()
    made = QXmlStreamWriter(device4)
    #  QXmlStreamWriter::QXmlStreamWriter(QByteArray *array)
    array = QByteArray(b'Hello World')
    made = QXmlStreamWriter(array)
    self.assertAnswer(array, QByteArray(b'Hello World'))
    array = QByteArray(b'abcdefgh')
    made = QXmlStreamWriter(array)
    self.assertAnswer(array, QByteArray(b'abcdefgh'))

  def test_write_attribute(self) -> None:
    """What 'writeAttribute' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeAttribute(const QXmlStreamAttribute
    #      &attribute)
    one.writeAttribute(QXmlStreamAttribute('a', 'one'))
    other.writeAttribute(QXmlStreamAttribute('b', 'two'))

  def test_write_attributes(self) -> None:
    """What 'writeAttributes' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeAttributes(const QXmlStreamAttributes
    #      &attributes)
    one.writeAttributes(QXmlStreamAttributes())
    other.writeAttributes(QXmlStreamAttributes())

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

  def test_write_start_document(self) -> None:
    """What 'writeStartDocument' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeStartDocument()
    one.writeStartDocument()
    other.writeStartDocument()

  def test_write_current_token(self) -> None:
    """What 'writeCurrentToken' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::writeCurrentToken(const QXmlStreamReader
    #      &reader)
    one.writeCurrentToken(QXmlStreamReader('Hello World'))
    other.writeCurrentToken(QXmlStreamReader())

  def test_raise_error(self) -> None:
    """What 'raiseError' answers."""
    one, other = self.one, self.other
    #  void QXmlStreamWriter::raiseError(QAnyStringView message)
    one.raiseError('Hello World')
    self.assertAnswer(one.errorString(), 'Hello World')
    self.assertAnswer(one.error(), QXmlStreamWriter.Error.Custom)
    self.assertAnswer(one.hasError(), True)
    other.raiseError('abcdefgh')
    self.assertAnswer(other.errorString(), 'abcdefgh')
    self.assertAnswer(other.error(), QXmlStreamWriter.Error.Custom)
    self.assertAnswer(other.hasError(), True)
