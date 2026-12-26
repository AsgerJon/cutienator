"""
TestQLowEnergyCharacteristicData asks each function of
QLowEnergyCharacteristicData what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetooth, QBluetoothUuid
from cutienator.QtBluetooth import QLowEnergyCharacteristic
from cutienator.QtBluetooth import QLowEnergyCharacteristicData
from cutienator.QtBluetooth import QLowEnergyDescriptorData
from cutienator.QtCore import QByteArray, QList, QUuid

from tests.charon_test import CharonTest


class TestQLowEnergyCharacteristicData(CharonTest):
  """The functions of QLowEnergyCharacteristicData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLowEnergyCharacteristicData()
    self.other = QLowEnergyCharacteristicData()

  def test_uuid(self) -> None:
    """What 'uuid' answers."""
    one, other = self.one, self.other
    #  QBluetoothUuid QLowEnergyCharacteristicData::uuid() const
    self.assertAnswer(one.uuid(), QBluetoothUuid())
    self.assertAnswer(other.uuid(), QBluetoothUuid())

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QByteArray QLowEnergyCharacteristicData::value() const
    self.assertAnswer(one.value(), QByteArray(b''))
    self.assertAnswer(other.value(), QByteArray(b''))

  def test_properties(self) -> None:
    """What 'properties' answers."""
    one, other = self.one, self.other
    #  QLowEnergyCharacteristic::PropertyTypes
    #      QLowEnergyCharacteristicData::properties() const
    self.assertAnswer(
        one.properties(), QLowEnergyCharacteristic.PropertyTypes.Unknown)
    self.assertAnswer(
        other.properties(), QLowEnergyCharacteristic.PropertyTypes.Unknown)

  def test_descriptors(self) -> None:
    """What 'descriptors' answers."""
    one, other = self.one, self.other
    #  QList<QLowEnergyDescriptorData>
    #      QLowEnergyCharacteristicData::descriptors() const
    self.assertEqual(len(one.descriptors()), 0)
    self.assertEqual(len(other.descriptors()), 0)

  def test_read_constraints(self) -> None:
    """What 'readConstraints' answers."""
    one, other = self.one, self.other
    #  QBluetooth::AttAccessConstraints
    #      QLowEnergyCharacteristicData::readConstraints() const
    self.assertAnswer(
        one.readConstraints(), QBluetooth.AttAccessConstraints(0))
    self.assertAnswer(
        other.readConstraints(), QBluetooth.AttAccessConstraints(0))

  def test_write_constraints(self) -> None:
    """What 'writeConstraints' answers."""
    one, other = self.one, self.other
    #  QBluetooth::AttAccessConstraints
    #      QLowEnergyCharacteristicData::writeConstraints() const
    self.assertAnswer(
        one.writeConstraints(), QBluetooth.AttAccessConstraints(0))
    self.assertAnswer(
        other.writeConstraints(), QBluetooth.AttAccessConstraints(0))

  def test_minimum_value_length(self) -> None:
    """What 'minimumValueLength' answers."""
    one, other = self.one, self.other
    #  int QLowEnergyCharacteristicData::minimumValueLength() const
    self.assertAnswer(one.minimumValueLength(), 0)
    self.assertAnswer(other.minimumValueLength(), 0)

  def test_maximum_value_length(self) -> None:
    """What 'maximumValueLength' answers."""
    one, other = self.one, self.other
    #  int QLowEnergyCharacteristicData::maximumValueLength() const
    self.assertAnswer(one.maximumValueLength(), 2147483647)
    self.assertAnswer(other.maximumValueLength(), 2147483647)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QLowEnergyCharacteristicData::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_set_uuid(self) -> None:
    """What 'setUuid' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyCharacteristicData::setUuid(const QBluetoothUuid &uuid)
    one.setUuid(QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp))
    self.assertAnswer(
        one.uuid(),
        QBluetoothUuid(QUuid('{00000001-0000-1000-8000-00805f9b34fb}')))
    self.assertAnswer(one.isValid(), True)
    other.setUuid(QBluetoothUuid())

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyCharacteristicData::setValue(const QByteArray &value)
    one.setValue(QByteArray(b'Hello World'))
    self.assertAnswer(one.value(), QByteArray(b'Hello World'))
    other.setValue(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.value(), QByteArray(b'abcdefgh'))

  def test_set_properties(self) -> None:
    """What 'setProperties' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyCharacteristicData::setProperties(
    #      QLowEnergyCharacteristic::PropertyTypes properties)
    one.setProperties(QLowEnergyCharacteristic.PropertyTypes.Broadcasting)
    self.assertAnswer(
        one.properties(),
        QLowEnergyCharacteristic.PropertyTypes.Broadcasting)
    other.setProperties(
        QLowEnergyCharacteristic.PropertyTypes.ExtendedProperty)
    self.assertAnswer(
        other.properties(),
        QLowEnergyCharacteristic.PropertyTypes.ExtendedProperty)

  def test_set_descriptors(self) -> None:
    """What 'setDescriptors' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyCharacteristicData::setDescriptors(const
    #      QList<QLowEnergyDescriptorData> &descriptors)
    one.setDescriptors(
        QList[QLowEnergyDescriptorData](
            [
                QLowEnergyDescriptorData(),
                QLowEnergyDescriptorData(),
                QLowEnergyDescriptorData()]))
    other.setDescriptors(
        QList[QLowEnergyDescriptorData](
            [
                QLowEnergyDescriptorData(),
                QLowEnergyDescriptorData(),
                QLowEnergyDescriptorData()]))

  def test_set_read_constraints(self) -> None:
    """What 'setReadConstraints' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyCharacteristicData::setReadConstraints(QBluetooth::AttA
    #      ccessConstraints constraints)
    one.setReadConstraints(
        QBluetooth.AttAccessConstraints.AttAuthorizationRequired)
    self.assertAnswer(
        one.readConstraints(),
        QBluetooth.AttAccessConstraints.AttAuthorizationRequired)
    other.setReadConstraints(
        QBluetooth.AttAccessConstraints.AttEncryptionRequired)
    self.assertAnswer(
        other.readConstraints(),
        QBluetooth.AttAccessConstraints.AttEncryptionRequired)

  def test_set_write_constraints(self) -> None:
    """What 'setWriteConstraints' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyCharacteristicData::setWriteConstraints(QBluetooth::Att
    #      AccessConstraints constraints)
    one.setWriteConstraints(
        QBluetooth.AttAccessConstraints.AttAuthorizationRequired)
    self.assertAnswer(
        one.writeConstraints(),
        QBluetooth.AttAccessConstraints.AttAuthorizationRequired)
    other.setWriteConstraints(
        QBluetooth.AttAccessConstraints.AttEncryptionRequired)
    self.assertAnswer(
        other.writeConstraints(),
        QBluetooth.AttAccessConstraints.AttEncryptionRequired)

  def test_set_value_length(self) -> None:
    """What 'setValueLength' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyCharacteristicData::setValueLength(int minimum, int
    #      maximum)
    one.setValueLength(2, 3)
    self.assertAnswer(one.minimumValueLength(), 2)
    self.assertAnswer(one.maximumValueLength(), 3)
    other.setValueLength(3, 5)
    self.assertAnswer(other.minimumValueLength(), 3)
    self.assertAnswer(other.maximumValueLength(), 5)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLowEnergyCharacteristicData &a, const
    #      QLowEnergyCharacteristicData &b)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLowEnergyCharacteristicData(), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLowEnergyCharacteristicData &a, const
    #      QLowEnergyCharacteristicData &b)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLowEnergyCharacteristicData(), True)

  def test_made(self) -> None:
    """What a new QLowEnergyCharacteristicData answers."""
    one, other = self.one, self.other
    #  QLowEnergyCharacteristicData::QLowEnergyCharacteristicData()
    made = QLowEnergyCharacteristicData()
    #  QLowEnergyCharacteristicData::QLowEnergyCharacteristicData(const
    #      QLowEnergyCharacteristicData &other)
    made = QLowEnergyCharacteristicData(other)
    made = QLowEnergyCharacteristicData(one)

  def test_add_descriptor(self) -> None:
    """What 'addDescriptor' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyCharacteristicData::addDescriptor(const
    #      QLowEnergyDescriptorData &descriptor)
    one.addDescriptor(QLowEnergyDescriptorData())
    other.addDescriptor(QLowEnergyDescriptorData())

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyCharacteristicData::swap(QLowEnergyCharacteristicData
    #      &other)
    one.swap(other)
    other.swap(one)
