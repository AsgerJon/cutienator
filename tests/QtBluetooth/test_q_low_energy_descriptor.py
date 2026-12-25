"""
TestQLowEnergyDescriptor asks each function of QLowEnergyDescriptor what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetoothUuid, QLowEnergyDescriptor
from cutienator.QtCore import QByteArray

from tests.charon_test import CharonTest


class TestQLowEnergyDescriptor(CharonTest):
  """The functions of QLowEnergyDescriptor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLowEnergyDescriptor()
    self.other = QLowEnergyDescriptor()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QLowEnergyDescriptor::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QByteArray QLowEnergyDescriptor::value() const
    self.assertAnswer(one.value(), QByteArray(b''))
    self.assertAnswer(other.value(), QByteArray(b''))

  def test_uuid(self) -> None:
    """What 'uuid' answers."""
    one, other = self.one, self.other
    #  QBluetoothUuid QLowEnergyDescriptor::uuid() const
    self.assertAnswer(one.uuid(), QBluetoothUuid())
    self.assertAnswer(other.uuid(), QBluetoothUuid())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QLowEnergyDescriptor::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QBluetoothUuid::DescriptorType QLowEnergyDescriptor::type() const
    self.assertAnswer(
        one.type(), QBluetoothUuid.DescriptorType.UnknownDescriptorType)
    self.assertAnswer(
        other.type(), QBluetoothUuid.DescriptorType.UnknownDescriptorType)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLowEnergyDescriptor &a, const
    #      QLowEnergyDescriptor &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLowEnergyDescriptor(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLowEnergyDescriptor &a, const
    #      QLowEnergyDescriptor &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLowEnergyDescriptor(), False)

  def test_made(self) -> None:
    """What a new QLowEnergyDescriptor answers."""
    one, other = self.one, self.other
    #  QLowEnergyDescriptor::QLowEnergyDescriptor()
    made = QLowEnergyDescriptor()
    #  QLowEnergyDescriptor::QLowEnergyDescriptor(const QLowEnergyDescriptor
    #      &other)
    made = QLowEnergyDescriptor(other)
    made = QLowEnergyDescriptor(one)
