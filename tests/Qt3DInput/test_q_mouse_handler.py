"""
TestQMouseHandler asks each function of QMouseHandler what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QMouseDevice, QMouseHandler
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQMouseHandler(CharonTest):
  """The functions of QMouseHandler."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMouseHandler()
    self.other = QMouseHandler()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QMouseHandler::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QMouseHandler.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QMouseHandler.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMouseHandler.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMouseHandler.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QMouseHandler::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source_device(self) -> None:
    """What 'sourceDevice' answers."""
    one, other = self.one, self.other
    #  QMouseDevice *Qt3DInput::QMouseHandler::sourceDevice() const
    self.assertIsNone(one.sourceDevice())
    self.assertIsNone(other.sourceDevice())

  def test_contains_mouse(self) -> None:
    """What 'containsMouse' answers."""
    one, other = self.one, self.other
    #  bool Qt3DInput::QMouseHandler::containsMouse() const
    self.assertAnswer(one.containsMouse(), False)
    self.assertAnswer(other.containsMouse(), False)

  def test_set_source_device(self) -> None:
    """What 'setSourceDevice' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QMouseHandler::setSourceDevice(QMouseDevice
    #      *mouseDevice)
    mouseDevice = QMouseDevice()
    one.setSourceDevice(mouseDevice)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 2)
    mouseDevice2 = QMouseDevice()
    other.setSourceDevice(mouseDevice2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 2)

  def test_set_contains_mouse(self) -> None:
    """What 'setContainsMouse' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QMouseHandler::setContainsMouse(bool contains)
    one.setContainsMouse(True)
    self.assertAnswer(one.containsMouse(), True)
    other.setContainsMouse(False)

  def test_made(self) -> None:
    """What a new QMouseHandler answers."""
    #  Qt3DInput::QMouseHandler::QMouseHandler(QNode *parent)
    parent = QNode()
    made = QMouseHandler(parent)
    parent2 = QNode()
    made = QMouseHandler(parent2)
    made = QMouseHandler()

  def test_source_device_changed(self) -> None:
    """What 'sourceDeviceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QMouseHandler::sourceDeviceChanged(QMouseDevice
    #      *mouseDevice)
    mouseDevice = QMouseDevice()
    self.assertEmits(one.sourceDeviceChanged, (mouseDevice,), (mouseDevice,))
    mouseDevice2 = QMouseDevice()
    self.assertEmits(
        other.sourceDeviceChanged, (mouseDevice2,), (mouseDevice2,))

  def test_contains_mouse_changed(self) -> None:
    """What 'containsMouseChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QMouseHandler::containsMouseChanged(bool
    #      containsMouse)
    self.assertEmits(one.containsMouseChanged, (True,), (True,))
    self.assertEmits(other.containsMouseChanged, (False,), (False,))

  def test_entered(self) -> None:
    """What 'entered' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QMouseHandler::entered()
    self.assertEmits(one.entered, (), ())
    self.assertEmits(other.entered, (), ())

  def test_exited(self) -> None:
    """What 'exited' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QMouseHandler::exited()
    self.assertEmits(one.exited, (), ())
    self.assertEmits(other.exited, (), ())
