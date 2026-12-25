"""
TestQPointingDevice asks each function of QPointingDevice what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication, QInputDevice, QPointingDevice
from cutienator.QtGui import QPointingDeviceUniqueId

from tests.charon_test import CharonTest


class TestQPointingDevice(CharonTest):
  """The functions of QPointingDevice."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPointingDevice()
    self.other = QPointingDevice()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPointingDevice::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPointingDevice.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPointingDevice.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPointingDevice.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPointingDevice.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPointingDevice::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_pointer_type(self) -> None:
    """What 'pointerType' answers."""
    one, other = self.one, self.other
    #  PointerType QPointingDevice::pointerType() const
    self.assertAnswer(one.pointerType(), QPointingDevice.PointerType.Unknown)
    self.assertAnswer(
        other.pointerType(), QPointingDevice.PointerType.Unknown)

  def test_maximum_points(self) -> None:
    """What 'maximumPoints' answers."""
    one, other = self.one, self.other
    #  int QPointingDevice::maximumPoints() const
    self.assertAnswer(one.maximumPoints(), 0)
    self.assertAnswer(other.maximumPoints(), 0)

  def test_button_count(self) -> None:
    """What 'buttonCount' answers."""
    one, other = self.one, self.other
    #  int QPointingDevice::buttonCount() const
    self.assertAnswer(one.buttonCount(), 0)
    self.assertAnswer(other.buttonCount(), 0)

  def test_unique_id(self) -> None:
    """What 'uniqueId' answers."""
    one, other = self.one, self.other
    #  QPointingDeviceUniqueId QPointingDevice::uniqueId() const
    given = one.uniqueId()
    self.assertIs(type(given), QPointingDeviceUniqueId)
    given = other.uniqueId()
    self.assertIs(type(given), QPointingDeviceUniqueId)

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QPointingDevice::setType(DeviceType devType)
    one.setType(QInputDevice.DeviceType.Mouse)
    self.assertAnswer(one.pointerType(), QPointingDevice.PointerType.Generic)
    self.assertAnswer(one.type(), QInputDevice.DeviceType.Mouse)
    other.setType(QInputDevice.DeviceType.AllDevices)
    self.assertAnswer(other.type(), QInputDevice.DeviceType.AllDevices)

  def test_set_capabilities(self) -> None:
    """What 'setCapabilities' answers."""
    one, other = self.one, self.other
    #  void QPointingDevice::setCapabilities(QInputDevice::Capabilities caps)
    one.setCapabilities(QInputDevice.Capabilities.Position)
    self.assertAnswer(one.capabilities(), QInputDevice.Capabilities.Position)
    other.setCapabilities(QInputDevice.Capabilities.All)
    self.assertAnswer(other.capabilities(), QInputDevice.Capabilities.All)

  def test_set_maximum_touch_points(self) -> None:
    """What 'setMaximumTouchPoints' answers."""
    one, other = self.one, self.other
    #  void QPointingDevice::setMaximumTouchPoints(int c)
    one.setMaximumTouchPoints(2)
    self.assertAnswer(one.maximumPoints(), 2)
    other.setMaximumTouchPoints(3)
    self.assertAnswer(other.maximumPoints(), 3)

  def test_made(self) -> None:
    """What a new QPointingDevice answers."""
    #  QPointingDevice::QPointingDevice(QObject *parent)
    parent = QObject()
    made = QPointingDevice(parent)
    parent2 = QObject()
    made = QPointingDevice(parent2)
    made = QPointingDevice()
    #  QPointingDevice::QPointingDevice(const QString &name, qint64 systemId,
    #      QInputDevice::DeviceType devType, PointerType pType, Capabilities
    #      caps, int maxPoints, int buttonCount, const QString &seatName,
    #      QPointingDeviceUniqueId uniqueId, QObject *parent)
    parent3 = QObject()
    made = QPointingDevice(
        'Hello World',
        2,
        QInputDevice.DeviceType.Mouse,
        QPointingDevice.PointerType.Generic,
        QInputDevice.Capabilities.Position,
        2,
        3,
        'abcdefgh',
        QPointingDeviceUniqueId(),
        parent3)
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Generic)
    self.assertAnswer(made.maximumPoints(), 2)
    self.assertAnswer(made.buttonCount(), 3)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.type(), QInputDevice.DeviceType.Mouse)
    self.assertAnswer(
        made.capabilities(), QInputDevice.Capabilities.Position)
    self.assertAnswer(made.systemId(), 2)
    self.assertAnswer(made.seatName(), 'abcdefgh')
    parent4 = QObject()
    made = QPointingDevice(
        'abcdefgh',
        3,
        QInputDevice.DeviceType.AllDevices,
        QPointingDevice.PointerType.AllPointerTypes,
        QInputDevice.Capabilities.All,
        3,
        5,
        'x=1; y=2',
        QPointingDeviceUniqueId(),
        parent4)
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.AllPointerTypes)
    self.assertAnswer(made.maximumPoints(), 3)
    self.assertAnswer(made.buttonCount(), 5)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.type(), QInputDevice.DeviceType.AllDevices)
    self.assertAnswer(made.capabilities(), QInputDevice.Capabilities.All)
    self.assertAnswer(made.systemId(), 3)
    self.assertAnswer(made.seatName(), 'x=1; y=2')
    made = QPointingDevice(
        'Hello World',
        2,
        QInputDevice.DeviceType.Mouse,
        QPointingDevice.PointerType.Generic,
        QInputDevice.Capabilities.Position,
        2,
        3)
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Generic)
    self.assertAnswer(made.maximumPoints(), 2)
    self.assertAnswer(made.buttonCount(), 3)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.type(), QInputDevice.DeviceType.Mouse)
    self.assertAnswer(
        made.capabilities(), QInputDevice.Capabilities.Position)
    self.assertAnswer(made.systemId(), 2)
    made = QPointingDevice(
        'Hello World',
        2,
        QInputDevice.DeviceType.Mouse,
        QPointingDevice.PointerType.Generic,
        QInputDevice.Capabilities.Position,
        2,
        3,
        'abcdefgh')
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Generic)
    self.assertAnswer(made.maximumPoints(), 2)
    self.assertAnswer(made.buttonCount(), 3)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.type(), QInputDevice.DeviceType.Mouse)
    self.assertAnswer(
        made.capabilities(), QInputDevice.Capabilities.Position)
    self.assertAnswer(made.systemId(), 2)
    self.assertAnswer(made.seatName(), 'abcdefgh')
    made = QPointingDevice(
        'Hello World',
        2,
        QInputDevice.DeviceType.Mouse,
        QPointingDevice.PointerType.Generic,
        QInputDevice.Capabilities.Position,
        2,
        3,
        'abcdefgh',
        QPointingDeviceUniqueId())
    self.assertAnswer(
        made.pointerType(), QPointingDevice.PointerType.Generic)
    self.assertAnswer(made.maximumPoints(), 2)
    self.assertAnswer(made.buttonCount(), 3)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.type(), QInputDevice.DeviceType.Mouse)
    self.assertAnswer(
        made.capabilities(), QInputDevice.Capabilities.Position)
    self.assertAnswer(made.systemId(), 2)
    self.assertAnswer(made.seatName(), 'abcdefgh')
