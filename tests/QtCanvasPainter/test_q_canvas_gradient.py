"""
TestQCanvasGradient asks each function of QCanvasGradient what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasBoxGradient, QCanvasBrush
from cutienator.QtCanvasPainter import QCanvasGradient, QCanvasGradientStop
from cutienator.QtCanvasPainter import QCanvasImage
from cutienator.QtCore import QList
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasGradient(CharonTest):
  """The functions of QCanvasGradient."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasBoxGradient()
    self.other = QCanvasBoxGradient()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QCanvasBrush::BrushType QCanvasGradient::type() const
    self.assertAnswer(one.type(), QCanvasBrush.BrushType.BoxGradient)
    self.assertAnswer(other.type(), QCanvasBrush.BrushType.BoxGradient)

  def test_start_color(self) -> None:
    """What 'startColor' answers."""
    one, other = self.one, self.other
    #  QColor QCanvasGradient::startColor() const
    self.assertAnswer(one.startColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.startColor(), QColor(0, 0, 0, 0))

  def test_end_color(self) -> None:
    """What 'endColor' answers."""
    one, other = self.one, self.other
    #  QColor QCanvasGradient::endColor() const
    self.assertAnswer(one.endColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.endColor(), QColor(0, 0, 0, 0))

  def test_stops(self) -> None:
    """What 'stops' answers."""
    one, other = self.one, self.other
    #  QCanvasGradientStops QCanvasGradient::stops() const
    self.assertEqual(len(one.stops()), 0)
    self.assertEqual(len(other.stops()), 0)

  def test_set_start_color(self) -> None:
    """What 'setStartColor' answers."""
    one, other = self.one, self.other
    #  void QCanvasGradient::setStartColor(QColor color)
    one.setStartColor(QColor(12, 34, 56))
    self.assertAnswer(one.startColor(), QColor(12, 34, 56, 255))
    self.assertAnswer(one.endColor(), QColor(12, 34, 56, 255))
    self.assertEqual(len(one.stops()), 1)
    other.setStartColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.startColor(), QColor(200, 100, 50, 128))
    self.assertAnswer(other.endColor(), QColor(200, 100, 50, 128))
    self.assertEqual(len(other.stops()), 1)

  def test_set_end_color(self) -> None:
    """What 'setEndColor' answers."""
    one, other = self.one, self.other
    #  void QCanvasGradient::setEndColor(QColor color)
    one.setEndColor(QColor(12, 34, 56))
    self.assertAnswer(one.startColor(), QColor(12, 34, 56, 255))
    self.assertAnswer(one.endColor(), QColor(12, 34, 56, 255))
    self.assertEqual(len(one.stops()), 1)
    other.setEndColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.startColor(), QColor(200, 100, 50, 128))
    self.assertAnswer(other.endColor(), QColor(200, 100, 50, 128))
    self.assertEqual(len(other.stops()), 1)

  def test_set_color_at(self) -> None:
    """What 'setColorAt' answers."""
    one, other = self.one, self.other
    #  void QCanvasGradient::setColorAt(qreal position, QColor color)
    one.setColorAt(1.5, QColor(12, 34, 56))
    self.assertAnswer(one.startColor(), QColor(12, 34, 56, 255))
    self.assertAnswer(one.endColor(), QColor(12, 34, 56, 255))
    self.assertEqual(len(one.stops()), 1)
    other.setColorAt(0.25, QColor(200, 100, 50, 128))
    self.assertAnswer(other.startColor(), QColor(200, 100, 50, 128))
    self.assertAnswer(other.endColor(), QColor(200, 100, 50, 128))
    self.assertEqual(len(other.stops()), 1)

  def test_set_stops(self) -> None:
    """What 'setStops' answers."""
    one, other = self.one, self.other
    #  void QCanvasGradient::setStops(const QCanvasGradientStops &stops)
    one.setStops(
        QList[QCanvasGradientStop](
            [
                QCanvasGradientStop(),
                QCanvasGradientStop(),
                QCanvasGradientStop()]))
    self.assertAnswer(one.startColor(), QColor())
    self.assertAnswer(one.endColor(), QColor())
    self.assertEqual(len(one.stops()), 3)
    other.setStops(
        QList[QCanvasGradientStop](
            [
                QCanvasGradientStop(),
                QCanvasGradientStop(),
                QCanvasGradientStop()]))
    self.assertAnswer(other.startColor(), QColor())
    self.assertAnswer(other.endColor(), QColor())
    self.assertEqual(len(other.stops()), 3)

  def test_set_image(self) -> None:
    """What 'setImage' answers."""
    one, other = self.one, self.other
    #  void QCanvasGradient::setImage(const QCanvasImage &image, int index)
    one.setImage(QCanvasImage(), 2)
    other.setImage(QCanvasImage(), 3)
    one.setImage(QCanvasImage())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCanvasGradient &lhs, const QCanvasGradient
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCanvasGradient &lhs, const QCanvasGradient
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)

  def test_add_color_stop(self) -> None:
    """What 'addColorStop' answers."""
    one, other = self.one, self.other
    #  void QCanvasGradient::addColorStop(qreal position, QColor color)
    one.addColorStop(1.5, QColor(12, 34, 56))
    self.assertAnswer(one.startColor(), QColor(12, 34, 56, 255))
    self.assertAnswer(one.endColor(), QColor(12, 34, 56, 255))
    self.assertEqual(len(one.stops()), 1)
    other.addColorStop(0.25, QColor(200, 100, 50, 128))
    self.assertAnswer(other.startColor(), QColor(200, 100, 50, 128))
    self.assertAnswer(other.endColor(), QColor(200, 100, 50, 128))
    self.assertEqual(len(other.stops()), 1)
