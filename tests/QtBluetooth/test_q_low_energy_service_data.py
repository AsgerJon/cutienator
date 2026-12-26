"""
TestQLowEnergyServiceData asks each function of QLowEnergyServiceData what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetoothUuid
from cutienator.QtBluetooth import QLowEnergyCharacteristicData
from cutienator.QtBluetooth import QLowEnergyServiceData
from cutienator.QtCore import QList, QUuid

from tests.charon_test import CharonTest


class TestQLowEnergyServiceData(CharonTest):
  """The functions of QLowEnergyServiceData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLowEnergyServiceData()
    self.other = QLowEnergyServiceData()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  ServiceType QLowEnergyServiceData::type() const
    self.assertAnswer(
        one.type(), QLowEnergyServiceData.ServiceType.ServiceTypePrimary)
    self.assertAnswer(
        other.type(), QLowEnergyServiceData.ServiceType.ServiceTypePrimary)

  def test_uuid(self) -> None:
    """What 'uuid' answers."""
    one, other = self.one, self.other
    #  QBluetoothUuid QLowEnergyServiceData::uuid() const
    self.assertAnswer(one.uuid(), QBluetoothUuid())
    self.assertAnswer(other.uuid(), QBluetoothUuid())

  def test_included_services(self) -> None:
    """What 'includedServices' answers."""
    one, other = self.one, self.other
    #  QList<QLowEnergyService *> QLowEnergyServiceData::includedServices()
    #      const
    self.assertEqual(len(one.includedServices()), 0)
    self.assertEqual(len(other.includedServices()), 0)

  def test_characteristics(self) -> None:
    """What 'characteristics' answers."""
    one, other = self.one, self.other
    #  QList<QLowEnergyCharacteristicData>
    #      QLowEnergyServiceData::characteristics() const
    self.assertEqual(len(one.characteristics()), 0)
    self.assertEqual(len(other.characteristics()), 0)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QLowEnergyServiceData::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyServiceData::setType(ServiceType type)
    one.setType(QLowEnergyServiceData.ServiceType.ServiceTypePrimary)
    other.setType(QLowEnergyServiceData.ServiceType.ServiceTypeSecondary)
    self.assertAnswer(
        other.type(), QLowEnergyServiceData.ServiceType.ServiceTypeSecondary)

  def test_set_uuid(self) -> None:
    """What 'setUuid' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyServiceData::setUuid(const QBluetoothUuid &uuid)
    one.setUuid(QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp))
    self.assertAnswer(
        one.uuid(),
        QBluetoothUuid(QUuid('{00000001-0000-1000-8000-00805f9b34fb}')))
    self.assertAnswer(one.isValid(), True)
    other.setUuid(QBluetoothUuid())

  def test_set_characteristics(self) -> None:
    """What 'setCharacteristics' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyServiceData::setCharacteristics(const
    #      QList<QLowEnergyCharacteristicData> &characteristics)
    one.setCharacteristics(
        QList[QLowEnergyCharacteristicData](
            [
                QLowEnergyCharacteristicData(),
                QLowEnergyCharacteristicData(),
                QLowEnergyCharacteristicData()]))
    other.setCharacteristics(
        QList[QLowEnergyCharacteristicData](
            [
                QLowEnergyCharacteristicData(),
                QLowEnergyCharacteristicData(),
                QLowEnergyCharacteristicData()]))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLowEnergyServiceData &a, const
    #      QLowEnergyServiceData &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLowEnergyServiceData(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLowEnergyServiceData &a, const
    #      QLowEnergyServiceData &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLowEnergyServiceData(), False)

  def test_made(self) -> None:
    """What a new QLowEnergyServiceData answers."""
    one, other = self.one, self.other
    #  QLowEnergyServiceData::QLowEnergyServiceData()
    made = QLowEnergyServiceData()
    #  QLowEnergyServiceData::QLowEnergyServiceData(const
    #      QLowEnergyServiceData &other)
    made = QLowEnergyServiceData(other)
    made = QLowEnergyServiceData(one)

  def test_add_characteristic(self) -> None:
    """What 'addCharacteristic' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyServiceData::addCharacteristic(const
    #      QLowEnergyCharacteristicData &characteristic)
    one.addCharacteristic(QLowEnergyCharacteristicData())
    other.addCharacteristic(QLowEnergyCharacteristicData())

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyServiceData::swap(QLowEnergyServiceData &other)
    one.swap(other)
    other.swap(one)
