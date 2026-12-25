"""
TestQVector4D asks each function of QVector4D what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QPointF
from cutienator.QtGui import QGuiApplication, QMatrix4x4, QVector2D
from cutienator.QtGui import QVector3D, QVector4D

from tests.charon_test import CharonTest


class TestQVector4D(CharonTest):
  """The functions of QVector4D."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVector4D(1.5, -2.0, 0.5, 2.0)
    self.other = QVector4D(0.25, 3.0, 1.0, 0.75)
    self.empty = QVector4D()

  def test_dot_product(self) -> None:
    """What 'dotProduct' answers."""
    #  float QVector4D::dotProduct(QVector4D v1, QVector4D v2)
    self.assertAnswer(
        QVector4D.dotProduct(
            QVector4D(0.25, 3.0, 1.0, 0.75), QVector4D(4.0, 0.5, -1.5, 1.0)),
        1.75)
    self.assertAnswer(
        QVector4D.dotProduct(
            QVector4D(4.0, 0.5, -1.5, 1.0), QVector4D(1.5, -2.0, 0.5, 2.0)),
        6.25)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QVector4D::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector4D::x() const
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(empty.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector4D::y() const
    self.assertAnswer(one.y(), -2.0)
    self.assertAnswer(other.y(), 3.0)
    self.assertAnswer(empty.y(), 0.0)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector4D::z() const
    self.assertAnswer(one.z(), 0.5)
    self.assertAnswer(other.z(), 1.0)
    self.assertAnswer(empty.z(), 0.0)

  def test_w(self) -> None:
    """What 'w' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector4D::w() const
    self.assertAnswer(one.w(), 2.0)
    self.assertAnswer(other.w(), 0.75)
    self.assertAnswer(empty.w(), 0.0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector4D::length() const
    self.assertAnswer(one.length(), 3.240370273590088)
    self.assertAnswer(other.length(), 3.259601354598999)
    self.assertAnswer(empty.length(), 0.0)

  def test_length_squared(self) -> None:
    """What 'lengthSquared' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector4D::lengthSquared() const
    self.assertAnswer(one.lengthSquared(), 10.5)
    self.assertAnswer(other.lengthSquared(), 10.625)
    self.assertAnswer(empty.lengthSquared(), 0.0)

  def test_normalized(self) -> None:
    """What 'normalized' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector4D QVector4D::normalized() const
    self.assertAnswer(
        one.normalized(),
        QVector4D(0.46291006, -0.6172134, 0.15430336, 0.6172134))
    self.assertAnswer(
        other.normalized(),
        QVector4D(0.07669649, 0.92035794, 0.30678597, 0.23008949))
    self.assertAnswer(empty.normalized(), QVector4D(0.0, 0.0, 0.0, 0.0))

  def test_to_vector2_d(self) -> None:
    """What 'toVector2D' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector2D QVector4D::toVector2D() const
    self.assertAnswer(one.toVector2D(), QVector2D(1.5, -2.0))
    self.assertAnswer(other.toVector2D(), QVector2D(0.25, 3.0))
    self.assertAnswer(empty.toVector2D(), QVector2D(0.0, 0.0))

  def test_to_vector2_daffine(self) -> None:
    """What 'toVector2DAffine' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector2D QVector4D::toVector2DAffine() const
    self.assertAnswer(one.toVector2DAffine(), QVector2D(0.75, -1.0))
    self.assertAnswer(other.toVector2DAffine(), QVector2D(0.33333334, 4.0))
    self.assertAnswer(empty.toVector2DAffine(), QVector2D(0.0, 0.0))

  def test_to_vector3_d(self) -> None:
    """What 'toVector3D' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector3D QVector4D::toVector3D() const
    self.assertAnswer(one.toVector3D(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(other.toVector3D(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(empty.toVector3D(), QVector3D(0.0, 0.0, 0.0))

  def test_to_vector3_daffine(self) -> None:
    """What 'toVector3DAffine' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector3D QVector4D::toVector3DAffine() const
    self.assertAnswer(one.toVector3DAffine(), QVector3D(0.75, -1.0, 0.25))
    self.assertAnswer(
        other.toVector3DAffine(), QVector3D(0.33333334, 4.0, 1.3333334))
    self.assertAnswer(empty.toVector3DAffine(), QVector3D(0.0, 0.0, 0.0))

  def test_to_point(self) -> None:
    """What 'toPoint' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QVector4D::toPoint() const
    self.assertAnswer(one.toPoint(), QPoint(2, -2))
    self.assertAnswer(other.toPoint(), QPoint(0, 3))
    self.assertAnswer(empty.toPoint(), QPoint(0, 0))

  def test_to_point_f(self) -> None:
    """What 'toPointF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QVector4D::toPointF() const
    self.assertAnswer(one.toPointF(), QPointF(1.5, -2.0))
    self.assertAnswer(other.toPointF(), QPointF(0.25, 3.0))
    self.assertAnswer(empty.toPointF(), QPointF(0.0, 0.0))

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QVector4D::setX(float x)
    one.setX(1.5)
    self.assertAnswer(one, QVector4D(1.5, -2.0, 0.5, 2.0))
    other.setX(0.25)
    self.assertAnswer(other, QVector4D(0.25, 3.0, 1.0, 0.75))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QVector4D::setY(float y)
    one.setY(1.5)
    self.assertAnswer(one, QVector4D(1.5, 1.5, 0.5, 2.0))
    other.setY(0.25)
    self.assertAnswer(other, QVector4D(0.25, 0.25, 1.0, 0.75))

  def test_set_z(self) -> None:
    """What 'setZ' answers."""
    one, other = self.one, self.other
    #  void QVector4D::setZ(float z)
    one.setZ(1.5)
    self.assertAnswer(one, QVector4D(1.5, -2.0, 1.5, 2.0))
    other.setZ(0.25)
    self.assertAnswer(other, QVector4D(0.25, 3.0, 0.25, 0.75))

  def test_set_w(self) -> None:
    """What 'setW' answers."""
    one, other = self.one, self.other
    #  void QVector4D::setW(float w)
    one.setW(1.5)
    self.assertAnswer(one, QVector4D(1.5, -2.0, 0.5, 1.5))
    other.setW(0.25)
    self.assertAnswer(other, QVector4D(0.25, 3.0, 1.0, 0.25))

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  float QVector4D::operator[](int i) const
    self.assertAnswer(one[2], 0.5)
    self.assertAnswer(other[3], 0.75)

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QVector4D &QVector4D::operator+=(QVector4D vector)
    one += other
    self.assertAnswer(one, QVector4D(1.75, 1.0, 1.5, 2.75))
    other += one
    self.assertAnswer(other, QVector4D(2.0, 4.0, 2.5, 3.5))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QVector4D &QVector4D::operator-=(QVector4D vector)
    one -= other
    self.assertAnswer(one, QVector4D(1.25, -5.0, -0.5, 1.25))
    other -= one
    self.assertAnswer(other, QVector4D(-1.0, 8.0, 1.5, -0.5))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QVector4D &QVector4D::operator*=(float factor)
    one *= 1.5
    self.assertAnswer(one, QVector4D(2.25, -3.0, 0.75, 3.0))
    other *= 0.25
    self.assertAnswer(other, QVector4D(0.0625, 0.75, 0.25, 0.1875))
    #  QVector4D &QVector4D::operator*=(QVector4D vector)
    one *= other
    self.assertAnswer(one, QVector4D(0.140625, -2.25, 0.1875, 0.5625))
    other *= one
    self.assertAnswer(
        other, QVector4D(0.0087890625, -1.6875, 0.046875, 0.10546875))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QVector4D &QVector4D::operator/=(float divisor)
    one /= 1.5
    self.assertAnswer(one, QVector4D(1.0, -1.3333334, 0.33333334, 1.3333334))
    other /= 0.25
    self.assertAnswer(other, QVector4D(1.0, 12.0, 4.0, 3.0))
    #  QVector4D &QVector4D::operator/=(QVector4D vector)
    one /= other
    self.assertAnswer(
        one, QVector4D(1.0, -0.11111111, 0.083333336, 0.44444445))
    other /= one
    self.assertAnswer(other, QVector4D(1.0, -108.0, 48.0, 6.75))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(QVector4D v1, QVector4D v2)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QVector4D(0.25, 3.0, 1.0, 0.75), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(QVector4D v1, QVector4D v2)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QVector4D(0.25, 3.0, 1.0, 0.75), False)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QVector4D operator+(QVector4D v1, QVector4D v2)
    self.assertAnswer(one + other, QVector4D(1.75, 1.0, 1.5, 2.75))
    self.assertAnswer(other + one, QVector4D(1.75, 1.0, 1.5, 2.75))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QVector4D operator-(QVector4D v1, QVector4D v2)
    self.assertAnswer(one - other, QVector4D(1.25, -5.0, -0.5, 1.25))
    self.assertAnswer(other - one, QVector4D(-1.25, 5.0, 0.5, -1.25))

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QVector4D operator*(float factor, QVector4D vector)
    self.assertAnswer(1.5 * one, QVector4D(2.25, -3.0, 0.75, 3.0))
    self.assertAnswer(0.25 * other, QVector4D(0.0625, 0.75, 0.25, 0.1875))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QVector4D operator*(QVector4D vector, float factor)
    self.assertAnswer(one * 1.5, QVector4D(2.25, -3.0, 0.75, 3.0))
    self.assertAnswer(other * 0.25, QVector4D(0.0625, 0.75, 0.25, 0.1875))
    #  QVector4D operator*(QVector4D v1, QVector4D v2)
    self.assertAnswer(one * other, QVector4D(0.375, -6.0, 0.5, 1.5))
    self.assertAnswer(other * one, QVector4D(0.375, -6.0, 0.5, 1.5))
    #  QVector4D operator*(const QVector4D &vector, const QMatrix4x4 &matrix)
    self.assertAnswer(
        one * QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0),
        QVector4D(1.5, -3.25, 0.25, 4.5))
    self.assertAnswer(
        other * QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0),
        QVector4D(-0.875, 3.0, 0.75, -1.25))

  def test_neg(self) -> None:
    """What 'operator-' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector4D operator-(QVector4D vector)
    self.assertAnswer(-one, QVector4D(-1.5, 2.0, -0.5, -2.0))
    self.assertAnswer(-other, QVector4D(-0.25, -3.0, -1.0, -0.75))
    self.assertAnswer(-empty, QVector4D(-0.0, -0.0, -0.0, -0.0))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QVector4D operator/(QVector4D vector, float divisor)
    self.assertAnswer(
        one / 1.5, QVector4D(1.0, -1.3333334, 0.33333334, 1.3333334))
    self.assertAnswer(other / 0.25, QVector4D(1.0, 12.0, 4.0, 3.0))
    #  QVector4D operator/(QVector4D vector, QVector4D divisor)
    self.assertAnswer(
        one / other, QVector4D(6.0, -0.6666667, 0.5, 2.6666667))
    self.assertAnswer(other / one, QVector4D(0.16666667, -1.5, 2.0, 0.375))

  def test_made(self) -> None:
    """What a new QVector4D answers."""
    #  QVector4D::QVector4D()
    self.assertAnswer(QVector4D(), QVector4D(0.0, 0.0, 0.0, 0.0))
    #  QVector4D::QVector4D(float xpos, float ypos, float zpos, float wpos)
    self.assertAnswer(
        QVector4D(1.5, 0.25, 3.0, -2.5), QVector4D(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        QVector4D(0.25, 3.0, -2.5, 1.5), QVector4D(0.25, 3.0, -2.5, 1.5))
    #  QVector4D::QVector4D(QPoint point)
    self.assertAnswer(
        QVector4D(QPoint(3, -4)), QVector4D(3.0, -4.0, 0.0, 0.0))
    self.assertAnswer(
        QVector4D(QPoint(-7, 5)), QVector4D(-7.0, 5.0, 0.0, 0.0))
    #  QVector4D::QVector4D(QPointF point)
    self.assertAnswer(
        QVector4D(QPointF(1.5, -2.0)), QVector4D(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(
        QVector4D(QPointF(-0.75, 3.25)), QVector4D(-0.75, 3.25, 0.0, 0.0))
    #  QVector4D::QVector4D(QVector2D vector)
    self.assertAnswer(
        QVector4D(QVector2D(1.5, -2.0)), QVector4D(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(
        QVector4D(QVector2D(0.25, 3.0)), QVector4D(0.25, 3.0, 0.0, 0.0))
    #  QVector4D::QVector4D(QVector2D vector, float zpos, float wpos)
    self.assertAnswer(
        QVector4D(QVector2D(1.5, -2.0), 1.5, 0.25),
        QVector4D(1.5, -2.0, 1.5, 0.25))
    self.assertAnswer(
        QVector4D(QVector2D(0.25, 3.0), 0.25, 3.0),
        QVector4D(0.25, 3.0, 0.25, 3.0))
    #  QVector4D::QVector4D(QVector3D vector)
    self.assertAnswer(
        QVector4D(QVector3D(1.5, -2.0, 0.5)), QVector4D(1.5, -2.0, 0.5, 0.0))
    self.assertAnswer(
        QVector4D(QVector3D(0.25, 3.0, 1.0)), QVector4D(0.25, 3.0, 1.0, 0.0))
    #  QVector4D::QVector4D(QVector3D vector, float wpos)
    self.assertAnswer(
        QVector4D(QVector3D(1.5, -2.0, 0.5), 1.5),
        QVector4D(1.5, -2.0, 0.5, 1.5))
    self.assertAnswer(
        QVector4D(QVector3D(0.25, 3.0, 1.0), 0.25),
        QVector4D(0.25, 3.0, 1.0, 0.25))
    #  QVector4D::QVector4D(const QVector4D &other)
    self.assertAnswer(
        QVector4D(QVector4D(0.25, 3.0, 1.0, 0.75)),
        QVector4D(0.25, 3.0, 1.0, 0.75))
    self.assertAnswer(
        QVector4D(QVector4D(4.0, 0.5, -1.5, 1.0)),
        QVector4D(4.0, 0.5, -1.5, 1.0))

  def test_normalize(self) -> None:
    """What 'normalize' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QVector4D::normalize()
    one.normalize()
    self.assertAnswer(
        one, QVector4D(0.46291006, -0.6172134, 0.15430336, 0.6172134))
    other.normalize()
    self.assertAnswer(
        other, QVector4D(0.07669649, 0.92035794, 0.30678597, 0.23008949))
    empty.normalize()
    self.assertAnswer(empty, QVector4D(0.0, 0.0, 0.0, 0.0))
