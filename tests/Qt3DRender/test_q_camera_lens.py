"""
TestQCameraLens asks each function of QCameraLens what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode, QNodeId
from cutienator.Qt3DRender import QCameraLens
from cutienator.QtGui import QGuiApplication, QMatrix4x4, QVector3D

from tests.charon_test import CharonTest


class TestQCameraLens(CharonTest):
  """The functions of QCameraLens."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCameraLens()
    self.other = QCameraLens()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QCameraLens::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QCameraLens.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QCameraLens.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCameraLens.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCameraLens.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QCameraLens::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_projection_type(self) -> None:
    """What 'projectionType' answers."""
    one, other = self.one, self.other
    #  ProjectionType Qt3DRender::QCameraLens::projectionType() const
    self.assertAnswer(
        one.projectionType(),
        QCameraLens.ProjectionType.PerspectiveProjection)
    self.assertAnswer(
        other.projectionType(),
        QCameraLens.ProjectionType.PerspectiveProjection)

  def test_near_plane(self) -> None:
    """What 'nearPlane' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCameraLens::nearPlane() const
    self.assertAnswer(one.nearPlane(), 0.10000000149011612)
    self.assertAnswer(other.nearPlane(), 0.10000000149011612)

  def test_far_plane(self) -> None:
    """What 'farPlane' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCameraLens::farPlane() const
    self.assertAnswer(one.farPlane(), 1024.0)
    self.assertAnswer(other.farPlane(), 1024.0)

  def test_field_of_view(self) -> None:
    """What 'fieldOfView' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCameraLens::fieldOfView() const
    self.assertAnswer(one.fieldOfView(), 25.0)
    self.assertAnswer(other.fieldOfView(), 25.0)

  def test_aspect_ratio(self) -> None:
    """What 'aspectRatio' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCameraLens::aspectRatio() const
    self.assertAnswer(one.aspectRatio(), 1.0)
    self.assertAnswer(other.aspectRatio(), 1.0)

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCameraLens::left() const
    self.assertAnswer(one.left(), -0.5)
    self.assertAnswer(other.left(), -0.5)

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCameraLens::right() const
    self.assertAnswer(one.right(), 0.5)
    self.assertAnswer(other.right(), 0.5)

  def test_bottom(self) -> None:
    """What 'bottom' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCameraLens::bottom() const
    self.assertAnswer(one.bottom(), -0.5)
    self.assertAnswer(other.bottom(), -0.5)

  def test_top(self) -> None:
    """What 'top' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QCameraLens::top() const
    self.assertAnswer(one.top(), 0.5)
    self.assertAnswer(other.top(), 0.5)

  def test_projection_matrix(self) -> None:
    """What 'projectionMatrix' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 Qt3DRender::QCameraLens::projectionMatrix() const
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
    #  float Qt3DRender::QCameraLens::exposure() const
    self.assertAnswer(one.exposure(), 0.0)
    self.assertAnswer(other.exposure(), 0.0)

  def test_set_orthographic_projection(self) -> None:
    """What 'setOrthographicProjection' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::setOrthographicProjection(float left,
    #      float right, float bottom, float top, float nearPlane, float
    #      farPlane)
    one.setOrthographicProjection(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(
        one.projectionType(),
        QCameraLens.ProjectionType.OrthographicProjection)
    self.assertAnswer(one.nearPlane(), 1.5)
    self.assertAnswer(one.farPlane(), 0.25)
    self.assertAnswer(one.left(), 1.5)
    self.assertAnswer(one.right(), 0.25)
    self.assertAnswer(one.bottom(), 3.0)
    self.assertAnswer(one.top(), -2.5)
    self.assertAnswer(
        one.projectionMatrix(),
        QMatrix4x4(
            -1.6,
            0.0,
            0.0,
            1.4,
            0.0,
            -0.36363637,
            0.0,
            0.09090909,
            0.0,
            0.0,
            1.6,
            1.4,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setOrthographicProjection(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(
        other.projectionType(),
        QCameraLens.ProjectionType.OrthographicProjection)
    self.assertAnswer(other.nearPlane(), 0.25)
    self.assertAnswer(other.farPlane(), 3.0)
    self.assertAnswer(other.left(), 0.25)
    self.assertAnswer(other.right(), 3.0)
    self.assertAnswer(other.bottom(), -2.5)
    self.assertAnswer(other.top(), 1.5)
    self.assertAnswer(
        other.projectionMatrix(),
        QMatrix4x4(
            0.72727275,
            0.0,
            0.0,
            -1.1818181,
            0.0,
            0.5,
            0.0,
            0.25,
            0.0,
            0.0,
            -0.72727275,
            -1.1818181,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_set_frustum_projection(self) -> None:
    """What 'setFrustumProjection' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::setFrustumProjection(float left, float
    #      right, float bottom, float top, float nearPlane, float farPlane)
    one.setFrustumProjection(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(
        one.projectionType(), QCameraLens.ProjectionType.FrustumProjection)
    self.assertAnswer(one.nearPlane(), 1.5)
    self.assertAnswer(one.farPlane(), 0.25)
    self.assertAnswer(one.left(), 1.5)
    self.assertAnswer(one.right(), 0.25)
    self.assertAnswer(one.bottom(), 3.0)
    self.assertAnswer(one.top(), -2.5)
    self.assertAnswer(
        one.projectionMatrix(),
        QMatrix4x4(
            -2.4,
            0.0,
            -1.4,
            0.0,
            0.0,
            -0.54545456,
            -0.09090909,
            0.0,
            0.0,
            0.0,
            1.4,
            0.6,
            0.0,
            0.0,
            -1.0,
            0.0))
    other.setFrustumProjection(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(
        other.projectionType(), QCameraLens.ProjectionType.FrustumProjection)
    self.assertAnswer(other.nearPlane(), 0.25)
    self.assertAnswer(other.farPlane(), 3.0)
    self.assertAnswer(other.left(), 0.25)
    self.assertAnswer(other.right(), 3.0)
    self.assertAnswer(other.bottom(), -2.5)
    self.assertAnswer(other.top(), 1.5)
    self.assertAnswer(
        other.projectionMatrix(),
        QMatrix4x4(
            0.18181819,
            0.0,
            1.1818181,
            0.0,
            0.0,
            0.125,
            -0.25,
            0.0,
            0.0,
            0.0,
            -1.1818181,
            -0.54545456,
            0.0,
            0.0,
            -1.0,
            0.0))

  def test_set_perspective_projection(self) -> None:
    """What 'setPerspectiveProjection' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::setPerspectiveProjection(float
    #      fieldOfView, float aspect, float nearPlane, float farPlane)
    one.setPerspectiveProjection(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.nearPlane(), 3.0)
    self.assertAnswer(one.farPlane(), -2.5)
    self.assertAnswer(one.fieldOfView(), 1.5)
    self.assertAnswer(one.aspectRatio(), 0.25)
    self.assertAnswer(
        one.projectionMatrix(),
        QMatrix4x4(
            305.56003,
            0.0,
            0.0,
            0.0,
            0.0,
            76.39001,
            0.0,
            0.0,
            0.0,
            0.0,
            0.09090909,
            -2.7272727,
            0.0,
            0.0,
            -1.0,
            0.0))
    other.setPerspectiveProjection(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.nearPlane(), -2.5)
    self.assertAnswer(other.farPlane(), 1.5)
    self.assertAnswer(other.fieldOfView(), 0.25)
    self.assertAnswer(other.aspectRatio(), 3.0)
    self.assertAnswer(
        other.projectionMatrix(),
        QMatrix4x4(
            152.7885,
            0.0,
            0.0,
            0.0,
            0.0,
            458.36548,
            0.0,
            0.0,
            0.0,
            0.0,
            0.25,
            1.875,
            0.0,
            0.0,
            -1.0,
            0.0))

  def test_set_projection_type(self) -> None:
    """What 'setProjectionType' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::setProjectionType(ProjectionType
    #      projectionType)
    one.setProjectionType(QCameraLens.ProjectionType.PerspectiveProjection)
    other.setProjectionType(QCameraLens.ProjectionType.CustomProjection)
    self.assertAnswer(
        other.projectionType(), QCameraLens.ProjectionType.CustomProjection)

  def test_set_near_plane(self) -> None:
    """What 'setNearPlane' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::setNearPlane(float nearPlane)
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
    #  void Qt3DRender::QCameraLens::setFarPlane(float farPlane)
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
    #  void Qt3DRender::QCameraLens::setFieldOfView(float fieldOfView)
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
    #  void Qt3DRender::QCameraLens::setAspectRatio(float aspectRatio)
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
    #  void Qt3DRender::QCameraLens::setLeft(float left)
    one.setLeft(1.5)
    self.assertAnswer(one.left(), 1.5)
    other.setLeft(0.25)
    self.assertAnswer(other.left(), 0.25)

  def test_set_right(self) -> None:
    """What 'setRight' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::setRight(float right)
    one.setRight(1.5)
    self.assertAnswer(one.right(), 1.5)
    other.setRight(0.25)
    self.assertAnswer(other.right(), 0.25)

  def test_set_bottom(self) -> None:
    """What 'setBottom' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::setBottom(float bottom)
    one.setBottom(1.5)
    self.assertAnswer(one.bottom(), 1.5)
    other.setBottom(0.25)
    self.assertAnswer(other.bottom(), 0.25)

  def test_set_top(self) -> None:
    """What 'setTop' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::setTop(float top)
    one.setTop(1.5)
    self.assertAnswer(one.top(), 1.5)
    other.setTop(0.25)
    self.assertAnswer(other.top(), 0.25)

  def test_set_projection_matrix(self) -> None:
    """What 'setProjectionMatrix' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::setProjectionMatrix(const QMatrix4x4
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
        one.projectionType(), QCameraLens.ProjectionType.CustomProjection)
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
        other.projectionType(), QCameraLens.ProjectionType.CustomProjection)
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
    #  void Qt3DRender::QCameraLens::setExposure(float exposure)
    one.setExposure(1.5)
    self.assertAnswer(one.exposure(), 1.5)
    other.setExposure(0.25)
    self.assertAnswer(other.exposure(), 0.25)

  def test_made(self) -> None:
    """What a new QCameraLens answers."""
    #  Qt3DRender::QCameraLens::QCameraLens(QNode *parent)
    parent = QNode()
    made = QCameraLens(parent)
    parent2 = QNode()
    made = QCameraLens(parent2)
    made = QCameraLens()

  def test_view_all(self) -> None:
    """What 'viewAll' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::viewAll(Qt3DCore::QNodeId cameraId)
    one.viewAll(QNodeId())
    other.viewAll(QNodeId())

  def test_view_entity(self) -> None:
    """What 'viewEntity' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::viewEntity(Qt3DCore::QNodeId entityId,
    #      Qt3DCore::QNodeId cameraId)
    one.viewEntity(QNodeId(), QNodeId())
    other.viewEntity(QNodeId(), QNodeId())

  def test_near_plane_changed(self) -> None:
    """What 'nearPlaneChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::nearPlaneChanged(float nearPlane)
    self.assertEmits(one.nearPlaneChanged, (1.5,), (1.5,))
    self.assertEmits(other.nearPlaneChanged, (0.25,), (0.25,))

  def test_far_plane_changed(self) -> None:
    """What 'farPlaneChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::farPlaneChanged(float farPlane)
    self.assertEmits(one.farPlaneChanged, (1.5,), (1.5,))
    self.assertEmits(other.farPlaneChanged, (0.25,), (0.25,))

  def test_field_of_view_changed(self) -> None:
    """What 'fieldOfViewChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::fieldOfViewChanged(float fieldOfView)
    self.assertEmits(one.fieldOfViewChanged, (1.5,), (1.5,))
    self.assertEmits(other.fieldOfViewChanged, (0.25,), (0.25,))

  def test_aspect_ratio_changed(self) -> None:
    """What 'aspectRatioChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::aspectRatioChanged(float aspectRatio)
    self.assertEmits(one.aspectRatioChanged, (1.5,), (1.5,))
    self.assertEmits(other.aspectRatioChanged, (0.25,), (0.25,))

  def test_left_changed(self) -> None:
    """What 'leftChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::leftChanged(float left)
    self.assertEmits(one.leftChanged, (1.5,), (1.5,))
    self.assertEmits(other.leftChanged, (0.25,), (0.25,))

  def test_right_changed(self) -> None:
    """What 'rightChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::rightChanged(float right)
    self.assertEmits(one.rightChanged, (1.5,), (1.5,))
    self.assertEmits(other.rightChanged, (0.25,), (0.25,))

  def test_bottom_changed(self) -> None:
    """What 'bottomChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::bottomChanged(float bottom)
    self.assertEmits(one.bottomChanged, (1.5,), (1.5,))
    self.assertEmits(other.bottomChanged, (0.25,), (0.25,))

  def test_top_changed(self) -> None:
    """What 'topChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::topChanged(float top)
    self.assertEmits(one.topChanged, (1.5,), (1.5,))
    self.assertEmits(other.topChanged, (0.25,), (0.25,))

  def test_projection_matrix_changed(self) -> None:
    """What 'projectionMatrixChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::projectionMatrixChanged(const QMatrix4x4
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
    #  void Qt3DRender::QCameraLens::exposureChanged(float exposure)
    self.assertEmits(one.exposureChanged, (1.5,), (1.5,))
    self.assertEmits(other.exposureChanged, (0.25,), (0.25,))

  def test_view_sphere(self) -> None:
    """What 'viewSphere' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCameraLens::viewSphere(const QVector3D &center,
    #      float radius)
    self.assertEmits(
        one.viewSphere,
        (QVector3D(1.5, -2.0, 0.5), 1.5),
        (QVector3D(1.5, -2.0, 0.5), 1.5))
    self.assertEmits(
        other.viewSphere,
        (QVector3D(0.25, 3.0, 1.0), 0.25),
        (QVector3D(0.25, 3.0, 1.0), 0.25))
