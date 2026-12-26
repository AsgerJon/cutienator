"""
TestQModbusRequest asks each function of QModbusRequest what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtSerialBus import QModbusPdu, QModbusRequest

from tests.charon_test import CharonTest


class TestQModbusRequest(CharonTest):
  """The functions of QModbusRequest."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModbusRequest(
        QModbusPdu.FunctionCode.ReadCoils, QByteArray(b'Hello World'))
    self.other = QModbusRequest()

  def test_minimum_data_size(self) -> None:
    """What 'minimumDataSize' answers."""
    one, other = self.one, self.other
    #  int QModbusRequest::minimumDataSize(const QModbusRequest &pdu)
    self.assertAnswer(QModbusRequest.minimumDataSize(other), -1)
    self.assertAnswer(QModbusRequest.minimumDataSize(one), 4)

  def test_calculate_data_size(self) -> None:
    """What 'calculateDataSize' answers."""
    one, other = self.one, self.other
    #  int QModbusRequest::calculateDataSize(const QModbusRequest &pdu)
    self.assertAnswer(QModbusRequest.calculateDataSize(other), -1)
    self.assertAnswer(QModbusRequest.calculateDataSize(one), 4)

  def test_made(self) -> None:
    """What a new QModbusRequest answers."""
    one, other = self.one, self.other
    #  QModbusRequest::QModbusRequest()
    made = QModbusRequest()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    #  QModbusRequest::QModbusRequest(const QModbusRequest &other)
    made = QModbusRequest(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    made = QModbusRequest(one)
    #  QModbusRequest::QModbusRequest(const QModbusPdu &pdu)
    made = QModbusRequest(
        QModbusPdu(
            QModbusPdu.FunctionCode.ReadCoils, QByteArray(b'Hello World')))
    made = QModbusRequest(QModbusPdu())
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    #  QModbusRequest::QModbusRequest(FunctionCode code, const QByteArray
    #      &newData)
    made = QModbusRequest(
        QModbusPdu.FunctionCode.ReadCoils, QByteArray(b'Hello World'))
    made = QModbusRequest(
        QModbusPdu.FunctionCode.UndefinedFunctionCode,
        QByteArray(b'abcdefgh'))
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 9)
    self.assertAnswer(made.dataSize(), 8)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b'abcdefgh'))
    made = QModbusRequest(QModbusPdu.FunctionCode.ReadCoils)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.data(), QByteArray(b''))
