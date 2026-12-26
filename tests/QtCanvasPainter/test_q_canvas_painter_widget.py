"""
TestQCanvasPainterWidget asks each function of QCanvasPainterWidget what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasPainterWidget
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQCanvasPainterWidget(CharonTest):
  """The functions of QCanvasPainterWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasPainterWidget()
    self.other = QCanvasPainterWidget()

  def test_fill_color(self) -> None:
    """What 'fillColor' answers."""
    one, other = self.one, self.other
    #  QColor QCanvasPainterWidget::fillColor() const
    self.assertAnswer(one.fillColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.fillColor(), QColor(0, 0, 0, 255))

  def test_has_shared_painter(self) -> None:
    """What 'hasSharedPainter' answers."""
    one, other = self.one, self.other
    #  bool QCanvasPainterWidget::hasSharedPainter() const
    self.assertAnswer(one.hasSharedPainter(), True)
    self.assertAnswer(other.hasSharedPainter(), True)

  def test_set_fill_color(self) -> None:
    """What 'setFillColor' answers."""
    one, other = self.one, self.other
    #  void QCanvasPainterWidget::setFillColor(QColor color)
    one.setFillColor(QColor(12, 34, 56))
    self.assertAnswer(one.fillColor(), QColor(12, 34, 56, 255))
    other.setFillColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.fillColor(), QColor(200, 100, 50, 128))

  def test_set_shared_painter(self) -> None:
    """What 'setSharedPainter' answers."""
    one, other = self.one, self.other
    #  void QCanvasPainterWidget::setSharedPainter(bool enable)
    one.setSharedPainter(True)
    other.setSharedPainter(False)
    self.assertAnswer(other.hasSharedPainter(), False)

  def test_made(self) -> None:
    """What a new QCanvasPainterWidget answers."""
    #  QCanvasPainterWidget::QCanvasPainterWidget(QWidget *parent)
    parent = QWidget()
    made = QCanvasPainterWidget(parent)
    parent2 = QWidget()
    made = QCanvasPainterWidget(parent2)
    made = QCanvasPainterWidget()

class TestQCanvasPainterWidgetOfQt(TestQCanvasPainterWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
