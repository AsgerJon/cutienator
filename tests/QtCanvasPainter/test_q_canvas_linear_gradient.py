"""
TestQCanvasLinearGradient asks each function of QCanvasLinearGradient what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasLinearGradient
from cutienator.QtCore import QPointF
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasLinearGradient(CharonTest):
  """The functions of QCanvasLinearGradient."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasLinearGradient(1.5, 0.25, 3.0, -2.5)
    self.other = QCanvasLinearGradient()

  def test_start_position(self) -> None:
    """What 'startPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QCanvasLinearGradient::startPosition() const
    self.assertAnswer(one.startPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(other.startPosition(), QPointF(0.0, 0.0))

  def test_end_position(self) -> None:
    """What 'endPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QCanvasLinearGradient::endPosition() const
    self.assertAnswer(one.endPosition(), QPointF(3.0, -2.5))
    self.assertAnswer(other.endPosition(), QPointF(0.0, 100.0))

  def test_set_start_position(self) -> None:
    """What 'setStartPosition' answers."""
    one, other = self.one, self.other
    #  void QCanvasLinearGradient::setStartPosition(qreal x, qreal y)
    one.setStartPosition(1.5, 0.25)
    other.setStartPosition(0.25, 3.0)
    self.assertAnswer(other.startPosition(), QPointF(0.25, 3.0))
    #  void QCanvasLinearGradient::setStartPosition(QPointF start)
    one.setStartPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.startPosition(), QPointF(1.5, -2.0))
    other.setStartPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.startPosition(), QPointF(-0.75, 3.25))

  def test_set_end_position(self) -> None:
    """What 'setEndPosition' answers."""
    one, other = self.one, self.other
    #  void QCanvasLinearGradient::setEndPosition(qreal x, qreal y)
    one.setEndPosition(1.5, 0.25)
    self.assertAnswer(one.endPosition(), QPointF(1.5, 0.25))
    other.setEndPosition(0.25, 3.0)
    self.assertAnswer(other.endPosition(), QPointF(0.25, 3.0))
    #  void QCanvasLinearGradient::setEndPosition(QPointF end)
    one.setEndPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.endPosition(), QPointF(1.5, -2.0))
    other.setEndPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.endPosition(), QPointF(-0.75, 3.25))

  def test_made(self) -> None:
    """What a new QCanvasLinearGradient answers."""
    one, other = self.one, self.other
    #  QCanvasLinearGradient::QCanvasLinearGradient()
    made = QCanvasLinearGradient()
    self.assertAnswer(made.startPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.endPosition(), QPointF(0.0, 100.0))
    #  QCanvasLinearGradient::QCanvasLinearGradient(qreal startX, qreal
    #      startY, qreal endX, qreal endY)
    made = QCanvasLinearGradient(1.5, 0.25, 3.0, -2.5)
    made = QCanvasLinearGradient(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(made.startPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(made.endPosition(), QPointF(-2.5, 1.5))
    #  QCanvasLinearGradient::QCanvasLinearGradient(QPointF start, QPointF
    #      end)
    made = QCanvasLinearGradient(QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    self.assertAnswer(made.startPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.endPosition(), QPointF(-0.75, 3.25))
    made = QCanvasLinearGradient(QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    self.assertAnswer(made.startPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.endPosition(), QPointF(4.0, 0.5))
    #  QCanvasLinearGradient::QCanvasLinearGradient(const
    #      QCanvasLinearGradient &a0)
    made = QCanvasLinearGradient(other)
    self.assertAnswer(made.startPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.endPosition(), QPointF(0.0, 100.0))
    made = QCanvasLinearGradient(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasLinearGradient::swap(QCanvasLinearGradient &other)
    one.swap(other)
    self.assertAnswer(one.startPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.endPosition(), QPointF(0.0, 100.0))
    other.swap(one)
