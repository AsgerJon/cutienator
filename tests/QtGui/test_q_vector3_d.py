"""
TestQVector3D asks each function of QVector3D what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QPointF, QRect
from cutienator.QtGui import QGuiApplication, QMatrix4x4, QVector2D
from cutienator.QtGui import QVector3D, QVector4D

from tests.charon_test import CharonTest


class TestQVector3D(CharonTest):
  """The functions of QVector3D."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVector3D(1.5, -2.0, 0.5)
    self.other = QVector3D(0.25, 3.0, 1.0)
    self.empty = QVector3D()

  def test_dot_product(self) -> None:
    """What 'dotProduct' answers."""
    #  float QVector3D::dotProduct(QVector3D v1, QVector3D v2)
    self.assertAnswer(
        QVector3D.dotProduct(
            QVector3D(0.25, 3.0, 1.0), QVector3D(4.0, 0.5, -1.5)),
        1.0)
    self.assertAnswer(
        QVector3D.dotProduct(
            QVector3D(4.0, 0.5, -1.5), QVector3D(1.5, -2.0, 0.5)),
        4.25)

  def test_cross_product(self) -> None:
    """What 'crossProduct' answers."""
    #  QVector3D QVector3D::crossProduct(QVector3D v1, QVector3D v2)
    self.assertAnswer(
        QVector3D.crossProduct(
            QVector3D(0.25, 3.0, 1.0), QVector3D(4.0, 0.5, -1.5)),
        QVector3D(-5.0, 4.375, -11.875))
    self.assertAnswer(
        QVector3D.crossProduct(
            QVector3D(4.0, 0.5, -1.5), QVector3D(1.5, -2.0, 0.5)),
        QVector3D(-2.75, -4.25, -8.75))

  def test_normal(self) -> None:
    """What 'normal' answers."""
    #  QVector3D QVector3D::normal(QVector3D v1, QVector3D v2)
    self.assertAnswer(
        QVector3D.normal(
            QVector3D(0.25, 3.0, 1.0), QVector3D(4.0, 0.5, -1.5)),
        QVector3D(-0.36745217, 0.32152066, -0.8726989))
    self.assertAnswer(
        QVector3D.normal(
            QVector3D(4.0, 0.5, -1.5), QVector3D(1.5, -2.0, 0.5)),
        QVector3D(-0.27204064, -0.42042646, -0.86558384))
    #  QVector3D QVector3D::normal(QVector3D v1, QVector3D v2, QVector3D v3)
    self.assertAnswer(
        QVector3D.normal(
            QVector3D(0.25, 3.0, 1.0),
            QVector3D(4.0, 0.5, -1.5),
            QVector3D(1.5, -2.0, 0.5)),
        QVector3D(-0.58307713, -0.06478635, -0.80982935))
    self.assertAnswer(
        QVector3D.normal(
            QVector3D(4.0, 0.5, -1.5),
            QVector3D(1.5, -2.0, 0.5),
            QVector3D(0.25, 3.0, 1.0)),
        QVector3D(-0.58307713, -0.06478635, -0.80982935))

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QVector3D::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector3D::x() const
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(empty.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector3D::y() const
    self.assertAnswer(one.y(), -2.0)
    self.assertAnswer(other.y(), 3.0)
    self.assertAnswer(empty.y(), 0.0)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector3D::z() const
    self.assertAnswer(one.z(), 0.5)
    self.assertAnswer(other.z(), 1.0)
    self.assertAnswer(empty.z(), 0.0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector3D::length() const
    self.assertAnswer(one.length(), 2.5495097637176514)
    self.assertAnswer(other.length(), 3.1721444129943848)
    self.assertAnswer(empty.length(), 0.0)

  def test_length_squared(self) -> None:
    """What 'lengthSquared' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QVector3D::lengthSquared() const
    self.assertAnswer(one.lengthSquared(), 6.5)
    self.assertAnswer(other.lengthSquared(), 10.0625)
    self.assertAnswer(empty.lengthSquared(), 0.0)

  def test_normalized(self) -> None:
    """What 'normalized' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector3D QVector3D::normalized() const
    self.assertAnswer(
        one.normalized(), QVector3D(0.5883484, -0.78446454, 0.19611613))
    self.assertAnswer(
        other.normalized(), QVector3D(0.07881104, 0.9457325, 0.31524417))
    self.assertAnswer(empty.normalized(), QVector3D(0.0, 0.0, 0.0))

  def test_project(self) -> None:
    """What 'project' answers."""
    one, other = self.one, self.other
    #  QVector3D QVector3D::project(const QMatrix4x4 &modelView, const
    #      QMatrix4x4 &projection, const QRect &viewport) const
    self.assertAnswer(
        one.project(
            QMatrix4x4(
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
            QMatrix4x4(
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
            QRect(2, 3, 40, 30)),
        QVector3D(122.0, -55.125, 2.1875))
    self.assertAnswer(
        other.project(
            QMatrix4x4(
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
            QMatrix4x4(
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
            QRect(-5, 10, 25, 15)),
        QVector3D(52.8125, 47.96875, 5.1875))

  def test_unproject(self) -> None:
    """What 'unproject' answers."""
    one, other = self.one, self.other
    #  QVector3D QVector3D::unproject(const QMatrix4x4 &modelView, const
    #      QMatrix4x4 &projection, const QRect &viewport) const
    self.assertAnswer(
        one.unproject(
            QMatrix4x4(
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
            QMatrix4x4(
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
            QRect(2, 3, 40, 30)),
        QVector3D(0.64750004, 0.28499997, -3.6133332))
    self.assertAnswer(
        other.unproject(
            QMatrix4x4(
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
            QMatrix4x4(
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
            QRect(-5, 10, 25, 15)),
        QVector3D(3.4946668, 0.6999999, -3.6773334))

  def test_distance_to_point(self) -> None:
    """What 'distanceToPoint' answers."""
    one, other = self.one, self.other
    #  float QVector3D::distanceToPoint(QVector3D point) const
    self.assertAnswer(one.distanceToPoint(other), 5.178079128265381)
    self.assertAnswer(other.distanceToPoint(one), 5.178079128265381)

  def test_distance_to_plane(self) -> None:
    """What 'distanceToPlane' answers."""
    one, other = self.one, self.other
    #  float QVector3D::distanceToPlane(QVector3D plane, QVector3D normal)
    #      const
    self.assertAnswer(
        one.distanceToPlane(other, QVector3D(4.0, 0.5, -1.5)), 3.25)
    self.assertAnswer(
        other.distanceToPlane(one, QVector3D(1.5, -2.0, 0.5)), -11.625)
    #  float QVector3D::distanceToPlane(QVector3D plane1, QVector3D plane2,
    #      QVector3D plane3) const
    self.assertAnswer(
        one.distanceToPlane(
            other, QVector3D(4.0, 0.5, -1.5), QVector3D(1.5, -2.0, 0.5)),
        0.0)
    self.assertAnswer(
        other.distanceToPlane(
            one, QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0)),
        0.0)

  def test_distance_to_line(self) -> None:
    """What 'distanceToLine' answers."""
    one, other = self.one, self.other
    #  float QVector3D::distanceToLine(QVector3D point, QVector3D direction)
    #      const
    self.assertAnswer(
        one.distanceToLine(other, QVector3D(4.0, 0.5, -1.5)),
        14.180752754211426)
    self.assertAnswer(
        other.distanceToLine(one, QVector3D(1.5, -2.0, 0.5)),
        25.1981201171875)

  def test_to_vector2_d(self) -> None:
    """What 'toVector2D' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector2D QVector3D::toVector2D() const
    self.assertAnswer(one.toVector2D(), QVector2D(1.5, -2.0))
    self.assertAnswer(other.toVector2D(), QVector2D(0.25, 3.0))
    self.assertAnswer(empty.toVector2D(), QVector2D(0.0, 0.0))

  def test_to_vector4_d(self) -> None:
    """What 'toVector4D' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector4D QVector3D::toVector4D() const
    self.assertAnswer(one.toVector4D(), QVector4D(1.5, -2.0, 0.5, 0.0))
    self.assertAnswer(other.toVector4D(), QVector4D(0.25, 3.0, 1.0, 0.0))
    self.assertAnswer(empty.toVector4D(), QVector4D(0.0, 0.0, 0.0, 0.0))

  def test_to_point(self) -> None:
    """What 'toPoint' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QVector3D::toPoint() const
    self.assertAnswer(one.toPoint(), QPoint(2, -2))
    self.assertAnswer(other.toPoint(), QPoint(0, 3))
    self.assertAnswer(empty.toPoint(), QPoint(0, 0))

  def test_to_point_f(self) -> None:
    """What 'toPointF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QVector3D::toPointF() const
    self.assertAnswer(one.toPointF(), QPointF(1.5, -2.0))
    self.assertAnswer(other.toPointF(), QPointF(0.25, 3.0))
    self.assertAnswer(empty.toPointF(), QPointF(0.0, 0.0))

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QVector3D::setX(float x)
    one.setX(1.5)
    self.assertAnswer(one, QVector3D(1.5, -2.0, 0.5))
    other.setX(0.25)
    self.assertAnswer(other, QVector3D(0.25, 3.0, 1.0))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QVector3D::setY(float y)
    one.setY(1.5)
    self.assertAnswer(one, QVector3D(1.5, 1.5, 0.5))
    other.setY(0.25)
    self.assertAnswer(other, QVector3D(0.25, 0.25, 1.0))

  def test_set_z(self) -> None:
    """What 'setZ' answers."""
    one, other = self.one, self.other
    #  void QVector3D::setZ(float z)
    one.setZ(1.5)
    self.assertAnswer(one, QVector3D(1.5, -2.0, 1.5))
    other.setZ(0.25)
    self.assertAnswer(other, QVector3D(0.25, 3.0, 0.25))

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one = self.one
    #  float QVector3D::operator[](int i) const
    self.assertAnswer(one[2], 0.5)

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QVector3D &QVector3D::operator+=(QVector3D vector)
    one += other
    self.assertAnswer(one, QVector3D(1.75, 1.0, 1.5))
    other += one
    self.assertAnswer(other, QVector3D(2.0, 4.0, 2.5))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QVector3D &QVector3D::operator-=(QVector3D vector)
    one -= other
    self.assertAnswer(one, QVector3D(1.25, -5.0, -0.5))
    other -= one
    self.assertAnswer(other, QVector3D(-1.0, 8.0, 1.5))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QVector3D &QVector3D::operator*=(float factor)
    one *= 1.5
    self.assertAnswer(one, QVector3D(2.25, -3.0, 0.75))
    other *= 0.25
    self.assertAnswer(other, QVector3D(0.0625, 0.75, 0.25))
    #  QVector3D &QVector3D::operator*=(QVector3D vector)
    one *= other
    self.assertAnswer(one, QVector3D(0.140625, -2.25, 0.1875))
    other *= one
    self.assertAnswer(other, QVector3D(0.0087890625, -1.6875, 0.046875))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QVector3D &QVector3D::operator/=(float divisor)
    one /= 1.5
    self.assertAnswer(one, QVector3D(1.0, -1.3333334, 0.33333334))
    other /= 0.25
    self.assertAnswer(other, QVector3D(1.0, 12.0, 4.0))
    #  QVector3D &QVector3D::operator/=(QVector3D vector)
    one /= other
    self.assertAnswer(one, QVector3D(1.0, -0.11111111, 0.083333336))
    other /= one
    self.assertAnswer(other, QVector3D(1.0, -108.0, 48.0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(QVector3D v1, QVector3D v2)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QVector3D(0.25, 3.0, 1.0), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(QVector3D v1, QVector3D v2)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QVector3D(0.25, 3.0, 1.0), False)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QVector3D operator+(QVector3D v1, QVector3D v2)
    self.assertAnswer(one + other, QVector3D(1.75, 1.0, 1.5))
    self.assertAnswer(other + one, QVector3D(1.75, 1.0, 1.5))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QVector3D operator-(QVector3D v1, QVector3D v2)
    self.assertAnswer(one - other, QVector3D(1.25, -5.0, -0.5))
    self.assertAnswer(other - one, QVector3D(-1.25, 5.0, 0.5))

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QVector3D operator*(float factor, QVector3D vector)
    self.assertAnswer(1.5 * one, QVector3D(2.25, -3.0, 0.75))
    self.assertAnswer(0.25 * other, QVector3D(0.0625, 0.75, 0.25))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QVector3D operator*(QVector3D vector, float factor)
    self.assertAnswer(one * 1.5, QVector3D(2.25, -3.0, 0.75))
    self.assertAnswer(other * 0.25, QVector3D(0.0625, 0.75, 0.25))
    #  QVector3D operator*(QVector3D v1, QVector3D v2)
    self.assertAnswer(one * other, QVector3D(0.375, -6.0, 0.5))
    self.assertAnswer(other * one, QVector3D(0.375, -6.0, 0.5))
    #  QVector3D operator*(const QVector3D &vector, const QMatrix4x4 &matrix)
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
        QVector3D(0.42857143, -0.9285714, 0.071428575))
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
        QVector3D(0.875, -3.0, -0.75))

  def test_neg(self) -> None:
    """What 'operator-' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector3D operator-(QVector3D vector)
    self.assertAnswer(-one, QVector3D(-1.5, 2.0, -0.5))
    self.assertAnswer(-other, QVector3D(-0.25, -3.0, -1.0))
    self.assertAnswer(-empty, QVector3D(-0.0, -0.0, -0.0))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QVector3D operator/(QVector3D vector, float divisor)
    self.assertAnswer(one / 1.5, QVector3D(1.0, -1.3333334, 0.33333334))
    self.assertAnswer(other / 0.25, QVector3D(1.0, 12.0, 4.0))
    #  QVector3D operator/(QVector3D vector, QVector3D divisor)
    self.assertAnswer(one / other, QVector3D(6.0, -0.6666667, 0.5))
    self.assertAnswer(other / one, QVector3D(0.16666667, -1.5, 2.0))

  def test_made(self) -> None:
    """What a new QVector3D answers."""
    #  QVector3D::QVector3D()
    self.assertAnswer(QVector3D(), QVector3D(0.0, 0.0, 0.0))
    #  QVector3D::QVector3D(float xpos, float ypos, float zpos)
    self.assertAnswer(QVector3D(1.5, 0.25, 3.0), QVector3D(1.5, 0.25, 3.0))
    self.assertAnswer(QVector3D(0.25, 3.0, -2.5), QVector3D(0.25, 3.0, -2.5))
    #  QVector3D::QVector3D(QPoint point)
    self.assertAnswer(QVector3D(QPoint(3, -4)), QVector3D(3.0, -4.0, 0.0))
    self.assertAnswer(QVector3D(QPoint(-7, 5)), QVector3D(-7.0, 5.0, 0.0))
    #  QVector3D::QVector3D(QPointF point)
    self.assertAnswer(
        QVector3D(QPointF(1.5, -2.0)), QVector3D(1.5, -2.0, 0.0))
    self.assertAnswer(
        QVector3D(QPointF(-0.75, 3.25)), QVector3D(-0.75, 3.25, 0.0))
    #  QVector3D::QVector3D(QVector2D vector)
    self.assertAnswer(
        QVector3D(QVector2D(1.5, -2.0)), QVector3D(1.5, -2.0, 0.0))
    self.assertAnswer(
        QVector3D(QVector2D(0.25, 3.0)), QVector3D(0.25, 3.0, 0.0))
    #  QVector3D::QVector3D(QVector2D vector, float zpos)
    self.assertAnswer(
        QVector3D(QVector2D(1.5, -2.0), 1.5), QVector3D(1.5, -2.0, 1.5))
    self.assertAnswer(
        QVector3D(QVector2D(0.25, 3.0), 0.25), QVector3D(0.25, 3.0, 0.25))
    #  QVector3D::QVector3D(QVector4D vector)
    self.assertAnswer(
        QVector3D(QVector4D(1.5, -2.0, 0.5, 2.0)), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        QVector3D(QVector4D(0.25, 3.0, 1.0, 0.75)),
        QVector3D(0.25, 3.0, 1.0))
    #  QVector3D::QVector3D(const QVector3D &other)
    self.assertAnswer(
        QVector3D(QVector3D(0.25, 3.0, 1.0)), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        QVector3D(QVector3D(4.0, 0.5, -1.5)), QVector3D(4.0, 0.5, -1.5))

  def test_normalize(self) -> None:
    """What 'normalize' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QVector3D::normalize()
    one.normalize()
    self.assertAnswer(one, QVector3D(0.5883484, -0.78446454, 0.19611613))
    other.normalize()
    self.assertAnswer(other, QVector3D(0.07881104, 0.9457325, 0.31524417))
    empty.normalize()
    self.assertAnswer(empty, QVector3D(0.0, 0.0, 0.0))
