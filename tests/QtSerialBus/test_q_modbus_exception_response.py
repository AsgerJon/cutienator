"""
TestQModbusExceptionResponse asks each function of QModbusExceptionResponse
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtSerialBus import QModbusExceptionResponse, QModbusPdu

from tests.charon_test import CharonTest


class TestQModbusExceptionResponse(CharonTest):
  """The functions of QModbusExceptionResponse."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModbusExceptionResponse(
        QModbusPdu.FunctionCode.ReadCoils,
        QModbusPdu.ExceptionCode.IllegalFunction)
    self.other = QModbusExceptionResponse()

  def test_set_function_code(self) -> None:
    """What 'setFunctionCode' answers."""
    one, other = self.one, self.other
    #  void QModbusExceptionResponse::setFunctionCode(FunctionCode c)
    one.setFunctionCode(QModbusPdu.FunctionCode.ReadCoils)
    other.setFunctionCode(QModbusPdu.FunctionCode.UndefinedFunctionCode)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.isException(), True)

  def test_set_exception_code(self) -> None:
    """What 'setExceptionCode' answers."""
    one, other = self.one, self.other
    #  void QModbusExceptionResponse::setExceptionCode(ExceptionCode ec)
    one.setExceptionCode(QModbusPdu.ExceptionCode.IllegalFunction)
    other.setExceptionCode(QModbusPdu.ExceptionCode.ExtendedException)
    self.assertAnswer(other.size(), 2)
    self.assertAnswer(other.dataSize(), 1)
    self.assertAnswer(other.data(), QByteArray(b'\xff'))

  def test_made(self) -> None:
    """What a new QModbusExceptionResponse answers."""
    one, other = self.one, self.other
    #  QModbusExceptionResponse::QModbusExceptionResponse()
    made = QModbusExceptionResponse()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.exceptionCode(), QModbusPdu.ExceptionCode.ExtendedException)
    self.assertAnswer(made.isException(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    #  QModbusExceptionResponse::QModbusExceptionResponse(const
    #      QModbusExceptionResponse &other)
    made = QModbusExceptionResponse(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.exceptionCode(), QModbusPdu.ExceptionCode.ExtendedException)
    self.assertAnswer(made.isException(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    made = QModbusExceptionResponse(one)
    #  QModbusExceptionResponse::QModbusExceptionResponse(const QModbusPdu
    #      &pdu)
    made = QModbusExceptionResponse(
        QModbusPdu(
            QModbusPdu.FunctionCode.ReadCoils, QByteArray(b'Hello World')))
    self.assertAnswer(
        made.exceptionCode(), QModbusPdu.ExceptionCode.ExtendedException)
    self.assertAnswer(made.isException(), False)
    self.assertAnswer(made.size(), 12)
    self.assertAnswer(made.dataSize(), 11)
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    made = QModbusExceptionResponse(QModbusPdu())
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.exceptionCode(), QModbusPdu.ExceptionCode.ExtendedException)
    self.assertAnswer(made.isException(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    #  QModbusExceptionResponse::QModbusExceptionResponse(FunctionCode fc,
    #      ExceptionCode ec)
    made = QModbusExceptionResponse(
        QModbusPdu.FunctionCode.ReadCoils,
        QModbusPdu.ExceptionCode.IllegalFunction)
    made = QModbusExceptionResponse(
        QModbusPdu.FunctionCode.UndefinedFunctionCode,
        QModbusPdu.ExceptionCode.ExtendedException)
    self.assertAnswer(made.exceptionCode(), QModbusPdu.ExceptionCode(-1))
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b'\xff'))

class TestQModbusExceptionResponseOfQt(TestQModbusExceptionResponse):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
