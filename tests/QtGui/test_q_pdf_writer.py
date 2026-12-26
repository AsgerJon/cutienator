"""
TestQPdfWriter asks each function of QPdfWriter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QUuid
from cutienator.QtGui import QGuiApplication, QPagedPaintDevice
from cutienator.QtGui import QPdfOutputIntent, QPdfWriter

from tests.charon_test import CharonTest


class TestQPdfWriter(CharonTest):
  """The functions of QPdfWriter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfWriter('Hello World')
    self.other = QPdfWriter('abcdefgh')

  def test_pdf_version(self) -> None:
    """What 'pdfVersion' answers."""
    one, other = self.one, self.other
    #  PdfVersion QPdfWriter::pdfVersion() const
    self.assertAnswer(
        one.pdfVersion(), QPagedPaintDevice.PdfVersion.PdfVersion_1_4)
    self.assertAnswer(
        other.pdfVersion(), QPagedPaintDevice.PdfVersion.PdfVersion_1_4)

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QPdfWriter::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_creator(self) -> None:
    """What 'creator' answers."""
    one, other = self.one, self.other
    #  QString QPdfWriter::creator() const
    self.assertAnswer(one.creator(), '')
    self.assertAnswer(other.creator(), '')

  def test_author(self) -> None:
    """What 'author' answers."""
    one, other = self.one, self.other
    #  QString QPdfWriter::author() const
    self.assertAnswer(one.author(), '')
    self.assertAnswer(other.author(), '')

  def test_resolution(self) -> None:
    """What 'resolution' answers."""
    one, other = self.one, self.other
    #  int QPdfWriter::resolution() const
    self.assertAnswer(one.resolution(), 1200)
    self.assertAnswer(other.resolution(), 1200)

  def test_document_xmp_metadata(self) -> None:
    """What 'documentXmpMetadata' answers."""
    one, other = self.one, self.other
    #  QByteArray QPdfWriter::documentXmpMetadata() const
    self.assertAnswer(one.documentXmpMetadata(), QByteArray(b''))
    self.assertAnswer(other.documentXmpMetadata(), QByteArray(b''))

  def test_color_model(self) -> None:
    """What 'colorModel' answers."""
    one, other = self.one, self.other
    #  ColorModel QPdfWriter::colorModel() const
    self.assertAnswer(one.colorModel(), QPdfWriter.ColorModel.Auto)
    self.assertAnswer(other.colorModel(), QPdfWriter.ColorModel.Auto)

  def test_output_intent(self) -> None:
    """What 'outputIntent' answers."""
    one, other = self.one, self.other
    #  QPdfOutputIntent QPdfWriter::outputIntent() const
    given = one.outputIntent()
    self.assertIs(type(given), QPdfOutputIntent)
    given = other.outputIntent()
    self.assertIs(type(given), QPdfOutputIntent)

  def test_set_pdf_version(self) -> None:
    """What 'setPdfVersion' answers."""
    one, other = self.one, self.other
    #  void QPdfWriter::setPdfVersion(PdfVersion version)
    one.setPdfVersion(QPagedPaintDevice.PdfVersion.PdfVersion_A1b)
    self.assertAnswer(
        one.pdfVersion(), QPagedPaintDevice.PdfVersion.PdfVersion_A1b)
    other.setPdfVersion(QPagedPaintDevice.PdfVersion.PdfVersion_X4)
    self.assertAnswer(
        other.pdfVersion(), QPagedPaintDevice.PdfVersion.PdfVersion_X4)

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QPdfWriter::setTitle(const QString &title)
    one.setTitle('Hello World')
    self.assertAnswer(one.title(), 'Hello World')
    other.setTitle('abcdefgh')
    self.assertAnswer(other.title(), 'abcdefgh')

  def test_set_creator(self) -> None:
    """What 'setCreator' answers."""
    one, other = self.one, self.other
    #  void QPdfWriter::setCreator(const QString &creator)
    one.setCreator('Hello World')
    self.assertAnswer(one.creator(), 'Hello World')
    other.setCreator('abcdefgh')
    self.assertAnswer(other.creator(), 'abcdefgh')

  def test_set_document_id(self) -> None:
    """What 'setDocumentId' answers."""
    one, other = self.one, self.other
    #  void QPdfWriter::setDocumentId(QUuid documentId)
    one.setDocumentId(QUuid('{12345678-90ab-4def-8123-456789abcdef}'))
    self.assertAnswer(
        one.documentId(), QUuid('{12345678-90ab-4def-8123-456789abcdef}'))
    other.setDocumentId(QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'))
    self.assertAnswer(
        other.documentId(), QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'))

  def test_set_author(self) -> None:
    """What 'setAuthor' answers."""
    one, other = self.one, self.other
    #  void QPdfWriter::setAuthor(const QString &author)
    one.setAuthor('Hello World')
    self.assertAnswer(one.author(), 'Hello World')
    other.setAuthor('abcdefgh')
    self.assertAnswer(other.author(), 'abcdefgh')

  def test_set_resolution(self) -> None:
    """What 'setResolution' answers."""
    one, other = self.one, self.other
    #  void QPdfWriter::setResolution(int resolution)
    one.setResolution(2)
    self.assertAnswer(one.resolution(), 2)
    other.setResolution(3)
    self.assertAnswer(other.resolution(), 3)

  def test_set_document_xmp_metadata(self) -> None:
    """What 'setDocumentXmpMetadata' answers."""
    one, other = self.one, self.other
    #  void QPdfWriter::setDocumentXmpMetadata(const QByteArray &xmpMetadata)
    one.setDocumentXmpMetadata(QByteArray(b'Hello World'))
    self.assertAnswer(one.documentXmpMetadata(), QByteArray(b'Hello World'))
    other.setDocumentXmpMetadata(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.documentXmpMetadata(), QByteArray(b'abcdefgh'))

  def test_set_color_model(self) -> None:
    """What 'setColorModel' answers."""
    one, other = self.one, self.other
    #  void QPdfWriter::setColorModel(ColorModel model)
    one.setColorModel(QPdfWriter.ColorModel.Grayscale)
    self.assertAnswer(one.colorModel(), QPdfWriter.ColorModel.Grayscale)
    other.setColorModel(QPdfWriter.ColorModel.Auto)

  def test_set_output_intent(self) -> None:
    """What 'setOutputIntent' answers."""
    one, other = self.one, self.other
    #  void QPdfWriter::setOutputIntent(const QPdfOutputIntent &intent)
    one.setOutputIntent(QPdfOutputIntent())
    other.setOutputIntent(QPdfOutputIntent())

  def test_made(self) -> None:
    """What a new QPdfWriter answers."""
    #  QPdfWriter::QPdfWriter(const QString &filename)
    made = QPdfWriter('Hello World')
    made = QPdfWriter('abcdefgh')
    #  QPdfWriter::QPdfWriter(QIODevice *device)
    device3 = QBuffer()
    made = QPdfWriter(device3)
    device4 = QBuffer()
    made = QPdfWriter(device4)

class TestQPdfWriterOfQt(TestQPdfWriter):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
