"""
TestQRadialGradient asks each function of QRadialGradient what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF
from cutienator.QtGui import QGuiApplication, QRadialGradient

from tests.charon_test import CharonTest


class TestQRadialGradient(CharonTest):
  """The functions of QRadialGradient."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRadialGradient(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.other = QRadialGradient()

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other = self.one, self.other
    #  QPointF QRadialGradient::center() const
    self.assertAnswer(one.center(), QPointF(1.5, 0.25))
    self.assertAnswer(other.center(), QPointF(0.0, 0.0))

  def test_focal_point(self) -> None:
    """What 'focalPoint' answers."""
    one, other = self.one, self.other
    #  QPointF QRadialGradient::focalPoint() const
    self.assertAnswer(one.focalPoint(), QPointF(-2.5, 1.5))
    self.assertAnswer(other.focalPoint(), QPointF(0.0, 0.0))

  def test_radius(self) -> None:
    """What 'radius' answers."""
    one, other = self.one, self.other
    #  qreal QRadialGradient::radius() const
    self.assertAnswer(one.radius(), 3.0)
    self.assertAnswer(other.radius(), 1.0)

  def test_center_radius(self) -> None:
    """What 'centerRadius' answers."""
    one, other = self.one, self.other
    #  qreal QRadialGradient::centerRadius() const
    self.assertAnswer(one.centerRadius(), 3.0)
    self.assertAnswer(other.centerRadius(), 1.0)

  def test_focal_radius(self) -> None:
    """What 'focalRadius' answers."""
    one, other = self.one, self.other
    #  qreal QRadialGradient::focalRadius() const
    self.assertAnswer(one.focalRadius(), 0.25)
    self.assertAnswer(other.focalRadius(), 0.0)

  def test_set_center(self) -> None:
    """What 'setCenter' answers."""
    one, other = self.one, self.other
    #  void QRadialGradient::setCenter(const QPointF &center)
    one.setCenter(QPointF(1.5, -2.0))
    self.assertAnswer(one.center(), QPointF(1.5, -2.0))
    other.setCenter(QPointF(-0.75, 3.25))
    self.assertAnswer(other.center(), QPointF(-0.75, 3.25))
    #  void QRadialGradient::setCenter(qreal x, qreal y)
    one.setCenter(1.5, 0.25)
    self.assertAnswer(one.center(), QPointF(1.5, 0.25))
    other.setCenter(0.25, 3.0)
    self.assertAnswer(other.center(), QPointF(0.25, 3.0))

  def test_set_focal_point(self) -> None:
    """What 'setFocalPoint' answers."""
    one, other = self.one, self.other
    #  void QRadialGradient::setFocalPoint(const QPointF &focalPoint)
    one.setFocalPoint(QPointF(1.5, -2.0))
    self.assertAnswer(one.focalPoint(), QPointF(1.5, -2.0))
    other.setFocalPoint(QPointF(-0.75, 3.25))
    self.assertAnswer(other.focalPoint(), QPointF(-0.75, 3.25))
    #  void QRadialGradient::setFocalPoint(qreal x, qreal y)
    one.setFocalPoint(1.5, 0.25)
    self.assertAnswer(one.focalPoint(), QPointF(1.5, 0.25))
    other.setFocalPoint(0.25, 3.0)
    self.assertAnswer(other.focalPoint(), QPointF(0.25, 3.0))

  def test_set_radius(self) -> None:
    """What 'setRadius' answers."""
    one, other = self.one, self.other
    #  void QRadialGradient::setRadius(qreal radius)
    one.setRadius(1.5)
    self.assertAnswer(one.radius(), 1.5)
    self.assertAnswer(one.centerRadius(), 1.5)
    other.setRadius(0.25)
    self.assertAnswer(other.radius(), 0.25)
    self.assertAnswer(other.centerRadius(), 0.25)

  def test_set_center_radius(self) -> None:
    """What 'setCenterRadius' answers."""
    one, other = self.one, self.other
    #  void QRadialGradient::setCenterRadius(qreal radius)
    one.setCenterRadius(1.5)
    self.assertAnswer(one.radius(), 1.5)
    self.assertAnswer(one.centerRadius(), 1.5)
    other.setCenterRadius(0.25)
    self.assertAnswer(other.radius(), 0.25)
    self.assertAnswer(other.centerRadius(), 0.25)

  def test_set_focal_radius(self) -> None:
    """What 'setFocalRadius' answers."""
    one, other = self.one, self.other
    #  void QRadialGradient::setFocalRadius(qreal radius)
    one.setFocalRadius(1.5)
    self.assertAnswer(one.focalRadius(), 1.5)
    other.setFocalRadius(0.25)
    self.assertAnswer(other.focalRadius(), 0.25)

  def test_made(self) -> None:
    """What a new QRadialGradient answers."""
    one, other = self.one, self.other
    #  QRadialGradient::QRadialGradient()
    made = QRadialGradient()
    self.assertAnswer(made.center(), QPointF(0.0, 0.0))
    self.assertAnswer(made.focalPoint(), QPointF(0.0, 0.0))
    self.assertAnswer(made.radius(), 1.0)
    self.assertAnswer(made.centerRadius(), 1.0)
    self.assertAnswer(made.focalRadius(), 0.0)
    #  QRadialGradient::QRadialGradient(const QPointF &center, qreal radius,
    #      const QPointF &focalPoint)
    made = QRadialGradient(QPointF(1.5, -2.0), 1.5, QPointF(-0.75, 3.25))
    self.assertAnswer(made.center(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.focalPoint(), QPointF(0.9097119310791173, -0.6226611725179405))
    self.assertAnswer(made.radius(), 1.5)
    self.assertAnswer(made.centerRadius(), 1.5)
    self.assertAnswer(made.focalRadius(), 0.0)
    made = QRadialGradient(QPointF(-0.75, 3.25), 0.25, QPointF(4.0, 0.5))
    self.assertAnswer(made.center(), QPointF(-0.75, 3.25))
    self.assertAnswer(
        made.focalPoint(), QPointF(-0.5338597852010887, 3.124866191432209))
    self.assertAnswer(made.radius(), 0.25)
    self.assertAnswer(made.centerRadius(), 0.25)
    self.assertAnswer(made.focalRadius(), 0.0)
    #  QRadialGradient::QRadialGradient(qreal cx, qreal cy, qreal radius,
    #      qreal fx, qreal fy)
    made = QRadialGradient(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(
        made.focalPoint(), QPointF(-1.3605764941709841, 1.1439301544284324))
    self.assertAnswer(made.focalRadius(), 0.0)
    made = QRadialGradient(0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(made.center(), QPointF(0.25, 3.0))
    self.assertAnswer(
        made.focalPoint(), QPointF(-0.7834728533922071, 5.273640277462855))
    self.assertAnswer(made.radius(), -2.5)
    self.assertAnswer(made.centerRadius(), -2.5)
    self.assertAnswer(made.focalRadius(), 0.0)
    #  QRadialGradient::QRadialGradient(const QPointF &center, qreal radius)
    made = QRadialGradient(QPointF(1.5, -2.0), 1.5)
    self.assertAnswer(made.center(), QPointF(1.5, -2.0))
    self.assertAnswer(made.focalPoint(), QPointF(1.5, -2.0))
    self.assertAnswer(made.radius(), 1.5)
    self.assertAnswer(made.centerRadius(), 1.5)
    self.assertAnswer(made.focalRadius(), 0.0)
    made = QRadialGradient(QPointF(-0.75, 3.25), 0.25)
    self.assertAnswer(made.center(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.focalPoint(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.radius(), 0.25)
    self.assertAnswer(made.centerRadius(), 0.25)
    self.assertAnswer(made.focalRadius(), 0.0)
    #  QRadialGradient::QRadialGradient(qreal cx, qreal cy, qreal radius)
    made = QRadialGradient(1.5, 0.25, 3.0)
    self.assertAnswer(made.focalPoint(), QPointF(1.5, 0.25))
    self.assertAnswer(made.focalRadius(), 0.0)
    made = QRadialGradient(0.25, 3.0, -2.5)
    self.assertAnswer(made.center(), QPointF(0.25, 3.0))
    self.assertAnswer(made.focalPoint(), QPointF(0.25, 3.0))
    self.assertAnswer(made.radius(), -2.5)
    self.assertAnswer(made.centerRadius(), -2.5)
    self.assertAnswer(made.focalRadius(), 0.0)
    #  QRadialGradient::QRadialGradient(const QPointF &center, qreal
    #      centerRadius, const QPointF &focalPoint, qreal focalRadius)
    made = QRadialGradient(
        QPointF(1.5, -2.0), 1.5, QPointF(-0.75, 3.25), 0.25)
    self.assertAnswer(made.center(), QPointF(1.5, -2.0))
    self.assertAnswer(made.focalPoint(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.radius(), 1.5)
    self.assertAnswer(made.centerRadius(), 1.5)
    made = QRadialGradient(
        QPointF(-0.75, 3.25), 0.25, QPointF(4.0, 0.5), 3.0)
    self.assertAnswer(made.center(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.focalPoint(), QPointF(4.0, 0.5))
    self.assertAnswer(made.radius(), 0.25)
    self.assertAnswer(made.centerRadius(), 0.25)
    self.assertAnswer(made.focalRadius(), 3.0)
    #  QRadialGradient::QRadialGradient(qreal cx, qreal cy, qreal
    #      centerRadius, qreal fx, qreal fy, qreal focalRadius)
    made = QRadialGradient(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    made = QRadialGradient(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(made.center(), QPointF(0.25, 3.0))
    self.assertAnswer(made.focalPoint(), QPointF(1.5, 0.25))
    self.assertAnswer(made.radius(), -2.5)
    self.assertAnswer(made.centerRadius(), -2.5)
    self.assertAnswer(made.focalRadius(), 3.0)
    #  QRadialGradient::QRadialGradient(const QRadialGradient &other)
    made = QRadialGradient(other)
    self.assertAnswer(made.center(), QPointF(0.0, 0.0))
    self.assertAnswer(made.focalPoint(), QPointF(0.0, 0.0))
    self.assertAnswer(made.radius(), 1.0)
    self.assertAnswer(made.centerRadius(), 1.0)
    self.assertAnswer(made.focalRadius(), 0.0)
    made = QRadialGradient(one)
