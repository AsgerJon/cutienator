"""
TestQCanvasImage asks each function of QCanvasImage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasImage
from cutienator.QtCore import QSize
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasImage(CharonTest):
  """The functions of QCanvasImage."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasImage()
    self.other = QCanvasImage()

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  int QCanvasImage::id() const
    self.assertAnswer(one.id(), 0)
    self.assertAnswer(other.id(), 0)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int QCanvasImage::width() const
    self.assertAnswer(one.width(), 0)
    self.assertAnswer(other.width(), 0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int QCanvasImage::height() const
    self.assertAnswer(one.height(), 0)
    self.assertAnswer(other.height(), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSize QCanvasImage::size() const
    self.assertAnswer(one.size(), QSize(0, 0))
    self.assertAnswer(other.size(), QSize(0, 0))

  def test_size_in_bytes(self) -> None:
    """What 'sizeInBytes' answers."""
    one, other = self.one, self.other
    #  qsizetype QCanvasImage::sizeInBytes() const
    self.assertAnswer(one.sizeInBytes(), 0)
    self.assertAnswer(other.sizeInBytes(), 0)

  def test_device_pixel_ratio(self) -> None:
    """What 'devicePixelRatio' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasImage::devicePixelRatio() const
    self.assertAnswer(one.devicePixelRatio(), 1.0)
    self.assertAnswer(other.devicePixelRatio(), 1.0)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QCanvasImage::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_tint_color(self) -> None:
    """What 'tintColor' answers."""
    one, other = self.one, self.other
    #  QColor QCanvasImage::tintColor() const
    self.assertAnswer(one.tintColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.tintColor(), QColor(255, 255, 255, 255))

  def test_set_tint_color(self) -> None:
    """What 'setTintColor' answers."""
    one, other = self.one, self.other
    #  void QCanvasImage::setTintColor(QColor color)
    one.setTintColor(QColor(12, 34, 56))
    self.assertAnswer(one.tintColor(), QColor(12, 34, 56, 255))
    other.setTintColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.tintColor(), QColor(200, 100, 50, 128))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCanvasImage &lhs, const QCanvasImage &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QCanvasImage(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCanvasImage &lhs, const QCanvasImage &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QCanvasImage(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QCanvasImage &a1)
    self.assertAnswer(self.debugged(one), 'QCanvasImage(0: 0 X 0) ')
    self.assertAnswer(self.debugged(other), 'QCanvasImage(0: 0 X 0) ')

  def test_made(self) -> None:
    """What a new QCanvasImage answers."""
    one, other = self.one, self.other
    #  QCanvasImage::QCanvasImage()
    made = QCanvasImage()
    #  QCanvasImage::QCanvasImage(const QCanvasImage &image)
    made = QCanvasImage(other)
    made = QCanvasImage(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasImage::swap(QCanvasImage &other)
    one.swap(other)
    other.swap(one)
