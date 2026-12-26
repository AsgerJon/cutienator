"""
TestQMatrix4x4 asks each function of QMatrix4x4 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QPointF, QRect, QRectF
from cutienator.QtGui import QGuiApplication, QMatrix3x3, QMatrix4x4
from cutienator.QtGui import QQuaternion, QTransform, QVector3D, QVector4D

from tests.charon_test import CharonTest


class TestQMatrix4x4(CharonTest):
  """The functions of QMatrix4x4."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMatrix4x4(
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
        1.0)
    self.other = QMatrix4x4(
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
        1.0)
    self.empty = QMatrix4x4()

  def test_column(self) -> None:
    """What 'column' answers."""
    one, other = self.one, self.other
    #  QVector4D QMatrix4x4::column(int index) const
    self.assertAnswer(one.column(2), QVector4D(0.0, 0.25, 1.5, 0.0))
    self.assertAnswer(other.column(3), QVector4D(0.0, -2.0, 4.0, 1.0))

  def test_row(self) -> None:
    """What 'row' answers."""
    one, other = self.one, self.other
    #  QVector4D QMatrix4x4::row(int index) const
    self.assertAnswer(one.row(2), QVector4D(0.0, 0.0, 1.5, 3.0))
    self.assertAnswer(other.row(3), QVector4D(0.0, 0.0, 0.0, 1.0))

  def test_is_affine(self) -> None:
    """What 'isAffine' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMatrix4x4::isAffine() const
    self.assertAnswer(one.isAffine(), True)
    self.assertAnswer(other.isAffine(), True)
    self.assertAnswer(empty.isAffine(), True)

  def test_is_identity(self) -> None:
    """What 'isIdentity' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMatrix4x4::isIdentity() const
    self.assertAnswer(one.isIdentity(), False)
    self.assertAnswer(other.isIdentity(), False)
    self.assertAnswer(empty.isIdentity(), True)

  def test_determinant(self) -> None:
    """What 'determinant' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  double QMatrix4x4::determinant() const
    self.assertAnswer(one.determinant(), 3.0)
    self.assertAnswer(other.determinant(), 1.25)
    self.assertAnswer(empty.determinant(), 1.0)

  def test_inverted(self) -> None:
    """What 'inverted' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 QMatrix4x4::inverted(bool *invertible) const
    self.assertAnswer(
        one.inverted(),
        (
            QMatrix4x4(
                1.0,
                -0.25,
                0.041666668,
                -1.875,
                -0.0,
                0.5,
                -0.083333336,
                -0.25,
                0.0,
                -0.0,
                0.6666667,
                -2.0,
                -0.0,
                0.0,
                -0.0,
                1.0),
            True))
    self.assertAnswer(
        other.inverted(),
        (
            QMatrix4x4(
                0.4,
                -0.0,
                -0.8,
                3.2,
                -0.0,
                1.0,
                -0.0,
                2.0,
                0.8,
                -0.0,
                0.4,
                -1.6,
                -0.0,
                0.0,
                -0.0,
                1.0),
            True))

  def test_transposed(self) -> None:
    """What 'transposed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QMatrix4x4 QMatrix4x4::transposed() const
    self.assertAnswer(
        one.transposed(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.5,
            2.0,
            0.0,
            0.0,
            0.0,
            0.25,
            1.5,
            0.0,
            2.0,
            1.0,
            3.0,
            1.0))
    self.assertAnswer(
        other.transposed(),
        QMatrix4x4(
            0.5,
            0.0,
            -1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.5,
            0.0,
            0.0,
            -2.0,
            4.0,
            1.0))
    self.assertAnswer(
        empty.transposed(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_to_transform(self) -> None:
    """What 'toTransform' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QTransform QMatrix4x4::toTransform() const
    self.assertAnswer(
        one.toTransform(),
        QTransform(1.0, 0.0, 0.0, 0.5, 2.0, 0.0, 2.0, 1.0, 1.0))
    self.assertAnswer(
        other.toTransform(),
        QTransform(0.5, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, -2.0, 1.0))
    self.assertAnswer(
        empty.toTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    #  QTransform QMatrix4x4::toTransform(float distanceToPlane) const
    self.assertAnswer(
        one.toTransform(1.5),
        QTransform(1.0, 0.0, 0.0, 0.5, 2.0, 0.0, 2.0, 1.0, -1.0))
    self.assertAnswer(
        other.toTransform(0.25),
        QTransform(0.5, 0.0, 4.0, 0.0, 1.0, 0.0, 0.0, -2.0, -15.0))

  def test_map(self) -> None:
    """What 'map' answers."""
    one, other = self.one, self.other
    #  QPoint QMatrix4x4::map(const QPoint &point) const
    self.assertAnswer(one.map(QPoint(3, -4)), QPoint(3, -7))
    self.assertAnswer(other.map(QPoint(-7, 5)), QPoint(-4, 3))
    #  QPointF QMatrix4x4::map(const QPointF &point) const
    self.assertAnswer(one.map(QPointF(1.5, -2.0)), QPointF(2.5, -3.0))
    self.assertAnswer(other.map(QPointF(-0.75, 3.25)), QPointF(-0.375, 1.25))
    #  QVector3D QMatrix4x4::map(const QVector3D &point) const
    self.assertAnswer(
        one.map(QVector3D(1.5, -2.0, 0.5)), QVector3D(2.5, -2.875, 3.75))
    self.assertAnswer(
        other.map(QVector3D(0.25, 3.0, 1.0)), QVector3D(1.125, 1.0, 4.25))
    #  QVector4D QMatrix4x4::map(const QVector4D &point) const
    self.assertAnswer(
        one.map(QVector4D(1.5, -2.0, 0.5, 2.0)),
        QVector4D(4.5, -1.875, 6.75, 2.0))
    self.assertAnswer(
        other.map(QVector4D(0.25, 3.0, 1.0, 0.75)),
        QVector4D(1.125, 1.5, 3.25, 0.75))

  def test_map_vector(self) -> None:
    """What 'mapVector' answers."""
    one, other = self.one, self.other
    #  QVector3D QMatrix4x4::mapVector(const QVector3D &vector) const
    self.assertAnswer(
        one.mapVector(QVector3D(1.5, -2.0, 0.5)),
        QVector3D(0.5, -3.875, 0.75))
    self.assertAnswer(
        other.mapVector(QVector3D(0.25, 3.0, 1.0)),
        QVector3D(1.125, 3.0, 0.25))

  def test_map_rect(self) -> None:
    """What 'mapRect' answers."""
    one, other = self.one, self.other
    #  QRect QMatrix4x4::mapRect(const QRect &rect) const
    self.assertAnswer(one.mapRect(QRect(2, 3, 40, 30)), QRect(6, 7, 55, 60))
    self.assertAnswer(
        other.mapRect(QRect(-5, 10, 25, 15)), QRect(-3, 8, 13, 15))
    #  QRectF QMatrix4x4::mapRect(const QRectF &rect) const
    self.assertAnswer(
        one.mapRect(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(4.5, 5.0, 55.25, 61.0))
    self.assertAnswer(
        other.mapRect(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-2.625, 8.0, 12.5, 15.0))

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Flags QMatrix4x4::flags() const
    self.assertAnswer(one.flags(), QMatrix4x4.Flags.General)
    self.assertAnswer(other.flags(), QMatrix4x4.Flags.General)
    self.assertAnswer(empty.flags(), QMatrix4x4.Flags.Identity)

  def test_set_column(self) -> None:
    """What 'setColumn' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::setColumn(int index, const QVector4D &value)
    one.setColumn(2, QVector4D(1.5, -2.0, 0.5, 2.0))
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.0,
            0.5,
            1.5,
            2.0,
            0.0,
            2.0,
            -2.0,
            1.0,
            0.0,
            0.0,
            0.5,
            3.0,
            0.0,
            0.0,
            2.0,
            1.0))
    other.setColumn(3, QVector4D(0.25, 3.0, 1.0, 0.75))
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.25,
            0.0,
            1.0,
            0.0,
            3.0,
            -1.0,
            0.0,
            0.5,
            1.0,
            0.0,
            0.0,
            0.0,
            0.75))

  def test_set_row(self) -> None:
    """What 'setRow' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::setRow(int index, const QVector4D &value)
    one.setRow(2, QVector4D(1.5, -2.0, 0.5, 2.0))
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            1.5,
            -2.0,
            0.5,
            2.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setRow(3, QVector4D(0.25, 3.0, 1.0, 0.75))
    self.assertAnswer(
        other,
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
            0.25,
            3.0,
            1.0,
            0.75))

  def test_set_to_identity(self) -> None:
    """What 'setToIdentity' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QMatrix4x4::setToIdentity()
    one.setToIdentity()
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setToIdentity()
    self.assertAnswer(
        other,
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    empty.setToIdentity()
    self.assertAnswer(
        empty,
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_call(self) -> None:
    """What 'operator()' answers."""
    one = self.one
    #  const float &QMatrix4x4::operator()(int row, int column) const
    self.assertAnswer(one(2, 3), 3.0)

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 &QMatrix4x4::operator+=(const QMatrix4x4 &other)
    one += other
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.5,
            0.5,
            1.0,
            2.0,
            0.0,
            3.0,
            0.25,
            -1.0,
            -1.0,
            0.0,
            2.0,
            7.0,
            0.0,
            0.0,
            0.0,
            2.0))
    other += one
    self.assertAnswer(
        other,
        QMatrix4x4(
            2.0,
            0.5,
            2.0,
            2.0,
            0.0,
            4.0,
            0.25,
            -3.0,
            -2.0,
            0.0,
            2.5,
            11.0,
            0.0,
            0.0,
            0.0,
            3.0))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 &QMatrix4x4::operator-=(const QMatrix4x4 &other)
    one -= other
    self.assertAnswer(
        one,
        QMatrix4x4(
            0.5,
            0.5,
            -1.0,
            2.0,
            0.0,
            1.0,
            0.25,
            3.0,
            1.0,
            0.0,
            1.0,
            -1.0,
            0.0,
            0.0,
            0.0,
            0.0))
    other -= one
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.0,
            -0.5,
            2.0,
            -2.0,
            0.0,
            0.0,
            -0.25,
            -5.0,
            -2.0,
            0.0,
            -0.5,
            5.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 &QMatrix4x4::operator*=(const QMatrix4x4 &other)
    one *= other
    self.assertAnswer(
        one,
        QMatrix4x4(
            0.5,
            0.5,
            1.0,
            1.0,
            -0.25,
            2.0,
            0.125,
            -2.0,
            -1.5,
            0.0,
            0.75,
            9.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other *= one
    self.assertAnswer(
        other,
        QMatrix4x4(
            -1.25,
            0.25,
            1.25,
            9.5,
            -0.25,
            2.0,
            0.125,
            -4.0,
            -1.25,
            -0.5,
            -0.625,
            7.5,
            0.0,
            0.0,
            0.0,
            1.0))
    #  QMatrix4x4 &QMatrix4x4::operator*=(float factor)
    one *= 1.5
    self.assertAnswer(
        one,
        QMatrix4x4(
            0.75,
            0.75,
            1.5,
            1.5,
            -0.375,
            3.0,
            0.1875,
            -3.0,
            -2.25,
            0.0,
            1.125,
            13.5,
            0.0,
            0.0,
            0.0,
            1.5))
    other *= 0.25
    self.assertAnswer(
        other,
        QMatrix4x4(
            -0.3125,
            0.0625,
            0.3125,
            2.375,
            -0.0625,
            0.5,
            0.03125,
            -1.0,
            -0.3125,
            -0.125,
            -0.15625,
            1.875,
            0.0,
            0.0,
            0.0,
            0.25))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 &QMatrix4x4::operator/=(float divisor)
    one /= 1.5
    self.assertAnswer(
        one,
        QMatrix4x4(
            0.6666667,
            0.33333334,
            0.0,
            1.3333334,
            0.0,
            1.3333334,
            0.16666667,
            0.6666667,
            0.0,
            0.0,
            1.0,
            2.0,
            0.0,
            0.0,
            0.0,
            0.6666667))
    other /= 0.25
    self.assertAnswer(
        other,
        QMatrix4x4(
            2.0,
            0.0,
            4.0,
            0.0,
            0.0,
            4.0,
            0.0,
            -8.0,
            -4.0,
            0.0,
            2.0,
            16.0,
            0.0,
            0.0,
            0.0,
            4.0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QMatrix4x4::operator==(const QMatrix4x4 &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QMatrix4x4(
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
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QMatrix4x4::operator!=(const QMatrix4x4 &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QMatrix4x4(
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
        True)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 operator+(const QMatrix4x4 &m1, const QMatrix4x4 &m2)
    self.assertAnswer(
        one + other,
        QMatrix4x4(
            1.5,
            0.5,
            1.0,
            2.0,
            0.0,
            3.0,
            0.25,
            -1.0,
            -1.0,
            0.0,
            2.0,
            7.0,
            0.0,
            0.0,
            0.0,
            2.0))
    self.assertAnswer(
        other + one,
        QMatrix4x4(
            1.5,
            0.5,
            1.0,
            2.0,
            0.0,
            3.0,
            0.25,
            -1.0,
            -1.0,
            0.0,
            2.0,
            7.0,
            0.0,
            0.0,
            0.0,
            2.0))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 operator-(const QMatrix4x4 &m1, const QMatrix4x4 &m2)
    self.assertAnswer(
        one - other,
        QMatrix4x4(
            0.5,
            0.5,
            -1.0,
            2.0,
            0.0,
            1.0,
            0.25,
            3.0,
            1.0,
            0.0,
            1.0,
            -1.0,
            0.0,
            0.0,
            0.0,
            0.0))
    self.assertAnswer(
        other - one,
        QMatrix4x4(
            -0.5,
            -0.5,
            1.0,
            -2.0,
            0.0,
            -1.0,
            -0.25,
            -3.0,
            -1.0,
            0.0,
            -1.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 operator*(const QMatrix4x4 &m1, const QMatrix4x4 &m2)
    self.assertAnswer(
        one * other,
        QMatrix4x4(
            0.5,
            0.5,
            1.0,
            1.0,
            -0.25,
            2.0,
            0.125,
            -2.0,
            -1.5,
            0.0,
            0.75,
            9.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        other * one,
        QMatrix4x4(
            0.5,
            0.25,
            1.5,
            4.0,
            0.0,
            2.0,
            0.25,
            -1.0,
            -1.0,
            -0.5,
            0.75,
            3.5,
            0.0,
            0.0,
            0.0,
            1.0))
    #  QVector3D operator*(const QMatrix4x4 &matrix, const QVector3D &vector)
    self.assertAnswer(
        one * QVector3D(1.5, -2.0, 0.5), QVector3D(2.5, -2.875, 3.75))
    self.assertAnswer(
        other * QVector3D(0.25, 3.0, 1.0), QVector3D(1.125, 1.0, 4.25))
    #  QVector4D operator*(const QMatrix4x4 &matrix, const QVector4D &vector)
    self.assertAnswer(
        one * QVector4D(1.5, -2.0, 0.5, 2.0),
        QVector4D(4.5, -1.875, 6.75, 2.0))
    self.assertAnswer(
        other * QVector4D(0.25, 3.0, 1.0, 0.75),
        QVector4D(1.125, 1.5, 3.25, 0.75))
    #  QPoint operator*(const QMatrix4x4 &matrix, const QPoint &point)
    self.assertAnswer(one * QPoint(3, -4), QPoint(3, -7))
    self.assertAnswer(other * QPoint(-7, 5), QPoint(-4, 3))
    #  QPointF operator*(const QMatrix4x4 &matrix, const QPointF &point)
    self.assertAnswer(one * QPointF(1.5, -2.0), QPointF(2.5, -3.0))
    self.assertAnswer(other * QPointF(-0.75, 3.25), QPointF(-0.375, 1.25))
    #  QMatrix4x4 operator*(const QMatrix4x4 &matrix, float factor)
    self.assertAnswer(
        one * 1.5,
        QMatrix4x4(
            1.5,
            0.75,
            0.0,
            3.0,
            0.0,
            3.0,
            0.375,
            1.5,
            0.0,
            0.0,
            2.25,
            4.5,
            0.0,
            0.0,
            0.0,
            1.5))
    self.assertAnswer(
        other * 0.25,
        QMatrix4x4(
            0.125,
            0.0,
            0.25,
            0.0,
            0.0,
            0.25,
            0.0,
            -0.5,
            -0.25,
            0.0,
            0.125,
            1.0,
            0.0,
            0.0,
            0.0,
            0.25))

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QPoint operator*(const QPoint &point, const QMatrix4x4 &matrix)
    self.assertAnswer(QPoint(3, -4) * one, QPoint(1, -2))
    self.assertAnswer(QPoint(-7, 5) * other, QPoint(0, -1))
    #  QPointF operator*(const QPointF &point, const QMatrix4x4 &matrix)
    self.assertAnswer(QPointF(1.5, -2.0) * one, QPointF(0.75, -1.625))
    self.assertAnswer(
        QPointF(-0.75, 3.25) * other,
        QPointF(0.06818182021379471, -0.5909090638160706))
    #  QMatrix4x4 operator*(float factor, const QMatrix4x4 &matrix)
    self.assertAnswer(
        1.5 * one,
        QMatrix4x4(
            1.5,
            0.75,
            0.0,
            3.0,
            0.0,
            3.0,
            0.375,
            1.5,
            0.0,
            0.0,
            2.25,
            4.5,
            0.0,
            0.0,
            0.0,
            1.5))
    self.assertAnswer(
        0.25 * other,
        QMatrix4x4(
            0.125,
            0.0,
            0.25,
            0.0,
            0.0,
            0.25,
            0.0,
            -0.5,
            -0.25,
            0.0,
            0.125,
            1.0,
            0.0,
            0.0,
            0.0,
            0.25))

  def test_neg(self) -> None:
    """What 'operator-' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QMatrix4x4 operator-(const QMatrix4x4 &matrix)
    self.assertAnswer(
        -one,
        QMatrix4x4(
            -1.0,
            -0.5,
            -0.0,
            -2.0,
            -0.0,
            -2.0,
            -0.25,
            -1.0,
            -0.0,
            -0.0,
            -1.5,
            -3.0,
            -0.0,
            -0.0,
            -0.0,
            -1.0))
    self.assertAnswer(
        -other,
        QMatrix4x4(
            -0.5,
            -0.0,
            -1.0,
            -0.0,
            -0.0,
            -1.0,
            -0.0,
            2.0,
            1.0,
            -0.0,
            -0.5,
            -4.0,
            -0.0,
            -0.0,
            -0.0,
            -1.0))
    self.assertAnswer(
        -empty,
        QMatrix4x4(
            -1.0,
            -0.0,
            -0.0,
            -0.0,
            -0.0,
            -1.0,
            -0.0,
            -0.0,
            -0.0,
            -0.0,
            -1.0,
            -0.0,
            -0.0,
            -0.0,
            -0.0,
            -1.0))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 operator/(const QMatrix4x4 &matrix, float divisor)
    self.assertAnswer(
        one / 1.5,
        QMatrix4x4(
            0.6666667,
            0.33333334,
            0.0,
            1.3333334,
            0.0,
            1.3333334,
            0.16666667,
            0.6666667,
            0.0,
            0.0,
            1.0,
            2.0,
            0.0,
            0.0,
            0.0,
            0.6666667))
    self.assertAnswer(
        other / 0.25,
        QMatrix4x4(
            2.0,
            0.0,
            4.0,
            0.0,
            0.0,
            4.0,
            0.0,
            -8.0,
            -4.0,
            0.0,
            2.0,
            16.0,
            0.0,
            0.0,
            0.0,
            4.0))

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug dbg, const QMatrix4x4 &m)
    self.assertAnswer(
        self.debugged(one),
        'QMatrix4x4(type:General\n         1       0.5         0         2 '
        '        \n         0         2      0.25         1         \n     '
        '    0         0       1.5         3         \n         0         0'
        '         0         1         \n) ')
    self.assertAnswer(
        self.debugged(other),
        'QMatrix4x4(type:General\n       0.5         0         1         0 '
        '        \n         0         1         0        -2         \n     '
        '   -1         0       0.5         4         \n         0         0'
        '         0         1         \n) ')

  def test_made(self) -> None:
    """What a new QMatrix4x4 answers."""
    #  QMatrix4x4::QMatrix4x4()
    self.assertAnswer(
        QMatrix4x4(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    #  QMatrix4x4::QMatrix4x4(float m11, float m12, float m13, float m14,
    #      float m21, float m22, float m23, float m24, float m31, float m32,
    #      float m33, float m34, float m41, float m42, float m43, float m44)
    self.assertAnswer(
        QMatrix4x4(
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5),
        QMatrix4x4(
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5))
    self.assertAnswer(
        QMatrix4x4(
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5),
        QMatrix4x4(
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5,
            0.25,
            3.0,
            -2.5,
            1.5))
    #  QMatrix4x4::QMatrix4x4(const QTransform &transform)
    self.assertAnswer(
        QMatrix4x4(
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)),
        QMatrix4x4(
            1.0,
            -0.25,
            0.0,
            3.0,
            0.5,
            2.0,
            0.0,
            -1.5,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        QMatrix4x4(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)),
        QMatrix4x4(
            0.5,
            0.0,
            0.0,
            10.0,
            0.0,
            4.0,
            0.0,
            20.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    #  QMatrix4x4::QMatrix4x4(const QMatrix4x4 &other)
    self.assertAnswer(
        QMatrix4x4(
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
                1.0)),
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
            1.0))
    self.assertAnswer(
        QMatrix4x4(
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
                1.0)),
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
            1.0))

  def test_fill(self) -> None:
    """What 'fill' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::fill(float value)
    one.fill(1.5)
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5,
            1.5))
    other.fill(0.25)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25,
            0.25))

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::scale(const QVector3D &vector)
    one.scale(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.5,
            -1.0,
            0.0,
            2.0,
            0.0,
            -4.0,
            0.125,
            1.0,
            0.0,
            -0.0,
            0.75,
            3.0,
            0.0,
            -0.0,
            0.0,
            1.0))
    other.scale(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.125,
            0.0,
            1.0,
            0.0,
            0.0,
            3.0,
            0.0,
            -2.0,
            -0.25,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void QMatrix4x4::scale(float x, float y)
    one.scale(1.5, 0.25)
    self.assertAnswer(
        one,
        QMatrix4x4(
            2.25,
            -0.25,
            0.0,
            2.0,
            0.0,
            -1.0,
            0.125,
            1.0,
            0.0,
            -0.0,
            0.75,
            3.0,
            0.0,
            -0.0,
            0.0,
            1.0))
    other.scale(0.25, 3.0)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.03125,
            0.0,
            1.0,
            0.0,
            0.0,
            9.0,
            0.0,
            -2.0,
            -0.0625,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void QMatrix4x4::scale(float x, float y, float z)
    one.scale(1.5, 0.25, 3.0)
    self.assertAnswer(
        one,
        QMatrix4x4(
            3.375,
            -0.0625,
            0.0,
            2.0,
            0.0,
            -0.25,
            0.375,
            1.0,
            0.0,
            -0.0,
            2.25,
            3.0,
            0.0,
            -0.0,
            0.0,
            1.0))
    other.scale(0.25, 3.0, -2.5)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.0078125,
            0.0,
            -2.5,
            0.0,
            0.0,
            27.0,
            -0.0,
            -2.0,
            -0.015625,
            0.0,
            -1.25,
            4.0,
            0.0,
            0.0,
            -0.0,
            1.0))
    #  void QMatrix4x4::scale(float factor)
    one.scale(1.5)
    self.assertAnswer(
        one,
        QMatrix4x4(
            5.0625,
            -0.09375,
            0.0,
            2.0,
            0.0,
            -0.375,
            0.5625,
            1.0,
            0.0,
            -0.0,
            3.375,
            3.0,
            0.0,
            -0.0,
            0.0,
            1.0))
    other.scale(0.25)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.001953125,
            0.0,
            -0.625,
            0.0,
            0.0,
            6.75,
            -0.0,
            -2.0,
            -0.00390625,
            0.0,
            -0.3125,
            4.0,
            0.0,
            0.0,
            -0.0,
            1.0))

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::translate(const QVector3D &vector)
    one.translate(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.5,
            0.0,
            2.0,
            0.25,
            -2.875,
            0.0,
            0.0,
            1.5,
            3.75,
            0.0,
            0.0,
            0.0,
            1.0))
    other.translate(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            1.125,
            0.0,
            1.0,
            0.0,
            1.0,
            -1.0,
            0.0,
            0.5,
            4.25,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void QMatrix4x4::translate(float x, float y)
    one.translate(1.5, 0.25)
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            4.125,
            0.0,
            2.0,
            0.25,
            -2.375,
            0.0,
            0.0,
            1.5,
            3.75,
            0.0,
            0.0,
            0.0,
            1.0))
    other.translate(0.25, 3.0)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            1.25,
            0.0,
            1.0,
            0.0,
            4.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void QMatrix4x4::translate(float x, float y, float z)
    one.translate(1.5, 0.25, 3.0)
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            5.75,
            0.0,
            2.0,
            0.25,
            -1.125,
            0.0,
            0.0,
            1.5,
            8.25,
            0.0,
            0.0,
            0.0,
            1.0))
    other.translate(0.25, 3.0, -2.5)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            -1.125,
            0.0,
            1.0,
            0.0,
            7.0,
            -1.0,
            0.0,
            0.5,
            2.5,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_rotate(self) -> None:
    """What 'rotate' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::rotate(float angle, const QVector3D &vector)
    one.rotate(1.5, QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.0022638,
            0.49464223,
            -0.028222293,
            2.0,
            0.015094744,
            2.0035737,
            0.21900986,
            1.0,
            0.030861642,
            0.02302267,
            1.4995058,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.rotate(0.25, QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.49586898,
            -0.0003406783,
            1.0020548,
            0.0,
            0.0013762186,
            0.999999,
            -0.0003410337,
            -2.0,
            -1.0020536,
            0.0015481571,
            0.49586895,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void QMatrix4x4::rotate(float angle, float x, float y, float z)
    one.rotate(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(
        one,
        QMatrix4x4(
            0.99422455,
            0.51130843,
            -0.009026799,
            2.0,
            -0.02278251,
            2.0038729,
            0.21558116,
            1.0,
            0.0003525,
            0.025792139,
            1.4997782,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.rotate(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.49848154,
            0.0020149604,
            1.0007558,
            0.0,
            0.0029357788,
            0.9999896,
            -0.0034757475,
            -2.0,
            -1.0007523,
            0.0046706074,
            0.49847046,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))
    one.rotate(1.5, 0.25, 3.0)
    self.assertAnswer(
        one,
        QMatrix4x4(
            0.9941362,
            0.5113158,
            0.015800636,
            2.0,
            -0.028341694,
            2.004336,
            0.21055679,
            1.0,
            -0.03877089,
            0.029052421,
            1.4992174,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void QMatrix4x4::rotate(const QQuaternion &quaternion)
    one.rotate(QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(
        one,
        QMatrix4x4(
            0.015800636,
            -0.9941362,
            -0.5113158,
            2.0,
            0.21055679,
            0.028341694,
            -2.004336,
            1.0,
            1.4992174,
            0.03877089,
            -0.029052421,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.rotate(QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(
        other,
        QMatrix4x4(
            -8.429476,
            -1.2561893,
            -5.3304415,
            0.0,
            -0.5086416,
            -0.23396859,
            -3.4645567,
            -2.0,
            5.9479694,
            -3.7492247,
            -7.1956763,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_ortho(self) -> None:
    """What 'ortho' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::ortho(const QRect &rect)
    one.ortho(QRect(2, 3, 40, 30))
    self.assertAnswer(
        one,
        QMatrix4x4(
            0.05,
            -0.033333335,
            0.0,
            1.5,
            0.0,
            -0.13333334,
            -0.25,
            3.4,
            0.0,
            0.0,
            -1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.ortho(QRect(-5, 10, 25, 15))
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.04,
            0.0,
            -1.0,
            -0.3,
            0.0,
            -0.13333334,
            0.0,
            0.33333325,
            -0.08,
            0.0,
            -0.5,
            4.6,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void QMatrix4x4::ortho(const QRectF &rect)
    one.ortho(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        one,
        QMatrix4x4(
            0.0025000002,
            0.0021857924,
            0.0,
            1.408545,
            0.0,
            0.00874317,
            0.25,
            3.2491803,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.ortho(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.0032,
            0.0,
            1.0,
            -0.32320002,
            0.0,
            0.01777778,
            0.0,
            0.022222131,
            -0.0064,
            0.0,
            0.5,
            4.6464,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void QMatrix4x4::ortho(float left, float right, float bottom, float
    #      top, float nearPlane, float farPlane)
    one.ortho(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(
        one,
        QMatrix4x4(
            -0.004,
            -0.00079483364,
            0.0,
            1.4122437,
            0.0,
            -0.0031793346,
            0.4,
            3.599975,
            0.0,
            0.0,
            2.4,
            5.1,
            0.0,
            0.0,
            0.0,
            1.0))
    other.ortho(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.0023272727,
            0.0,
            -0.72727275,
            -1.5087999,
            0.0,
            0.00888889,
            0.0,
            0.026666576,
            -0.0046545453,
            0.0,
            -0.36363637,
            4.0630546,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_frustum(self) -> None:
    """What 'frustum' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::frustum(float left, float right, float bottom, float
    #      top, float nearPlane, float farPlane)
    one.frustum(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(
        one,
        QMatrix4x4(
            -2.4,
            -0.27272728,
            -3.4454546,
            0.0,
            0.0,
            -1.0909091,
            -0.8318182,
            0.15,
            0.0,
            0.0,
            -0.9000001,
            0.90000004,
            0.0,
            0.0,
            -1.0,
            0.0))
    other.frustum(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.09090909,
            0.0,
            -0.59090906,
            -0.54545456,
            0.0,
            0.125,
            1.75,
            0.0,
            -0.18181819,
            0.0,
            -5.772727,
            -0.27272728,
            0.0,
            0.0,
            -1.0,
            0.0))

  def test_perspective(self) -> None:
    """What 'perspective' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::perspective(float verticalAngle, float aspectRatio,
    #      float nearPlane, float farPlane)
    one.perspective(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(
        one,
        QMatrix4x4(
            305.56003,
            38.195004,
            -2.0,
            0.0,
            0.0,
            152.78001,
            -0.97727275,
            -0.6818182,
            0.0,
            0.0,
            -2.8636363,
            -4.090909,
            0.0,
            0.0,
            -1.0,
            0.0))
    other.perspective(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(
        other,
        QMatrix4x4(
            76.39425,
            0.0,
            0.25,
            1.875,
            0.0,
            458.36548,
            2.0,
            0.0,
            -152.7885,
            0.0,
            -3.875,
            0.9375,
            0.0,
            0.0,
            -1.0,
            0.0))

  def test_look_at(self) -> None:
    """What 'lookAt' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::lookAt(const QVector3D &eye, const QVector3D &center,
    #      const QVector3D &up)
    one.lookAt(
        QVector3D(1.5, -2.0, 0.5),
        QVector3D(0.25, 3.0, 1.0),
        QVector3D(4.0, 0.5, -1.5))
    self.assertAnswer(
        one,
        QMatrix4x4(
            0.10047847,
            0.13564135,
            -1.1052173,
            2.6731737,
            1.8692222,
            0.27847028,
            -0.7006867,
            -0.89654934,
            0.36210337,
            -1.4484135,
            -0.14484136,
            -0.36756134,
            0.0,
            0.0,
            0.0,
            1.0))
    other.lookAt(
        QVector3D(0.25, 3.0, 1.0),
        QVector3D(4.0, 0.5, -1.5),
        QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        other,
        QMatrix4x4(
            -1.067029,
            0.1795913,
            0.28141797,
            -0.5534346,
            0.09878637,
            -0.6256468,
            0.7738264,
            -0.92158246,
            0.31504077,
            0.8534955,
            0.64984214,
            0.7109113,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_viewport(self) -> None:
    """What 'viewport' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::viewport(const QRectF &rect)
    one.viewport(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        one,
        QMatrix4x4(
            20.0,
            7.625,
            0.0,
            32.125,
            0.0,
            30.5,
            0.125,
            35.625,
            0.0,
            0.0,
            0.75,
            3.75,
            0.0,
            0.0,
            0.0,
            1.0))
    other.viewport(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(
        other,
        QMatrix4x4(
            6.25,
            0.0,
            0.5,
            4.125,
            0.0,
            7.5,
            0.0,
            15.5,
            -12.5,
            0.0,
            0.25,
            -3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void QMatrix4x4::viewport(float left, float bottom, float width, float
    #      height, float nearPlane, float farPlane)
    one.viewport(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(
        one,
        QMatrix4x4(
            30.0,
            -9.53125,
            0.0,
            84.5,
            0.0,
            -38.125,
            -0.078125,
            5.234375,
            0.0,
            0.0,
            -0.46875,
            4.40625,
            0.0,
            0.0,
            0.0,
            1.0))
    other.viewport(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(
        other,
        QMatrix4x4(
            -7.8125,
            0.0,
            0.6875,
            -1.3125,
            0.0,
            5.625,
            0.0,
            43.625,
            15.625,
            0.0,
            0.34375,
            9.90625,
            0.0,
            0.0,
            0.0,
            1.0))
    one.viewport(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(
        one,
        QMatrix4x4(
            45.0,
            11.9140625,
            0.0,
            184.03125,
            0.0,
            47.65625,
            -0.0390625,
            43.320312,
            0.0,
            0.0,
            -0.234375,
            4.171875,
            0.0,
            0.0,
            0.0,
            1.0))
    one.viewport(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(
        one,
        QMatrix4x4(
            67.5,
            -14.892578,
            0.0,
            307.1172,
            0.0,
            -59.570312,
            0.009765625,
            -4.3847656,
            0.0,
            0.0,
            0.05859375,
            3.8789062,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_flip_coordinates(self) -> None:
    """What 'flipCoordinates' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QMatrix4x4::flipCoordinates()
    one.flipCoordinates()
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.0,
            -0.5,
            -0.0,
            2.0,
            0.0,
            -2.0,
            -0.25,
            1.0,
            0.0,
            -0.0,
            -1.5,
            3.0,
            0.0,
            -0.0,
            -0.0,
            1.0))
    other.flipCoordinates()
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.5,
            -0.0,
            -1.0,
            0.0,
            0.0,
            -1.0,
            -0.0,
            -2.0,
            -1.0,
            -0.0,
            -0.5,
            4.0,
            0.0,
            -0.0,
            -0.0,
            1.0))
    empty.flipCoordinates()
    self.assertAnswer(
        empty,
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_optimize(self) -> None:
    """What 'optimize' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QMatrix4x4::optimize()
    one.optimize()
    self.assertAnswer(
        one,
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
            1.0))
    other.optimize()
    self.assertAnswer(
        other,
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
            1.0))
    empty.optimize()
    self.assertAnswer(
        empty,
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_projected_rotate(self) -> None:
    """What 'projectedRotate' answers."""
    one, other = self.one, self.other
    #  void QMatrix4x4::projectedRotate(float angle, float x, float y, float
    #      z, float distanceToPlane)
    one.projectedRotate(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.018082,
            0.51466393,
            0.0,
            2.0,
            -0.020025715,
            1.9987144,
            0.25,
            1.0,
            0.04016519,
            -0.0030090942,
            1.5,
            3.0,
            0.013388396,
            -0.0010030314,
            0.0,
            1.0))
    other.projectedRotate(0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.49999768,
            -0.0007843164,
            1.0,
            0.0,
            0.022440685,
            1.0250102,
            0.0,
            -2.0,
            -1.0417558,
            -0.048464127,
            0.5,
            4.0,
            -0.010440113,
            -0.01250819,
            0.0,
            1.0))
    #  void QMatrix4x4::projectedRotate(float angle, float x, float y, float
    #      z)
    one.projectedRotate(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(
        one,
        QMatrix4x4(
            1.0091752,
            0.53163165,
            0.0,
            2.0,
            -0.0533919,
            1.9980955,
            0.25,
            1.0,
            0.04026059,
            -0.0023406865,
            1.5,
            3.0,
            0.013420196,
            -0.0007802289,
            0.0,
            1.0))
    other.projectedRotate(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(
        other,
        QMatrix4x4(
            0.49999413,
            -0.0015686243,
            1.0,
            0.0,
            0.024045164,
            1.0249748,
            0.0,
            -2.0,
            -1.0418367,
            -0.046841912,
            0.5,
            4.0,
            -0.010462132,
            -0.012494791,
            0.0,
            1.0))

  def test_normal_matrix(self) -> None:
    """What 'normalMatrix' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QMatrix3x3 QMatrix4x4::normalMatrix() const
    given = one.normalMatrix()
    self.assertIs(type(given), QMatrix3x3)
    self.assertAnswer(given.isIdentity(), False)
    given = other.normalMatrix()
    self.assertIs(type(given), QMatrix3x3)
    self.assertAnswer(given.isIdentity(), False)
    given = empty.normalMatrix()
    self.assertIs(type(given), QMatrix3x3)
