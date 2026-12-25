"""
TestQModbusDataUnit asks each function of QModbusDataUnit what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtSerialBus import QModbusDataUnit

from tests.charon_test import CharonTest


class TestQModbusDataUnit(CharonTest):
  """The functions of QModbusDataUnit."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModbusDataUnit(
        QModbusDataUnit.RegisterType.DiscreteInputs, 2, 2)
    self.other = QModbusDataUnit()

  def test_register_type(self) -> None:
    """What 'registerType' answers."""
    one, other = self.one, self.other
    #  RegisterType QModbusDataUnit::registerType() const
    self.assertAnswer(
        one.registerType(), QModbusDataUnit.RegisterType.DiscreteInputs)
    self.assertAnswer(
        other.registerType(), QModbusDataUnit.RegisterType.Invalid)

  def test_start_address(self) -> None:
    """What 'startAddress' answers."""
    one, other = self.one, self.other
    #  int QModbusDataUnit::startAddress() const
    self.assertAnswer(one.startAddress(), 2)
    self.assertAnswer(other.startAddress(), -1)

  def test_values(self) -> None:
    """What 'values' answers."""
    one, other = self.one, self.other
    #  QList<quint16> QModbusDataUnit::values() const
    self.assertAnswer(one.values(), QList['quint16']([0, 0]))
    self.assertAnswer(other.values(), QList['quint16']([]))

  def test_value_count(self) -> None:
    """What 'valueCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QModbusDataUnit::valueCount() const
    self.assertAnswer(one.valueCount(), 2)
    self.assertAnswer(other.valueCount(), 0)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  quint16 QModbusDataUnit::value(qsizetype index) const
    self.assertAnswer(one.value(2), 0)
    self.assertAnswer(other.value(3), 0)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QModbusDataUnit::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_set_register_type(self) -> None:
    """What 'setRegisterType' answers."""
    one, other = self.one, self.other
    #  void QModbusDataUnit::setRegisterType(RegisterType type)
    one.setRegisterType(QModbusDataUnit.RegisterType.DiscreteInputs)
    other.setRegisterType(QModbusDataUnit.RegisterType.HoldingRegisters)
    self.assertAnswer(
        other.registerType(), QModbusDataUnit.RegisterType.HoldingRegisters)

  def test_set_start_address(self) -> None:
    """What 'setStartAddress' answers."""
    one, other = self.one, self.other
    #  void QModbusDataUnit::setStartAddress(int newAddress)
    one.setStartAddress(2)
    other.setStartAddress(3)
    self.assertAnswer(other.startAddress(), 3)

  def test_set_values(self) -> None:
    """What 'setValues' answers."""
    one, other = self.one, self.other
    #  void QModbusDataUnit::setValues(const QList<quint16> &newValues)
    one.setValues(QList['quint16']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.values(), QList['quint16']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(one.valueCount(), 8)
    other.setValues(QList['quint16']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.values(), QList['quint16']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(other.valueCount(), 8)

  def test_set_value_count(self) -> None:
    """What 'setValueCount' answers."""
    one, other = self.one, self.other
    #  void QModbusDataUnit::setValueCount(qsizetype newCount)
    one.setValueCount(2)
    other.setValueCount(3)
    self.assertAnswer(other.valueCount(), 3)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QModbusDataUnit::setValue(qsizetype index, quint16 newValue)
    one.setValue(2, 2)
    other.setValue(3, 3)

  def test_made(self) -> None:
    """What a new QModbusDataUnit answers."""
    one, other = self.one, self.other
    #  QModbusDataUnit::QModbusDataUnit()
    made = QModbusDataUnit()
    self.assertAnswer(
        made.registerType(), QModbusDataUnit.RegisterType.Invalid)
    self.assertAnswer(made.startAddress(), -1)
    self.assertAnswer(made.values(), QList['quint16']([]))
    self.assertAnswer(made.valueCount(), 0)
    self.assertAnswer(made.isValid(), False)
    #  QModbusDataUnit::QModbusDataUnit(RegisterType type)
    made = QModbusDataUnit(QModbusDataUnit.RegisterType.DiscreteInputs)
    self.assertAnswer(made.startAddress(), 0)
    self.assertAnswer(made.values(), QList['quint16']([]))
    self.assertAnswer(made.valueCount(), 0)
    made = QModbusDataUnit(QModbusDataUnit.RegisterType.HoldingRegisters)
    self.assertAnswer(
        made.registerType(), QModbusDataUnit.RegisterType.HoldingRegisters)
    self.assertAnswer(made.startAddress(), 0)
    self.assertAnswer(made.values(), QList['quint16']([]))
    self.assertAnswer(made.valueCount(), 0)
    #  QModbusDataUnit::QModbusDataUnit(RegisterType type, int
    #      newStartAddress, quint16 newValueCount)
    made = QModbusDataUnit(QModbusDataUnit.RegisterType.DiscreteInputs, 2, 2)
    made = QModbusDataUnit(
        QModbusDataUnit.RegisterType.HoldingRegisters, 3, 3)
    self.assertAnswer(
        made.registerType(), QModbusDataUnit.RegisterType.HoldingRegisters)
    self.assertAnswer(made.startAddress(), 3)
    self.assertAnswer(made.values(), QList['quint16']([0, 0, 0]))
    self.assertAnswer(made.valueCount(), 3)
    #  QModbusDataUnit::QModbusDataUnit(RegisterType type, int
    #      newStartAddress, const QList<quint16> &newValues)
    made = QModbusDataUnit(
        QModbusDataUnit.RegisterType.DiscreteInputs,
        2,
        QList['quint16']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        made.values(), QList['quint16']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(made.valueCount(), 8)
    made = QModbusDataUnit(
        QModbusDataUnit.RegisterType.HoldingRegisters,
        3,
        QList['quint16']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        made.registerType(), QModbusDataUnit.RegisterType.HoldingRegisters)
    self.assertAnswer(made.startAddress(), 3)
    self.assertAnswer(
        made.values(), QList['quint16']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(made.valueCount(), 8)
    #  QModbusDataUnit::QModbusDataUnit(const QModbusDataUnit &other)
    made = QModbusDataUnit(other)
    self.assertAnswer(
        made.registerType(), QModbusDataUnit.RegisterType.Invalid)
    self.assertAnswer(made.startAddress(), -1)
    self.assertAnswer(made.values(), QList['quint16']([]))
    self.assertAnswer(made.valueCount(), 0)
    self.assertAnswer(made.isValid(), False)
    made = QModbusDataUnit(one)
