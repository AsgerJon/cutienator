"""
TestQCamera asks each function of QCamera what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QEntity, QNode
from cutienator.Qt3DRender import QCamera, QCameraLens
from cutienator.QtGui import QGuiApplication, QMatrix4x4, QQuaternion
from cutienator.QtGui import QVector3D

from tests.charon_test import CharonTest


class TestQCamera(CharonTest):
  """The functions of QCamera."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCamera()
    self.other = QCamera()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QCamera::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCamera.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QCamera.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCamera.tr('Hello World'), 'Hello World')
    self.assertAnswer(QCamera.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QCamera::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_lens(self) -> None:
    """What 'lens' answers."""
    one, other = self.one, self.other
    #  QCameraLens *Qt3DRender::QCamera::lens() const
    self.assertIs(type(one.lens()), QCameraLens)
    self.assertIs(type(other.lens()), QCameraLens)

  def test_transform(self) -> None:
    """What 'transform' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QTransform *Qt3DRender::QCamera::transform() const
    self.assertIsNotNone(one.transform())
    self.assertIsNotNone(other.transform())

  def test_tilt_rotation(self) -> None:
    """What 'tiltRotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion Qt3DRender::QCamera::tiltRotation(float angle) const
    self.assertAnswer(
        one.tiltRotation(1.5),
        QQuaternion(0.99991435, 0.013089596, -0.0, -0.0))
    self.assertAnswer(
        other.tiltRotation(0.25),
        QQuaternion(0.9999976, 0.00218166, -0.0, -0.0))

  def test_pan_rotation(self) -> None:
    """What 'panRotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion Qt3DRender::QCamera::panRotation(float angle) const
    self.assertAnswer(
        one.panRotation(1.5), QQuaternion(0.99991435, 0.0, 0.013089596, 0.0))
    self.assertAnswer(
        other.panRotation(0.25),
        QQuaternion(0.9999976, 0.0, 0.00218166, 0.0))

  def test_roll_rotation(self) -> None:
    """What 'rollRotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion Qt3DRender::QCamera::rollRotation(float angle) const
    self.assertAnswer(
        one.rollRotation(1.5),
        QQuaternion(0.99991435, -0.0, -0.0, 0.013089596))
    self.assertAnswer(
        other.rollRotation(0.25),
        QQuaternion(0.9999976, -0.0, -0.0, 0.00218166))

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion Qt3DRender::QCamera::rotation(float angle, const QVector3D
    #      &axis) const
    self.assertAnswer(
        one.rotation(1.5, QVector3D(1.5, -2.0, 0.5)),
        QQuaternion(0.99991435, 0.007701243, -0.010268324, 0.002567081))
    self.assertAnswer(
        other.rotation(0.25, QVector3D(0.25, 3.0, 1.0)),
        QQuaternion(0.9999976, 0.0001719389, 0.0020632667, 0.0006877556))

  def test_near_plane(self) -> None:
    """What 'nearPlane' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCamera::nearPlane() const
    self.assertAnswer(one.nearPlane(), 0.10000000149011612)
    self.assertAnswer(other.nearPlane(), 0.10000000149011612)

  def test_far_plane(self) -> None:
    """What 'farPlane' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCamera::farPlane() const
    self.assertAnswer(one.farPlane(), 1024.0)
    self.assertAnswer(other.farPlane(), 1024.0)

  def test_field_of_view(self) -> None:
    """What 'fieldOfView' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCamera::fieldOfView() const
    self.assertAnswer(one.fieldOfView(), 25.0)
    self.assertAnswer(other.fieldOfView(), 25.0)

  def test_aspect_ratio(self) -> None:
    """What 'aspectRatio' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCamera::aspectRatio() const
    self.assertAnswer(one.aspectRatio(), 1.0)
    self.assertAnswer(other.aspectRatio(), 1.0)

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCamera::left() const
    self.assertAnswer(one.left(), -0.5)
    self.assertAnswer(other.left(), -0.5)

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCamera::right() const
    self.assertAnswer(one.right(), 0.5)
    self.assertAnswer(other.right(), 0.5)

  def test_bottom(self) -> None:
    """What 'bottom' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCamera::bottom() const
    self.assertAnswer(one.bottom(), -0.5)
    self.assertAnswer(other.bottom(), -0.5)

  def test_top(self) -> None:
    """What 'top' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCamera::top() const
    self.assertAnswer(one.top(), 0.5)
    self.assertAnswer(other.top(), 0.5)

  def test_projection_matrix(self) -> None:
    """What 'projectionMatrix' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 Qt3DRender::QCamera::projectionMatrix() const
    self.assertAnswer(
        one.projectionMatrix(),
        QMatrix4x4(
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0001953,
            -0.20001954,
            0.0,
            0.0,
            -1.0,
            0.0))
    self.assertAnswer(
        other.projectionMatrix(),
        QMatrix4x4(
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0001953,
            -0.20001954,
            0.0,
            0.0,
            -1.0,
            0.0))

  def test_exposure(self) -> None:
    """What 'exposure' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCamera::exposure() const
    self.assertAnswer(one.exposure(), 0.0)
    self.assertAnswer(other.exposure(), 0.0)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QCamera::position() const
    self.assertAnswer(one.position(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.position(), QVector3D(0.0, 0.0, 0.0))

  def test_up_vector(self) -> None:
    """What 'upVector' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QCamera::upVector() const
    self.assertAnswer(one.upVector(), QVector3D(0.0, 1.0, 0.0))
    self.assertAnswer(other.upVector(), QVector3D(0.0, 1.0, 0.0))

  def test_view_center(self) -> None:
    """What 'viewCenter' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QCamera::viewCenter() const
    self.assertAnswer(one.viewCenter(), QVector3D(0.0, 0.0, -100.0))
    self.assertAnswer(other.viewCenter(), QVector3D(0.0, 0.0, -100.0))

  def test_view_vector(self) -> None:
    """What 'viewVector' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QCamera::viewVector() const
    self.assertAnswer(one.viewVector(), QVector3D(0.0, 0.0, -100.0))
    self.assertAnswer(other.viewVector(), QVector3D(0.0, 0.0, -100.0))

  def test_view_matrix(self) -> None:
    """What 'viewMatrix' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 Qt3DRender::QCamera::viewMatrix() const
    self.assertAnswer(
        one.viewMatrix(),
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
        other.viewMatrix(),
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

  def test_set_near_plane(self) -> None:
    """What 'setNearPlane' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setNearPlane(float nearPlane)
    one.setNearPlane(1.5)
    self.assertAnswer(one.nearPlane(), 1.5)
    self.assertAnswer(
        one.projectionMatrix(),
        QMatrix4x4(
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.002934,
            -3.004401,
            0.0,
            0.0,
            -1.0,
            0.0))
    other.setNearPlane(0.25)
    self.assertAnswer(other.nearPlane(), 0.25)
    self.assertAnswer(
        other.projectionMatrix(),
        QMatrix4x4(
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0004884,
            -0.50012213,
            0.0,
            0.0,
            -1.0,
            0.0))

  def test_set_far_plane(self) -> None:
    """What 'setFarPlane' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setFarPlane(float farPlane)
    one.setFarPlane(1.5)
    self.assertAnswer(one.farPlane(), 1.5)
    self.assertAnswer(
        one.projectionMatrix(),
        QMatrix4x4(
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.1428572,
            -0.21428573,
            0.0,
            0.0,
            -1.0,
            0.0))
    other.setFarPlane(0.25)
    self.assertAnswer(other.farPlane(), 0.25)
    self.assertAnswer(
        other.projectionMatrix(),
        QMatrix4x4(
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            -2.3333333,
            -0.3333333,
            0.0,
            0.0,
            -1.0,
            0.0))

  def test_set_field_of_view(self) -> None:
    """What 'setFieldOfView' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setFieldOfView(float fieldOfView)
    one.setFieldOfView(1.5)
    self.assertAnswer(one.fieldOfView(), 1.5)
    self.assertAnswer(
        one.projectionMatrix(),
        QMatrix4x4(
            76.39001,
            0.0,
            0.0,
            0.0,
            0.0,
            76.39001,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0001953,
            -0.20001954,
            0.0,
            0.0,
            -1.0,
            0.0))
    other.setFieldOfView(0.25)
    self.assertAnswer(other.fieldOfView(), 0.25)
    self.assertAnswer(
        other.projectionMatrix(),
        QMatrix4x4(
            458.36548,
            0.0,
            0.0,
            0.0,
            0.0,
            458.36548,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0001953,
            -0.20001954,
            0.0,
            0.0,
            -1.0,
            0.0))

  def test_set_aspect_ratio(self) -> None:
    """What 'setAspectRatio' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setAspectRatio(float aspectRatio)
    one.setAspectRatio(1.5)
    self.assertAnswer(one.aspectRatio(), 1.5)
    self.assertAnswer(
        one.projectionMatrix(),
        QMatrix4x4(
            3.007139,
            0.0,
            0.0,
            0.0,
            0.0,
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0001953,
            -0.20001954,
            0.0,
            0.0,
            -1.0,
            0.0))
    other.setAspectRatio(0.25)
    self.assertAnswer(other.aspectRatio(), 0.25)
    self.assertAnswer(
        other.projectionMatrix(),
        QMatrix4x4(
            18.042833,
            0.0,
            0.0,
            0.0,
            0.0,
            4.5107083,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0001953,
            -0.20001954,
            0.0,
            0.0,
            -1.0,
            0.0))

  def test_set_left(self) -> None:
    """What 'setLeft' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setLeft(float left)
    one.setLeft(1.5)
    self.assertAnswer(one.left(), 1.5)
    other.setLeft(0.25)
    self.assertAnswer(other.left(), 0.25)

  def test_set_right(self) -> None:
    """What 'setRight' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setRight(float right)
    one.setRight(1.5)
    self.assertAnswer(one.right(), 1.5)
    other.setRight(0.25)
    self.assertAnswer(other.right(), 0.25)

  def test_set_bottom(self) -> None:
    """What 'setBottom' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setBottom(float bottom)
    one.setBottom(1.5)
    self.assertAnswer(one.bottom(), 1.5)
    other.setBottom(0.25)
    self.assertAnswer(other.bottom(), 0.25)

  def test_set_top(self) -> None:
    """What 'setTop' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setTop(float top)
    one.setTop(1.5)
    self.assertAnswer(one.top(), 1.5)
    other.setTop(0.25)
    self.assertAnswer(other.top(), 0.25)

  def test_set_projection_matrix(self) -> None:
    """What 'setProjectionMatrix' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setProjectionMatrix(const QMatrix4x4
    #      &projectionMatrix)
    one.setProjectionMatrix(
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
    self.assertAnswer(
        one.projectionMatrix(),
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
    other.setProjectionMatrix(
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
        other.projectionMatrix(),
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

  def test_set_exposure(self) -> None:
    """What 'setExposure' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setExposure(float exposure)
    one.setExposure(1.5)
    self.assertAnswer(one.exposure(), 1.5)
    other.setExposure(0.25)
    self.assertAnswer(other.exposure(), 0.25)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setPosition(const QVector3D &position)
    one.setPosition(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.viewVector(), QVector3D(-1.5, 2.0, -100.5))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.9998887,
            0.0,
            -0.014923711,
            -1.4923712,
            0.00029689743,
            0.99980223,
            0.019892128,
            1.989213,
            0.014920757,
            -0.019894343,
            0.9996908,
            -0.5620152,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setPosition(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.viewVector(), QVector3D(-0.25, -3.0, -101.0))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.999997,
            0.0,
            -0.00247524,
            -0.24752401,
            -7.348935e-05,
            0.9995593,
            -0.029689696,
            -2.9689696,
            0.0024741488,
            0.029689785,
            0.9995561,
            -1.089244,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_set_up_vector(self) -> None:
    """What 'setUpVector' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setUpVector(const QVector3D &upVector)
    one.setUpVector(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.upVector(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            -0.8,
            -0.6,
            0.0,
            0.0,
            0.6,
            -0.8,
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
    other.setUpVector(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.upVector(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.9965457,
            -0.083045475,
            0.0,
            0.0,
            0.083045475,
            0.9965457,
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

  def test_set_view_center(self) -> None:
    """What 'setViewCenter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::setViewCenter(const QVector3D &viewCenter)
    one.setViewCenter(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.viewCenter(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.viewVector(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            -0.3162278,
            0.0,
            0.9486833,
            0.0,
            0.7442084,
            0.6201737,
            0.2480695,
            0.0,
            -0.5883484,
            0.78446454,
            -0.19611613,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setViewCenter(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.viewCenter(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.viewVector(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            -0.9701425,
            0.0,
            0.24253562,
            0.0,
            -0.22937381,
            0.32494625,
            -0.91749525,
            0.0,
            -0.07881104,
            -0.9457325,
            -0.31524417,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_made(self) -> None:
    """What a new QCamera answers."""
    #  Qt3DRender::QCamera::QCamera(QNode *parent)
    parent = QNode()
    made = QCamera(parent)
    parent2 = QNode()
    made = QCamera(parent2)
    made = QCamera()

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::translate(const QVector3D &vLocal,
    #      CameraTranslationOption option)
    one.translate(
        QVector3D(1.5, -2.0, 0.5),
        QCamera.CameraTranslationOption.DontTranslateViewCenter)
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, -0.5))
    self.assertAnswer(
        one.upVector(), QVector3D(0.00030289261, 0.9997981, 0.020091878))
    self.assertAnswer(one.viewVector(), QVector3D(-1.5, 2.0, -99.5))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.9998863,
            2.910383e-11,
            -0.015073663,
            -1.5073663,
            0.00030289256,
            0.9997979,
            0.020091875,
            2.0091875,
            0.015070619,
            -0.02009416,
            0.9996844,
            0.43704796,
            0.0,
            0.0,
            0.0,
            1.0))
    other.translate(
        QVector3D(0.25, 3.0, 1.0),
        QCamera.CameraTranslationOption.DontTranslateViewCenter)
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, -1.0))
    self.assertAnswer(
        other.upVector(), QVector3D(-7.64872e-05, 0.99954116, -0.030288931))
    self.assertAnswer(other.viewVector(), QVector3D(-0.25, -3.0, -99.0))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.9999967,
            0.0,
            -0.0025252441,
            -0.25252444,
            -7.648719e-05,
            0.999541,
            -0.03028893,
            -3.0288928,
            0.0025240856,
            0.030289028,
            0.9995379,
            0.9080398,
            0.0,
            0.0,
            0.0,
            1.0))
    one.translate(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one.position(), QVector3D(2.9916883, -3.9895492, -1.0626364))
    self.assertAnswer(
        one.viewCenter(), QVector3D(1.4916884, -1.9895492, -100.56264))
    self.assertAnswer(one.viewVector(), QVector3D(-1.4999999, 2.0, -99.5))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.9998863,
            2.910383e-11,
            -0.015073662,
            -3.007366,
            0.00030289253,
            0.9997979,
            0.020091875,
            4.0091867,
            0.015070618,
            -0.02009416,
            0.9996844,
            0.93704784,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_translate_world(self) -> None:
    """What 'translateWorld' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::translateWorld(const QVector3D &vWorld,
    #      CameraTranslationOption option)
    one.translateWorld(
        QVector3D(1.5, -2.0, 0.5),
        QCamera.CameraTranslationOption.DontTranslateViewCenter)
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.viewVector(), QVector3D(-1.5, 2.0, -100.5))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.9998887,
            0.0,
            -0.014923711,
            -1.4923712,
            0.00029689743,
            0.99980223,
            0.019892128,
            1.989213,
            0.014920757,
            -0.019894343,
            0.9996908,
            -0.5620152,
            0.0,
            0.0,
            0.0,
            1.0))
    other.translateWorld(
        QVector3D(0.25, 3.0, 1.0),
        QCamera.CameraTranslationOption.DontTranslateViewCenter)
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.viewVector(), QVector3D(-0.25, -3.0, -101.0))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.999997,
            0.0,
            -0.00247524,
            -0.24752401,
            -7.348935e-05,
            0.9995593,
            -0.029689696,
            -2.9689696,
            0.0024741488,
            0.029689785,
            0.9995561,
            -1.089244,
            0.0,
            0.0,
            0.0,
            1.0))
    one.translateWorld(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.position(), QVector3D(3.0, -4.0, 1.0))
    self.assertAnswer(one.viewCenter(), QVector3D(1.5, -2.0, -99.5))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.9998887,
            0.0,
            -0.014923711,
            -2.9847424,
            0.00029689743,
            0.99980223,
            0.019892128,
            3.978426,
            0.014920757,
            -0.019894343,
            0.9996908,
            -1.1240304,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_tilt(self) -> None:
    """What 'tilt' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::tilt(float angle)
    one.tilt(1.5)
    self.assertAnswer(
        one.upVector(), QVector3D(-1.6880222e-08, 0.9996574, 0.026177049))
    self.assertAnswer(one.viewCenter(), QVector3D(0.0, 2.6176953, -99.96574))
    self.assertAnswer(one.viewVector(), QVector3D(0.0, 2.6176953, -99.96574))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            1.0,
            1.6874436e-08,
            4.4187276e-10,
            0.0,
            -1.688022e-08,
            0.9996573,
            0.026176952,
            0.0,
            0.0,
            -0.026176952,
            0.9996573,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.tilt(0.25)
    self.assertAnswer(
        other.upVector(), QVector3D(4.3655746e-09, 0.99999046, 0.0043632984))
    self.assertAnswer(
        other.viewCenter(), QVector3D(0.0, 0.43633512, -99.999054))
    self.assertAnswer(
        other.viewVector(), QVector3D(0.0, 0.43633512, -99.999054))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.99999994,
            -4.365533e-09,
            -1.9048534e-11,
            0.0,
            4.365574e-09,
            0.9999904,
            0.0043633506,
            0.0,
            0.0,
            -0.004363351,
            0.99999046,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_pan(self) -> None:
    """What 'pan' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::pan(float angle)
    one.pan(1.5)
    self.assertAnswer(
        one.viewCenter(), QVector3D(2.6176953, 9.313226e-09, -99.96573))
    self.assertAnswer(
        one.viewVector(), QVector3D(2.6176953, 9.313226e-09, -99.96573))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.9996573,
            0.0,
            0.026176954,
            0.0,
            -2.4379188e-12,
            0.9999999,
            9.310034e-11,
            0.0,
            -0.026176954,
            -9.313226e-11,
            0.9996573,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.pan(0.25)
    self.assertAnswer(
        other.viewCenter(), QVector3D(0.43633127, -7.6220313e-06, -99.99905))
    self.assertAnswer(
        other.viewVector(), QVector3D(0.43633127, -7.6220313e-06, -99.99905))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.99999046,
            0.0,
            0.004363313,
            0.0,
            3.3257305e-10,
            0.99999994,
            -7.6219585e-08,
            0.0,
            -0.004363313,
            7.622031e-08,
            0.99999046,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void Qt3DRender::QCamera::pan(float angle, const QVector3D &axis)
    one.pan(1.5, QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one.upVector(), QVector3D(0.004975515, 0.9998683, -0.015453815))
    self.assertAnswer(
        one.viewCenter(), QVector3D(0.56037354, -1.5481718, -99.98644))
    self.assertAnswer(
        one.viewVector(), QVector3D(0.56037354, -1.5481718, -99.98644))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.99997205,
            -0.0048882416,
            0.0056800274,
            0.0,
            0.004975516,
            0.9998684,
            -0.015453894,
            0.0,
            -0.005603736,
            0.015481719,
            0.9998645,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.pan(0.25, QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other.upVector(),
        QVector3D(0.0013762092, 0.99999887, -0.00034099817))
    self.assertAnswer(
        other.viewCenter(), QVector3D(0.84895205, -0.03527906, -99.99638))
    self.assertAnswer(
        other.viewVector(), QVector3D(0.84895205, -0.03527906, -99.99638))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.9999629,
            -0.0013732647,
            0.008489997,
            0.0,
            0.0013762105,
            0.9999989,
            -0.00034111922,
            0.0,
            -0.008489521,
            0.00035279064,
            0.99996394,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_roll(self) -> None:
    """What 'roll' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::roll(float angle)
    one.roll(1.5)
    self.assertAnswer(one.upVector(), QVector3D(0.02617694, 0.99965733, 0.0))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.99965733,
            -0.02617694,
            0.0,
            0.0,
            0.02617694,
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
    other.roll(0.25)
    self.assertAnswer(
        other.upVector(), QVector3D(0.004363304, 0.99999046, 0.0))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.99999046,
            -0.004363304,
            0.0,
            0.0,
            0.004363304,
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

  def test_tilt_about_view_center(self) -> None:
    """What 'tiltAboutViewCenter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::tiltAboutViewCenter(float angle)
    one.tiltAboutViewCenter(1.5)
    self.assertAnswer(one.position(), QVector3D(0.0, 2.6176953, -0.03426361))
    self.assertAnswer(
        one.upVector(), QVector3D(-1.6880222e-08, 0.9996574, -0.02617693))
    self.assertAnswer(
        one.viewVector(), QVector3D(0.0, -2.6176953, -99.96574))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            1.0,
            1.6874436e-08,
            -4.4187276e-10,
            -4.4187274e-08,
            -1.688022e-08,
            0.9996573,
            -0.026176952,
            -2.617695,
            0.0,
            0.026176952,
            0.9996573,
            -0.03427142,
            0.0,
            0.0,
            0.0,
            1.0))
    other.tiltAboutViewCenter(0.25)
    self.assertAnswer(
        other.position(), QVector3D(0.0, 0.4363275, -0.0009536743))
    self.assertAnswer(
        other.upVector(),
        QVector3D(4.3655746e-09, 0.99999046, -0.0043632984))
    self.assertAnswer(
        other.viewVector(), QVector3D(0.0, -0.4363275, -99.99905))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.99999994,
            -4.365533e-09,
            1.90482e-11,
            1.90482e-09,
            4.365574e-09,
            0.9999904,
            -0.004363274,
            -0.4363275,
            0.0,
            0.0043632747,
            0.99999046,
            -0.0009501515,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_pan_about_view_center(self) -> None:
    """What 'panAboutViewCenter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::panAboutViewCenter(float angle)
    one.panAboutViewCenter(1.5)
    self.assertAnswer(
        one.position(), QVector3D(2.6176953, -9.313226e-09, -0.03427124))
    self.assertAnswer(
        one.viewVector(), QVector3D(-2.6176953, 9.313226e-09, -99.96573))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.9996573,
            0.0,
            -0.026176954,
            -2.6176953,
            2.4379188e-12,
            0.9999999,
            9.310034e-11,
            9.310034e-09,
            0.026176954,
            -9.313226e-11,
            0.9996573,
            -0.034263793,
            0.0,
            0.0,
            0.0,
            1.0))
    other.panAboutViewCenter(0.25)
    self.assertAnswer(
        other.position(),
        QVector3D(0.43633127, 7.6220313e-06, -0.0009536743))
    self.assertAnswer(
        other.viewVector(),
        QVector3D(-0.43633127, -7.6220313e-06, -99.99905))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.99999046,
            0.0,
            -0.004363313,
            -0.43633127,
            -3.3257305e-10,
            0.99999994,
            -7.6219585e-08,
            -7.6219585e-06,
            0.004363313,
            7.622031e-08,
            0.99999046,
            -0.00095018465,
            0.0,
            0.0,
            0.0,
            1.0))
    #  void Qt3DRender::QCamera::panAboutViewCenter(float angle, const
    #      QVector3D &axis)
    one.panAboutViewCenter(1.5, QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one.position(), QVector3D(0.56827945, -1.5318316, -0.01335907))
    self.assertAnswer(
        one.upVector(), QVector3D(-0.0052918526, 0.9998682, 0.015348434))
    self.assertAnswer(
        one.viewVector(), QVector3D(-0.56827945, 1.5318316, -99.98664))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.99996984,
            0.0053783683,
            -0.0056009837,
            -0.56009835,
            -0.0052918526,
            0.99986815,
            0.01534842,
            1.534842,
            0.005682795,
            -0.015318317,
            0.9998665,
            -0.013337211,
            0.0,
            0.0,
            0.0,
            1.0))
    other.panAboutViewCenter(0.25, QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other.position(), QVector3D(0.8490007, -0.033493277, -0.003616333))
    self.assertAnswer(
        other.upVector(), QVector3D(-0.0013747698, 0.999999, 0.0003466606))
    self.assertAnswer(
        other.viewVector(), QVector3D(-0.8490007, 0.033493277, -99.99638))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.99996305,
            0.0013776633,
            -0.008489539,
            -0.8489539,
            -0.0013747702,
            0.99999905,
            0.00034661678,
            0.034661677,
            0.008490007,
            -0.0003349328,
            0.99996394,
            -0.0036030374,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_roll_about_view_center(self) -> None:
    """What 'rollAboutViewCenter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::rollAboutViewCenter(float angle)
    one.rollAboutViewCenter(1.5)
    self.assertAnswer(
        one.upVector(), QVector3D(-0.02617694, 0.99965733, 0.0))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.99965733,
            0.02617694,
            0.0,
            0.0,
            -0.02617694,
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
    other.rollAboutViewCenter(0.25)
    self.assertAnswer(
        other.upVector(), QVector3D(-0.004363304, 0.99999046, 0.0))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            0.99999046,
            0.004363304,
            0.0,
            0.0,
            -0.004363304,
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

  def test_rotate(self) -> None:
    """What 'rotate' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::rotate(const QQuaternion &q)
    one.rotate(QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(one.upVector(), QVector3D(-1.0, 0.0, 0.0))
    self.assertAnswer(one.viewCenter(), QVector3D(0.0, 100.0, 0.0))
    self.assertAnswer(one.viewVector(), QVector3D(0.0, 100.0, 0.0))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.0,
            0.0,
            1.0,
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
            0.0,
            1.0))
    other.rotate(QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(other.upVector(), QVector3D(2.5, 4.375, -2.5))
    self.assertAnswer(other.viewCenter(), QVector3D(-362.5, 350.0, 250.0))
    self.assertAnswer(other.viewVector(), QVector3D(-362.5, 350.0, 250.0))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            -0.62222224,
            -0.08888889,
            -0.7777778,
            0.0,
            0.44444448,
            0.7777778,
            -0.44444448,
            0.0,
            0.64444447,
            -0.62222224,
            -0.44444445,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_rotate_about_view_center(self) -> None:
    """What 'rotateAboutViewCenter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::rotateAboutViewCenter(const QQuaternion &q)
    one.rotateAboutViewCenter(QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(one.position(), QVector3D(0.0, -100.0, -100.0))
    self.assertAnswer(one.upVector(), QVector3D(-1.0, 0.0, 0.0))
    self.assertAnswer(one.viewVector(), QVector3D(0.0, 100.0, 0.0))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            0.0,
            0.0,
            1.0,
            100.0,
            -1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            -1.0,
            0.0,
            -100.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.rotateAboutViewCenter(QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(other.position(), QVector3D(362.5, -350.0, -350.0))
    self.assertAnswer(other.upVector(), QVector3D(2.5, 4.375, -2.5))
    self.assertAnswer(other.viewVector(), QVector3D(-362.5, 350.0, 250.0))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            -0.62222224,
            -0.08888889,
            -0.7777778,
            -77.77779,
            0.44444448,
            0.7777778,
            -0.44444448,
            -44.444473,
            0.64444447,
            -0.62222224,
            -0.44444445,
            -606.94446,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_view_all(self) -> None:
    """What 'viewAll' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::viewAll()
    one.viewAll()
    other.viewAll()

  def test_view_sphere(self) -> None:
    """What 'viewSphere' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::viewSphere(const QVector3D &center, float
    #      radius)
    one.viewSphere(QVector3D(1.5, -2.0, 0.5), 1.5)
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, 7.776856))
    self.assertAnswer(one.viewCenter(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.viewVector(), QVector3D(0.0, 0.0, -7.276856))
    self.assertAnswer(
        one.viewMatrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            -1.5,
            0.0,
            1.0,
            0.0,
            2.0,
            0.0,
            0.0,
            1.0,
            -7.776856,
            0.0,
            0.0,
            0.0,
            1.0))
    other.viewSphere(QVector3D(0.25, 3.0, 1.0), 0.25)
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, 2.2128093))
    self.assertAnswer(other.viewCenter(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.viewVector(), QVector3D(0.0, 0.0, -1.2128093))
    self.assertAnswer(
        other.viewMatrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            -0.25,
            0.0,
            1.0,
            0.0,
            -3.0,
            0.0,
            0.0,
            1.0,
            -2.2128093,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_view_entity(self) -> None:
    """What 'viewEntity' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::viewEntity(Qt3DCore::QEntity *entity)
    entity = QEntity()
    one.viewEntity(entity)
    entity2 = QEntity()
    other.viewEntity(entity2)

  def test_near_plane_changed(self) -> None:
    """What 'nearPlaneChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::nearPlaneChanged(float nearPlane)
    self.assertEmits(one.nearPlaneChanged, (1.5,), (1.5,))
    self.assertEmits(other.nearPlaneChanged, (0.25,), (0.25,))

  def test_far_plane_changed(self) -> None:
    """What 'farPlaneChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::farPlaneChanged(float farPlane)
    self.assertEmits(one.farPlaneChanged, (1.5,), (1.5,))
    self.assertEmits(other.farPlaneChanged, (0.25,), (0.25,))

  def test_field_of_view_changed(self) -> None:
    """What 'fieldOfViewChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::fieldOfViewChanged(float fieldOfView)
    self.assertEmits(one.fieldOfViewChanged, (1.5,), (1.5,))
    self.assertEmits(other.fieldOfViewChanged, (0.25,), (0.25,))

  def test_aspect_ratio_changed(self) -> None:
    """What 'aspectRatioChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::aspectRatioChanged(float aspectRatio)
    self.assertEmits(one.aspectRatioChanged, (1.5,), (1.5,))
    self.assertEmits(other.aspectRatioChanged, (0.25,), (0.25,))

  def test_left_changed(self) -> None:
    """What 'leftChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::leftChanged(float left)
    self.assertEmits(one.leftChanged, (1.5,), (1.5,))
    self.assertEmits(other.leftChanged, (0.25,), (0.25,))

  def test_right_changed(self) -> None:
    """What 'rightChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::rightChanged(float right)
    self.assertEmits(one.rightChanged, (1.5,), (1.5,))
    self.assertEmits(other.rightChanged, (0.25,), (0.25,))

  def test_bottom_changed(self) -> None:
    """What 'bottomChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::bottomChanged(float bottom)
    self.assertEmits(one.bottomChanged, (1.5,), (1.5,))
    self.assertEmits(other.bottomChanged, (0.25,), (0.25,))

  def test_top_changed(self) -> None:
    """What 'topChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::topChanged(float top)
    self.assertEmits(one.topChanged, (1.5,), (1.5,))
    self.assertEmits(other.topChanged, (0.25,), (0.25,))

  def test_projection_matrix_changed(self) -> None:
    """What 'projectionMatrixChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::projectionMatrixChanged(const QMatrix4x4
    #      &projectionMatrix)
    self.assertEmits(
        one.projectionMatrixChanged,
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
        other.projectionMatrixChanged,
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

  def test_exposure_changed(self) -> None:
    """What 'exposureChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::exposureChanged(float exposure)
    self.assertEmits(one.exposureChanged, (1.5,), (1.5,))
    self.assertEmits(other.exposureChanged, (0.25,), (0.25,))

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::positionChanged(const QVector3D &position)
    self.assertEmits(
        one.positionChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.positionChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_up_vector_changed(self) -> None:
    """What 'upVectorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::upVectorChanged(const QVector3D &upVector)
    self.assertEmits(
        one.upVectorChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.upVectorChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_view_center_changed(self) -> None:
    """What 'viewCenterChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::viewCenterChanged(const QVector3D
    #      &viewCenter)
    self.assertEmits(
        one.viewCenterChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.viewCenterChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_view_vector_changed(self) -> None:
    """What 'viewVectorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::viewVectorChanged(const QVector3D
    #      &viewVector)
    self.assertEmits(
        one.viewVectorChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.viewVectorChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_view_matrix_changed(self) -> None:
    """What 'viewMatrixChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCamera::viewMatrixChanged()
    self.assertEmits(one.viewMatrixChanged, (), ())
    self.assertEmits(other.viewMatrixChanged, (), ())
