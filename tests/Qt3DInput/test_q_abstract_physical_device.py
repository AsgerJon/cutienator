"""
TestQAbstractPhysicalDevice asks each function of QAbstractPhysicalDevice
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QAbstractPhysicalDevice, QAxisSetting
from cutienator.QtCore import QStringList
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractPhysicalDevice(CharonTest):
  """The functions of QAbstractPhysicalDevice."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstractPhysicalDevice()
    self.other = QAbstractPhysicalDevice()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QAbstractPhysicalDevice::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAbstractPhysicalDevice.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractPhysicalDevice.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractPhysicalDevice.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractPhysicalDevice.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QAbstractPhysicalDevice::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_axis_count(self) -> None:
    """What 'axisCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QAbstractPhysicalDevice::axisCount() const
    self.assertAnswer(one.axisCount(), 0)
    self.assertAnswer(other.axisCount(), 0)

  def test_button_count(self) -> None:
    """What 'buttonCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QAbstractPhysicalDevice::buttonCount() const
    self.assertAnswer(one.buttonCount(), 0)
    self.assertAnswer(other.buttonCount(), 0)

  def test_axis_names(self) -> None:
    """What 'axisNames' answers."""
    one, other = self.one, self.other
    #  QStringList Qt3DInput::QAbstractPhysicalDevice::axisNames() const
    self.assertAnswer(one.axisNames(), QStringList([]))
    self.assertAnswer(other.axisNames(), QStringList([]))

  def test_button_names(self) -> None:
    """What 'buttonNames' answers."""
    one, other = self.one, self.other
    #  QStringList Qt3DInput::QAbstractPhysicalDevice::buttonNames() const
    self.assertAnswer(one.buttonNames(), QStringList([]))
    self.assertAnswer(other.buttonNames(), QStringList([]))

  def test_axis_identifier(self) -> None:
    """What 'axisIdentifier' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QAbstractPhysicalDevice::axisIdentifier(const QString
    #      &name) const
    self.assertAnswer(one.axisIdentifier('Hello World'), -1)
    self.assertAnswer(other.axisIdentifier('abcdefgh'), -1)

  def test_button_identifier(self) -> None:
    """What 'buttonIdentifier' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QAbstractPhysicalDevice::buttonIdentifier(const QString
    #      &name) const
    self.assertAnswer(one.buttonIdentifier('Hello World'), -1)
    self.assertAnswer(other.buttonIdentifier('abcdefgh'), -1)

  def test_axis_settings(self) -> None:
    """What 'axisSettings' answers."""
    one, other = self.one, self.other
    #  QList<QAxisSetting *>
    #      Qt3DInput::QAbstractPhysicalDevice::axisSettings() const
    self.assertEqual(len(one.axisSettings()), 0)
    self.assertEqual(len(other.axisSettings()), 0)

  def test_made(self) -> None:
    """What a new QAbstractPhysicalDevice answers."""
    #  Qt3DInput::QAbstractPhysicalDevice::QAbstractPhysicalDevice(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QAbstractPhysicalDevice(parent)
    parent2 = QNode()
    made = QAbstractPhysicalDevice(parent2)
    made = QAbstractPhysicalDevice()

  def test_add_axis_setting(self) -> None:
    """What 'addAxisSetting' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAbstractPhysicalDevice::addAxisSetting(QAxisSetting
    #      *axisSetting)
    axisSetting = QAxisSetting()
    one.addAxisSetting(axisSetting)
    self.assertEqual(len(one.axisSettings()), 1)
    axisSetting2 = QAxisSetting()
    other.addAxisSetting(axisSetting2)
    self.assertEqual(len(other.axisSettings()), 1)

  def test_remove_axis_setting(self) -> None:
    """What 'removeAxisSetting' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DInput::QAbstractPhysicalDevice::removeAxisSetting(QAxisSetting
    #      *axisSetting)
    axisSetting = QAxisSetting()
    one.removeAxisSetting(axisSetting)
    axisSetting2 = QAxisSetting()
    other.removeAxisSetting(axisSetting2)

class TestQAbstractPhysicalDeviceOfQt(TestQAbstractPhysicalDevice):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
