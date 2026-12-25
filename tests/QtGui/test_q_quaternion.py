"""
TestQQuaternion asks each function of QQuaternion what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QMatrix3x3, QQuaternion
from cutienator.QtGui import QVector3D, QVector4D

from tests.charon_test import CharonTest


class TestQQuaternion(CharonTest):
  """The functions of QQuaternion."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuaternion(0.5, 0.5, -0.5, 0.5)
    self.other = QQuaternion(1.0, 0.25, 2.0, -0.75)
    self.empty = QQuaternion()

  def test_dot_product(self) -> None:
    """What 'dotProduct' answers."""
    #  float QQuaternion::dotProduct(const QQuaternion &q1, const QQuaternion
    #      &q2)
    self.assertAnswer(
        QQuaternion.dotProduct(
            QQuaternion(1.0, 0.25, 2.0, -0.75),
            QQuaternion(0.5, 0.5, -0.5, 0.5)),
        -0.75)
    self.assertAnswer(
        QQuaternion.dotProduct(
            QQuaternion(0.5, 0.5, -0.5, 0.5),
            QQuaternion(1.0, 0.25, 2.0, -0.75)),
        -0.75)

  def test_from_axis_and_angle(self) -> None:
    """What 'fromAxisAndAngle' answers."""
    #  QQuaternion QQuaternion::fromAxisAndAngle(const QVector3D &axis, float
    #      angle)
    self.assertAnswer(
        QQuaternion.fromAxisAndAngle(QVector3D(1.5, -2.0, 0.5), 1.5),
        QQuaternion(0.99991435, 0.007701243, -0.010268324, 0.002567081))
    self.assertAnswer(
        QQuaternion.fromAxisAndAngle(QVector3D(0.25, 3.0, 1.0), 0.25),
        QQuaternion(0.9999976, 0.0001719389, 0.0020632667, 0.0006877556))
    #  QQuaternion QQuaternion::fromAxisAndAngle(float x, float y, float z,
    #      float angle)
    self.assertAnswer(
        QQuaternion.fromAxisAndAngle(1.5, 0.25, 3.0, -2.5),
        QQuaternion(0.999762, -0.009728925, -0.0016214876, -0.01945785))
    self.assertAnswer(
        QQuaternion.fromAxisAndAngle(0.25, 3.0, -2.5, 1.5),
        QQuaternion(0.99991435, 0.00083626364, 0.010035164, -0.008362636))

  def test_from_euler_angles(self) -> None:
    """What 'fromEulerAngles' answers."""
    #  QQuaternion QQuaternion::fromEulerAngles(float pitch, float yaw, float
    #      roll)
    self.assertAnswer(
        QQuaternion.fromEulerAngles(1.5, 0.25, 3.0),
        QQuaternion(0.9995701, 0.013142183, 0.0018380807, 0.026146097))
    self.assertAnswer(
        QQuaternion.fromEulerAngles(0.25, 3.0, -2.5),
        QQuaternion(0.99941576, 0.0016093475, 0.026218234, -0.021864453))

  def test_from_axes(self) -> None:
    """What 'fromAxes' answers."""
    #  QQuaternion QQuaternion::fromAxes(const QVector3D &xAxis, const
    #      QVector3D &yAxis, const QVector3D &zAxis)
    self.assertAnswer(
        QQuaternion.fromAxes(
            QVector3D(1.5, -2.0, 0.5),
            QVector3D(0.25, 3.0, 1.0),
            QVector3D(4.0, 0.5, -1.5)),
        QQuaternion(1.0, 0.125, 0.875, -0.5625))
    self.assertAnswer(
        QQuaternion.fromAxes(
            QVector3D(0.25, 3.0, 1.0),
            QVector3D(4.0, 0.5, -1.5),
            QVector3D(1.5, -2.0, 0.5)),
        QQuaternion(0.75, 0.16666667, 0.16666667, -0.33333334))

  def test_from_direction(self) -> None:
    """What 'fromDirection' answers."""
    #  QQuaternion QQuaternion::fromDirection(const QVector3D &direction,
    #      const QVector3D &up)
    self.assertAnswer(
        QQuaternion.fromDirection(
            QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0)),
        QQuaternion(0.7641141, 0.4425496, 0.4539733, -0.119112514))
    self.assertAnswer(
        QQuaternion.fromDirection(
            QVector3D(0.25, 3.0, 1.0), QVector3D(4.0, 0.5, -1.5)),
        QQuaternion(0.65760076, -0.5012856, -0.30181226, -0.47453487))

  def test_rotation_to(self) -> None:
    """What 'rotationTo' answers."""
    #  QQuaternion QQuaternion::rotationTo(const QVector3D &from, const
    #      QVector3D &to)
    self.assertAnswer(
        QQuaternion.rotationTo(
            QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0)),
        QQuaternion(0.42795986, -0.50562143, -0.19863698, 0.72231627))
    self.assertAnswer(
        QQuaternion.rotationTo(
            QVector3D(0.25, 3.0, 1.0), QVector3D(4.0, 0.5, -1.5)),
        QQuaternion(0.7325616, -0.25012502, 0.21885939, -0.5940469))

  def test_slerp(self) -> None:
    """What 'slerp' answers."""
    #  QQuaternion QQuaternion::slerp(const QQuaternion &q1, const
    #      QQuaternion &q2, float t)
    self.assertAnswer(
        QQuaternion.slerp(
            QQuaternion(1.0, 0.25, 2.0, -0.75),
            QQuaternion(0.5, 0.5, -0.5, 0.5),
            1.5),
        QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(
        QQuaternion.slerp(
            QQuaternion(0.5, 0.5, -0.5, 0.5),
            QQuaternion(1.0, 0.25, 2.0, -0.75),
            0.25),
        QQuaternion(0.1182951, 0.32205808, -0.9333471, 0.5937421))

  def test_nlerp(self) -> None:
    """What 'nlerp' answers."""
    #  QQuaternion QQuaternion::nlerp(const QQuaternion &q1, const
    #      QQuaternion &q2, float t)
    self.assertAnswer(
        QQuaternion.nlerp(
            QQuaternion(1.0, 0.25, 2.0, -0.75),
            QQuaternion(0.5, 0.5, -0.5, 0.5),
            1.5),
        QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(
        QQuaternion.nlerp(
            QQuaternion(0.5, 0.5, -0.5, 0.5),
            QQuaternion(1.0, 0.25, 2.0, -0.75),
            0.25),
        QQuaternion(0.11433239, 0.28583097, -0.80032676, 0.5144958))

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QQuaternion::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), False)

  def test_is_identity(self) -> None:
    """What 'isIdentity' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QQuaternion::isIdentity() const
    self.assertAnswer(one.isIdentity(), False)
    self.assertAnswer(other.isIdentity(), False)
    self.assertAnswer(empty.isIdentity(), True)

  def test_vector(self) -> None:
    """What 'vector' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector3D QQuaternion::vector() const
    self.assertAnswer(one.vector(), QVector3D(0.5, -0.5, 0.5))
    self.assertAnswer(other.vector(), QVector3D(0.25, 2.0, -0.75))
    self.assertAnswer(empty.vector(), QVector3D(0.0, 0.0, 0.0))

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QQuaternion::x() const
    self.assertAnswer(one.x(), 0.5)
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(empty.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QQuaternion::y() const
    self.assertAnswer(one.y(), -0.5)
    self.assertAnswer(other.y(), 2.0)
    self.assertAnswer(empty.y(), 0.0)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QQuaternion::z() const
    self.assertAnswer(one.z(), 0.5)
    self.assertAnswer(other.z(), -0.75)
    self.assertAnswer(empty.z(), 0.0)

  def test_scalar(self) -> None:
    """What 'scalar' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QQuaternion::scalar() const
    self.assertAnswer(one.scalar(), 0.5)
    self.assertAnswer(other.scalar(), 1.0)
    self.assertAnswer(empty.scalar(), 1.0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QQuaternion::length() const
    self.assertAnswer(one.length(), 1.0)
    self.assertAnswer(other.length(), 2.3717081546783447)
    self.assertAnswer(empty.length(), 1.0)

  def test_length_squared(self) -> None:
    """What 'lengthSquared' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float QQuaternion::lengthSquared() const
    self.assertAnswer(one.lengthSquared(), 1.0)
    self.assertAnswer(other.lengthSquared(), 5.625)
    self.assertAnswer(empty.lengthSquared(), 1.0)

  def test_normalized(self) -> None:
    """What 'normalized' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QQuaternion QQuaternion::normalized() const
    self.assertAnswer(one.normalized(), QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(
        other.normalized(),
        QQuaternion(0.42163703, 0.10540926, 0.84327406, -0.31622776))
    self.assertAnswer(empty.normalized(), QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_inverted(self) -> None:
    """What 'inverted' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QQuaternion QQuaternion::inverted() const
    self.assertAnswer(one.inverted(), QQuaternion(0.5, -0.5, 0.5, -0.5))
    self.assertAnswer(
        other.inverted(),
        QQuaternion(0.17777778, -0.044444446, -0.35555556, 0.13333334))
    self.assertAnswer(empty.inverted(), QQuaternion(1.0, -0.0, -0.0, -0.0))

  def test_conjugated(self) -> None:
    """What 'conjugated' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QQuaternion QQuaternion::conjugated() const
    self.assertAnswer(one.conjugated(), QQuaternion(0.5, -0.5, 0.5, -0.5))
    self.assertAnswer(
        other.conjugated(), QQuaternion(1.0, -0.25, -2.0, 0.75))
    self.assertAnswer(empty.conjugated(), QQuaternion(1.0, -0.0, -0.0, -0.0))

  def test_rotated_vector(self) -> None:
    """What 'rotatedVector' answers."""
    one, other = self.one, self.other
    #  QVector3D QQuaternion::rotatedVector(const QVector3D &vector) const
    self.assertAnswer(
        one.rotatedVector(QVector3D(1.5, -2.0, 0.5)),
        QVector3D(2.0, -0.5, 1.5))
    self.assertAnswer(
        other.rotatedVector(QVector3D(0.25, 3.0, 1.0)),
        QVector3D(10.25, 9.5, -11.09375))

  def test_to_vector4_d(self) -> None:
    """What 'toVector4D' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector4D QQuaternion::toVector4D() const
    self.assertAnswer(one.toVector4D(), QVector4D(0.5, -0.5, 0.5, 0.5))
    self.assertAnswer(other.toVector4D(), QVector4D(0.25, 2.0, -0.75, 1.0))
    self.assertAnswer(empty.toVector4D(), QVector4D(0.0, 0.0, 0.0, 1.0))

  def test_to_euler_angles(self) -> None:
    """What 'toEulerAngles' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVector3D QQuaternion::toEulerAngles() const
    self.assertAnswer(one.toEulerAngles(), QVector3D(90.0, -90.0, 0.0))
    self.assertAnswer(
        other.toEulerAngles(), QVector3D(38.4786, 124.59229, -6.5198026))
    self.assertAnswer(empty.toEulerAngles(), QVector3D(-0.0, 0.0, 0.0))

  def test_set_vector(self) -> None:
    """What 'setVector' answers."""
    one, other = self.one, self.other
    #  void QQuaternion::setVector(const QVector3D &vector)
    one.setVector(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one, QQuaternion(0.5, 1.5, -2.0, 0.5))
    other.setVector(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other, QQuaternion(1.0, 0.25, 3.0, 1.0))
    #  void QQuaternion::setVector(float x, float y, float z)
    one.setVector(1.5, 0.25, 3.0)
    self.assertAnswer(one, QQuaternion(0.5, 1.5, 0.25, 3.0))
    other.setVector(0.25, 3.0, -2.5)
    self.assertAnswer(other, QQuaternion(1.0, 0.25, 3.0, -2.5))

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QQuaternion::setX(float x)
    one.setX(1.5)
    self.assertAnswer(one, QQuaternion(0.5, 1.5, -0.5, 0.5))
    other.setX(0.25)
    self.assertAnswer(other, QQuaternion(1.0, 0.25, 2.0, -0.75))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QQuaternion::setY(float y)
    one.setY(1.5)
    self.assertAnswer(one, QQuaternion(0.5, 0.5, 1.5, 0.5))
    other.setY(0.25)
    self.assertAnswer(other, QQuaternion(1.0, 0.25, 0.25, -0.75))

  def test_set_z(self) -> None:
    """What 'setZ' answers."""
    one, other = self.one, self.other
    #  void QQuaternion::setZ(float z)
    one.setZ(1.5)
    self.assertAnswer(one, QQuaternion(0.5, 0.5, -0.5, 1.5))
    other.setZ(0.25)
    self.assertAnswer(other, QQuaternion(1.0, 0.25, 2.0, 0.25))

  def test_set_scalar(self) -> None:
    """What 'setScalar' answers."""
    one, other = self.one, self.other
    #  void QQuaternion::setScalar(float scalar)
    one.setScalar(1.5)
    self.assertAnswer(one, QQuaternion(1.5, 0.5, -0.5, 0.5))
    other.setScalar(0.25)
    self.assertAnswer(other, QQuaternion(0.25, 0.25, 2.0, -0.75))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QQuaternion &QQuaternion::operator+=(const QQuaternion &quaternion)
    one += other
    self.assertAnswer(one, QQuaternion(1.5, 0.75, 1.5, -0.25))
    other += one
    self.assertAnswer(other, QQuaternion(2.5, 1.0, 3.5, -1.0))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QQuaternion &QQuaternion::operator-=(const QQuaternion &quaternion)
    one -= other
    self.assertAnswer(one, QQuaternion(-0.5, 0.25, -2.5, 1.25))
    other -= one
    self.assertAnswer(other, QQuaternion(1.5, 0.0, 4.5, -2.0))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QQuaternion &QQuaternion::operator*=(float factor)
    one *= 1.5
    self.assertAnswer(one, QQuaternion(0.75, 0.75, -0.75, 0.75))
    other *= 0.25
    self.assertAnswer(other, QQuaternion(0.25, 0.0625, 0.5, -0.1875))
    #  QQuaternion &QQuaternion::operator*=(const QQuaternion &quaternion)
    one *= other
    self.assertAnswer(one, QQuaternion(0.65625, 0.0, 0.375, 0.46875))
    other *= one
    self.assertAnswer(
        other, QQuaternion(0.064453125, 0.34570312, 0.39257812, 0.017578125))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QQuaternion &QQuaternion::operator/=(float divisor)
    one /= 1.5
    self.assertAnswer(
        one, QQuaternion(0.33333334, 0.33333334, -0.33333334, 0.33333334))
    other /= 0.25
    self.assertAnswer(other, QQuaternion(4.0, 1.0, 8.0, -3.0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QQuaternion &q1, const QQuaternion &q2)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QQuaternion(0.5, 0.5, -0.5, 0.5), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QQuaternion &q1, const QQuaternion &q2)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QQuaternion(0.5, 0.5, -0.5, 0.5), True)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QQuaternion operator+(const QQuaternion &q1, const QQuaternion &q2)
    self.assertAnswer(one + other, QQuaternion(1.5, 0.75, 1.5, -0.25))
    self.assertAnswer(other + one, QQuaternion(1.5, 0.75, 1.5, -0.25))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QQuaternion operator-(const QQuaternion &q1, const QQuaternion &q2)
    self.assertAnswer(one - other, QQuaternion(-0.5, 0.25, -2.5, 1.25))
    self.assertAnswer(other - one, QQuaternion(0.5, -0.25, 2.5, -1.25))

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QQuaternion operator*(float factor, const QQuaternion &quaternion)
    self.assertAnswer(1.5 * one, QQuaternion(0.75, 0.75, -0.75, 0.75))
    self.assertAnswer(0.25 * other, QQuaternion(0.25, 0.0625, 0.5, -0.1875))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QQuaternion operator*(const QQuaternion &quaternion, float factor)
    self.assertAnswer(one * 1.5, QQuaternion(0.75, 0.75, -0.75, 0.75))
    self.assertAnswer(other * 0.25, QQuaternion(0.25, 0.0625, 0.5, -0.1875))
    #  QQuaternion operator*(const QQuaternion &q1, const QQuaternion &q2)
    self.assertAnswer(one * other, QQuaternion(1.75, 0.0, 1.0, 1.25))
    self.assertAnswer(other * one, QQuaternion(1.75, 1.25, 0.0, -1.0))

  def test_neg(self) -> None:
    """What 'operator-' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QQuaternion operator-(const QQuaternion &quaternion)
    self.assertAnswer(-one, QQuaternion(-0.5, -0.5, 0.5, -0.5))
    self.assertAnswer(-other, QQuaternion(-1.0, -0.25, -2.0, 0.75))
    self.assertAnswer(-empty, QQuaternion(-1.0, -0.0, -0.0, -0.0))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QQuaternion operator/(const QQuaternion &quaternion, float divisor)
    self.assertAnswer(
        one / 1.5,
        QQuaternion(0.33333334, 0.33333334, -0.33333334, 0.33333334))
    self.assertAnswer(other / 0.25, QQuaternion(4.0, 1.0, 8.0, -3.0))

  def test_made(self) -> None:
    """What a new QQuaternion answers."""
    #  QQuaternion::QQuaternion()
    self.assertAnswer(QQuaternion(), QQuaternion(1.0, 0.0, 0.0, 0.0))
    #  QQuaternion::QQuaternion(float scalar, float xpos, float ypos, float
    #      zpos)
    self.assertAnswer(
        QQuaternion(1.5, 0.25, 3.0, -2.5), QQuaternion(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        QQuaternion(0.25, 3.0, -2.5, 1.5), QQuaternion(0.25, 3.0, -2.5, 1.5))
    #  QQuaternion::QQuaternion(float scalar, const QVector3D &vector)
    self.assertAnswer(
        QQuaternion(1.5, QVector3D(1.5, -2.0, 0.5)),
        QQuaternion(1.5, 1.5, -2.0, 0.5))
    self.assertAnswer(
        QQuaternion(0.25, QVector3D(0.25, 3.0, 1.0)),
        QQuaternion(0.25, 0.25, 3.0, 1.0))
    #  QQuaternion::QQuaternion(const QVector4D &vector)
    self.assertAnswer(
        QQuaternion(QVector4D(1.5, -2.0, 0.5, 2.0)),
        QQuaternion(2.0, 1.5, -2.0, 0.5))
    self.assertAnswer(
        QQuaternion(QVector4D(0.25, 3.0, 1.0, 0.75)),
        QQuaternion(0.75, 0.25, 3.0, 1.0))
    #  QQuaternion::QQuaternion(const QQuaternion &other)
    self.assertAnswer(
        QQuaternion(QQuaternion(1.0, 0.25, 2.0, -0.75)),
        QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(
        QQuaternion(QQuaternion(0.5, 0.5, -0.5, 0.5)),
        QQuaternion(0.5, 0.5, -0.5, 0.5))

  def test_normalize(self) -> None:
    """What 'normalize' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QQuaternion::normalize()
    one.normalize()
    self.assertAnswer(one, QQuaternion(0.5, 0.5, -0.5, 0.5))
    other.normalize()
    self.assertAnswer(
        other, QQuaternion(0.42163703, 0.10540926, 0.84327406, -0.31622776))
    empty.normalize()
    self.assertAnswer(empty, QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_get_axis_and_angle(self) -> None:
    """What 'getAxisAndAngle' answers."""
    one, other = self.one, self.other
    #  void QQuaternion::getAxisAndAngle(QVector3D *axis, float *angle) const
    axis = QVector3D(1.5, -2.0, 0.5)
    self.assertAnswer(one.getAxisAndAngle(axis), 120.00000762939453)
    self.assertAnswer(axis, QVector3D(0.57735026, -0.57735026, 0.57735026))
    axis = QVector3D(0.25, 3.0, 1.0)
    self.assertAnswer(other.getAxisAndAngle(axis), 130.12403869628906)
    self.assertAnswer(axis, QVector3D(0.11624764, 0.9299811, -0.3487429))
    #  void QQuaternion::getAxisAndAngle(float *x, float *y, float *z, float
    #      *angle) const
    self.assertAnswer(
        one.getAxisAndAngle(),
        (
            0.5773502588272095,
            -0.5773502588272095,
            0.5773502588272095,
            120.00000762939453))
    self.assertAnswer(
        other.getAxisAndAngle(),
        (
            0.11624763906002045,
            0.9299811124801636,
            -0.34874290227890015,
            130.12403869628906))

  def test_get_euler_angles(self) -> None:
    """What 'getEulerAngles' answers."""
    one, other = self.one, self.other
    #  void QQuaternion::getEulerAngles(float *pitch, float *yaw, float
    #      *roll) const
    self.assertAnswer(one.getEulerAngles(), (90.0, -90.0, 0.0))
    self.assertAnswer(
        other.getEulerAngles(),
        (38.478599548339844, 124.59229278564453, -6.519802570343018))

  def test_get_axes(self) -> None:
    """What 'getAxes' answers."""
    one, other = self.one, self.other
    #  void QQuaternion::getAxes(QVector3D *xAxis, QVector3D *yAxis,
    #      QVector3D *zAxis) const
    xAxis = QVector3D(1.5, -2.0, 0.5)
    yAxis = QVector3D(0.25, 3.0, 1.0)
    zAxis = QVector3D(4.0, 0.5, -1.5)
    one.getAxes(xAxis, yAxis, zAxis)
    self.assertAnswer(xAxis, QVector3D(0.0, 0.0, 1.0))
    self.assertAnswer(yAxis, QVector3D(-1.0, 0.0, 0.0))
    self.assertAnswer(zAxis, QVector3D(0.0, -1.0, 0.0))
    xAxis = QVector3D(0.25, 3.0, 1.0)
    yAxis = QVector3D(4.0, 0.5, -1.5)
    zAxis = QVector3D(1.5, -2.0, 0.5)
    other.getAxes(xAxis, yAxis, zAxis)
    self.assertAnswer(xAxis, QVector3D(-8.125, -0.5, -4.375))
    self.assertAnswer(yAxis, QVector3D(2.5, -0.25, -2.5))
    self.assertAnswer(zAxis, QVector3D(3.625, -3.5, -7.125))

  def test_from_rotation_matrix(self) -> None:
    """What 'fromRotationMatrix' answers."""
    #  QQuaternion QQuaternion::fromRotationMatrix(const QMatrix3x3 &rot3x3)
    self.assertAnswer(
        QQuaternion.fromRotationMatrix(QMatrix3x3()),
        QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_to_rotation_matrix(self) -> None:
    """What 'toRotationMatrix' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QMatrix3x3 QQuaternion::toRotationMatrix() const
    given = one.toRotationMatrix()
    self.assertIs(type(given), QMatrix3x3)
    self.assertAnswer(given.isIdentity(), False)
    given = other.toRotationMatrix()
    self.assertIs(type(given), QMatrix3x3)
    self.assertAnswer(given.isIdentity(), False)
    given = empty.toRotationMatrix()
    self.assertIs(type(given), QMatrix3x3)
