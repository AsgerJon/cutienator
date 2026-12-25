"""
TestQPdfPageRenderer asks each function of QPdfPageRenderer what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QSize
from cutienator.QtGui import QGuiApplication
from cutienator.QtPdf import QPdfDocument, QPdfDocumentRenderOptions
from cutienator.QtPdf import QPdfPageRenderer

from tests.charon_test import CharonTest


class TestQPdfPageRenderer(CharonTest):
  """The functions of QPdfPageRenderer."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfPageRenderer()
    self.other = QPdfPageRenderer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPdfPageRenderer::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPdfPageRenderer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPdfPageRenderer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPdfPageRenderer.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPdfPageRenderer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPdfPageRenderer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_render_mode(self) -> None:
    """What 'renderMode' answers."""
    one, other = self.one, self.other
    #  RenderMode QPdfPageRenderer::renderMode() const
    self.assertAnswer(
        one.renderMode(), QPdfPageRenderer.RenderMode.SingleThreaded)
    self.assertAnswer(
        other.renderMode(), QPdfPageRenderer.RenderMode.SingleThreaded)

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QPdfDocument *QPdfPageRenderer::document() const
    self.assertIsNone(one.document())
    self.assertIsNone(other.document())

  def test_set_render_mode(self) -> None:
    """What 'setRenderMode' answers."""
    one, other = self.one, self.other
    #  void QPdfPageRenderer::setRenderMode(RenderMode mode)
    one.setRenderMode(QPdfPageRenderer.RenderMode.SingleThreaded)
    other.setRenderMode(QPdfPageRenderer.RenderMode.SingleThreaded)

  def test_set_document(self) -> None:
    """What 'setDocument' answers."""
    one, other = self.one, self.other
    #  void QPdfPageRenderer::setDocument(QPdfDocument *document)
    document = QPdfDocument()
    one.setDocument(document)
    document2 = QPdfDocument()
    other.setDocument(document2)

  def test_made(self) -> None:
    """What a new QPdfPageRenderer answers."""
    #  QPdfPageRenderer::QPdfPageRenderer()
    made = QPdfPageRenderer()
    #  QPdfPageRenderer::QPdfPageRenderer(QObject *parent)
    parent3 = QObject()
    made = QPdfPageRenderer(parent3)
    parent4 = QObject()
    made = QPdfPageRenderer(parent4)

  def test_request_page(self) -> None:
    """What 'requestPage' answers."""
    one, other = self.one, self.other
    #  quint64 QPdfPageRenderer::requestPage(int pageNumber, QSize imageSize,
    #      QPdfDocumentRenderOptions options)
    self.assertAnswer(
        one.requestPage(2, QSize(30, 20), QPdfDocumentRenderOptions()), 0)
    self.assertAnswer(
        other.requestPage(3, QSize(7, 45), QPdfDocumentRenderOptions()), 0)
    self.assertAnswer(one.requestPage(2, QSize(30, 20)), 0)

  def test_document_changed(self) -> None:
    """What 'documentChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfPageRenderer::documentChanged(QPdfDocument *document)
    document = QPdfDocument()
    self.assertEmits(one.documentChanged, (document,), (document,))
    document2 = QPdfDocument()
    self.assertEmits(other.documentChanged, (document2,), (document2,))

  def test_render_mode_changed(self) -> None:
    """What 'renderModeChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfPageRenderer::renderModeChanged(QPdfPageRenderer::RenderMode
    #      renderMode)
    self.assertEmits(
        one.renderModeChanged,
        (QPdfPageRenderer.RenderMode.SingleThreaded,),
        (QPdfPageRenderer.RenderMode.SingleThreaded,))
    self.assertEmits(
        other.renderModeChanged,
        (QPdfPageRenderer.RenderMode.SingleThreaded,),
        (QPdfPageRenderer.RenderMode.SingleThreaded,))
