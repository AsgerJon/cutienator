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
    self.one = QModbusPdu(
        QModbusPdu.FunctionCode.ReadCoils, QByteArray(b'Hello World'))
    self.other = QModbusPdu()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QModbusPdu::isValid() const
    self.assertAnswer(one.isValid(), True)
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
    self.assertAnswer(one.size(), 12)
    self.assertAnswer(other.size(), 1)

  def test_data_size(self) -> None:
    """What 'dataSize' answers."""
    one, other = self.one, self.other
    #  qint16 QModbusPdu::dataSize() const
    self.assertAnswer(one.dataSize(), 11)
    self.assertAnswer(other.dataSize(), 0)

  def test_function_code(self) -> None:
    """What 'functionCode' answers."""
    one, other = self.one, self.other
    #  FunctionCode QModbusPdu::functionCode() const
    self.assertAnswer(one.functionCode(), QModbusPdu.FunctionCode.ReadCoils)
    self.assertAnswer(other.functionCode(), QModbusPdu.FunctionCode.Invalid)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QByteArray QModbusPdu::data() const
    self.assertAnswer(one.data(), QByteArray(b'Hello World'))
    self.assertAnswer(other.data(), QByteArray(b''))

  def test_set_function_code(self) -> None:
    """What 'setFunctionCode' answers."""
    one, other = self.one, self.other
    #  void QModbusPdu::setFunctionCode(FunctionCode code)
    one.setFunctionCode(QModbusPdu.FunctionCode.ReadCoils)
    other.setFunctionCode(QModbusPdu.FunctionCode.UndefinedFunctionCode)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QModbusPdu::setData(const QByteArray &newData)
    one.setData(QByteArray(b'Hello World'))
    other.setData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.size(), 9)
    self.assertAnswer(other.dataSize(), 8)
    self.assertAnswer(other.data(), QByteArray(b'abcdefgh'))

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QModbusPdu &a1)
    self.assertAnswer(self.written(one), QByteArray(b'\x01Hello World'))
    self.assertAnswer(self.written(other), QByteArray(b'\x00'))

  def test_made(self) -> None:
    """What a new QModbusPdu answers."""
    one, other = self.one, self.other
    #  QModbusPdu::QModbusPdu()
    made = QModbusPdu()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    #  QModbusPdu::QModbusPdu(FunctionCode code, const QByteArray &newData)
    made = QModbusPdu(
        QModbusPdu.FunctionCode.ReadCoils, QByteArray(b'Hello World'))
    made = QModbusPdu(
        QModbusPdu.FunctionCode.UndefinedFunctionCode,
        QByteArray(b'abcdefgh'))
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 9)
    self.assertAnswer(made.dataSize(), 8)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b'abcdefgh'))
    #  QModbusPdu::QModbusPdu(const QModbusPdu &a0)
    made = QModbusPdu(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.dataSize(), 0)
    self.assertAnswer(made.functionCode(), QModbusPdu.FunctionCode.Invalid)
    self.assertAnswer(made.data(), QByteArray(b''))
    made = QModbusPdu(one)

class TestQModbusPduOfQt(TestQModbusPdu):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
