"""
TestQModbusResponse asks each function of QModbusResponse what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtSerialBus import QModbusPdu, QModbusResponse

from tests.charon_test import CharonTest


class TestQModbusResponse(CharonTest):
  """The functions of QModbusResponse."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModbusResponse(
        QModbusPdu.FunctionCode.ReadCoils, QByteArray(b'Hello World'))
    self.other = QModbusResponse()

  def test_minimum_data_size(self) -> None:
    """What 'minimumDataSize' answers."""
    one, other = self.one, self.other
    #  int QModbusResponse::minimumDataSize(const QModbusResponse &pdu)
    self.assertAnswer(QModbusResponse.minimumDataSize(other), -1)
    self.assertAnswer(QModbusResponse.minimumDataSize(one), 2)

  def test_calculate_data_size(self) -> None:
    """What 'calculateDataSize' answers."""
    one, other = self.one, self.other
    #  int QModbusResponse::calculateDataSize(const QModbusResponse &pdu)
    self.assertAnswer(QModbusResponse.calculateDataSize(other), -1)
    self.assertAnswer(QModbusResponse.calculateDataSize(one), 73)

  def test_made(self) -> None:
    """What a new QModbusResponse answers."""
    one, other = self.one, self.other
    #  QModbusResponse::QModbusResponse()
    made = QModbusResponse()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    #  QModbusResponse::QModbusResponse(const QModbusResponse &other)
    made = QModbusResponse(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    made = QModbusResponse(one)
    #  QModbusResponse::QModbusResponse(const QModbusPdu &pdu)
    made = QModbusResponse(
        QModbusPdu(
            QModbusPdu.FunctionCode.ReadCoils, QByteArray(b'Hello World')))
    made = QModbusResponse(QModbusPdu())
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    #  QModbusResponse::QModbusResponse(FunctionCode code, const QByteArray
    #      &newData)
    made = QModbusResponse(
        QModbusPdu.FunctionCode.ReadCoils, QByteArray(b'Hello World'))
    made = QModbusResponse(
        QModbusPdu.FunctionCode.UndefinedFunctionCode,
        QByteArray(b'abcdefgh'))
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 9)
    self.assertAnswer(made.dataSize(), 8)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b'abcdefgh'))
    made = QModbusResponse(QModbusPdu.FunctionCode.ReadCoils)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.data(), QByteArray(b''))
