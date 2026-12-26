"""
TestQCanvasRadialGradient asks each function of QCanvasRadialGradient what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasRadialGradient
from cutienator.QtCore import QPointF
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasRadialGradient(CharonTest):
  """The functions of QCanvasRadialGradient."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasRadialGradient(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.other = QCanvasRadialGradient()

  def test_center_position(self) -> None:
    """What 'centerPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QCanvasRadialGradient::centerPosition() const
    self.assertAnswer(one.centerPosition(), QPointF(-2.5, 1.5))
    self.assertAnswer(other.centerPosition(), QPointF(0.0, 0.0))

  def test_inner_center_position(self) -> None:
    """What 'innerCenterPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QCanvasRadialGradient::innerCenterPosition() const
    self.assertAnswer(one.innerCenterPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(other.innerCenterPosition(), QPointF(0.0, 0.0))

  def test_outer_center_position(self) -> None:
    """What 'outerCenterPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QCanvasRadialGradient::outerCenterPosition() const
    self.assertAnswer(one.outerCenterPosition(), QPointF(-2.5, 1.5))
    self.assertAnswer(other.outerCenterPosition(), QPointF(0.0, 0.0))

  def test_outer_radius(self) -> None:
    """What 'outerRadius' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasRadialGradient::outerRadius() const
    self.assertAnswer(one.outerRadius(), 0.25)
    self.assertAnswer(other.outerRadius(), 100.0)

  def test_inner_radius(self) -> None:
    """What 'innerRadius' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasRadialGradient::innerRadius() const
    self.assertAnswer(one.innerRadius(), 3.0)
    self.assertAnswer(other.innerRadius(), 0.0)

  def test_set_center_position(self) -> None:
    """What 'setCenterPosition' answers."""
    one, other = self.one, self.other
    #  void QCanvasRadialGradient::setCenterPosition(qreal x, qreal y)
    one.setCenterPosition(1.5, 0.25)
    self.assertAnswer(one.centerPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(one.outerCenterPosition(), QPointF(1.5, 0.25))
    other.setCenterPosition(0.25, 3.0)
    self.assertAnswer(other.centerPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(other.innerCenterPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(other.outerCenterPosition(), QPointF(0.25, 3.0))
    #  void QCanvasRadialGradient::setCenterPosition(QPointF center)
    one.setCenterPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.centerPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(one.innerCenterPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(one.outerCenterPosition(), QPointF(1.5, -2.0))
    other.setCenterPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.centerPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.innerCenterPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.outerCenterPosition(), QPointF(-0.75, 3.25))

  def test_set_inner_center_position(self) -> None:
    """What 'setInnerCenterPosition' answers."""
    one, other = self.one, self.other
    #  void QCanvasRadialGradient::setInnerCenterPosition(qreal x, qreal y)
    one.setInnerCenterPosition(1.5, 0.25)
    other.setInnerCenterPosition(0.25, 3.0)
    self.assertAnswer(other.innerCenterPosition(), QPointF(0.25, 3.0))
    #  void QCanvasRadialGradient::setInnerCenterPosition(QPointF center)
    one.setInnerCenterPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.innerCenterPosition(), QPointF(1.5, -2.0))
    other.setInnerCenterPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.innerCenterPosition(), QPointF(-0.75, 3.25))

  def test_set_outer_center_position(self) -> None:
    """What 'setOuterCenterPosition' answers."""
    one, other = self.one, self.other
    #  void QCanvasRadialGradient::setOuterCenterPosition(qreal x, qreal y)
    one.setOuterCenterPosition(1.5, 0.25)
    self.assertAnswer(one.centerPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(one.outerCenterPosition(), QPointF(1.5, 0.25))
    other.setOuterCenterPosition(0.25, 3.0)
    self.assertAnswer(other.centerPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(other.outerCenterPosition(), QPointF(0.25, 3.0))
    #  void QCanvasRadialGradient::setOuterCenterPosition(QPointF center)
    one.setOuterCenterPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.centerPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(one.outerCenterPosition(), QPointF(1.5, -2.0))
    other.setOuterCenterPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.centerPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.outerCenterPosition(), QPointF(-0.75, 3.25))

  def test_set_outer_radius(self) -> None:
    """What 'setOuterRadius' answers."""
    one, other = self.one, self.other
    #  void QCanvasRadialGradient::setOuterRadius(qreal radius)
    one.setOuterRadius(1.5)
    self.assertAnswer(one.outerRadius(), 1.5)
    other.setOuterRadius(0.25)
    self.assertAnswer(other.outerRadius(), 0.25)

  def test_set_inner_radius(self) -> None:
    """What 'setInnerRadius' answers."""
    one, other = self.one, self.other
    #  void QCanvasRadialGradient::setInnerRadius(qreal radius)
    one.setInnerRadius(1.5)
    self.assertAnswer(one.innerRadius(), 1.5)
    other.setInnerRadius(0.25)
    self.assertAnswer(other.innerRadius(), 0.25)

  def test_made(self) -> None:
    """What a new QCanvasRadialGradient answers."""
    one, other = self.one, self.other
    #  QCanvasRadialGradient::QCanvasRadialGradient()
    made = QCanvasRadialGradient()
    self.assertAnswer(made.centerPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.innerCenterPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.outerCenterPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.outerRadius(), 100.0)
    self.assertAnswer(made.innerRadius(), 0.0)
    #  QCanvasRadialGradient::QCanvasRadialGradient(qreal centerX, qreal
    #      centerY, qreal innerRadius, qreal outerRadius)
    made = QCanvasRadialGradient(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(made.centerPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(made.outerCenterPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(made.outerRadius(), -2.5)
    made = QCanvasRadialGradient(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(made.centerPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(made.innerCenterPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(made.outerCenterPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(made.outerRadius(), 1.5)
    self.assertAnswer(made.innerRadius(), -2.5)
    #  QCanvasRadialGradient::QCanvasRadialGradient(QPointF centerPosition,
    #      qreal innerRadius, qreal outerRadius)
    made = QCanvasRadialGradient(QPointF(1.5, -2.0), 1.5, 0.25)
    self.assertAnswer(made.centerPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.innerCenterPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.outerCenterPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.innerRadius(), 1.5)
    made = QCanvasRadialGradient(QPointF(-0.75, 3.25), 0.25, 3.0)
    self.assertAnswer(made.centerPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.innerCenterPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.outerCenterPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.outerRadius(), 3.0)
    self.assertAnswer(made.innerRadius(), 0.25)
    #  QCanvasRadialGradient::QCanvasRadialGradient(qreal innerCenterX, qreal
    #      innerCenterY, qreal innerRadius, qreal outerCenterX, qreal
    #      outerCenterY, qreal outerRadius)
    made = QCanvasRadialGradient(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    made = QCanvasRadialGradient(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(made.centerPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(made.innerCenterPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(made.outerCenterPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(made.outerRadius(), 3.0)
    self.assertAnswer(made.innerRadius(), -2.5)
    #  QCanvasRadialGradient::QCanvasRadialGradient(QPointF
    #      innerCenterPosition, qreal innerRadius, QPointF
    #      outerCenterPosition, qreal outerRadius)
    made = QCanvasRadialGradient(
        QPointF(1.5, -2.0), 1.5, QPointF(-0.75, 3.25), 0.25)
    self.assertAnswer(made.centerPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.innerCenterPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.outerCenterPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.innerRadius(), 1.5)
    made = QCanvasRadialGradient(
        QPointF(-0.75, 3.25), 0.25, QPointF(4.0, 0.5), 3.0)
    self.assertAnswer(made.centerPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.innerCenterPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.outerCenterPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.outerRadius(), 3.0)
    self.assertAnswer(made.innerRadius(), 0.25)
    #  QCanvasRadialGradient::QCanvasRadialGradient(const
    #      QCanvasRadialGradient &a0)
    made = QCanvasRadialGradient(other)
    self.assertAnswer(made.centerPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.innerCenterPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.outerCenterPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.outerRadius(), 100.0)
    self.assertAnswer(made.innerRadius(), 0.0)
    made = QCanvasRadialGradient(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasRadialGradient::swap(QCanvasRadialGradient &other)
    one.swap(other)
    self.assertAnswer(one.centerPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.innerCenterPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.outerCenterPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.outerRadius(), 100.0)
    self.assertAnswer(one.innerRadius(), 0.0)
    other.swap(one)
