"""
TestQCanvasConicalGradient asks each function of QCanvasConicalGradient what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasConicalGradient
from cutienator.QtCore import QPointF
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasConicalGradient(CharonTest):
  """The functions of QCanvasConicalGradient."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasConicalGradient(1.5, 0.25, 3.0)
    self.other = QCanvasConicalGradient()

  def test_center_position(self) -> None:
    """What 'centerPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QCanvasConicalGradient::centerPosition() const
    self.assertAnswer(one.centerPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(other.centerPosition(), QPointF(0.0, 0.0))

  def test_start_angle(self) -> None:
    """What 'startAngle' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasConicalGradient::startAngle() const
    self.assertAnswer(one.startAngle(), 3.0)
    self.assertAnswer(other.startAngle(), 0.0)

  def test_set_center_position(self) -> None:
    """What 'setCenterPosition' answers."""
    one, other = self.one, self.other
    #  void QCanvasConicalGradient::setCenterPosition(qreal x, qreal y)
    one.setCenterPosition(1.5, 0.25)
    other.setCenterPosition(0.25, 3.0)
    self.assertAnswer(other.centerPosition(), QPointF(0.25, 3.0))
    #  void QCanvasConicalGradient::setCenterPosition(QPointF center)
    one.setCenterPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.centerPosition(), QPointF(1.5, -2.0))
    other.setCenterPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.centerPosition(), QPointF(-0.75, 3.25))

  def test_set_start_angle(self) -> None:
    """What 'setStartAngle' answers."""
    one, other = self.one, self.other
    #  void QCanvasConicalGradient::setStartAngle(qreal angle)
    one.setStartAngle(1.5)
    self.assertAnswer(one.startAngle(), 1.5)
    other.setStartAngle(0.25)
    self.assertAnswer(other.startAngle(), 0.25)

  def test_made(self) -> None:
    """What a new QCanvasConicalGradient answers."""
    one, other = self.one, self.other
    #  QCanvasConicalGradient::QCanvasConicalGradient()
    made = QCanvasConicalGradient()
    self.assertAnswer(made.centerPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startAngle(), 0.0)
    #  QCanvasConicalGradient::QCanvasConicalGradient(qreal centerX, qreal
    #      centerY, qreal startAngle)
    made = QCanvasConicalGradient(1.5, 0.25, 3.0)
    made = QCanvasConicalGradient(0.25, 3.0, -2.5)
    self.assertAnswer(made.centerPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(made.startAngle(), -2.5)
    #  QCanvasConicalGradient::QCanvasConicalGradient(QPointF center, qreal
    #      startAngle)
    made = QCanvasConicalGradient(QPointF(1.5, -2.0), 1.5)
    self.assertAnswer(made.centerPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.startAngle(), 1.5)
    made = QCanvasConicalGradient(QPointF(-0.75, 3.25), 0.25)
    self.assertAnswer(made.centerPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.startAngle(), 0.25)
    #  QCanvasConicalGradient::QCanvasConicalGradient(const
    #      QCanvasConicalGradient &a0)
    made = QCanvasConicalGradient(other)
    self.assertAnswer(made.centerPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.startAngle(), 0.0)
    made = QCanvasConicalGradient(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasConicalGradient::swap(QCanvasConicalGradient &other)
    one.swap(other)
    self.assertAnswer(one.centerPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.startAngle(), 0.0)
    other.swap(one)
