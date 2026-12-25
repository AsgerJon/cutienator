"""
TestQVector2D asks each function of QVector2D what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QPointF
from cutienator.QtGui import QGuiApplication, QVector2D, QVector3D, QVector4D

from tests.charon_test import CharonTest


class TestQVector2D(CharonTest):
  """The functions of QVector2D."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVector2D(1.5, -2.0)
    self.other = QVector2D(0.25, 3.0)
    self.empty = QVector2D()

  def test_dot_product(self) -> None:
    """What 'dotProduct' answers."""
    #  float QVector2D::dotProduct(QVector2D v1, QVector2D v2)
    self.assertAnswer(
        QVector2D.dotProduct(QVector2D(0.25, 3.0), QVector2D(4.0, 0.5)), 2.5)
    self.assertAnswer(
        QVector2D.dotProduct(QVector2D(4.0, 0.5), QVector2D(1.5, -2.0)), 5.0)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QVector2D::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector2D::x() const
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(empty.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector2D::y() const
    self.assertAnswer(one.y(), -2.0)
    self.assertAnswer(other.y(), 3.0)
    self.assertAnswer(empty.y(), 0.0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector2D::length() const
    self.assertAnswer(one.length(), 2.5)
    self.assertAnswer(other.length(), 3.0103986263275146)
    self.assertAnswer(empty.length(), 0.0)

  def test_length_squared(self) -> None:
    """What 'lengthSquared' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector2D::lengthSquared() const
    self.assertAnswer(one.lengthSquared(), 6.25)
    self.assertAnswer(other.lengthSquared(), 9.0625)
    self.assertAnswer(empty.lengthSquared(), 0.0)

  def test_normalized(self) -> None:
    """What 'normalized' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector2D QVector2D::normalized() const
    self.assertAnswer(one.normalized(), QVector2D(0.6, -0.8))
    self.assertAnswer(other.normalized(), QVector2D(0.08304548, 0.9965458))
    self.assertAnswer(empty.normalized(), QVector2D(0.0, 0.0))

  def test_distance_to_point(self) -> None:
    """What 'distanceToPoint' answers."""
    one, other = self.one, self.other
    #  float QVector2D::distanceToPoint(QVector2D point) const
    self.assertAnswer(one.distanceToPoint(other), 5.153882026672363)
    self.assertAnswer(other.distanceToPoint(one), 5.153882026672363)

  def test_distance_to_line(self) -> None:
    """What 'distanceToLine' answers."""
    one, other = self.one, self.other
    #  float QVector2D::distanceToLine(QVector2D point, QVector2D direction)
    #      const
    self.assertAnswer(
        one.distanceToLine(other, QVector2D(4.0, 0.5)), 10.752906799316406)
    self.assertAnswer(
        other.distanceToLine(one, QVector2D(1.5, -2.0)), 25.0175724029541)

  def test_to_vector3_d(self) -> None:
    """What 'toVector3D' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector3D QVector2D::toVector3D() const
    self.assertAnswer(one.toVector3D(), QVector3D(1.5, -2.0, 0.0))
    self.assertAnswer(other.toVector3D(), QVector3D(0.25, 3.0, 0.0))
    self.assertAnswer(empty.toVector3D(), QVector3D(0.0, 0.0, 0.0))

  def test_to_vector4_d(self) -> None:
    """What 'toVector4D' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector4D QVector2D::toVector4D() const
    self.assertAnswer(one.toVector4D(), QVector4D(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(other.toVector4D(), QVector4D(0.25, 3.0, 0.0, 0.0))
    self.assertAnswer(empty.toVector4D(), QVector4D(0.0, 0.0, 0.0, 0.0))

  def test_to_point(self) -> None:
    """What 'toPoint' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QVector2D::toPoint() const
    self.assertAnswer(one.toPoint(), QPoint(2, -2))
    self.assertAnswer(other.toPoint(), QPoint(0, 3))
    self.assertAnswer(empty.toPoint(), QPoint(0, 0))

  def test_to_point_f(self) -> None:
    """What 'toPointF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QVector2D::toPointF() const
    self.assertAnswer(one.toPointF(), QPointF(1.5, -2.0))
    self.assertAnswer(other.toPointF(), QPointF(0.25, 3.0))
    self.assertAnswer(empty.toPointF(), QPointF(0.0, 0.0))

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QVector2D::setX(float x)
    one.setX(1.5)
    self.assertAnswer(one, QVector2D(1.5, -2.0))
    other.setX(0.25)
    self.assertAnswer(other, QVector2D(0.25, 3.0))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QVector2D::setY(float y)
    one.setY(1.5)
    self.assertAnswer(one, QVector2D(1.5, 1.5))
    other.setY(0.25)
    self.assertAnswer(other, QVector2D(0.25, 0.25))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QVector2D &QVector2D::operator+=(QVector2D vector)
    one += other
    self.assertAnswer(one, QVector2D(1.75, 1.0))
    other += one
    self.assertAnswer(other, QVector2D(2.0, 4.0))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QVector2D &QVector2D::operator-=(QVector2D vector)
    one -= other
    self.assertAnswer(one, QVector2D(1.25, -5.0))
    other -= one
    self.assertAnswer(other, QVector2D(-1.0, 8.0))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QVector2D &QVector2D::operator*=(float factor)
    one *= 1.5
    self.assertAnswer(one, QVector2D(2.25, -3.0))
    other *= 0.25
    self.assertAnswer(other, QVector2D(0.0625, 0.75))
    #  QVector2D &QVector2D::operator*=(QVector2D vector)
    one *= other
    self.assertAnswer(one, QVector2D(0.140625, -2.25))
    other *= one
    self.assertAnswer(other, QVector2D(0.0087890625, -1.6875))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QVector2D &QVector2D::operator/=(float divisor)
    one /= 1.5
    self.assertAnswer(one, QVector2D(1.0, -1.3333334))
    other /= 0.25
    self.assertAnswer(other, QVector2D(1.0, 12.0))
    #  QVector2D &QVector2D::operator/=(QVector2D vector)
    one /= other
    self.assertAnswer(one, QVector2D(1.0, -0.11111111))
    other /= one
    self.assertAnswer(other, QVector2D(1.0, -108.0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(QVector2D v1, QVector2D v2)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QVector2D(0.25, 3.0), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(QVector2D v1, QVector2D v2)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QVector2D(0.25, 3.0), False)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QVector2D operator+(QVector2D v1, QVector2D v2)
    self.assertAnswer(one + other, QVector2D(1.75, 1.0))
    self.assertAnswer(other + one, QVector2D(1.75, 1.0))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QVector2D operator-(QVector2D v1, QVector2D v2)
    self.assertAnswer(one - other, QVector2D(1.25, -5.0))
    self.assertAnswer(other - one, QVector2D(-1.25, 5.0))

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QVector2D operator*(float factor, QVector2D vector)
    self.assertAnswer(1.5 * one, QVector2D(2.25, -3.0))
    self.assertAnswer(0.25 * other, QVector2D(0.0625, 0.75))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QVector2D operator*(QVector2D vector, float factor)
    self.assertAnswer(one * 1.5, QVector2D(2.25, -3.0))
    self.assertAnswer(other * 0.25, QVector2D(0.0625, 0.75))
    #  QVector2D operator*(QVector2D v1, QVector2D v2)
    self.assertAnswer(one * other, QVector2D(0.375, -6.0))
    self.assertAnswer(other * one, QVector2D(0.375, -6.0))

  def test_neg(self) -> None:
    """What 'operator-' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector2D operator-(QVector2D vector)
    self.assertAnswer(-one, QVector2D(-1.5, 2.0))
    self.assertAnswer(-other, QVector2D(-0.25, -3.0))
    self.assertAnswer(-empty, QVector2D(-0.0, -0.0))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QVector2D operator/(QVector2D vector, float divisor)
    self.assertAnswer(one / 1.5, QVector2D(1.0, -1.3333334))
    self.assertAnswer(other / 0.25, QVector2D(1.0, 12.0))
    #  QVector2D operator/(QVector2D vector, QVector2D divisor)
    self.assertAnswer(one / other, QVector2D(6.0, -0.6666667))
    self.assertAnswer(other / one, QVector2D(0.16666667, -1.5))

  def test_made(self) -> None:
    """What a new QVector2D answers."""
    #  QVector2D::QVector2D()
    self.assertAnswer(QVector2D(), QVector2D(0.0, 0.0))
    #  QVector2D::QVector2D(float xpos, float ypos)
    self.assertAnswer(QVector2D(1.5, 0.25), QVector2D(1.5, 0.25))
    self.assertAnswer(QVector2D(0.25, 3.0), QVector2D(0.25, 3.0))
    #  QVector2D::QVector2D(QPoint point)
    self.assertAnswer(QVector2D(QPoint(3, -4)), QVector2D(3.0, -4.0))
    self.assertAnswer(QVector2D(QPoint(-7, 5)), QVector2D(-7.0, 5.0))
    #  QVector2D::QVector2D(QPointF point)
    self.assertAnswer(QVector2D(QPointF(1.5, -2.0)), QVector2D(1.5, -2.0))
    self.assertAnswer(
        QVector2D(QPointF(-0.75, 3.25)), QVector2D(-0.75, 3.25))
    #  QVector2D::QVector2D(QVector3D vector)
    self.assertAnswer(
        QVector2D(QVector3D(1.5, -2.0, 0.5)), QVector2D(1.5, -2.0))
    self.assertAnswer(
        QVector2D(QVector3D(0.25, 3.0, 1.0)), QVector2D(0.25, 3.0))
    #  QVector2D::QVector2D(QVector4D vector)
    self.assertAnswer(
        QVector2D(QVector4D(1.5, -2.0, 0.5, 2.0)), QVector2D(1.5, -2.0))
    self.assertAnswer(
        QVector2D(QVector4D(0.25, 3.0, 1.0, 0.75)), QVector2D(0.25, 3.0))
    #  QVector2D::QVector2D(const QVector2D &other)
    self.assertAnswer(QVector2D(QVector2D(0.25, 3.0)), QVector2D(0.25, 3.0))
    self.assertAnswer(QVector2D(QVector2D(4.0, 0.5)), QVector2D(4.0, 0.5))

  def test_normalize(self) -> None:
    """What 'normalize' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QVector2D::normalize()
    one.normalize()
    self.assertAnswer(one, QVector2D(0.6, -0.8))
    other.normalize()
    self.assertAnswer(other, QVector2D(0.08304548, 0.9965458))
    empty.normalize()
    self.assertAnswer(empty, QVector2D(0.0, 0.0))
