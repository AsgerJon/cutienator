"""
TestQPdfLink asks each function of QPdfLink what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QPointF, QRectF, QUrl
from cutienator.QtGui import QClipboard, QGuiApplication
from cutienator.QtPdf import QPdfLink

from tests.charon_test import CharonTest


class TestQPdfLink(CharonTest):
  """The functions of QPdfLink."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfLink()
    self.other = QPdfLink()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QPdfLink::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_page(self) -> None:
    """What 'page' answers."""
    one, other = self.one, self.other
    #  int QPdfLink::page() const
    self.assertAnswer(one.page(), -1)
    self.assertAnswer(other.page(), -1)

  def test_location(self) -> None:
    """What 'location' answers."""
    one, other = self.one, self.other
    #  QPointF QPdfLink::location() const
    self.assertAnswer(one.location(), QPointF(0.0, 0.0))
    self.assertAnswer(other.location(), QPointF(0.0, 0.0))

  def test_zoom(self) -> None:
    """What 'zoom' answers."""
    one, other = self.one, self.other
    #  qreal QPdfLink::zoom() const
    self.assertAnswer(one.zoom(), 1.0)
    self.assertAnswer(other.zoom(), 1.0)

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QPdfLink::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_context_before(self) -> None:
    """What 'contextBefore' answers."""
    one, other = self.one, self.other
    #  QString QPdfLink::contextBefore() const
    self.assertAnswer(one.contextBefore(), '')
    self.assertAnswer(other.contextBefore(), '')

  def test_context_after(self) -> None:
    """What 'contextAfter' answers."""
    one, other = self.one, self.other
    #  QString QPdfLink::contextAfter() const
    self.assertAnswer(one.contextAfter(), '')
    self.assertAnswer(other.contextAfter(), '')

  def test_rectangles(self) -> None:
    """What 'rectangles' answers."""
    one, other = self.one, self.other
    #  QList<QRectF> QPdfLink::rectangles() const
    self.assertAnswer(one.rectangles(), QList[QRectF]([]))
    self.assertAnswer(other.rectangles(), QList[QRectF]([]))

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QPdfLink::toString() const
    self.assertAnswer(one.toString(), '')
    self.assertAnswer(other.toString(), '')

  def test_made(self) -> None:
    """What a new QPdfLink answers."""
    one, other = self.one, self.other
    #  QPdfLink::QPdfLink()
    made = QPdfLink()
    #  QPdfLink::QPdfLink(const QPdfLink &other)
    made = QPdfLink(other)
    made = QPdfLink(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPdfLink::swap(QPdfLink &other)
    one.swap(other)
    other.swap(one)

  def test_copy_to_clipboard(self) -> None:
    """What 'copyToClipboard' answers."""
    one, other = self.one, self.other
    #  void QPdfLink::copyToClipboard(QClipboard::Mode mode) const
    one.copyToClipboard(QClipboard.Mode.Selection)
    other.copyToClipboard(QClipboard.Mode.FindBuffer)
    one.copyToClipboard()
