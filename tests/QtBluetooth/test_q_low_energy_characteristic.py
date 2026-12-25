"""
TestQLowEnergyCharacteristic asks each function of QLowEnergyCharacteristic
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetoothUuid, QLowEnergyCharacteristic
from cutienator.QtBluetooth import QLowEnergyDescriptor
from cutienator.QtCore import QByteArray

from tests.charon_test import CharonTest


class TestQLowEnergyCharacteristic(CharonTest):
  """The functions of QLowEnergyCharacteristic."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLowEnergyCharacteristic()
    self.other = QLowEnergyCharacteristic()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QLowEnergyCharacteristic::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_uuid(self) -> None:
    """What 'uuid' answers."""
    one, other = self.one, self.other
    #  QBluetoothUuid QLowEnergyCharacteristic::uuid() const
    self.assertAnswer(one.uuid(), QBluetoothUuid())
    self.assertAnswer(other.uuid(), QBluetoothUuid())

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QByteArray QLowEnergyCharacteristic::value() const
    self.assertAnswer(one.value(), QByteArray(b''))
    self.assertAnswer(other.value(), QByteArray(b''))

  def test_properties(self) -> None:
    """What 'properties' answers."""
    one, other = self.one, self.other
    #  QLowEnergyCharacteristic::PropertyTypes
    #      QLowEnergyCharacteristic::properties() const
    self.assertAnswer(
        one.properties(), QLowEnergyCharacteristic.PropertyTypes.Unknown)
    self.assertAnswer(
        other.properties(), QLowEnergyCharacteristic.PropertyTypes.Unknown)

  def test_descriptor(self) -> None:
    """What 'descriptor' answers."""
    one, other = self.one, self.other
    #  QLowEnergyDescriptor QLowEnergyCharacteristic::descriptor(const
    #      QBluetoothUuid &uuid) const
    given = one.descriptor(QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp))
    self.assertIs(type(given), QLowEnergyDescriptor)
    given = other.descriptor(QBluetoothUuid())
    self.assertIs(type(given), QLowEnergyDescriptor)

  def test_descriptors(self) -> None:
    """What 'descriptors' answers."""
    one, other = self.one, self.other
    #  QList<QLowEnergyDescriptor> QLowEnergyCharacteristic::descriptors()
    #      const
    self.assertEqual(len(one.descriptors()), 0)
    self.assertEqual(len(other.descriptors()), 0)

  def test_client_characteristic_configuration(self) -> None:
    """What 'clientCharacteristicConfiguration' answers."""
    one, other = self.one, self.other
    #  QLowEnergyDescriptor
    #      QLowEnergyCharacteristic::clientCharacteristicConfiguration()
    #      const
    given = one.clientCharacteristicConfiguration()
    self.assertIs(type(given), QLowEnergyDescriptor)
    given = other.clientCharacteristicConfiguration()
    self.assertIs(type(given), QLowEnergyDescriptor)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QLowEnergyCharacteristic::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLowEnergyCharacteristic &a, const
    #      QLowEnergyCharacteristic &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLowEnergyCharacteristic(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLowEnergyCharacteristic &a, const
    #      QLowEnergyCharacteristic &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLowEnergyCharacteristic(), False)

  def test_made(self) -> None:
    """What a new QLowEnergyCharacteristic answers."""
    one, other = self.one, self.other
    #  QLowEnergyCharacteristic::QLowEnergyCharacteristic()
    made = QLowEnergyCharacteristic()
    #  QLowEnergyCharacteristic::QLowEnergyCharacteristic(const
    #      QLowEnergyCharacteristic &other)
    made = QLowEnergyCharacteristic(other)
    made = QLowEnergyCharacteristic(one)
