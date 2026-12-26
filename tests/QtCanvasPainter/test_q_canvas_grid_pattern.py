"""
TestQCanvasGridPattern asks each function of QCanvasGridPattern what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasGridPattern
from cutienator.QtCore import QByteArray, QPointF, QSizeF
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasGridPattern(CharonTest):
  """The functions of QCanvasGridPattern."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasGridPattern(1.5, 0.25, 3.0, -2.5)
    self.other = QCanvasGridPattern()

  def test_start_position(self) -> None:
    """What 'startPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QCanvasGridPattern::startPosition() const
    self.assertAnswer(one.startPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(other.startPosition(), QPointF(0.0, 0.0))

  def test_cell_size(self) -> None:
    """What 'cellSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QCanvasGridPattern::cellSize() const
    self.assertAnswer(one.cellSize(), QSizeF(3.0, -2.5))
    self.assertAnswer(other.cellSize(), QSizeF(10.0, 10.0))

  def test_line_width(self) -> None:
    """What 'lineWidth' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasGridPattern::lineWidth() const
    self.assertAnswer(one.lineWidth(), 1.0)
    self.assertAnswer(other.lineWidth(), 1.0)

  def test_feather(self) -> None:
    """What 'feather' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasGridPattern::feather() const
    self.assertAnswer(one.feather(), 1.0)
    self.assertAnswer(other.feather(), 1.0)

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasGridPattern::rotation() const
    self.assertAnswer(one.rotation(), 0.0)
    self.assertAnswer(other.rotation(), 0.0)

  def test_line_color(self) -> None:
    """What 'lineColor' answers."""
    one, other = self.one, self.other
    #  QColor QCanvasGridPattern::lineColor() const
    self.assertAnswer(one.lineColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.lineColor(), QColor(255, 255, 255, 255))

  def test_background_color(self) -> None:
    """What 'backgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QCanvasGridPattern::backgroundColor() const
    self.assertAnswer(one.backgroundColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.backgroundColor(), QColor(0, 0, 0, 255))

  def test_set_start_position(self) -> None:
    """What 'setStartPosition' answers."""
    one, other = self.one, self.other
    #  void QCanvasGridPattern::setStartPosition(qreal x, qreal y)
    one.setStartPosition(1.5, 0.25)
    other.setStartPosition(0.25, 3.0)
    self.assertAnswer(other.startPosition(), QPointF(0.25, 3.0))
    #  void QCanvasGridPattern::setStartPosition(QPointF point)
    one.setStartPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.startPosition(), QPointF(1.5, -2.0))
    other.setStartPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.startPosition(), QPointF(-0.75, 3.25))

  def test_set_cell_size(self) -> None:
    """What 'setCellSize' answers."""
    one, other = self.one, self.other
    #  void QCanvasGridPattern::setCellSize(qreal width, qreal height)
    one.setCellSize(1.5, 0.25)
    self.assertAnswer(one.cellSize(), QSizeF(1.5, 0.25))
    other.setCellSize(0.25, 3.0)
    self.assertAnswer(other.cellSize(), QSizeF(0.25, 3.0))
    #  void QCanvasGridPattern::setCellSize(QSizeF size)
    one.setCellSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.cellSize(), QSizeF(2.5, 4.0))
    other.setCellSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.cellSize(), QSizeF(6.25, 1.5))

  def test_set_line_width(self) -> None:
    """What 'setLineWidth' answers."""
    one, other = self.one, self.other
    #  void QCanvasGridPattern::setLineWidth(qreal width)
    one.setLineWidth(1.5)
    self.assertAnswer(one.lineWidth(), 1.5)
    other.setLineWidth(0.25)
    self.assertAnswer(other.lineWidth(), 0.25)

  def test_set_feather(self) -> None:
    """What 'setFeather' answers."""
    one, other = self.one, self.other
    #  void QCanvasGridPattern::setFeather(qreal feather)
    one.setFeather(1.5)
    self.assertAnswer(one.feather(), 1.5)
    other.setFeather(0.25)
    self.assertAnswer(other.feather(), 0.25)

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QCanvasGridPattern::setRotation(qreal rotation)
    one.setRotation(1.5)
    self.assertAnswer(one.rotation(), 1.5)
    other.setRotation(0.25)
    self.assertAnswer(other.rotation(), 0.25)

  def test_set_line_color(self) -> None:
    """What 'setLineColor' answers."""
    one, other = self.one, self.other
    #  void QCanvasGridPattern::setLineColor(QColor color)
    one.setLineColor(QColor(12, 34, 56))
    self.assertAnswer(one.lineColor(), QColor(12, 34, 56, 255))
    other.setLineColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.lineColor(), QColor(200, 100, 50, 128))

  def test_set_background_color(self) -> None:
    """What 'setBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void QCanvasGridPattern::setBackgroundColor(QColor color)
    one.setBackgroundColor(QColor(12, 34, 56))
    self.assertAnswer(one.backgroundColor(), QColor(12, 34, 56, 255))
    other.setBackgroundColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.backgroundColor(), QColor(200, 100, 50, 128))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCanvasGridPattern &lhs, const
    #      QCanvasGridPattern &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QCanvasGridPattern(1.5, 0.25, 3.0, -2.5), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCanvasGridPattern &lhs, const
    #      QCanvasGridPattern &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QCanvasGridPattern(1.5, 0.25, 3.0, -2.5), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QCanvasGridPattern &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'?\xf8\x00\x00\x00\x00\x00\x00?\xd0\x00\x00\x00\x00\x00\x00@'
            b'\x08\x00\x00\x00\x00\x00\x00\xc0\x04\x00\x00\x00\x00\x00\x00'
            b'?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x01\xff\xff\xff\xff\xff\xff'
            b'\xff\xff\x00\x00\x01\xff\xff\x00\x00\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00@$\x00\x00\x00\x00\x00\x00@$\x00\x00\x00\x00\x00\x00?'
            b'\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x01\xff\xff\xff\xff\xff\xff'
            b'\xff\xff\x00\x00\x01\xff\xff\x00\x00\x00\x00\x00\x00\x00\x00'))
    #  QDebug operator<<(QDebug a0, const QCanvasGridPattern &a1)
    self.assertAnswer(
        self.debugged(one), 'QCanvasGridPattern(QPointF(1.5,0.25)) ')
    self.assertAnswer(
        self.debugged(other), 'QCanvasGridPattern(QPointF(0,0)) ')

  def test_made(self) -> None:
    """What a new QCanvasGridPattern answers."""
    one, other = self.one, self.other
    #  QCanvasGridPattern::QCanvasGridPattern()
    made = QCanvasGridPattern()
    self.assertAnswer(made.startPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.cellSize(), QSizeF(10.0, 10.0))
    #  QCanvasGridPattern::QCanvasGridPattern(QPointF startPosition, QSizeF
    #      cellSize)
    made = QCanvasGridPattern(QPointF(1.5, -2.0), QSizeF(2.5, 4.0))
    self.assertAnswer(made.startPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.cellSize(), QSizeF(2.5, 4.0))
    made = QCanvasGridPattern(QPointF(-0.75, 3.25), QSizeF(6.25, 1.5))
    self.assertAnswer(made.startPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.cellSize(), QSizeF(6.25, 1.5))
    #  QCanvasGridPattern::QCanvasGridPattern(qreal startX, qreal startY,
    #      qreal cellWidth, qreal cellHeight)
    made = QCanvasGridPattern(1.5, 0.25, 3.0, -2.5)
    made = QCanvasGridPattern(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(made.startPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(made.cellSize(), QSizeF(-2.5, 1.5))
    #  QCanvasGridPattern::QCanvasGridPattern(const QCanvasGridPattern &a0)
    made = QCanvasGridPattern(other)
    self.assertAnswer(made.startPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.cellSize(), QSizeF(10.0, 10.0))
    made = QCanvasGridPattern(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasGridPattern::swap(QCanvasGridPattern &other)
    one.swap(other)
    self.assertAnswer(one.startPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.cellSize(), QSizeF(10.0, 10.0))
    other.swap(one)
