"""
TestQTransform asks each function of QTransform what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode, QTransform
from cutienator.QtGui import QGuiApplication, QMatrix4x4, QQuaternion
from cutienator.QtGui import QVector3D

from tests.charon_test import CharonTest


class TestQTransform(CharonTest):
  """The functions of QTransform."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTransform()
    self.other = QTransform()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QTransform::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTransform.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTransform.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTransform.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTransform.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_from_axis_and_angle(self) -> None:
    """What 'fromAxisAndAngle' answers."""
    #  QQuaternion Qt3DCore::QTransform::fromAxisAndAngle(const QVector3D
    #      &axis, float angle)
    self.assertAnswer(
        QTransform.fromAxisAndAngle(QVector3D(1.5, -2.0, 0.5), 1.5),
        QQuaternion(0.99991435, 0.007701243, -0.010268324, 0.002567081))
    self.assertAnswer(
        QTransform.fromAxisAndAngle(QVector3D(0.25, 3.0, 1.0), 0.25),
        QQuaternion(0.9999976, 0.0001719389, 0.0020632667, 0.0006877556))
    #  QQuaternion Qt3DCore::QTransform::fromAxisAndAngle(float x, float y,
    #      float z, float angle)
    self.assertAnswer(
        QTransform.fromAxisAndAngle(1.5, 0.25, 3.0, -2.5),
        QQuaternion(0.999762, -0.009728925, -0.0016214876, -0.01945785))
    self.assertAnswer(
        QTransform.fromAxisAndAngle(0.25, 3.0, -2.5, 1.5),
        QQuaternion(0.99991435, 0.00083626364, 0.010035164, -0.008362636))

  def test_from_axes_and_angles(self) -> None:
    """What 'fromAxesAndAngles' answers."""
    #  QQuaternion Qt3DCore::QTransform::fromAxesAndAngles(const QVector3D
    #      &axis1, float angle1, const QVector3D &axis2, float angle2)
    self.assertAnswer(
        QTransform.fromAxesAndAngles(
            QVector3D(1.5, -2.0, 0.5), 1.5, QVector3D(0.25, 3.0, 1.0), 0.25),
        QQuaternion(0.9999301, 0.007885456, -0.008200342, 0.003237134))
    self.assertAnswer(
        QTransform.fromAxesAndAngles(
            QVector3D(0.25, 3.0, 1.0), 0.25, QVector3D(4.0, 0.5, -1.5), 3.0),
        QQuaternion(0.9996506, 0.024536729, 0.0050872616, -0.008391773))
    #  QQuaternion Qt3DCore::QTransform::fromAxesAndAngles(const QVector3D
    #      &axis1, float angle1, const QVector3D &axis2, float angle2, const
    #      QVector3D &axis3, float angle3)
    self.assertAnswer(
        QTransform.fromAxesAndAngles(
            QVector3D(1.5, -2.0, 0.5),
            1.5,
            QVector3D(0.25, 3.0, 1.0),
            0.25,
            QVector3D(4.0, 0.5, -1.5),
            3.0),
        QQuaternion(0.99944985, 0.032159925, -0.0053055286, -0.006115961))
    self.assertAnswer(
        QTransform.fromAxesAndAngles(
            QVector3D(0.25, 3.0, 1.0),
            0.25,
            QVector3D(4.0, 0.5, -1.5),
            3.0,
            QVector3D(1.5, -2.0, 0.5),
            -2.5),
        QQuaternion(0.9996046, 0.011579037, 0.021980308, -0.013151813))

  def test_from_axes(self) -> None:
    """What 'fromAxes' answers."""
    #  QQuaternion Qt3DCore::QTransform::fromAxes(const QVector3D &xAxis,
    #      const QVector3D &yAxis, const QVector3D &zAxis)
    self.assertAnswer(
        QTransform.fromAxes(
            QVector3D(1.5, -2.0, 0.5),
            QVector3D(0.25, 3.0, 1.0),
            QVector3D(4.0, 0.5, -1.5)),
        QQuaternion(1.0, 0.125, 0.875, -0.5625))
    self.assertAnswer(
        QTransform.fromAxes(
            QVector3D(0.25, 3.0, 1.0),
            QVector3D(4.0, 0.5, -1.5),
            QVector3D(1.5, -2.0, 0.5)),
        QQuaternion(0.75, 0.16666667, 0.16666667, -0.33333334))

  def test_from_euler_angles(self) -> None:
    """What 'fromEulerAngles' answers."""
    #  QQuaternion Qt3DCore::QTransform::fromEulerAngles(const QVector3D
    #      &eulerAngles)
    self.assertAnswer(
        QTransform.fromEulerAngles(QVector3D(1.5, -2.0, 0.5)),
        QQuaternion(0.9997515, 0.013011334, -0.01750785, 0.004590714))
    self.assertAnswer(
        QTransform.fromEulerAngles(QVector3D(0.25, 3.0, 1.0)),
        QQuaternion(0.99961734, 0.0024092628, 0.026156858, 0.008666418))
    #  QQuaternion Qt3DCore::QTransform::fromEulerAngles(float pitch, float
    #      yaw, float roll)
    self.assertAnswer(
        QTransform.fromEulerAngles(1.5, 0.25, 3.0),
        QQuaternion(0.9995701, 0.013142183, 0.0018380807, 0.026146097))
    self.assertAnswer(
        QTransform.fromEulerAngles(0.25, 3.0, -2.5),
        QQuaternion(0.99941576, 0.0016093475, 0.026218234, -0.021864453))

  def test_rotate_around(self) -> None:
    """What 'rotateAround' answers."""
    #  QMatrix4x4 Qt3DCore::QTransform::rotateAround(const QVector3D &point,
    #      float angle, const QVector3D &axis)
    self.assertAnswer(
        QTransform.rotateAround(
            QVector3D(1.5, -2.0, 0.5), 1.5, QVector3D(0.25, 3.0, 1.0)),
        QMatrix4x4(
            0.9996595,
            -0.00822659,
            0.024764907,
            -0.028324842,
            0.008277671,
            0.9999638,
            -0.001960871,
            -0.011508465,
            -0.024747878,
            0.0021651944,
            0.99969137,
            0.041606516,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        QTransform.rotateAround(
            QVector3D(0.25, 3.0, 1.0), 0.25, QVector3D(4.0, 0.5, -1.5)),
        QMatrix4x4(
            0.9999987,
            0.001522704,
            0.0005041314,
            -0.0050719082,
            -0.0015206421,
            0.9999906,
            -0.004058182,
            0.0044665337,
            -0.0005103174,
            0.004057409,
            0.9999916,
            -0.012036204,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_rotate_from_axes(self) -> None:
    """What 'rotateFromAxes' answers."""
    #  QMatrix4x4 Qt3DCore::QTransform::rotateFromAxes(const QVector3D
    #      &xAxis, const QVector3D &yAxis, const QVector3D &zAxis)
    self.assertAnswer(
        QTransform.rotateFromAxes(
            QVector3D(1.5, -2.0, 0.5),
            QVector3D(0.25, 3.0, 1.0),
            QVector3D(4.0, 0.5, -1.5)),
        QMatrix4x4(
            1.5,
            0.25,
            4.0,
            0.0,
            -2.0,
            3.0,
            0.5,
            0.0,
            0.5,
            1.0,
            -1.5,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        QTransform.rotateFromAxes(
            QVector3D(0.25, 3.0, 1.0),
            QVector3D(4.0, 0.5, -1.5),
            QVector3D(1.5, -2.0, 0.5)),
        QMatrix4x4(
            0.25,
            4.0,
            1.5,
            0.0,
            3.0,
            0.5,
            -2.0,
            0.0,
            1.0,
            -1.5,
            0.5,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QTransform::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  float Qt3DCore::QTransform::scale() const
    self.assertAnswer(one.scale(), 1.0)
    self.assertAnswer(other.scale(), 1.0)

  def test_scale3_d(self) -> None:
    """What 'scale3D' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DCore::QTransform::scale3D() const
    self.assertAnswer(one.scale3D(), QVector3D(1.0, 1.0, 1.0))
    self.assertAnswer(other.scale3D(), QVector3D(1.0, 1.0, 1.0))

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion Qt3DCore::QTransform::rotation() const
    self.assertAnswer(one.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_translation(self) -> None:
    """What 'translation' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DCore::QTransform::translation() const
    self.assertAnswer(one.translation(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.translation(), QVector3D(0.0, 0.0, 0.0))

  def test_matrix(self) -> None:
    """What 'matrix' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 Qt3DCore::QTransform::matrix() const
    self.assertAnswer(
        one.matrix(),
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
    self.assertAnswer(
        other.matrix(),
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

  def test_world_matrix(self) -> None:
    """What 'worldMatrix' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 Qt3DCore::QTransform::worldMatrix() const
    self.assertAnswer(
        one.worldMatrix(),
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
    self.assertAnswer(
        other.worldMatrix(),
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

  def test_rotation_x(self) -> None:
    """What 'rotationX' answers."""
    one, other = self.one, self.other
    #  float Qt3DCore::QTransform::rotationX() const
    self.assertAnswer(one.rotationX(), 0.0)
    self.assertAnswer(other.rotationX(), 0.0)

  def test_rotation_y(self) -> None:
    """What 'rotationY' answers."""
    one, other = self.one, self.other
    #  float Qt3DCore::QTransform::rotationY() const
    self.assertAnswer(one.rotationY(), 0.0)
    self.assertAnswer(other.rotationY(), 0.0)

  def test_rotation_z(self) -> None:
    """What 'rotationZ' answers."""
    one, other = self.one, self.other
    #  float Qt3DCore::QTransform::rotationZ() const
    self.assertAnswer(one.rotationZ(), 0.0)
    self.assertAnswer(other.rotationZ(), 0.0)

  def test_set_scale(self) -> None:
    """What 'setScale' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::setScale(float scale)
    one.setScale(1.5)
    self.assertAnswer(one.scale(), 1.5)
    self.assertAnswer(one.scale3D(), QVector3D(1.5, 1.5, 1.5))
    self.assertAnswer(
        one.matrix(),
        QMatrix4x4(
            1.5,
            0.0,
            0.0,
            0.0,
            0.0,
            1.5,
            0.0,
            0.0,
            0.0,
            0.0,
            1.5,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setScale(0.25)
    self.assertAnswer(other.scale(), 0.25)
    self.assertAnswer(other.scale3D(), QVector3D(0.25, 0.25, 0.25))
    self.assertAnswer(
        other.matrix(),
        QMatrix4x4(
            0.25,
            0.0,
            0.0,
            0.0,
            0.0,
            0.25,
            0.0,
            0.0,
            0.0,
            0.0,
            0.25,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_set_scale3_d(self) -> None:
    """What 'setScale3D' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::setScale3D(const QVector3D &scale)
    one.setScale3D(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.scale(), 1.5)
    self.assertAnswer(one.scale3D(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one.matrix(),
        QMatrix4x4(
            1.5,
            -0.0,
            0.0,
            0.0,
            0.0,
            -2.0,
            0.0,
            0.0,
            0.0,
            -0.0,
            0.5,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setScale3D(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.scale(), 0.25)
    self.assertAnswer(other.scale3D(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other.matrix(),
        QMatrix4x4(
            0.25,
            0.0,
            0.0,
            0.0,
            0.0,
            3.0,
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

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::setRotation(const QQuaternion &rotation)
    one.setRotation(QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(one.rotation(), QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(
        one.matrix(),
        QMatrix4x4(
            0.0,
            -1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(one.rotationX(), 90.0)
    self.assertAnswer(one.rotationY(), -90.0)
    other.setRotation(QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(
        other.matrix(),
        QMatrix4x4(
            -8.125,
            2.5,
            3.625,
            0.0,
            -0.5,
            -0.25,
            -3.5,
            0.0,
            -4.375,
            -2.5,
            -7.125,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(other.rotationX(), 38.478599548339844)
    self.assertAnswer(other.rotationY(), 124.59229278564453)
    self.assertAnswer(other.rotationZ(), -6.519802570343018)

  def test_set_translation(self) -> None:
    """What 'setTranslation' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::setTranslation(const QVector3D
    #      &translation)
    one.setTranslation(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.translation(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one.matrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            1.5,
            0.0,
            1.0,
            0.0,
            -2.0,
            0.0,
            0.0,
            1.0,
            0.5,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setTranslation(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.translation(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other.matrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.25,
            0.0,
            1.0,
            0.0,
            3.0,
            0.0,
            0.0,
            1.0,
            1.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_set_matrix(self) -> None:
    """What 'setMatrix' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::setMatrix(const QMatrix4x4 &matrix)
    one.setMatrix(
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
    self.assertAnswer(one.scale3D(), QVector3D(1.0, 2.0, 1.5))
    self.assertAnswer(one.translation(), QVector3D(2.0, 1.0, 3.0))
    self.assertAnswer(
        one.matrix(),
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
    self.assertAnswer(one.rotationX(), -0.0)
    other.setMatrix(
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
    self.assertAnswer(other.scale(), 1.1180340051651)
    self.assertAnswer(other.scale3D(), QVector3D(1.118034, 1.0, 1.118034))
    self.assertAnswer(
        other.rotation(), QQuaternion(0.85065085, 0.0, 0.5257311, 0.0))
    self.assertAnswer(other.translation(), QVector3D(0.0, -2.0, 4.0))
    self.assertAnswer(
        other.matrix(),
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
    self.assertAnswer(other.rotationX(), -0.0)
    self.assertAnswer(other.rotationY(), 63.43494415283203)

  def test_set_rotation_x(self) -> None:
    """What 'setRotationX' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::setRotationX(float rotationX)
    one.setRotationX(1.5)
    self.assertAnswer(
        one.rotation(), QQuaternion(0.99991435, 0.013089596, 0.0, 0.0))
    self.assertAnswer(
        one.matrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.99965733,
            -0.02617695,
            0.0,
            0.0,
            0.02617695,
            0.99965733,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(one.rotationX(), 1.5)
    other.setRotationX(0.25)
    self.assertAnswer(
        other.rotation(), QQuaternion(0.9999976, 0.00218166, 0.0, 0.0))
    self.assertAnswer(
        other.matrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.99999046,
            -0.0043633096,
            0.0,
            0.0,
            0.0043633096,
            0.99999046,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(other.rotationX(), 0.25)

  def test_set_rotation_y(self) -> None:
    """What 'setRotationY' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::setRotationY(float rotationY)
    one.setRotationY(1.5)
    self.assertAnswer(
        one.rotation(), QQuaternion(0.99991435, 0.0, 0.013089596, 0.0))
    self.assertAnswer(
        one.matrix(),
        QMatrix4x4(
            0.99965733,
            0.0,
            0.02617695,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            -0.02617695,
            0.0,
            0.99965733,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(one.rotationY(), 1.5)
    other.setRotationY(0.25)
    self.assertAnswer(
        other.rotation(), QQuaternion(0.9999976, 0.0, 0.00218166, 0.0))
    self.assertAnswer(
        other.matrix(),
        QMatrix4x4(
            0.99999046,
            0.0,
            0.0043633096,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            -0.0043633096,
            0.0,
            0.99999046,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(other.rotationY(), 0.25)

  def test_set_rotation_z(self) -> None:
    """What 'setRotationZ' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::setRotationZ(float rotationZ)
    one.setRotationZ(1.5)
    self.assertAnswer(
        one.rotation(), QQuaternion(0.99991435, 0.0, 0.0, 0.013089596))
    self.assertAnswer(
        one.matrix(),
        QMatrix4x4(
            0.99965733,
            -0.02617695,
            0.0,
            0.0,
            0.02617695,
            0.99965733,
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
    self.assertAnswer(one.rotationZ(), 1.5)
    other.setRotationZ(0.25)
    self.assertAnswer(
        other.rotation(), QQuaternion(0.9999976, 0.0, 0.0, 0.00218166))
    self.assertAnswer(
        other.matrix(),
        QMatrix4x4(
            0.99999046,
            -0.0043633096,
            0.0,
            0.0,
            0.0043633096,
            0.99999046,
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
    self.assertAnswer(other.rotationZ(), 0.25)

  def test_made(self) -> None:
    """What a new QTransform answers."""
    #  Qt3DCore::QTransform::QTransform(QNode *parent)
    parent = QNode()
    made = QTransform(parent)
    parent2 = QNode()
    made = QTransform(parent2)
    made = QTransform()

  def test_scale_changed(self) -> None:
    """What 'scaleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::scaleChanged(float scale)
    self.assertEmits(one.scaleChanged, (1.5,), (1.5,))
    self.assertEmits(other.scaleChanged, (0.25,), (0.25,))

  def test_scale3_dchanged(self) -> None:
    """What 'scale3DChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::scale3DChanged(const QVector3D &scale)
    self.assertEmits(
        one.scale3DChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.scale3DChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_rotation_changed(self) -> None:
    """What 'rotationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::rotationChanged(const QQuaternion
    #      &rotation)
    self.assertEmits(
        one.rotationChanged,
        (QQuaternion(0.5, 0.5, -0.5, 0.5),),
        (QQuaternion(0.5, 0.5, -0.5, 0.5),))
    self.assertEmits(
        other.rotationChanged,
        (QQuaternion(1.0, 0.25, 2.0, -0.75),),
        (QQuaternion(1.0, 0.25, 2.0, -0.75),))

  def test_translation_changed(self) -> None:
    """What 'translationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::translationChanged(const QVector3D
    #      &translation)
    self.assertEmits(
        one.translationChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.translationChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_matrix_changed(self) -> None:
    """What 'matrixChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::matrixChanged()
    self.assertEmits(one.matrixChanged, (), ())
    self.assertEmits(other.matrixChanged, (), ())

  def test_rotation_xchanged(self) -> None:
    """What 'rotationXChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::rotationXChanged(float rotationX)
    self.assertEmits(one.rotationXChanged, (1.5,), (1.5,))
    self.assertEmits(other.rotationXChanged, (0.25,), (0.25,))

  def test_rotation_ychanged(self) -> None:
    """What 'rotationYChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::rotationYChanged(float rotationY)
    self.assertEmits(one.rotationYChanged, (1.5,), (1.5,))
    self.assertEmits(other.rotationYChanged, (0.25,), (0.25,))

  def test_rotation_zchanged(self) -> None:
    """What 'rotationZChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::rotationZChanged(float rotationZ)
    self.assertEmits(one.rotationZChanged, (1.5,), (1.5,))
    self.assertEmits(other.rotationZChanged, (0.25,), (0.25,))

  def test_world_matrix_changed(self) -> None:
    """What 'worldMatrixChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QTransform::worldMatrixChanged(const QMatrix4x4
    #      &worldMatrix)
    self.assertEmits(
        one.worldMatrixChanged,
        (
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
                1.0),),
        (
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
                1.0),))
    self.assertEmits(
        other.worldMatrixChanged,
        (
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
                1.0),),
        (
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
                1.0),))
