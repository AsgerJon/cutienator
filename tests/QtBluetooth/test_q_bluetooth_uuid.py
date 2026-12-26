"""
TestQBluetoothUuid asks each function of QBluetoothUuid what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetoothUuid
from cutienator.QtCore import QByteArray, QUuid

from tests.charon_test import CharonTest


class TestQBluetoothUuid(CharonTest):
  """The functions of QBluetoothUuid."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp)
    self.other = QBluetoothUuid()

  def test_service_class_to_string(self) -> None:
    """What 'serviceClassToString' answers."""
    #  QString QBluetoothUuid::serviceClassToString(ServiceClassUuid uuid)
    self.assertAnswer(
        QBluetoothUuid.serviceClassToString(
            QBluetoothUuid.ServiceClassUuid.ServiceDiscoveryServer),
        'Service Discovery')
    self.assertAnswer(
        QBluetoothUuid.serviceClassToString(
            QBluetoothUuid.ServiceClassUuid.ContinuousGlucoseMonitoring),
        'Continuous Glucose Monitoring')

  def test_protocol_to_string(self) -> None:
    """What 'protocolToString' answers."""
    #  QString QBluetoothUuid::protocolToString(ProtocolUuid uuid)
    self.assertAnswer(
        QBluetoothUuid.protocolToString(QBluetoothUuid.ProtocolUuid.Sdp),
        'Service Discovery Protocol')
    self.assertAnswer(
        QBluetoothUuid.protocolToString(QBluetoothUuid.ProtocolUuid.L2cap),
        'Layer 2 Control Protocol')

  def test_characteristic_to_string(self) -> None:
    """What 'characteristicToString' answers."""
    #  QString QBluetoothUuid::characteristicToString(CharacteristicType
    #      uuid)
    self.assertAnswer(
        QBluetoothUuid.characteristicToString(
            QBluetoothUuid.CharacteristicType.DeviceName),
        'GAP Device Name')
    self.assertAnswer(
        QBluetoothUuid.characteristicToString(
            QBluetoothUuid.CharacteristicType.BarometricPressureTrend),
        'Barometric Pressure Trend')

  def test_descriptor_to_string(self) -> None:
    """What 'descriptorToString' answers."""
    #  QString QBluetoothUuid::descriptorToString(DescriptorType uuid)
    self.assertAnswer(
        QBluetoothUuid.descriptorToString(
            QBluetoothUuid.DescriptorType.CharacteristicExtendedProperties),
        'Characteristic Extended Properties')
    self.assertAnswer(
        QBluetoothUuid.descriptorToString(
            QBluetoothUuid.DescriptorType
            .EnvironmentalSensingTriggerSetting),
        'Environmental Sensing Trigger Setting')

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  int QBluetoothUuid::minimumSize() const
    self.assertAnswer(one.minimumSize(), 2)
    self.assertAnswer(other.minimumSize(), 0)

  def test_to_uint16(self) -> None:
    """What 'toUInt16' answers."""
    one, other = self.one, self.other
    #  quint16 QBluetoothUuid::toUInt16(bool *ok) const
    self.assertAnswer(one.toUInt16(), (1, True))
    self.assertAnswer(other.toUInt16(), (0, False))

  def test_to_uint32(self) -> None:
    """What 'toUInt32' answers."""
    one, other = self.one, self.other
    #  quint32 QBluetoothUuid::toUInt32(bool *ok) const
    self.assertAnswer(one.toUInt32(), (1, True))
    self.assertAnswer(other.toUInt32(), (0, False))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QBluetoothUuid &a, const QBluetoothUuid &b)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QBluetoothUuid &a, const QBluetoothUuid &b)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QBluetoothUuid &uuid)
    self.assertAnswer(
        self.debugged(one), '"{00000001-0000-1000-8000-00805f9b34fb}" ')
    self.assertAnswer(
        self.debugged(other), '"{00000000-0000-0000-0000-000000000000}" ')

  def test_made(self) -> None:
    """What a new QBluetoothUuid answers."""
    one, other = self.one, self.other
    #  QBluetoothUuid::QBluetoothUuid()
    made = QBluetoothUuid()
    self.assertAnswer(made.minimumSize(), 0)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00'))
    #  QBluetoothUuid::QBluetoothUuid(ProtocolUuid uuid)
    made = QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp)
    made = QBluetoothUuid(QBluetoothUuid.ProtocolUuid.L2cap)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(
            b'\x00\x00\x01\x00\x00\x00\x10\x00\x80\x00\x00\x80_\x9b4\xfb'))
    #  QBluetoothUuid::QBluetoothUuid(ServiceClassUuid uuid)
    made = QBluetoothUuid(
        QBluetoothUuid.ServiceClassUuid.ServiceDiscoveryServer)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(
            b'\x00\x00\x10\x00\x00\x00\x10\x00\x80\x00\x00\x80_\x9b4\xfb'))
    made = QBluetoothUuid(
        QBluetoothUuid.ServiceClassUuid.ContinuousGlucoseMonitoring)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(
            b'\x00\x00\x18\x1f\x00\x00\x10\x00\x80\x00\x00\x80_\x9b4\xfb'))
    #  QBluetoothUuid::QBluetoothUuid(CharacteristicType uuid)
    made = QBluetoothUuid(QBluetoothUuid.CharacteristicType.DeviceName)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(
            b'\x00\x00*\x00\x00\x00\x10\x00\x80\x00\x00\x80_\x9b4\xfb'))
    made = QBluetoothUuid(
        QBluetoothUuid.CharacteristicType.BarometricPressureTrend)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(
            b'\x00\x00*\xa3\x00\x00\x10\x00\x80\x00\x00\x80_\x9b4\xfb'))
    #  QBluetoothUuid::QBluetoothUuid(DescriptorType uuid)
    made = QBluetoothUuid(
        QBluetoothUuid.DescriptorType.CharacteristicExtendedProperties)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(
            b'\x00\x00)\x00\x00\x00\x10\x00\x80\x00\x00\x80_\x9b4\xfb'))
    made = QBluetoothUuid(
        QBluetoothUuid.DescriptorType.EnvironmentalSensingTriggerSetting)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(b'\x00\x00)\r\x00\x00\x10\x00\x80\x00\x00\x80_\x9b4\xfb'))
    #  QBluetoothUuid::QBluetoothUuid(quint16 uuid)
    made = QBluetoothUuid(2)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(
            b'\x00\x00\x00\x02\x00\x00\x10\x00\x80\x00\x00\x80_\x9b4\xfb'))
    made = QBluetoothUuid(3)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(
            b'\x00\x00\x00\x03\x00\x00\x10\x00\x80\x00\x00\x80_\x9b4\xfb'))
    #  QBluetoothUuid::QBluetoothUuid(const QBluetoothUuid &uuid)
    made = QBluetoothUuid(other)
    self.assertAnswer(made.minimumSize(), 0)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00'))
    made = QBluetoothUuid(one)
    #  QBluetoothUuid::QBluetoothUuid(const QUuid &uuid)
    made = QBluetoothUuid(QUuid('{12345678-90ab-4def-8123-456789abcdef}'))
    self.assertAnswer(made.minimumSize(), 16)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(b'\x124Vx\x90\xabM\xef\x81#Eg\x89\xab\xcd\xef'))
    made = QBluetoothUuid(QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'))
    self.assertAnswer(made.minimumSize(), 16)
    self.assertAnswer(
        made.toRfc4122(),
        QByteArray(b'\xfe\xdc\xba\x98vTC!\xa0\xb1\xc2\xd3\xe4\xf5\x06\x17'))
