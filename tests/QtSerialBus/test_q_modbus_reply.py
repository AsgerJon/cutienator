"""
TestQModbusReply asks each function of QModbusReply what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QObject
from cutienator.QtSerialBus import QModbusDataUnit, QModbusDevice, QModbusPdu
from cutienator.QtSerialBus import QModbusReply, QModbusResponse

from tests.charon_test import CharonTest


class TestQModbusReply(CharonTest):
  """The functions of QModbusReply."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModbusReply(QModbusReply.ReplyType.Common, 2)
    self.other = QModbusReply(QModbusReply.ReplyType.Broadcast, 3)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QModbusReply::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QModbusReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QModbusReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QModbusReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QModbusReply.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QModbusReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  ReplyType QModbusReply::type() const
    self.assertAnswer(one.type(), QModbusReply.ReplyType.Common)
    self.assertAnswer(other.type(), QModbusReply.ReplyType.Broadcast)

  def test_server_address(self) -> None:
    """What 'serverAddress' answers."""
    one, other = self.one, self.other
    #  int QModbusReply::serverAddress() const
    self.assertAnswer(one.serverAddress(), 2)
    self.assertAnswer(other.serverAddress(), 3)

  def test_is_finished(self) -> None:
    """What 'isFinished' answers."""
    one, other = self.one, self.other
    #  bool QModbusReply::isFinished() const
    self.assertAnswer(one.isFinished(), False)
    self.assertAnswer(other.isFinished(), False)

  def test_result(self) -> None:
    """What 'result' answers."""
    one, other = self.one, self.other
    #  QModbusDataUnit QModbusReply::result() const
    given = one.result()
    self.assertIs(type(given), QModbusDataUnit)
    given = other.result()
    self.assertIs(type(given), QModbusDataUnit)

  def test_raw_result(self) -> None:
    """What 'rawResult' answers."""
    one, other = self.one, self.other
    #  QModbusResponse QModbusReply::rawResult() const
    given = one.rawResult()
    self.assertIs(type(given), QModbusResponse)
    given = other.rawResult()
    self.assertIs(type(given), QModbusResponse)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QModbusReply::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  QModbusDevice::Error QModbusReply::error() const
    self.assertAnswer(one.error(), QModbusDevice.Error.NoError)
    self.assertAnswer(other.error(), QModbusDevice.Error.NoError)

  def test_intermediate_errors(self) -> None:
    """What 'intermediateErrors' answers."""
    one, other = self.one, self.other
    #  QList<QModbusDevice::IntermediateError>
    #      QModbusReply::intermediateErrors() const
    self.assertAnswer(
        one.intermediateErrors(), QList[QModbusDevice.IntermediateError]([]))
    self.assertAnswer(
        other.intermediateErrors(),
        QList[QModbusDevice.IntermediateError]([]))

  def test_set_result(self) -> None:
    """What 'setResult' answers."""
    one, other = self.one, self.other
    #  void QModbusReply::setResult(const QModbusDataUnit &unit)
    one.setResult(
        QModbusDataUnit(QModbusDataUnit.RegisterType.DiscreteInputs, 2, 2))
    other.setResult(QModbusDataUnit())

  def test_set_raw_result(self) -> None:
    """What 'setRawResult' answers."""
    one, other = self.one, self.other
    #  void QModbusReply::setRawResult(const QModbusResponse &unit)
    one.setRawResult(
        QModbusResponse(
            QModbusPdu.FunctionCode.ReadCoils, QByteArray(b'Hello World')))
    other.setRawResult(QModbusResponse())

  def test_set_finished(self) -> None:
    """What 'setFinished' answers."""
    one, other = self.one, self.other
    #  void QModbusReply::setFinished(bool isFinished)
    one.setFinished(True)
    self.assertAnswer(one.isFinished(), True)
    other.setFinished(False)

  def test_set_error(self) -> None:
    """What 'setError' answers."""
    one, other = self.one, self.other
    #  void QModbusReply::setError(QModbusDevice::Error error, const QString
    #      &errorText)
    one.setError(QModbusDevice.Error.ReadError, 'Hello World')
    self.assertAnswer(one.isFinished(), True)
    self.assertAnswer(one.errorString(), 'Hello World')
    self.assertAnswer(one.error(), QModbusDevice.Error.ReadError)
    other.setError(QModbusDevice.Error.InvalidResponseError, 'abcdefgh')
    self.assertAnswer(other.isFinished(), True)
    self.assertAnswer(other.errorString(), 'abcdefgh')
    self.assertAnswer(
        other.error(), QModbusDevice.Error.InvalidResponseError)

  def test_made(self) -> None:
    """What a new QModbusReply answers."""
    #  QModbusReply::QModbusReply(ReplyType type, int serverAddress, QObject
    #      *parent)
    parent = QObject()
    made = QModbusReply(QModbusReply.ReplyType.Common, 2, parent)
    parent2 = QObject()
    made = QModbusReply(QModbusReply.ReplyType.Broadcast, 3, parent2)
    self.assertAnswer(made.type(), QModbusReply.ReplyType.Broadcast)
    self.assertAnswer(made.serverAddress(), 3)
    made = QModbusReply(QModbusReply.ReplyType.Common, 2)

  def test_add_intermediate_error(self) -> None:
    """What 'addIntermediateError' answers."""
    one, other = self.one, self.other
    #  void
    #      QModbusReply::addIntermediateError(QModbusDevice::IntermediateErro
    #      r error)
    one.addIntermediateError(
        QModbusDevice.IntermediateError.ResponseRequestMismatch)
    other.addIntermediateError(
        QModbusDevice.IntermediateError.ResponseRequestMismatch)

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QModbusReply::finished()
    self.assertEmits(one.finished, (), ())
    self.assertEmits(other.finished, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QModbusReply::errorOccurred(QModbusDevice::Error error)
    self.assertEmits(
        one.errorOccurred,
        (QModbusDevice.Error.ReadError,),
        (QModbusDevice.Error.ReadError,))
    self.assertEmits(
        other.errorOccurred,
        (QModbusDevice.Error.InvalidResponseError,),
        (QModbusDevice.Error.InvalidResponseError,))

  def test_intermediate_error_occurred(self) -> None:
    """What 'intermediateErrorOccurred' answers."""
    one, other = self.one, self.other
    #  void QModbusReply::intermediateErrorOccurred(QModbusDevice::Intermedia
    #      teError error)
    self.assertEmits(
        one.intermediateErrorOccurred,
        (QModbusDevice.IntermediateError.ResponseRequestMismatch,),
        (QModbusDevice.IntermediateError.ResponseRequestMismatch,))
    self.assertEmits(
        other.intermediateErrorOccurred,
        (QModbusDevice.IntermediateError.ResponseRequestMismatch,),
        (QModbusDevice.IntermediateError.ResponseRequestMismatch,))
