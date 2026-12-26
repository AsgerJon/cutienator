"""
TestQLowEnergyDescriptorData asks each function of QLowEnergyDescriptorData
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QBluetooth, QBluetoothUuid
from cutienator.QtBluetooth import QLowEnergyDescriptorData
from cutienator.QtCore import QByteArray, QUuid

from tests.charon_test import CharonTest


class TestQLowEnergyDescriptorData(CharonTest):
  """The functions of QLowEnergyDescriptorData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLowEnergyDescriptorData()
    self.other = QLowEnergyDescriptorData()

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QByteArray QLowEnergyDescriptorData::value() const
    self.assertAnswer(one.value(), QByteArray(b''))
    self.assertAnswer(other.value(), QByteArray(b''))

  def test_uuid(self) -> None:
    """What 'uuid' answers."""
    one, other = self.one, self.other
    #  QBluetoothUuid QLowEnergyDescriptorData::uuid() const
    self.assertAnswer(one.uuid(), QBluetoothUuid())
    self.assertAnswer(other.uuid(), QBluetoothUuid())

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QLowEnergyDescriptorData::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_readable(self) -> None:
    """What 'isReadable' answers."""
    one, other = self.one, self.other
    #  bool QLowEnergyDescriptorData::isReadable() const
    self.assertAnswer(one.isReadable(), True)
    self.assertAnswer(other.isReadable(), True)

  def test_read_constraints(self) -> None:
    """What 'readConstraints' answers."""
    one, other = self.one, self.other
    #  QBluetooth::AttAccessConstraints
    #      QLowEnergyDescriptorData::readConstraints() const
    self.assertAnswer(
        one.readConstraints(), QBluetooth.AttAccessConstraints(0))
    self.assertAnswer(
        other.readConstraints(), QBluetooth.AttAccessConstraints(0))

  def test_is_writable(self) -> None:
    """What 'isWritable' answers."""
    one, other = self.one, self.other
    #  bool QLowEnergyDescriptorData::isWritable() const
    self.assertAnswer(one.isWritable(), True)
    self.assertAnswer(other.isWritable(), True)

  def test_write_constraints(self) -> None:
    """What 'writeConstraints' answers."""
    one, other = self.one, self.other
    #  QBluetooth::AttAccessConstraints
    #      QLowEnergyDescriptorData::writeConstraints() const
    self.assertAnswer(
        one.writeConstraints(), QBluetooth.AttAccessConstraints(0))
    self.assertAnswer(
        other.writeConstraints(), QBluetooth.AttAccessConstraints(0))

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyDescriptorData::setValue(const QByteArray &value)
    one.setValue(QByteArray(b'Hello World'))
    self.assertAnswer(one.value(), QByteArray(b'Hello World'))
    other.setValue(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.value(), QByteArray(b'abcdefgh'))

  def test_set_uuid(self) -> None:
    """What 'setUuid' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyDescriptorData::setUuid(const QBluetoothUuid &uuid)
    one.setUuid(QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp))
    self.assertAnswer(
        one.uuid(),
        QBluetoothUuid(QUuid('{00000001-0000-1000-8000-00805f9b34fb}')))
    self.assertAnswer(one.isValid(), True)
    other.setUuid(QBluetoothUuid())

  def test_set_read_permissions(self) -> None:
    """What 'setReadPermissions' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyDescriptorData::setReadPermissions(bool readable,
    #      QBluetooth::AttAccessConstraints constraints)
    one.setReadPermissions(
        True, QBluetooth.AttAccessConstraints.AttAuthorizationRequired)
    self.assertAnswer(
        one.readConstraints(),
        QBluetooth.AttAccessConstraints.AttAuthorizationRequired)
    other.setReadPermissions(
        False, QBluetooth.AttAccessConstraints.AttEncryptionRequired)
    self.assertAnswer(other.isReadable(), False)
    self.assertAnswer(
        other.readConstraints(),
        QBluetooth.AttAccessConstraints.AttEncryptionRequired)
    one.setReadPermissions(True)
    self.assertAnswer(
        one.readConstraints(), QBluetooth.AttAccessConstraints(0))

  def test_set_write_permissions(self) -> None:
    """What 'setWritePermissions' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyDescriptorData::setWritePermissions(bool writable,
    #      QBluetooth::AttAccessConstraints constraints)
    one.setWritePermissions(
        True, QBluetooth.AttAccessConstraints.AttAuthorizationRequired)
    self.assertAnswer(
        one.writeConstraints(),
        QBluetooth.AttAccessConstraints.AttAuthorizationRequired)
    other.setWritePermissions(
        False, QBluetooth.AttAccessConstraints.AttEncryptionRequired)
    self.assertAnswer(other.isWritable(), False)
    self.assertAnswer(
        other.writeConstraints(),
        QBluetooth.AttAccessConstraints.AttEncryptionRequired)
    one.setWritePermissions(True)
    self.assertAnswer(
        one.writeConstraints(), QBluetooth.AttAccessConstraints(0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLowEnergyDescriptorData &a, const
    #      QLowEnergyDescriptorData &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLowEnergyDescriptorData(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLowEnergyDescriptorData &a, const
    #      QLowEnergyDescriptorData &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLowEnergyDescriptorData(), False)

  def test_made(self) -> None:
    """What a new QLowEnergyDescriptorData answers."""
    one, other = self.one, self.other
    #  QLowEnergyDescriptorData::QLowEnergyDescriptorData()
    made = QLowEnergyDescriptorData()
    #  QLowEnergyDescriptorData::QLowEnergyDescriptorData(const
    #      QBluetoothUuid &uuid, const QByteArray &value)
    made = QLowEnergyDescriptorData(
        QBluetoothUuid(QBluetoothUuid.ProtocolUuid.Sdp),
        QByteArray(b'Hello World'))
    self.assertAnswer(made.value(), QByteArray(b'Hello World'))
    self.assertAnswer(
        made.uuid(),
        QBluetoothUuid(QUuid('{00000001-0000-1000-8000-00805f9b34fb}')))
    self.assertAnswer(made.isValid(), True)
    made = QLowEnergyDescriptorData(
        QBluetoothUuid(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.value(), QByteArray(b'abcdefgh'))
    #  QLowEnergyDescriptorData::QLowEnergyDescriptorData(const
    #      QLowEnergyDescriptorData &other)
    made = QLowEnergyDescriptorData(other)
    made = QLowEnergyDescriptorData(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyDescriptorData::swap(QLowEnergyDescriptorData &other)
    one.swap(other)
    other.swap(one)
