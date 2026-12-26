"""
TestQSerialPort asks each function of QSerialPort what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QIODeviceBase, QObject
from cutienator.QtSerialPort import QSerialPort

from tests.charon_test import CharonTest


class TestQSerialPort(CharonTest):
  """The functions of QSerialPort."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSerialPort()
    self.other = QSerialPort()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSerialPort::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSerialPort.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSerialPort.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSerialPort.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSerialPort.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSerialPort::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_port_name(self) -> None:
    """What 'portName' answers."""
    one, other = self.one, self.other
    #  QString QSerialPort::portName() const
    self.assertAnswer(one.portName(), '')
    self.assertAnswer(other.portName(), '')

  def test_baud_rate(self) -> None:
    """What 'baudRate' answers."""
    one, other = self.one, self.other
    #  qint32 QSerialPort::baudRate(Directions directions) const
    self.assertAnswer(one.baudRate(QSerialPort.Directions.Input), 9600)
    self.assertAnswer(
        other.baudRate(QSerialPort.Directions.AllDirections), 9600)
    self.assertAnswer(one.baudRate(), 9600)

  def test_data_bits(self) -> None:
    """What 'dataBits' answers."""
    one, other = self.one, self.other
    #  DataBits QSerialPort::dataBits() const
    self.assertAnswer(one.dataBits(), QSerialPort.DataBits.Data8)
    self.assertAnswer(other.dataBits(), QSerialPort.DataBits.Data8)

  def test_parity(self) -> None:
    """What 'parity' answers."""
    one, other = self.one, self.other
    #  Parity QSerialPort::parity() const
    self.assertAnswer(one.parity(), QSerialPort.Parity.NoParity)
    self.assertAnswer(other.parity(), QSerialPort.Parity.NoParity)

  def test_stop_bits(self) -> None:
    """What 'stopBits' answers."""
    one, other = self.one, self.other
    #  StopBits QSerialPort::stopBits() const
    self.assertAnswer(one.stopBits(), QSerialPort.StopBits.OneStop)
    self.assertAnswer(other.stopBits(), QSerialPort.StopBits.OneStop)

  def test_flow_control(self) -> None:
    """What 'flowControl' answers."""
    one, other = self.one, self.other
    #  FlowControl QSerialPort::flowControl() const
    self.assertAnswer(
        one.flowControl(), QSerialPort.FlowControl.NoFlowControl)
    self.assertAnswer(
        other.flowControl(), QSerialPort.FlowControl.NoFlowControl)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  SerialPortError QSerialPort::error() const
    self.assertAnswer(one.error(), QSerialPort.SerialPortError.NoError)
    self.assertAnswer(other.error(), QSerialPort.SerialPortError.NoError)

  def test_read_buffer_size(self) -> None:
    """What 'readBufferSize' answers."""
    one, other = self.one, self.other
    #  qint64 QSerialPort::readBufferSize() const
    self.assertAnswer(one.readBufferSize(), 0)
    self.assertAnswer(other.readBufferSize(), 0)

  def test_write_buffer_size(self) -> None:
    """What 'writeBufferSize' answers."""
    one, other = self.one, self.other
    #  qint64 QSerialPort::writeBufferSize() const
    self.assertAnswer(one.writeBufferSize(), 0)
    self.assertAnswer(other.writeBufferSize(), 0)

  def test_is_sequential(self) -> None:
    """What 'isSequential' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::isSequential() const
    self.assertAnswer(one.isSequential(), True)
    self.assertAnswer(other.isSequential(), True)

  def test_bytes_available(self) -> None:
    """What 'bytesAvailable' answers."""
    one, other = self.one, self.other
    #  qint64 QSerialPort::bytesAvailable() const
    self.assertAnswer(one.bytesAvailable(), 0)
    self.assertAnswer(other.bytesAvailable(), 0)

  def test_bytes_to_write(self) -> None:
    """What 'bytesToWrite' answers."""
    one, other = self.one, self.other
    #  qint64 QSerialPort::bytesToWrite() const
    self.assertAnswer(one.bytesToWrite(), 0)
    self.assertAnswer(other.bytesToWrite(), 0)

  def test_can_read_line(self) -> None:
    """What 'canReadLine' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::canReadLine() const
    self.assertAnswer(one.canReadLine(), False)
    self.assertAnswer(other.canReadLine(), False)

  def test_is_break_enabled(self) -> None:
    """What 'isBreakEnabled' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::isBreakEnabled() const
    self.assertAnswer(one.isBreakEnabled(), False)
    self.assertAnswer(other.isBreakEnabled(), False)

  def test_settings_restored_on_close(self) -> None:
    """What 'settingsRestoredOnClose' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::settingsRestoredOnClose() const
    self.assertAnswer(one.settingsRestoredOnClose(), True)
    self.assertAnswer(other.settingsRestoredOnClose(), True)

  def test_handle(self) -> None:
    """What 'handle' answers."""
    one, other = self.one, self.other
    #  Handle QSerialPort::handle() const
    self.assertAnswer(one.handle(), -1)
    self.assertAnswer(other.handle(), -1)

  def test_set_port_name(self) -> None:
    """What 'setPortName' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::setPortName(const QString &name)
    one.setPortName('Hello World')
    self.assertAnswer(one.portName(), 'Hello World')
    other.setPortName('abcdefgh')
    self.assertAnswer(other.portName(), 'abcdefgh')

  def test_set_baud_rate(self) -> None:
    """What 'setBaudRate' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::setBaudRate(qint32 baudRate, Directions directions)
    self.assertAnswer(one.setBaudRate(2, QSerialPort.Directions.Input), True)
    self.assertAnswer(
        other.setBaudRate(3, QSerialPort.Directions.AllDirections), True)
    self.assertAnswer(
        one.setBaudRate(5, QSerialPort.Directions.Output), True)
    self.assertAnswer(
        other.setBaudRate(7, QSerialPort.Directions.Input), True)
    self.assertAnswer(one.setBaudRate(2), True)

  def test_set_data_bits(self) -> None:
    """What 'setDataBits' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::setDataBits(DataBits dataBits)
    self.assertAnswer(one.setDataBits(QSerialPort.DataBits.Data5), True)
    self.assertAnswer(one.dataBits(), QSerialPort.DataBits.Data5)
    self.assertAnswer(other.setDataBits(QSerialPort.DataBits.Data8), True)
    self.assertAnswer(one.setDataBits(QSerialPort.DataBits.Data7), True)
    self.assertAnswer(one.dataBits(), QSerialPort.DataBits.Data7)
    self.assertAnswer(other.setDataBits(QSerialPort.DataBits.Data6), True)
    self.assertAnswer(other.dataBits(), QSerialPort.DataBits.Data6)

  def test_set_parity(self) -> None:
    """What 'setParity' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::setParity(Parity parity)
    self.assertAnswer(one.setParity(QSerialPort.Parity.EvenParity), True)
    self.assertAnswer(one.parity(), QSerialPort.Parity.EvenParity)
    self.assertAnswer(other.setParity(QSerialPort.Parity.MarkParity), True)
    self.assertAnswer(other.parity(), QSerialPort.Parity.MarkParity)
    self.assertAnswer(one.setParity(QSerialPort.Parity.SpaceParity), True)
    self.assertAnswer(one.parity(), QSerialPort.Parity.SpaceParity)
    self.assertAnswer(other.setParity(QSerialPort.Parity.OddParity), True)
    self.assertAnswer(other.parity(), QSerialPort.Parity.OddParity)

  def test_set_stop_bits(self) -> None:
    """What 'setStopBits' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::setStopBits(StopBits stopBits)
    self.assertAnswer(one.setStopBits(QSerialPort.StopBits.OneStop), True)
    self.assertAnswer(other.setStopBits(QSerialPort.StopBits.TwoStop), True)
    self.assertAnswer(other.stopBits(), QSerialPort.StopBits.TwoStop)
    self.assertAnswer(
        one.setStopBits(QSerialPort.StopBits.OneAndHalfStop), True)
    self.assertAnswer(one.stopBits(), QSerialPort.StopBits.OneAndHalfStop)
    self.assertAnswer(other.setStopBits(QSerialPort.StopBits.OneStop), True)
    self.assertAnswer(other.stopBits(), QSerialPort.StopBits.OneStop)

  def test_set_flow_control(self) -> None:
    """What 'setFlowControl' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::setFlowControl(FlowControl flowControl)
    self.assertAnswer(
        one.setFlowControl(QSerialPort.FlowControl.HardwareControl), True)
    self.assertAnswer(
        one.flowControl(), QSerialPort.FlowControl.HardwareControl)
    self.assertAnswer(
        other.setFlowControl(QSerialPort.FlowControl.SoftwareControl), True)
    self.assertAnswer(
        other.flowControl(), QSerialPort.FlowControl.SoftwareControl)
    self.assertAnswer(
        one.setFlowControl(QSerialPort.FlowControl.HardwareControl), True)
    self.assertAnswer(
        other.setFlowControl(QSerialPort.FlowControl.SoftwareControl), True)

  def test_set_data_terminal_ready(self) -> None:
    """What 'setDataTerminalReady' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::setDataTerminalReady(bool set)
    self.assertAnswer(one.setDataTerminalReady(True), False)
    self.assertAnswer(one.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(one.errorString(), 'Device is not open')
    self.assertAnswer(other.setDataTerminalReady(False), False)
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(other.errorString(), 'Device is not open')
    self.assertAnswer(one.setDataTerminalReady(True), False)
    self.assertAnswer(other.setDataTerminalReady(False), False)

  def test_set_request_to_send(self) -> None:
    """What 'setRequestToSend' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::setRequestToSend(bool set)
    self.assertAnswer(one.setRequestToSend(True), False)
    self.assertAnswer(one.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(one.errorString(), 'Device is not open')
    self.assertAnswer(other.setRequestToSend(False), False)
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(other.errorString(), 'Device is not open')
    self.assertAnswer(one.setRequestToSend(True), False)
    self.assertAnswer(other.setRequestToSend(False), False)

  def test_set_read_buffer_size(self) -> None:
    """What 'setReadBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::setReadBufferSize(qint64 size)
    one.setReadBufferSize(2)
    self.assertAnswer(one.readBufferSize(), 2)
    other.setReadBufferSize(3)
    self.assertAnswer(other.readBufferSize(), 3)

  def test_set_write_buffer_size(self) -> None:
    """What 'setWriteBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::setWriteBufferSize(qint64 size)
    one.setWriteBufferSize(2)
    self.assertAnswer(one.writeBufferSize(), 2)
    other.setWriteBufferSize(3)
    self.assertAnswer(other.writeBufferSize(), 3)

  def test_set_break_enabled(self) -> None:
    """What 'setBreakEnabled' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::setBreakEnabled(bool set)
    self.assertAnswer(one.setBreakEnabled(True), False)
    self.assertAnswer(one.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(one.errorString(), 'Device is not open')
    self.assertAnswer(other.setBreakEnabled(False), False)
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(other.errorString(), 'Device is not open')
    self.assertAnswer(one.setBreakEnabled(True), False)
    self.assertAnswer(other.setBreakEnabled(False), False)
    self.assertAnswer(one.setBreakEnabled(), False)

  def test_set_settings_restored_on_close(self) -> None:
    """What 'setSettingsRestoredOnClose' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::setSettingsRestoredOnClose(bool restore)
    one.setSettingsRestoredOnClose(True)
    other.setSettingsRestoredOnClose(False)
    self.assertAnswer(other.settingsRestoredOnClose(), False)

  def test_made(self) -> None:
    """What a new QSerialPort answers."""
    #  QSerialPort::QSerialPort(QObject *parent)
    parent = QObject()
    made = QSerialPort(parent)
    parent2 = QObject()
    made = QSerialPort(parent2)
    made = QSerialPort()
    #  QSerialPort::QSerialPort(const QString &name, QObject *parent)
    parent3 = QObject()
    made = QSerialPort('Hello World', parent3)
    self.assertAnswer(made.portName(), 'Hello World')
    parent4 = QObject()
    made = QSerialPort('abcdefgh', parent4)
    self.assertAnswer(made.portName(), 'abcdefgh')
    made = QSerialPort('Hello World')
    self.assertAnswer(made.portName(), 'Hello World')

  def test_open(self) -> None:
    """What 'open' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::open(OpenMode mode)
    self.assertAnswer(one.open(QIODeviceBase.OpenMode.ReadOnly), False)
    self.assertAnswer(
        one.error(), QSerialPort.SerialPortError.DeviceNotFoundError)
    self.assertAnswer(one.errorString(), 'No such file or directory')
    self.assertAnswer(other.open(QIODeviceBase.OpenMode.ExistingOnly), False)
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.DeviceNotFoundError)
    self.assertAnswer(other.errorString(), 'No such file or directory')
    self.assertAnswer(one.open(QIODeviceBase.OpenMode.Truncate), False)
    self.assertAnswer(
        one.error(), QSerialPort.SerialPortError.UnsupportedOperationError)
    self.assertAnswer(one.errorString(), 'Unsupported open mode')
    self.assertAnswer(other.open(QIODeviceBase.OpenMode.Append), False)
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.UnsupportedOperationError)
    self.assertAnswer(other.errorString(), 'Unsupported open mode')

  def test_close(self) -> None:
    """What 'close' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::close()
    one.close()
    self.assertAnswer(one.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(one.errorString(), 'Device is not open')
    other.close()
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(other.errorString(), 'Device is not open')

  def test_is_data_terminal_ready(self) -> None:
    """What 'isDataTerminalReady' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::isDataTerminalReady()
    self.assertAnswer(one.isDataTerminalReady(), False)
    self.assertAnswer(one.error(), QSerialPort.SerialPortError.ResourceError)
    self.assertAnswer(one.errorString(), 'Bad file descriptor')
    self.assertAnswer(other.isDataTerminalReady(), False)
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.ResourceError)
    self.assertAnswer(other.errorString(), 'Bad file descriptor')

  def test_is_request_to_send(self) -> None:
    """What 'isRequestToSend' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::isRequestToSend()
    self.assertAnswer(one.isRequestToSend(), False)
    self.assertAnswer(one.error(), QSerialPort.SerialPortError.ResourceError)
    self.assertAnswer(one.errorString(), 'Bad file descriptor')
    self.assertAnswer(other.isRequestToSend(), False)
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.ResourceError)
    self.assertAnswer(other.errorString(), 'Bad file descriptor')

  def test_pinout_signals(self) -> None:
    """What 'pinoutSignals' answers."""
    one, other = self.one, self.other
    #  PinoutSignals QSerialPort::pinoutSignals()
    self.assertAnswer(
        one.pinoutSignals(), QSerialPort.PinoutSignals.NoSignal)
    self.assertAnswer(one.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(one.errorString(), 'Device is not open')
    self.assertAnswer(
        other.pinoutSignals(), QSerialPort.PinoutSignals.NoSignal)
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(other.errorString(), 'Device is not open')

  def test_flush(self) -> None:
    """What 'flush' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::flush()
    self.assertAnswer(one.flush(), False)
    self.assertAnswer(one.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(one.errorString(), 'Device is not open')
    self.assertAnswer(other.flush(), False)
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(other.errorString(), 'Device is not open')

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::clear(Directions directions)
    self.assertAnswer(one.clear(QSerialPort.Directions.Input), False)
    self.assertAnswer(one.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(one.errorString(), 'Device is not open')
    self.assertAnswer(
        other.clear(QSerialPort.Directions.AllDirections), False)
    self.assertAnswer(
        other.error(), QSerialPort.SerialPortError.NotOpenError)
    self.assertAnswer(other.errorString(), 'Device is not open')
    self.assertAnswer(one.clear(QSerialPort.Directions.Output), False)
    self.assertAnswer(other.clear(QSerialPort.Directions.Input), False)
    self.assertAnswer(one.clear(), False)

  def test_clear_error(self) -> None:
    """What 'clearError' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::clearError()
    one.clearError()
    self.assertAnswer(one.errorString(), 'No error')
    other.clearError()
    self.assertAnswer(other.errorString(), 'No error')

  def test_wait_for_bytes_written(self) -> None:
    """What 'waitForBytesWritten' answers."""
    one, other = self.one, self.other
    #  bool QSerialPort::waitForBytesWritten(int msecs)
    self.assertAnswer(one.waitForBytesWritten(2), False)
    self.assertAnswer(other.waitForBytesWritten(3), False)
    self.assertAnswer(one.waitForBytesWritten(5), False)
    self.assertAnswer(other.waitForBytesWritten(7), False)
    self.assertAnswer(one.waitForBytesWritten(), False)

  def test_baud_rate_changed(self) -> None:
    """What 'baudRateChanged' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::baudRateChanged(qint32 baudRate,
    #      QSerialPort::Directions directions)
    self.assertEmits(
        one.baudRateChanged,
        (2, QSerialPort.Directions.Input),
        (2, QSerialPort.Directions.Input))
    self.assertEmits(
        other.baudRateChanged,
        (3, QSerialPort.Directions.AllDirections),
        (3, QSerialPort.Directions.AllDirections))

  def test_data_bits_changed(self) -> None:
    """What 'dataBitsChanged' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::dataBitsChanged(QSerialPort::DataBits dataBits)
    self.assertEmits(
        one.dataBitsChanged,
        (QSerialPort.DataBits.Data5,),
        (QSerialPort.DataBits.Data5,))
    self.assertEmits(
        other.dataBitsChanged,
        (QSerialPort.DataBits.Data8,),
        (QSerialPort.DataBits.Data8,))

  def test_parity_changed(self) -> None:
    """What 'parityChanged' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::parityChanged(QSerialPort::Parity parity)
    self.assertEmits(
        one.parityChanged,
        (QSerialPort.Parity.EvenParity,),
        (QSerialPort.Parity.EvenParity,))
    self.assertEmits(
        other.parityChanged,
        (QSerialPort.Parity.MarkParity,),
        (QSerialPort.Parity.MarkParity,))

  def test_stop_bits_changed(self) -> None:
    """What 'stopBitsChanged' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::stopBitsChanged(QSerialPort::StopBits stopBits)
    self.assertEmits(
        one.stopBitsChanged,
        (QSerialPort.StopBits.OneStop,),
        (QSerialPort.StopBits.OneStop,))
    self.assertEmits(
        other.stopBitsChanged,
        (QSerialPort.StopBits.TwoStop,),
        (QSerialPort.StopBits.TwoStop,))

  def test_flow_control_changed(self) -> None:
    """What 'flowControlChanged' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::flowControlChanged(QSerialPort::FlowControl
    #      flowControl)
    self.assertEmits(
        one.flowControlChanged,
        (QSerialPort.FlowControl.HardwareControl,),
        (QSerialPort.FlowControl.HardwareControl,))
    self.assertEmits(
        other.flowControlChanged,
        (QSerialPort.FlowControl.SoftwareControl,),
        (QSerialPort.FlowControl.SoftwareControl,))

  def test_data_terminal_ready_changed(self) -> None:
    """What 'dataTerminalReadyChanged' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::dataTerminalReadyChanged(bool set)
    self.assertEmits(one.dataTerminalReadyChanged, (True,), (True,))
    self.assertEmits(other.dataTerminalReadyChanged, (False,), (False,))

  def test_request_to_send_changed(self) -> None:
    """What 'requestToSendChanged' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::requestToSendChanged(bool set)
    self.assertEmits(one.requestToSendChanged, (True,), (True,))
    self.assertEmits(other.requestToSendChanged, (False,), (False,))

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::errorOccurred(QSerialPort::SerialPortError error)
    self.assertEmits(
        one.errorOccurred,
        (QSerialPort.SerialPortError.DeviceNotFoundError,),
        (QSerialPort.SerialPortError.DeviceNotFoundError,))
    self.assertEmits(
        other.errorOccurred,
        (QSerialPort.SerialPortError.NotOpenError,),
        (QSerialPort.SerialPortError.NotOpenError,))

  def test_break_enabled_changed(self) -> None:
    """What 'breakEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::breakEnabledChanged(bool set)
    self.assertEmits(one.breakEnabledChanged, (True,), (True,))
    self.assertEmits(other.breakEnabledChanged, (False,), (False,))

  def test_settings_restored_on_close_changed(self) -> None:
    """What 'settingsRestoredOnCloseChanged' answers."""
    one, other = self.one, self.other
    #  void QSerialPort::settingsRestoredOnCloseChanged(bool restore)
    self.assertEmits(one.settingsRestoredOnCloseChanged, (True,), (True,))
    self.assertEmits(
        other.settingsRestoredOnCloseChanged, (False,), (False,))

class TestQSerialPortOfQt(TestQSerialPort):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
