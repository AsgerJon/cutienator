"""
TestQCanBusFrame asks each function of QCanBusFrame what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtSerialBus import QCanBusFrame

from tests.charon_test import CharonTest


class TestQCanBusFrame(CharonTest):
  """The functions of QCanBusFrame."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanBusFrame(QCanBusFrame.FrameType.DataFrame)
    self.other = QCanBusFrame()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QCanBusFrame::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_frame_type(self) -> None:
    """What 'frameType' answers."""
    one, other = self.one, self.other
    #  FrameType QCanBusFrame::frameType() const
    self.assertAnswer(one.frameType(), QCanBusFrame.FrameType.DataFrame)
    self.assertAnswer(other.frameType(), QCanBusFrame.FrameType.DataFrame)

  def test_has_extended_frame_format(self) -> None:
    """What 'hasExtendedFrameFormat' answers."""
    one, other = self.one, self.other
    #  bool QCanBusFrame::hasExtendedFrameFormat() const
    self.assertAnswer(one.hasExtendedFrameFormat(), False)
    self.assertAnswer(other.hasExtendedFrameFormat(), False)

  def test_frame_id(self) -> None:
    """What 'frameId' answers."""
    one, other = self.one, self.other
    #  QCanBusFrame::FrameId QCanBusFrame::frameId() const
    self.assertAnswer(one.frameId(), 0)
    self.assertAnswer(other.frameId(), 0)

  def test_payload(self) -> None:
    """What 'payload' answers."""
    one, other = self.one, self.other
    #  QByteArray QCanBusFrame::payload() const
    self.assertAnswer(one.payload(), QByteArray(b''))
    self.assertAnswer(other.payload(), QByteArray(b''))

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  FrameErrors QCanBusFrame::error() const
    self.assertAnswer(one.error(), QCanBusFrame.FrameErrors.NoError)
    self.assertAnswer(other.error(), QCanBusFrame.FrameErrors.NoError)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QCanBusFrame::toString() const
    self.assertAnswer(one.toString(), '     000   [0]')
    self.assertAnswer(other.toString(), '     000   [0]')

  def test_has_flexible_data_rate_format(self) -> None:
    """What 'hasFlexibleDataRateFormat' answers."""
    one, other = self.one, self.other
    #  bool QCanBusFrame::hasFlexibleDataRateFormat() const
    self.assertAnswer(one.hasFlexibleDataRateFormat(), False)
    self.assertAnswer(other.hasFlexibleDataRateFormat(), False)

  def test_has_bitrate_switch(self) -> None:
    """What 'hasBitrateSwitch' answers."""
    one, other = self.one, self.other
    #  bool QCanBusFrame::hasBitrateSwitch() const
    self.assertAnswer(one.hasBitrateSwitch(), False)
    self.assertAnswer(other.hasBitrateSwitch(), False)

  def test_has_error_state_indicator(self) -> None:
    """What 'hasErrorStateIndicator' answers."""
    one, other = self.one, self.other
    #  bool QCanBusFrame::hasErrorStateIndicator() const
    self.assertAnswer(one.hasErrorStateIndicator(), False)
    self.assertAnswer(other.hasErrorStateIndicator(), False)

  def test_has_local_echo(self) -> None:
    """What 'hasLocalEcho' answers."""
    one, other = self.one, self.other
    #  bool QCanBusFrame::hasLocalEcho() const
    self.assertAnswer(one.hasLocalEcho(), False)
    self.assertAnswer(other.hasLocalEcho(), False)

  def test_set_frame_type(self) -> None:
    """What 'setFrameType' answers."""
    one, other = self.one, self.other
    #  void QCanBusFrame::setFrameType(FrameType newFormat)
    one.setFrameType(QCanBusFrame.FrameType.DataFrame)
    other.setFrameType(QCanBusFrame.FrameType.InvalidFrame)
    self.assertAnswer(other.isValid(), False)
    self.assertAnswer(other.frameType(), QCanBusFrame.FrameType.InvalidFrame)
    self.assertAnswer(other.toString(), '(Invalid)')

  def test_set_extended_frame_format(self) -> None:
    """What 'setExtendedFrameFormat' answers."""
    one, other = self.one, self.other
    #  void QCanBusFrame::setExtendedFrameFormat(bool isExtended)
    one.setExtendedFrameFormat(True)
    self.assertAnswer(one.hasExtendedFrameFormat(), True)
    self.assertAnswer(one.toString(), '00000000   [0]')
    other.setExtendedFrameFormat(False)

  def test_set_payload(self) -> None:
    """What 'setPayload' answers."""
    one, other = self.one, self.other
    #  void QCanBusFrame::setPayload(const QByteArray &data)
    one.setPayload(QByteArray(b'Hello World'))
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(one.payload(), QByteArray(b'Hello World'))
    self.assertAnswer(
        one.toString(), '     000  [11]  48 65 6C 6C 6F 20 57 6F 72 6C 64')
    self.assertAnswer(one.hasFlexibleDataRateFormat(), True)
    other.setPayload(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.payload(), QByteArray(b'abcdefgh'))
    self.assertAnswer(
        other.toString(), '     000   [8]  61 62 63 64 65 66 67 68')

  def test_set_error(self) -> None:
    """What 'setError' answers."""
    one, other = self.one, self.other
    #  void QCanBusFrame::setError(FrameErrors e)
    one.setError(QCanBusFrame.FrameErrors.TransmissionTimeoutError)
    other.setError(QCanBusFrame.FrameErrors.AnyError)

  def test_set_flexible_data_rate_format(self) -> None:
    """What 'setFlexibleDataRateFormat' answers."""
    one, other = self.one, self.other
    #  void QCanBusFrame::setFlexibleDataRateFormat(bool isFlexibleData)
    one.setFlexibleDataRateFormat(True)
    self.assertAnswer(one.toString(), '     000  [00]')
    self.assertAnswer(one.hasFlexibleDataRateFormat(), True)
    other.setFlexibleDataRateFormat(False)

  def test_set_bitrate_switch(self) -> None:
    """What 'setBitrateSwitch' answers."""
    one, other = self.one, self.other
    #  void QCanBusFrame::setBitrateSwitch(bool bitrateSwitch)
    one.setBitrateSwitch(True)
    self.assertAnswer(one.toString(), '     000  [00]')
    self.assertAnswer(one.hasFlexibleDataRateFormat(), True)
    self.assertAnswer(one.hasBitrateSwitch(), True)
    other.setBitrateSwitch(False)

  def test_set_error_state_indicator(self) -> None:
    """What 'setErrorStateIndicator' answers."""
    one, other = self.one, self.other
    #  void QCanBusFrame::setErrorStateIndicator(bool errorStateIndicator)
    one.setErrorStateIndicator(True)
    self.assertAnswer(one.toString(), '     000  [00]')
    self.assertAnswer(one.hasFlexibleDataRateFormat(), True)
    self.assertAnswer(one.hasErrorStateIndicator(), True)
    other.setErrorStateIndicator(False)

  def test_set_local_echo(self) -> None:
    """What 'setLocalEcho' answers."""
    one, other = self.one, self.other
    #  void QCanBusFrame::setLocalEcho(bool localEcho)
    one.setLocalEcho(True)
    self.assertAnswer(one.hasLocalEcho(), True)
    other.setLocalEcho(False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QCanBusFrame &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00\x00\x00\x00\x01\x02\x00\x00\xff\xff\xff\xff\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x00\x01\x02\x00\x00\xff\xff\xff\xff\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00'))

  def test_made(self) -> None:
    """What a new QCanBusFrame answers."""
    one, other = self.one, self.other
    #  QCanBusFrame::QCanBusFrame(FrameType type)
    made = QCanBusFrame(QCanBusFrame.FrameType.DataFrame)
    made = QCanBusFrame(QCanBusFrame.FrameType.InvalidFrame)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.frameType(), QCanBusFrame.FrameType.InvalidFrame)
    self.assertAnswer(made.toString(), '(Invalid)')
    made = QCanBusFrame()
    #  QCanBusFrame::QCanBusFrame(const QCanBusFrame &other)
    made = QCanBusFrame(other)
    made = QCanBusFrame(one)
