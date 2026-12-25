"""
TestQBluetoothDeviceInfo asks each function of QBluetoothDeviceInfo what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetoothAddress, QBluetoothDeviceInfo
from cutienator.QtBluetooth import QBluetoothUuid
from cutienator.QtCore import QByteArray, QList, QUuid

from tests.charon_test import CharonTest


class TestQBluetoothDeviceInfo(CharonTest):
  """The functions of QBluetoothDeviceInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBluetoothDeviceInfo()
    self.other = QBluetoothDeviceInfo()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QBluetoothDeviceInfo::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_cached(self) -> None:
    """What 'isCached' answers."""
    one, other = self.one, self.other
    #  bool QBluetoothDeviceInfo::isCached() const
    self.assertAnswer(one.isCached(), False)
    self.assertAnswer(other.isCached(), False)

  def test_address(self) -> None:
    """What 'address' answers."""
    one, other = self.one, self.other
    #  QBluetoothAddress QBluetoothDeviceInfo::address() const
    self.assertAnswer(one.address(), QBluetoothAddress())
    self.assertAnswer(other.address(), QBluetoothAddress())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QBluetoothDeviceInfo::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_service_classes(self) -> None:
    """What 'serviceClasses' answers."""
    one, other = self.one, self.other
    #  ServiceClasses QBluetoothDeviceInfo::serviceClasses() const
    self.assertAnswer(
        one.serviceClasses(), QBluetoothDeviceInfo.ServiceClasses.NoService)
    self.assertAnswer(
        other.serviceClasses(),
        QBluetoothDeviceInfo.ServiceClasses.NoService)

  def test_major_device_class(self) -> None:
    """What 'majorDeviceClass' answers."""
    one, other = self.one, self.other
    #  MajorDeviceClass QBluetoothDeviceInfo::majorDeviceClass() const
    self.assertAnswer(
        one.majorDeviceClass(),
        QBluetoothDeviceInfo.MajorDeviceClass.MiscellaneousDevice)
    self.assertAnswer(
        other.majorDeviceClass(),
        QBluetoothDeviceInfo.MajorDeviceClass.MiscellaneousDevice)

  def test_minor_device_class(self) -> None:
    """What 'minorDeviceClass' answers."""
    one, other = self.one, self.other
    #  quint8 QBluetoothDeviceInfo::minorDeviceClass() const
    self.assertAnswer(one.minorDeviceClass(), 0)
    self.assertAnswer(other.minorDeviceClass(), 0)

  def test_rssi(self) -> None:
    """What 'rssi' answers."""
    one, other = self.one, self.other
    #  qint16 QBluetoothDeviceInfo::rssi() const
    self.assertAnswer(one.rssi(), 1)
    self.assertAnswer(other.rssi(), 1)

  def test_service_uuids(self) -> None:
    """What 'serviceUuids' answers."""
    one, other = self.one, self.other
    #  QList<QBluetoothUuid> QBluetoothDeviceInfo::serviceUuids() const
    self.assertAnswer(one.serviceUuids(), QList[QBluetoothUuid]([]))
    self.assertAnswer(other.serviceUuids(), QList[QBluetoothUuid]([]))

  def test_manufacturer_data(self) -> None:
    """What 'manufacturerData' answers."""
    one, other = self.one, self.other
    #  QByteArray QBluetoothDeviceInfo::manufacturerData(quint16
    #      manufacturerId) const
    self.assertAnswer(one.manufacturerData(2), QByteArray(b''))
    self.assertAnswer(other.manufacturerData(3), QByteArray(b''))

  def test_service_ids(self) -> None:
    """What 'serviceIds' answers."""
    one, other = self.one, self.other
    #  QList<QBluetoothUuid> QBluetoothDeviceInfo::serviceIds() const
    self.assertAnswer(one.serviceIds(), QList[QBluetoothUuid]([]))
    self.assertAnswer(other.serviceIds(), QList[QBluetoothUuid]([]))

  def test_service_data(self) -> None:
    """What 'serviceData' answers."""
    one, other = self.one, self.other
    #  QByteArray QBluetoothDeviceInfo::serviceData(const QBluetoothUuid
    #      &serviceId) const
    self.assertAnswer(
        one.serviceData(QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp)),
        QByteArray(b''))
    self.assertAnswer(other.serviceData(QBluetoothUuid()), QByteArray(b''))

  def test_core_configurations(self) -> None:
    """What 'coreConfigurations' answers."""
    one, other = self.one, self.other
    #  QBluetoothDeviceInfo::CoreConfigurations
    #      QBluetoothDeviceInfo::coreConfigurations() const
    self.assertAnswer(
        one.coreConfigurations(),
        QBluetoothDeviceInfo.CoreConfigurations.UnknownCoreConfiguration)
    self.assertAnswer(
        other.coreConfigurations(),
        QBluetoothDeviceInfo.CoreConfigurations.UnknownCoreConfiguration)

  def test_device_uuid(self) -> None:
    """What 'deviceUuid' answers."""
    one, other = self.one, self.other
    #  QBluetoothUuid QBluetoothDeviceInfo::deviceUuid() const
    self.assertAnswer(one.deviceUuid(), QBluetoothUuid())
    self.assertAnswer(other.deviceUuid(), QBluetoothUuid())

  def test_set_cached(self) -> None:
    """What 'setCached' answers."""
    one, other = self.one, self.other
    #  void QBluetoothDeviceInfo::setCached(bool cached)
    one.setCached(True)
    self.assertAnswer(one.isCached(), True)
    other.setCached(False)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QBluetoothDeviceInfo::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_rssi(self) -> None:
    """What 'setRssi' answers."""
    one, other = self.one, self.other
    #  void QBluetoothDeviceInfo::setRssi(qint16 signal)
    one.setRssi(2)
    self.assertAnswer(one.rssi(), 2)
    other.setRssi(3)
    self.assertAnswer(other.rssi(), 3)

  def test_set_service_uuids(self) -> None:
    """What 'setServiceUuids' answers."""
    one, other = self.one, self.other
    #  void QBluetoothDeviceInfo::setServiceUuids(const QList<QBluetoothUuid>
    #      &uuids)
    one.setServiceUuids(
        QList[QBluetoothUuid](
            [
                QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp),
                QBluetoothUuid(),
                QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp)]))
    self.assertAnswer(
        one.serviceUuids(),
        QList[QBluetoothUuid](
            [
                QBluetoothUuid(
                    QUuid('{00000001-0000-1000-8000-00805f9b34fb}')),
                QBluetoothUuid(),
                QBluetoothUuid(
                    QUuid('{00000001-0000-1000-8000-00805f9b34fb}'))]))
    other.setServiceUuids(
        QList[QBluetoothUuid](
            [
                QBluetoothUuid(),
                QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp),
                QBluetoothUuid()]))
    self.assertAnswer(
        other.serviceUuids(),
        QList[QBluetoothUuid](
            [
                QBluetoothUuid(),
                QBluetoothUuid(
                    QUuid('{00000001-0000-1000-8000-00805f9b34fb}')),
                QBluetoothUuid()]))

  def test_set_manufacturer_data(self) -> None:
    """What 'setManufacturerData' answers."""
    one, other = self.one, self.other
    #  bool QBluetoothDeviceInfo::setManufacturerData(quint16 manufacturerId,
    #      const QByteArray &data)
    self.assertAnswer(
        one.setManufacturerData(2, QByteArray(b'Hello World')), True)
    self.assertAnswer(
        other.setManufacturerData(3, QByteArray(b'abcdefgh')), True)
    self.assertAnswer(
        one.setManufacturerData(5, QByteArray(b'x=1; y=2')), True)
    self.assertAnswer(
        other.setManufacturerData(7, QByteArray(b'Hello World')), True)

  def test_set_service_data(self) -> None:
    """What 'setServiceData' answers."""
    one, other = self.one, self.other
    #  bool QBluetoothDeviceInfo::setServiceData(const QBluetoothUuid
    #      &serviceId, const QByteArray &data)
    self.assertAnswer(
        one.setServiceData(
            QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp),
            QByteArray(b'Hello World')),
        True)
    self.assertAnswer(
        one.serviceIds(),
        QList[QBluetoothUuid](
            [
                QBluetoothUuid(
                    QUuid('{00000001-0000-1000-8000-00805f9b34fb}'))]))
    self.assertAnswer(
        other.setServiceData(QBluetoothUuid(), QByteArray(b'abcdefgh')),
        True)
    self.assertAnswer(
        other.serviceIds(), QList[QBluetoothUuid]([QBluetoothUuid()]))
    self.assertAnswer(
        one.setServiceData(
            QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp),
            QByteArray(b'x=1; y=2')),
        True)
    self.assertAnswer(
        one.serviceIds(),
        QList[QBluetoothUuid](
            [
                QBluetoothUuid(
                    QUuid('{00000001-0000-1000-8000-00805f9b34fb}')),
                QBluetoothUuid(
                    QUuid('{00000001-0000-1000-8000-00805f9b34fb}'))]))
    self.assertAnswer(
        other.setServiceData(QBluetoothUuid(), QByteArray(b'Hello World')),
        True)
    self.assertAnswer(
        other.serviceIds(),
        QList[QBluetoothUuid]([QBluetoothUuid(), QBluetoothUuid()]))

  def test_set_core_configurations(self) -> None:
    """What 'setCoreConfigurations' answers."""
    one, other = self.one, self.other
    #  void QBluetoothDeviceInfo::setCoreConfigurations(
    #      QBluetoothDeviceInfo::CoreConfigurations coreConfigs)
    one.setCoreConfigurations(
        QBluetoothDeviceInfo.CoreConfigurations.LowEnergyCoreConfiguration)
    self.assertAnswer(
        one.coreConfigurations(),
        QBluetoothDeviceInfo.CoreConfigurations.LowEnergyCoreConfiguration)
    other.setCoreConfigurations(
        QBluetoothDeviceInfo.CoreConfigurations
        .BaseRateAndLowEnergyCoreConfiguration)
    self.assertAnswer(
        other.coreConfigurations(),
        QBluetoothDeviceInfo.CoreConfigurations
        .BaseRateAndLowEnergyCoreConfiguration)

  def test_set_device_uuid(self) -> None:
    """What 'setDeviceUuid' answers."""
    one, other = self.one, self.other
    #  void QBluetoothDeviceInfo::setDeviceUuid(const QBluetoothUuid &uuid)
    one.setDeviceUuid(QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp))
    self.assertAnswer(
        one.deviceUuid(),
        QBluetoothUuid(QUuid('{00000001-0000-1000-8000-00805f9b34fb}')))
    other.setDeviceUuid(QBluetoothUuid())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QBluetoothDeviceInfo &a, const
    #      QBluetoothDeviceInfo &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QBluetoothDeviceInfo(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QBluetoothDeviceInfo &a, const
    #      QBluetoothDeviceInfo &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QBluetoothDeviceInfo(), False)

  def test_made(self) -> None:
    """What a new QBluetoothDeviceInfo answers."""
    one, other = self.one, self.other
    #  QBluetoothDeviceInfo::QBluetoothDeviceInfo()
    made = QBluetoothDeviceInfo()
    #  QBluetoothDeviceInfo::QBluetoothDeviceInfo(const QBluetoothAddress
    #      &address, const QString &name, quint32 classOfDevice)
    made = QBluetoothDeviceInfo(QBluetoothAddress(2), 'Hello World', 2)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.address(), QBluetoothAddress('00:00:00:00:00:02'))
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.rssi(), 0)
    made = QBluetoothDeviceInfo(QBluetoothAddress(), 'abcdefgh', 3)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.rssi(), 0)
    #  QBluetoothDeviceInfo::QBluetoothDeviceInfo(const QBluetoothUuid &uuid,
    #      const QString &name, quint32 classOfDevice)
    made = QBluetoothDeviceInfo(
        QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp), 'Hello World', 2)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.rssi(), 0)
    self.assertAnswer(
        made.deviceUuid(),
        QBluetoothUuid(QUuid('{00000001-0000-1000-8000-00805f9b34fb}')))
    made = QBluetoothDeviceInfo(QBluetoothUuid(), 'abcdefgh', 3)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.rssi(), 0)
    #  QBluetoothDeviceInfo::QBluetoothDeviceInfo(const QBluetoothDeviceInfo
    #      &other)
    made = QBluetoothDeviceInfo(other)
    made = QBluetoothDeviceInfo(one)
