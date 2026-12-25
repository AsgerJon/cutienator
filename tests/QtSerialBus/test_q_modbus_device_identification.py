"""
TestQModbusDeviceIdentification asks each function of
QModbusDeviceIdentification what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList
from cutienator.QtSerialBus import QModbusDeviceIdentification

from tests.charon_test import CharonTest


class TestQModbusDeviceIdentification(CharonTest):
  """The functions of QModbusDeviceIdentification."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModbusDeviceIdentification()
    self.other = QModbusDeviceIdentification()

  def test_from_byte_array(self) -> None:
    """What 'fromByteArray' answers."""
    #  QModbusDeviceIdentification
    #      QModbusDeviceIdentification::fromByteArray(const QByteArray &ba)
    given = QModbusDeviceIdentification.fromByteArray(
        QByteArray(b'Hello World'))
    self.assertIs(type(given), QModbusDeviceIdentification)
    given = QModbusDeviceIdentification.fromByteArray(
        QByteArray(b'abcdefgh'))
    self.assertIs(type(given), QModbusDeviceIdentification)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QModbusDeviceIdentification::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_object_ids(self) -> None:
    """What 'objectIds' answers."""
    one, other = self.one, self.other
    #  QList<int> QModbusDeviceIdentification::objectIds() const
    self.assertAnswer(one.objectIds(), QList[int]([]))
    self.assertAnswer(other.objectIds(), QList[int]([]))

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QModbusDeviceIdentification::contains(uint objectId) const
    self.assertAnswer(one.contains(2), False)
    self.assertAnswer(other.contains(3), False)
    self.assertAnswer(one.contains(5), False)
    self.assertAnswer(other.contains(7), False)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QByteArray QModbusDeviceIdentification::value(uint objectId) const
    self.assertAnswer(one.value(2), QByteArray(b''))
    self.assertAnswer(other.value(3), QByteArray(b''))

  def test_conformity_level(self) -> None:
    """What 'conformityLevel' answers."""
    one, other = self.one, self.other
    #  ConformityLevel QModbusDeviceIdentification::conformityLevel() const
    self.assertAnswer(
        one.conformityLevel(),
        QModbusDeviceIdentification.ConformityLevel.BasicConformityLevel)
    self.assertAnswer(
        other.conformityLevel(),
        QModbusDeviceIdentification.ConformityLevel.BasicConformityLevel)

  def test_set_conformity_level(self) -> None:
    """What 'setConformityLevel' answers."""
    one, other = self.one, self.other
    #  void QModbusDeviceIdentification::setConformityLevel(ConformityLevel
    #      level)
    one.setConformityLevel(
        QModbusDeviceIdentification.ConformityLevel.BasicConformityLevel)
    other.setConformityLevel(
        QModbusDeviceIdentification.ConformityLevel
        .ExtendedIndividualConformityLevel)
    self.assertAnswer(
        other.conformityLevel(),
        QModbusDeviceIdentification.ConformityLevel
        .ExtendedIndividualConformityLevel)

  def test_made(self) -> None:
    """What a new QModbusDeviceIdentification answers."""
    one, other = self.one, self.other
    #  QModbusDeviceIdentification::QModbusDeviceIdentification()
    made = QModbusDeviceIdentification()
    #  QModbusDeviceIdentification::QModbusDeviceIdentification(const
    #      QModbusDeviceIdentification &other)
    made = QModbusDeviceIdentification(other)
    made = QModbusDeviceIdentification(one)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QModbusDeviceIdentification::remove(uint objectId)
    one.remove(2)
    other.remove(3)

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  bool QModbusDeviceIdentification::insert(uint objectId, const
    #      QByteArray &data)
    self.assertAnswer(one.insert(2, QByteArray(b'Hello World')), True)
    self.assertAnswer(one.objectIds(), QList[int]([2]))
    self.assertAnswer(other.insert(3, QByteArray(b'abcdefgh')), True)
    self.assertAnswer(other.objectIds(), QList[int]([3]))
    self.assertAnswer(one.insert(5, QByteArray(b'x=1; y=2')), True)
    self.assertAnswer(one.objectIds(), QList[int]([2, 5]))
    self.assertAnswer(other.insert(7, QByteArray(b'Hello World')), True)
    self.assertAnswer(other.objectIds(), QList[int]([3, 7]))
