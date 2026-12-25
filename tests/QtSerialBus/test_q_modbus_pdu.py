"""
TestQModbusPdu asks each function of QModbusPdu what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtSerialBus import QModbusPdu

from tests.charon_test import CharonTest


class TestQModbusPdu(CharonTest):
  """The functions of QModbusPdu."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModbusPdu()
    self.other = QModbusPdu()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QModbusPdu::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_exception_code(self) -> None:
    """What 'exceptionCode' answers."""
    one, other = self.one, self.other
    #  ExceptionCode QModbusPdu::exceptionCode() const
    self.assertAnswer(
        one.exceptionCode(), QModbusPdu.ExceptionCode.ExtendedException)
    self.assertAnswer(
        other.exceptionCode(), QModbusPdu.ExceptionCode.ExtendedException)

  def test_is_exception(self) -> None:
    """What 'isException' answers."""
    one, other = self.one, self.other
    #  bool QModbusPdu::isException() const
    self.assertAnswer(one.isException(), False)
    self.assertAnswer(other.isException(), False)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qint16 QModbusPdu::size() const
    self.assertAnswer(one.size(), 1)
    self.assertAnswer(other.size(), 1)

  def test_data_size(self) -> None:
    """What 'dataSize' answers."""
    one, other = self.one, self.other
    #  qint16 QModbusPdu::dataSize() const
    self.assertAnswer(one.dataSize(), 0)
    self.assertAnswer(other.dataSize(), 0)

  def test_function_code(self) -> None:
    """What 'functionCode' answers."""
    one, other = self.one, self.other
    #  FunctionCode QModbusPdu::functionCode() const
    self.assertAnswer(one.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(other.functionCode(), QModbusPdu.FunctionCode.Invalid)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QByteArray QModbusPdu::data() const
    self.assertAnswer(one.data(), QByteArray(b''))
    self.assertAnswer(other.data(), QByteArray(b''))

  def test_set_function_code(self) -> None:
    """What 'setFunctionCode' answers."""
    one, other = self.one, self.other
    #  void QModbusPdu::setFunctionCode(FunctionCode code)
    one.setFunctionCode(QModbusPdu.FunctionCode.ReadCoils)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.functionCode(), QModbusPdu.FunctionCode.ReadCoils)
    other.setFunctionCode(QModbusPdu.FunctionCode.UndefinedFunctionCode)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QModbusPdu::setData(const QByteArray &newData)
    one.setData(QByteArray(b'Hello World'))
    self.assertAnswer(one.size(), 12)
    self.assertAnswer(one.dataSize(), 11)
    self.assertAnswer(one.data(), QByteArray(b'Hello World'))
    other.setData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.size(), 9)
    self.assertAnswer(other.dataSize(), 8)
    self.assertAnswer(other.data(), QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QModbusPdu answers."""
    #  QModbusPdu::QModbusPdu()
    made = QModbusPdu()
