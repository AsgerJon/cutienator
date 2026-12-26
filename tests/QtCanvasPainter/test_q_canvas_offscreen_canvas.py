"""
TestQCanvasOffscreenCanvas asks each function of QCanvasOffscreenCanvas what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
from cutienator.QtCore import QSize
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasOffscreenCanvas(CharonTest):
  """The functions of QCanvasOffscreenCanvas."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasOffscreenCanvas()
    self.other = QCanvasOffscreenCanvas()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QCanvasOffscreenCanvas::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int QCanvasOffscreenCanvas::width() const
    self.assertAnswer(one.width(), 0)
    self.assertAnswer(other.width(), 0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int QCanvasOffscreenCanvas::height() const
    self.assertAnswer(one.height(), 0)
    self.assertAnswer(other.height(), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSize QCanvasOffscreenCanvas::size() const
    self.assertAnswer(one.size(), QSize(-1, -1))
    self.assertAnswer(other.size(), QSize(-1, -1))

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Flags QCanvasOffscreenCanvas::flags() const
    self.assertAnswer(one.flags(), QCanvasOffscreenCanvas.Flags(0))
    self.assertAnswer(other.flags(), QCanvasOffscreenCanvas.Flags(0))

  def test_fill_color(self) -> None:
    """What 'fillColor' answers."""
    one, other = self.one, self.other
    #  QColor QCanvasOffscreenCanvas::fillColor() const
    self.assertAnswer(one.fillColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.fillColor(), QColor(0, 0, 0, 0))

  def test_set_fill_color(self) -> None:
    """What 'setFillColor' answers."""
    one, other = self.one, self.other
    #  void QCanvasOffscreenCanvas::setFillColor(QColor color)
    one.setFillColor(QColor(12, 34, 56))
    self.assertAnswer(one.fillColor(), QColor(12, 34, 56, 255))
    other.setFillColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.fillColor(), QColor(200, 100, 50, 128))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCanvasOffscreenCanvas &lhs, const
    #      QCanvasOffscreenCanvas &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QCanvasOffscreenCanvas(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCanvasOffscreenCanvas &lhs, const
    #      QCanvasOffscreenCanvas &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QCanvasOffscreenCanvas(), False)

  def test_made(self) -> None:
    """What a new QCanvasOffscreenCanvas answers."""
    one, other = self.one, self.other
    #  QCanvasOffscreenCanvas::QCanvasOffscreenCanvas()
    made = QCanvasOffscreenCanvas()
    #  QCanvasOffscreenCanvas::QCanvasOffscreenCanvas(const
    #      QCanvasOffscreenCanvas &canvas)
    made = QCanvasOffscreenCanvas(other)
    made = QCanvasOffscreenCanvas(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasOffscreenCanvas::swap(QCanvasOffscreenCanvas &other)
    one.swap(other)
    other.swap(one)
