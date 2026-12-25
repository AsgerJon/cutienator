"""
TestQTextDocumentWriter asks each function of QTextDocumentWriter what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QList
from cutienator.QtGui import QGuiApplication, QTextDocument
from cutienator.QtGui import QTextDocumentWriter

from tests.charon_test import CharonTest


class TestQTextDocumentWriter(CharonTest):
  """The functions of QTextDocumentWriter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextDocumentWriter()
    self.other = QTextDocumentWriter()

  def test_supported_document_formats(self) -> None:
    """What 'supportedDocumentFormats' answers."""
    #  QList<QByteArray> QTextDocumentWriter::supportedDocumentFormats()
    self.assertAnswer(
        QTextDocumentWriter.supportedDocumentFormats(),
        QList[QByteArray](
            [
                QByteArray(b'HTML'),
                QByteArray(b'ODF'),
                QByteArray(b'markdown'),
                QByteArray(b'plaintext')]))

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QByteArray QTextDocumentWriter::format() const
    self.assertAnswer(one.format(), QByteArray(b''))
    self.assertAnswer(other.format(), QByteArray(b''))

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QIODevice *QTextDocumentWriter::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QTextDocumentWriter::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QTextDocumentWriter::setFormat(const QByteArray &format)
    one.setFormat(QByteArray(b'Hello World'))
    self.assertAnswer(one.format(), QByteArray(b'Hello World'))
    other.setFormat(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.format(), QByteArray(b'abcdefgh'))

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QTextDocumentWriter::setDevice(QIODevice *device)
    device = QBuffer()
    one.setDevice(device)
    device2 = QBuffer()
    other.setDevice(device2)

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QTextDocumentWriter::setFileName(const QString &fileName)
    one.setFileName('Hello World')
    self.assertAnswer(one.fileName(), 'Hello World')
    other.setFileName('abcdefgh')
    self.assertAnswer(other.fileName(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QTextDocumentWriter answers."""
    #  QTextDocumentWriter::QTextDocumentWriter()
    made = QTextDocumentWriter()
    #  QTextDocumentWriter::QTextDocumentWriter(QIODevice *device, const
    #      QByteArray &format)
    device3 = QBuffer()
    made = QTextDocumentWriter(device3, QByteArray(b'Hello World'))
    self.assertAnswer(made.format(), QByteArray(b'Hello World'))
    device4 = QBuffer()
    made = QTextDocumentWriter(device4, QByteArray(b'abcdefgh'))
    self.assertAnswer(made.format(), QByteArray(b'abcdefgh'))
    #  QTextDocumentWriter::QTextDocumentWriter(const QString &fileName,
    #      const QByteArray &format)
    made = QTextDocumentWriter('Hello World', QByteArray(b'Hello World'))
    self.assertAnswer(made.format(), QByteArray(b'Hello World'))
    self.assertAnswer(made.fileName(), 'Hello World')
    made = QTextDocumentWriter('abcdefgh', QByteArray(b'abcdefgh'))
    self.assertAnswer(made.format(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.fileName(), 'abcdefgh')
    made = QTextDocumentWriter('Hello World')
    self.assertAnswer(made.fileName(), 'Hello World')

  def test_write(self) -> None:
    """What 'write' answers."""
    one, other = self.one, self.other
    #  bool QTextDocumentWriter::write(const QTextDocument *document)
    document = QTextDocument()
    self.assertAnswer(one.write(document), False)
    document2 = QTextDocument()
    self.assertAnswer(other.write(document2), False)
    document3 = QTextDocument()
    self.assertAnswer(one.write(document3), False)
    document4 = QTextDocument()
    self.assertAnswer(other.write(document4), False)
