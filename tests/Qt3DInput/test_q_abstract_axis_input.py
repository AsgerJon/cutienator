"""
TestQAbstractAxisInput asks each function of QAbstractAxisInput what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DInput import QAbstractAxisInput, QAbstractPhysicalDevice
from cutienator.Qt3DInput import QAnalogAxisInput
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractAxisInput(CharonTest):
  """The functions of QAbstractAxisInput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAnalogAxisInput()
    self.other = QAnalogAxisInput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QAbstractAxisInput::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QAbstractAxisInput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractAxisInput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractAxisInput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractAxisInput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QAbstractAxisInput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source_device(self) -> None:
    """What 'sourceDevice' answers."""
    one, other = self.one, self.other
    #  QAbstractPhysicalDevice *Qt3DInput::QAbstractAxisInput::sourceDevice()
    #      const
    self.assertIsNone(one.sourceDevice())
    self.assertIsNone(other.sourceDevice())

  def test_set_source_device(self) -> None:
    """What 'setSourceDevice' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAbstractAxisInput::setSourceDevice(
    #      QAbstractPhysicalDevice *sourceDevice)
    sourceDevice = QAbstractPhysicalDevice()
    one.setSourceDevice(sourceDevice)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    sourceDevice2 = QAbstractPhysicalDevice()
    other.setSourceDevice(sourceDevice2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_source_device_changed(self) -> None:
    """What 'sourceDeviceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAbstractAxisInput::sourceDeviceChanged(
    #      QAbstractPhysicalDevice *sourceDevice)
    sourceDevice = QAbstractPhysicalDevice()
    self.assertEmits(
        one.sourceDeviceChanged, (sourceDevice,), (sourceDevice,))
    sourceDevice2 = QAbstractPhysicalDevice()
    self.assertEmits(
        other.sourceDeviceChanged, (sourceDevice2,), (sourceDevice2,))
