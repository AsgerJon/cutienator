"""
TestQInputDevice asks each function of QInputDevice what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QRect
from cutienator.QtGui import QGuiApplication, QInputDevice

from tests.charon_test import CharonTest


class TestQInputDevice(CharonTest):
  """The functions of QInputDevice."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QInputDevice()
    self.other = QInputDevice()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QInputDevice::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QInputDevice.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QInputDevice.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QInputDevice.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QInputDevice.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_primary_keyboard(self) -> None:
    """What 'primaryKeyboard' answers."""
    #  const QInputDevice *QInputDevice::primaryKeyboard(const QString
    #      &seatName)
    self.assertIs(
        type(QInputDevice.primaryKeyboard('Hello World')), QInputDevice)
    self.assertIs(
        type(QInputDevice.primaryKeyboard('abcdefgh')), QInputDevice)
    self.assertIs(type(QInputDevice.primaryKeyboard()), QInputDevice)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QInputDevice::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QInputDevice::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  DeviceType QInputDevice::type() const
    self.assertAnswer(one.type(), QInputDevice.DeviceType.Unknown)
    self.assertAnswer(other.type(), QInputDevice.DeviceType.Unknown)

  def test_capabilities(self) -> None:
    """What 'capabilities' answers."""
    one, other = self.one, self.other
    #  Capabilities QInputDevice::capabilities() const
    self.assertAnswer(one.capabilities(), QInputDevice.Capabilities.NULL)
    self.assertAnswer(other.capabilities(), QInputDevice.Capabilities.NULL)

  def test_has_capability(self) -> None:
    """What 'hasCapability' answers."""
    one, other = self.one, self.other
    #  bool QInputDevice::hasCapability(Capability cap) const
    self.assertAnswer(
        one.hasCapability(QInputDevice.Capability.Position), False)
    self.assertAnswer(
        other.hasCapability(QInputDevice.Capability.All), False)
    self.assertAnswer(
        one.hasCapability(QInputDevice.Capability.Scroll), False)
    self.assertAnswer(
        other.hasCapability(QInputDevice.Capability.MouseEmulation), False)

  def test_system_id(self) -> None:
    """What 'systemId' answers."""
    one, other = self.one, self.other
    #  qint64 QInputDevice::systemId() const
    self.assertAnswer(one.systemId(), -1)
    self.assertAnswer(other.systemId(), -1)

  def test_seat_name(self) -> None:
    """What 'seatName' answers."""
    one, other = self.one, self.other
    #  QString QInputDevice::seatName() const
    self.assertAnswer(one.seatName(), '')
    self.assertAnswer(other.seatName(), '')

  def test_available_virtual_geometry(self) -> None:
    """What 'availableVirtualGeometry' answers."""
    one, other = self.one, self.other
    #  QRect QInputDevice::availableVirtualGeometry() const
    self.assertAnswer(one.availableVirtualGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.availableVirtualGeometry(), QRect(0, 0, 0, 0))

  def test_made(self) -> None:
    """What a new QInputDevice answers."""
    #  QInputDevice::QInputDevice(QObject *parent)
    parent = QObject()
    made = QInputDevice(parent)
    parent2 = QObject()
    made = QInputDevice(parent2)
    made = QInputDevice()
    #  QInputDevice::QInputDevice(const QString &name, qint64 systemId,
    #      DeviceType type, const QString &seatName, QObject *parent)
    parent3 = QObject()
    made = QInputDevice(
        'Hello World', 2, QInputDevice.DeviceType.Mouse, 'abcdefgh', parent3)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.type(), QInputDevice.DeviceType.Mouse)
    self.assertAnswer(made.systemId(), 2)
    self.assertAnswer(made.seatName(), 'abcdefgh')
    parent4 = QObject()
    made = QInputDevice(
        'abcdefgh',
        3,
        QInputDevice.DeviceType.AllDevices,
        'x=1; y=2',
        parent4)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.type(), QInputDevice.DeviceType.AllDevices)
    self.assertAnswer(made.systemId(), 3)
    self.assertAnswer(made.seatName(), 'x=1; y=2')
    made = QInputDevice('Hello World', 2, QInputDevice.DeviceType.Mouse)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.type(), QInputDevice.DeviceType.Mouse)
    self.assertAnswer(made.systemId(), 2)
    made = QInputDevice(
        'Hello World', 2, QInputDevice.DeviceType.Mouse, 'abcdefgh')
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.type(), QInputDevice.DeviceType.Mouse)
    self.assertAnswer(made.systemId(), 2)
    self.assertAnswer(made.seatName(), 'abcdefgh')

  def test_available_virtual_geometry_changed(self) -> None:
    """What 'availableVirtualGeometryChanged' answers."""
    one, other = self.one, self.other
    #  void QInputDevice::availableVirtualGeometryChanged(QRect area)
    self.assertEmits(
        one.availableVirtualGeometryChanged,
        (QRect(2, 3, 40, 30),),
        (QRect(2, 3, 40, 30),))
    self.assertEmits(
        other.availableVirtualGeometryChanged,
        (QRect(-5, 10, 25, 15),),
        (QRect(-5, 10, 25, 15),))

  def test_capabilities_changed(self) -> None:
    """What 'capabilitiesChanged' answers."""
    one, other = self.one, self.other
    #  void QInputDevice::capabilitiesChanged(Capabilities capabilities)
    self.assertEmits(
        one.capabilitiesChanged,
        (QInputDevice.Capabilities.Position,),
        (QInputDevice.Capabilities.Position,))
    self.assertEmits(
        other.capabilitiesChanged,
        (QInputDevice.Capabilities.All,),
        (QInputDevice.Capabilities.All,))

class TestQInputDeviceOfQt(TestQInputDevice):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
