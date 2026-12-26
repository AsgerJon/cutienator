"""
TestQLowEnergyAdvertisingData asks each function of QLowEnergyAdvertisingData
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetoothUuid, QLowEnergyAdvertisingData
from cutienator.QtCore import QByteArray, QList, QUuid

from tests.charon_test import CharonTest


class TestQLowEnergyAdvertisingData(CharonTest):
  """The functions of QLowEnergyAdvertisingData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLowEnergyAdvertisingData()
    self.other = QLowEnergyAdvertisingData()

  def test_invalid_manufacturer_id(self) -> None:
    """What 'invalidManufacturerId' answers."""
    #  quint16 QLowEnergyAdvertisingData::invalidManufacturerId()
    self.assertAnswer(
        QLowEnergyAdvertisingData.invalidManufacturerId(), 65535)

  def test_local_name(self) -> None:
    """What 'localName' answers."""
    one, other = self.one, self.other
    #  QString QLowEnergyAdvertisingData::localName() const
    self.assertAnswer(one.localName(), '')
    self.assertAnswer(other.localName(), '')

  def test_manufacturer_id(self) -> None:
    """What 'manufacturerId' answers."""
    one, other = self.one, self.other
    #  quint16 QLowEnergyAdvertisingData::manufacturerId() const
    self.assertAnswer(one.manufacturerId(), 65535)
    self.assertAnswer(other.manufacturerId(), 65535)

  def test_manufacturer_data(self) -> None:
    """What 'manufacturerData' answers."""
    one, other = self.one, self.other
    #  QByteArray QLowEnergyAdvertisingData::manufacturerData() const
    self.assertAnswer(one.manufacturerData(), QByteArray(b''))
    self.assertAnswer(other.manufacturerData(), QByteArray(b''))

  def test_include_power_level(self) -> None:
    """What 'includePowerLevel' answers."""
    one, other = self.one, self.other
    #  bool QLowEnergyAdvertisingData::includePowerLevel() const
    self.assertAnswer(one.includePowerLevel(), False)
    self.assertAnswer(other.includePowerLevel(), False)

  def test_discoverability(self) -> None:
    """What 'discoverability' answers."""
    one, other = self.one, self.other
    #  Discoverability QLowEnergyAdvertisingData::discoverability() const
    self.assertAnswer(
        one.discoverability(),
        QLowEnergyAdvertisingData.Discoverability.DiscoverabilityNone)
    self.assertAnswer(
        other.discoverability(),
        QLowEnergyAdvertisingData.Discoverability.DiscoverabilityNone)

  def test_services(self) -> None:
    """What 'services' answers."""
    one, other = self.one, self.other
    #  QList<QBluetoothUuid> QLowEnergyAdvertisingData::services() const
    self.assertAnswer(one.services(), QList[QBluetoothUuid]([]))
    self.assertAnswer(other.services(), QList[QBluetoothUuid]([]))

  def test_raw_data(self) -> None:
    """What 'rawData' answers."""
    one, other = self.one, self.other
    #  QByteArray QLowEnergyAdvertisingData::rawData() const
    self.assertAnswer(one.rawData(), QByteArray(b''))
    self.assertAnswer(other.rawData(), QByteArray(b''))

  def test_set_local_name(self) -> None:
    """What 'setLocalName' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyAdvertisingData::setLocalName(const QString &name)
    one.setLocalName('Hello World')
    self.assertAnswer(one.localName(), 'Hello World')
    other.setLocalName('abcdefgh')
    self.assertAnswer(other.localName(), 'abcdefgh')

  def test_set_manufacturer_data(self) -> None:
    """What 'setManufacturerData' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyAdvertisingData::setManufacturerData(quint16 id, const
    #      QByteArray &data)
    one.setManufacturerData(2, QByteArray(b'Hello World'))
    self.assertAnswer(one.manufacturerId(), 2)
    self.assertAnswer(one.manufacturerData(), QByteArray(b'Hello World'))
    other.setManufacturerData(3, QByteArray(b'abcdefgh'))
    self.assertAnswer(other.manufacturerId(), 3)
    self.assertAnswer(other.manufacturerData(), QByteArray(b'abcdefgh'))

  def test_set_include_power_level(self) -> None:
    """What 'setIncludePowerLevel' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyAdvertisingData::setIncludePowerLevel(bool doInclude)
    one.setIncludePowerLevel(True)
    self.assertAnswer(one.includePowerLevel(), True)
    other.setIncludePowerLevel(False)

  def test_set_discoverability(self) -> None:
    """What 'setDiscoverability' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyAdvertisingData::setDiscoverability(Discoverability
    #      mode)
    one.setDiscoverability(
        QLowEnergyAdvertisingData.Discoverability.DiscoverabilityLimited)
    self.assertAnswer(
        one.discoverability(),
        QLowEnergyAdvertisingData.Discoverability.DiscoverabilityLimited)
    other.setDiscoverability(
        QLowEnergyAdvertisingData.Discoverability.DiscoverabilityGeneral)
    self.assertAnswer(
        other.discoverability(),
        QLowEnergyAdvertisingData.Discoverability.DiscoverabilityGeneral)

  def test_set_services(self) -> None:
    """What 'setServices' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyAdvertisingData::setServices(const
    #      QList<QBluetoothUuid> &services)
    one.setServices(
        QList[QBluetoothUuid](
            [
                QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp),
                QBluetoothUuid(),
                QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp)]))
    self.assertAnswer(
        one.services(),
        QList[QBluetoothUuid](
            [
                QBluetoothUuid(
                    QUuid('{00000001-0000-1000-8000-00805f9b34fb}')),
                QBluetoothUuid(),
                QBluetoothUuid(
                    QUuid('{00000001-0000-1000-8000-00805f9b34fb}'))]))
    other.setServices(
        QList[QBluetoothUuid](
            [
                QBluetoothUuid(),
                QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp),
                QBluetoothUuid()]))
    self.assertAnswer(
        other.services(),
        QList[QBluetoothUuid](
            [
                QBluetoothUuid(),
                QBluetoothUuid(
                    QUuid('{00000001-0000-1000-8000-00805f9b34fb}')),
                QBluetoothUuid()]))

  def test_set_raw_data(self) -> None:
    """What 'setRawData' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyAdvertisingData::setRawData(const QByteArray &data)
    one.setRawData(QByteArray(b'Hello World'))
    self.assertAnswer(one.rawData(), QByteArray(b'Hello World'))
    other.setRawData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.rawData(), QByteArray(b'abcdefgh'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLowEnergyAdvertisingData &a, const
    #      QLowEnergyAdvertisingData &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLowEnergyAdvertisingData(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLowEnergyAdvertisingData &a, const
    #      QLowEnergyAdvertisingData &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLowEnergyAdvertisingData(), False)

  def test_made(self) -> None:
    """What a new QLowEnergyAdvertisingData answers."""
    one, other = self.one, self.other
    #  QLowEnergyAdvertisingData::QLowEnergyAdvertisingData()
    made = QLowEnergyAdvertisingData()
    #  QLowEnergyAdvertisingData::QLowEnergyAdvertisingData(const
    #      QLowEnergyAdvertisingData &other)
    made = QLowEnergyAdvertisingData(other)
    made = QLowEnergyAdvertisingData(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyAdvertisingData::swap(QLowEnergyAdvertisingData &other)
    one.swap(other)
    other.swap(one)
