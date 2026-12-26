"""
TestQ3DCamera asks each function of Q3DCamera what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDataVisualization import Q3DCamera
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQ3DCamera(CharonTest):
  """The functions of Q3DCamera."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Q3DCamera()
    self.other = Q3DCamera()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Q3DCamera::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        Q3DCamera.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(Q3DCamera.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Q3DCamera.tr('Hello World'), 'Hello World')
    self.assertAnswer(Q3DCamera.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Q3DCamera::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_x_rotation(self) -> None:
    """What 'xRotation' answers."""
    one, other = self.one, self.other
    #  float Q3DCamera::xRotation() const
    self.assertAnswer(one.xRotation(), 0.0)
    self.assertAnswer(other.xRotation(), 0.0)

  def test_y_rotation(self) -> None:
    """What 'yRotation' answers."""
    one, other = self.one, self.other
    #  float Q3DCamera::yRotation() const
    self.assertAnswer(one.yRotation(), 0.0)
    self.assertAnswer(other.yRotation(), 0.0)

  def test_wrap_xrotation(self) -> None:
    """What 'wrapXRotation' answers."""
    one, other = self.one, self.other
    #  bool Q3DCamera::wrapXRotation() const
    self.assertAnswer(one.wrapXRotation(), True)
    self.assertAnswer(other.wrapXRotation(), True)

  def test_wrap_yrotation(self) -> None:
    """What 'wrapYRotation' answers."""
    one, other = self.one, self.other
    #  bool Q3DCamera::wrapYRotation() const
    self.assertAnswer(one.wrapYRotation(), False)
    self.assertAnswer(other.wrapYRotation(), False)

  def test_camera_preset(self) -> None:
    """What 'cameraPreset' answers."""
    one, other = self.one, self.other
    #  CameraPreset Q3DCamera::cameraPreset() const
    self.assertAnswer(
        one.cameraPreset(), Q3DCamera.CameraPreset.CameraPresetNone)
    self.assertAnswer(
        other.cameraPreset(), Q3DCamera.CameraPreset.CameraPresetNone)

  def test_zoom_level(self) -> None:
    """What 'zoomLevel' answers."""
    one, other = self.one, self.other
    #  float Q3DCamera::zoomLevel() const
    self.assertAnswer(one.zoomLevel(), 100.0)
    self.assertAnswer(other.zoomLevel(), 100.0)

  def test_min_zoom_level(self) -> None:
    """What 'minZoomLevel' answers."""
    one, other = self.one, self.other
    #  float Q3DCamera::minZoomLevel() const
    self.assertAnswer(one.minZoomLevel(), 10.0)
    self.assertAnswer(other.minZoomLevel(), 10.0)

  def test_max_zoom_level(self) -> None:
    """What 'maxZoomLevel' answers."""
    one, other = self.one, self.other
    #  float Q3DCamera::maxZoomLevel() const
    self.assertAnswer(one.maxZoomLevel(), 500.0)
    self.assertAnswer(other.maxZoomLevel(), 500.0)

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  QVector3D Q3DCamera::target() const
    self.assertAnswer(one.target(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.target(), QVector3D(0.0, 0.0, 0.0))

  def test_set_xrotation(self) -> None:
    """What 'setXRotation' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::setXRotation(float rotation)
    one.setXRotation(1.5)
    self.assertAnswer(one.xRotation(), 1.5)
    other.setXRotation(0.25)
    self.assertAnswer(other.xRotation(), 0.25)

  def test_set_yrotation(self) -> None:
    """What 'setYRotation' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::setYRotation(float rotation)
    one.setYRotation(1.5)
    self.assertAnswer(one.yRotation(), 1.5)
    other.setYRotation(0.25)
    self.assertAnswer(other.yRotation(), 0.25)

  def test_set_wrap_xrotation(self) -> None:
    """What 'setWrapXRotation' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::setWrapXRotation(bool isEnabled)
    one.setWrapXRotation(True)
    other.setWrapXRotation(False)
    self.assertAnswer(other.wrapXRotation(), False)

  def test_set_wrap_yrotation(self) -> None:
    """What 'setWrapYRotation' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::setWrapYRotation(bool isEnabled)
    one.setWrapYRotation(True)
    self.assertAnswer(one.wrapYRotation(), True)
    other.setWrapYRotation(False)

  def test_set_camera_preset(self) -> None:
    """What 'setCameraPreset' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::setCameraPreset(CameraPreset preset)
    one.setCameraPreset(Q3DCamera.CameraPreset.CameraPresetNone)
    other.setCameraPreset(Q3DCamera.CameraPreset.CameraPresetDirectlyBelow)
    self.assertAnswer(
        other.cameraPreset(),
        Q3DCamera.CameraPreset.CameraPresetDirectlyBelow)

  def test_set_zoom_level(self) -> None:
    """What 'setZoomLevel' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::setZoomLevel(float zoomLevel)
    one.setZoomLevel(1.5)
    self.assertAnswer(one.zoomLevel(), 10.0)
    other.setZoomLevel(0.25)
    self.assertAnswer(other.zoomLevel(), 10.0)

  def test_set_min_zoom_level(self) -> None:
    """What 'setMinZoomLevel' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::setMinZoomLevel(float zoomLevel)
    one.setMinZoomLevel(1.5)
    self.assertAnswer(one.minZoomLevel(), 1.5)
    other.setMinZoomLevel(0.25)
    self.assertAnswer(other.minZoomLevel(), 1.0)

  def test_set_max_zoom_level(self) -> None:
    """What 'setMaxZoomLevel' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::setMaxZoomLevel(float zoomLevel)
    one.setMaxZoomLevel(1.5)
    self.assertAnswer(one.zoomLevel(), 1.5)
    self.assertAnswer(one.minZoomLevel(), 1.5)
    self.assertAnswer(one.maxZoomLevel(), 1.5)
    other.setMaxZoomLevel(0.25)
    self.assertAnswer(other.zoomLevel(), 1.0)
    self.assertAnswer(other.minZoomLevel(), 1.0)
    self.assertAnswer(other.maxZoomLevel(), 1.0)

  def test_set_camera_position(self) -> None:
    """What 'setCameraPosition' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::setCameraPosition(float horizontal, float vertical,
    #      float zoom)
    one.setCameraPosition(1.5, 0.25, 3.0)
    self.assertAnswer(one.xRotation(), 1.5)
    self.assertAnswer(one.yRotation(), 0.25)
    self.assertAnswer(one.zoomLevel(), 10.0)
    other.setCameraPosition(0.25, 3.0, -2.5)
    self.assertAnswer(other.xRotation(), 0.25)
    self.assertAnswer(other.yRotation(), 3.0)
    self.assertAnswer(other.zoomLevel(), 10.0)
    one.setCameraPosition(1.5, 0.25)
    self.assertAnswer(one.zoomLevel(), 100.0)

  def test_set_target(self) -> None:
    """What 'setTarget' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::setTarget(const QVector3D &target)
    one.setTarget(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.target(), QVector3D(1.0, -1.0, 0.5))
    other.setTarget(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.target(), QVector3D(0.25, 1.0, 1.0))

  def test_made(self) -> None:
    """What a new Q3DCamera answers."""
    #  Q3DCamera::Q3DCamera(QObject *parent)
    parent = QObject()
    made = Q3DCamera(parent)
    parent2 = QObject()
    made = Q3DCamera(parent2)
    made = Q3DCamera()

  def test_x_rotation_changed(self) -> None:
    """What 'xRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::xRotationChanged(float rotation)
    self.assertEmits(one.xRotationChanged, (1.5,), (1.5,))
    self.assertEmits(other.xRotationChanged, (0.25,), (0.25,))

  def test_y_rotation_changed(self) -> None:
    """What 'yRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::yRotationChanged(float rotation)
    self.assertEmits(one.yRotationChanged, (1.5,), (1.5,))
    self.assertEmits(other.yRotationChanged, (0.25,), (0.25,))

  def test_zoom_level_changed(self) -> None:
    """What 'zoomLevelChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::zoomLevelChanged(float zoomLevel)
    self.assertEmits(one.zoomLevelChanged, (1.5,), (1.5,))
    self.assertEmits(other.zoomLevelChanged, (0.25,), (0.25,))

  def test_camera_preset_changed(self) -> None:
    """What 'cameraPresetChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::cameraPresetChanged(Q3DCamera::CameraPreset preset)
    self.assertEmits(
        one.cameraPresetChanged,
        (Q3DCamera.CameraPreset.CameraPresetNone,),
        (Q3DCamera.CameraPreset.CameraPresetNone,))
    self.assertEmits(
        other.cameraPresetChanged,
        (Q3DCamera.CameraPreset.CameraPresetDirectlyBelow,),
        (Q3DCamera.CameraPreset.CameraPresetDirectlyBelow,))

  def test_wrap_xrotation_changed(self) -> None:
    """What 'wrapXRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::wrapXRotationChanged(bool isEnabled)
    self.assertEmits(one.wrapXRotationChanged, (True,), (True,))
    self.assertEmits(other.wrapXRotationChanged, (False,), (False,))

  def test_wrap_yrotation_changed(self) -> None:
    """What 'wrapYRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::wrapYRotationChanged(bool isEnabled)
    self.assertEmits(one.wrapYRotationChanged, (True,), (True,))
    self.assertEmits(other.wrapYRotationChanged, (False,), (False,))

  def test_target_changed(self) -> None:
    """What 'targetChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::targetChanged(const QVector3D &target)
    self.assertEmits(
        one.targetChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.targetChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_min_zoom_level_changed(self) -> None:
    """What 'minZoomLevelChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::minZoomLevelChanged(float zoomLevel)
    self.assertEmits(one.minZoomLevelChanged, (1.5,), (1.5,))
    self.assertEmits(other.minZoomLevelChanged, (0.25,), (0.25,))

  def test_max_zoom_level_changed(self) -> None:
    """What 'maxZoomLevelChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DCamera::maxZoomLevelChanged(float zoomLevel)
    self.assertEmits(one.maxZoomLevelChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxZoomLevelChanged, (0.25,), (0.25,))

class TestQ3DCameraOfQt(TestQ3DCamera):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
