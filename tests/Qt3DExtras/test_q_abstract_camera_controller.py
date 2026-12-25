"""
TestQAbstractCameraController asks each function of QAbstractCameraController
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DExtras import QAbstractCameraController
from cutienator.Qt3DExtras import QFirstPersonCameraController
from cutienator.Qt3DInput import QKeyboardDevice, QMouseDevice
from cutienator.Qt3DRender import QCamera
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractCameraController(CharonTest):
  """The functions of QAbstractCameraController."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFirstPersonCameraController()
    self.other = QFirstPersonCameraController()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QAbstractCameraController::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAbstractCameraController.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractCameraController.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractCameraController.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractCameraController.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QAbstractCameraController::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_camera(self) -> None:
    """What 'camera' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QCamera *Qt3DExtras::QAbstractCameraController::camera()
    #      const
    self.assertIsNone(one.camera())
    self.assertIsNone(other.camera())

  def test_linear_speed(self) -> None:
    """What 'linearSpeed' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QAbstractCameraController::linearSpeed() const
    self.assertAnswer(one.linearSpeed(), 10.0)
    self.assertAnswer(other.linearSpeed(), 10.0)

  def test_look_speed(self) -> None:
    """What 'lookSpeed' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QAbstractCameraController::lookSpeed() const
    self.assertAnswer(one.lookSpeed(), 180.0)
    self.assertAnswer(other.lookSpeed(), 180.0)

  def test_acceleration(self) -> None:
    """What 'acceleration' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QAbstractCameraController::acceleration() const
    self.assertAnswer(one.acceleration(), -1.0)
    self.assertAnswer(other.acceleration(), -1.0)

  def test_deceleration(self) -> None:
    """What 'deceleration' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QAbstractCameraController::deceleration() const
    self.assertAnswer(one.deceleration(), -1.0)
    self.assertAnswer(other.deceleration(), -1.0)

  def test_keyboard_device(self) -> None:
    """What 'keyboardDevice' answers."""
    one, other = self.one, self.other
    #  Qt3DInput::QKeyboardDevice
    #      *Qt3DExtras::QAbstractCameraController::keyboardDevice() const
    self.assertIs(type(one.keyboardDevice()), QKeyboardDevice)
    self.assertIs(type(other.keyboardDevice()), QKeyboardDevice)

  def test_mouse_device(self) -> None:
    """What 'mouseDevice' answers."""
    one, other = self.one, self.other
    #  Qt3DInput::QMouseDevice
    #      *Qt3DExtras::QAbstractCameraController::mouseDevice() const
    self.assertIs(type(one.mouseDevice()), QMouseDevice)
    self.assertIs(type(other.mouseDevice()), QMouseDevice)

  def test_set_camera(self) -> None:
    """What 'setCamera' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DExtras::QAbstractCameraController::setCamera(Qt3DRender::QCame
    #      ra *camera)
    camera = QCamera()
    one.setCamera(camera)
    self.assertEqual(len(one.childNodes()), 3)
    self.assertEqual(len(one.children()), 3)
    camera2 = QCamera()
    other.setCamera(camera2)
    self.assertEqual(len(other.childNodes()), 3)
    self.assertEqual(len(other.children()), 3)

  def test_set_linear_speed(self) -> None:
    """What 'setLinearSpeed' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractCameraController::setLinearSpeed(float
    #      linearSpeed)
    one.setLinearSpeed(1.5)
    self.assertAnswer(one.linearSpeed(), 1.5)
    other.setLinearSpeed(0.25)
    self.assertAnswer(other.linearSpeed(), 0.25)

  def test_set_look_speed(self) -> None:
    """What 'setLookSpeed' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractCameraController::setLookSpeed(float
    #      lookSpeed)
    one.setLookSpeed(1.5)
    self.assertAnswer(one.lookSpeed(), 1.5)
    other.setLookSpeed(0.25)
    self.assertAnswer(other.lookSpeed(), 0.25)

  def test_set_acceleration(self) -> None:
    """What 'setAcceleration' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractCameraController::setAcceleration(float
    #      acceleration)
    one.setAcceleration(1.5)
    self.assertAnswer(one.acceleration(), 1.5)
    other.setAcceleration(0.25)
    self.assertAnswer(other.acceleration(), 0.25)

  def test_set_deceleration(self) -> None:
    """What 'setDeceleration' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractCameraController::setDeceleration(float
    #      deceleration)
    one.setDeceleration(1.5)
    self.assertAnswer(one.deceleration(), 1.5)
    other.setDeceleration(0.25)
    self.assertAnswer(other.deceleration(), 0.25)

  def test_camera_changed(self) -> None:
    """What 'cameraChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractCameraController::cameraChanged()
    self.assertEmits(one.cameraChanged, (), ())
    self.assertEmits(other.cameraChanged, (), ())

  def test_linear_speed_changed(self) -> None:
    """What 'linearSpeedChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractCameraController::linearSpeedChanged()
    self.assertEmits(one.linearSpeedChanged, (), ())
    self.assertEmits(other.linearSpeedChanged, (), ())

  def test_look_speed_changed(self) -> None:
    """What 'lookSpeedChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractCameraController::lookSpeedChanged()
    self.assertEmits(one.lookSpeedChanged, (), ())
    self.assertEmits(other.lookSpeedChanged, (), ())

  def test_acceleration_changed(self) -> None:
    """What 'accelerationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractCameraController::accelerationChanged(float
    #      acceleration)
    self.assertEmits(one.accelerationChanged, (1.5,), (1.5,))
    self.assertEmits(other.accelerationChanged, (0.25,), (0.25,))

  def test_deceleration_changed(self) -> None:
    """What 'decelerationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QAbstractCameraController::decelerationChanged(float
    #      deceleration)
    self.assertEmits(one.decelerationChanged, (1.5,), (1.5,))
    self.assertEmits(other.decelerationChanged, (0.25,), (0.25,))
