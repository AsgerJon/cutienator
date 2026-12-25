"""
TestQStylePainter asks each function of QStylePainter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGui import QBrush, QColor, QPainter, QPicture
from cutienator.QtWidgets import QApplication, QStylePainter, QWidget

from tests.charon_test import CharonTest


class TestQStylePainter(CharonTest):
  """The functions of QStylePainter."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStylePainter()
    self.other = QStylePainter()

  def test_style(self) -> None:
    """What 'style' answers."""
    one, other = self.one, self.other
    #  QStyle *QStylePainter::style() const
    self.assertIsNone(one.style())
    self.assertIsNone(other.style())

  def test_made(self) -> None:
    """What a new QStylePainter answers."""
    #  QStylePainter::QStylePainter()
    made = QStylePainter()
    #  QStylePainter::QStylePainter(QWidget *w)
    w5 = QWidget()
    made = QStylePainter(w5)
    w6 = QWidget()
    made = QStylePainter(w6)
    #  QStylePainter::QStylePainter(QPaintDevice *pd, QWidget *w)
    pd3 = QPicture()
    w7 = QWidget()
    made = QStylePainter(pd3, w7)
    self.assertAnswer(made.isActive(), True)
    self.assertAnswer(
        made.background(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.renderHints(),
        QPainter.RenderHints.TextAntialiasing |
        QPainter.RenderHints.SmoothPixmapTransform)
    pd4 = QPicture()
    w8 = QWidget()
    made = QStylePainter(pd4, w8)
    self.assertAnswer(made.isActive(), True)
    self.assertAnswer(
        made.background(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.renderHints(),
        QPainter.RenderHints.TextAntialiasing |
        QPainter.RenderHints.SmoothPixmapTransform)

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  bool QStylePainter::begin(QWidget *w)
    w = QWidget()
    self.assertAnswer(one.begin(w), False)
    w2 = QWidget()
    self.assertAnswer(other.begin(w2), False)
    w3 = QWidget()
    self.assertAnswer(one.begin(w3), False)
    w4 = QWidget()
    self.assertAnswer(other.begin(w4), False)
    #  bool QStylePainter::begin(QPaintDevice *pd, QWidget *w)
    pd = QPicture()
    w5 = QWidget()
    self.assertAnswer(one.begin(pd, w5), True)
    self.assertAnswer(one.isActive(), True)
    self.assertAnswer(
        one.background(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        one.renderHints(),
        QPainter.RenderHints.TextAntialiasing |
        QPainter.RenderHints.SmoothPixmapTransform)
    pd2 = QPicture()
    w6 = QWidget()
    self.assertAnswer(other.begin(pd2, w6), True)
    self.assertAnswer(other.isActive(), True)
    self.assertAnswer(
        other.background(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.renderHints(),
        QPainter.RenderHints.TextAntialiasing |
        QPainter.RenderHints.SmoothPixmapTransform)
    pd3 = QPicture()
    w7 = QWidget()
    self.assertAnswer(one.begin(pd3, w7), False)
    pd4 = QPicture()
    w8 = QWidget()
    self.assertAnswer(other.begin(pd4, w8), False)
