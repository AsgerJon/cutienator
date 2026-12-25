"""
TestQConicalGradient asks each function of QConicalGradient what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF
from cutienator.QtGui import QConicalGradient, QGuiApplication

from tests.charon_test import CharonTest


class TestQConicalGradient(CharonTest):
  """The functions of QConicalGradient."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QConicalGradient(1.5, 0.25, 3.0)
    self.other = QConicalGradient()

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other = self.one, self.other
    #  QPointF QConicalGradient::center() const
    self.assertAnswer(one.center(), QPointF(1.5, 0.25))
    self.assertAnswer(other.center(), QPointF(0.0, 0.0))

  def test_angle(self) -> None:
    """What 'angle' answers."""
    one, other = self.one, self.other
    #  qreal QConicalGradient::angle() const
    self.assertAnswer(one.angle(), 3.0)
    self.assertAnswer(other.angle(), 0.0)

  def test_set_center(self) -> None:
    """What 'setCenter' answers."""
    one, other = self.one, self.other
    #  void QConicalGradient::setCenter(const QPointF &center)
    one.setCenter(QPointF(1.5, -2.0))
    self.assertAnswer(one.center(), QPointF(1.5, -2.0))
    other.setCenter(QPointF(-0.75, 3.25))
    self.assertAnswer(other.center(), QPointF(-0.75, 3.25))
    #  void QConicalGradient::setCenter(qreal x, qreal y)
    one.setCenter(1.5, 0.25)
    self.assertAnswer(one.center(), QPointF(1.5, 0.25))
    other.setCenter(0.25, 3.0)
    self.assertAnswer(other.center(), QPointF(0.25, 3.0))

  def test_set_angle(self) -> None:
    """What 'setAngle' answers."""
    one, other = self.one, self.other
    #  void QConicalGradient::setAngle(qreal angle)
    one.setAngle(1.5)
    self.assertAnswer(one.angle(), 1.5)
    other.setAngle(0.25)
    self.assertAnswer(other.angle(), 0.25)

  def test_made(self) -> None:
    """What a new QConicalGradient answers."""
    one, other = self.one, self.other
    #  QConicalGradient::QConicalGradient()
    made = QConicalGradient()
    self.assertAnswer(made.center(), QPointF(0.0, 0.0))
    self.assertAnswer(made.angle(), 0.0)
    #  QConicalGradient::QConicalGradient(const QPointF &center, qreal
    #      startAngle)
    made = QConicalGradient(QPointF(1.5, -2.0), 1.5)
    self.assertAnswer(made.center(), QPointF(1.5, -2.0))
    self.assertAnswer(made.angle(), 1.5)
    made = QConicalGradient(QPointF(-0.75, 3.25), 0.25)
    self.assertAnswer(made.center(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.angle(), 0.25)
    #  QConicalGradient::QConicalGradient(qreal cx, qreal cy, qreal
    #      startAngle)
    made = QConicalGradient(1.5, 0.25, 3.0)
    made = QConicalGradient(0.25, 3.0, -2.5)
    self.assertAnswer(made.center(), QPointF(0.25, 3.0))
    self.assertAnswer(made.angle(), -2.5)
    #  QConicalGradient::QConicalGradient(const QConicalGradient &other)
    made = QConicalGradient(other)
    self.assertAnswer(made.center(), QPointF(0.0, 0.0))
    self.assertAnswer(made.angle(), 0.0)
    made = QConicalGradient(one)
