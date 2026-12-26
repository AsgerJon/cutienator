"""
TestOwnDevice has a program write a device for a CAN bus that hears what it
says itself. By hand: Qt's own devices need a bus.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import List

from cutienator.QtCore import QByteArray, QCoreApplication, QVariant
from cutienator.QtSerialBus import QCanBusDevice, QCanBusFrame

from tests.kept_test import KeptTest

STATE, ERROR = (QCanBusDevice.CanBusDeviceState, QCanBusDevice.CanBusError)
KEY, SIDE = QCanBusDevice.ConfigurationKey, QCanBusDevice.Directions


class Echo(QCanBusDevice):
  """A device that hears what it writes, once it is let."""

  def __init__(self) -> None:
    """It can be opened."""
    super().__init__()
    self.canOpen, self.closed = True, 0

  def open(self) -> bool:
    """Opens, or says why not."""
    if not self.canOpen:
      self.setError('no bus', ERROR.ConnectionError)
      return False
    self.setState(STATE.ConnectedState)
    return True

  def close(self) -> None:
    """Closes."""
    self.closed += 1
    self.setState(STATE.UnconnectedState)

  def writeFrame(self, frame: QCanBusFrame) -> bool:
    """Puts one with those that wait."""
    self.enqueueOutgoingFrame(frame)
    return True

  def carry(self) -> int:
    """Writes all that wait, and hears them."""
    frames = []  # type: List[QCanBusFrame]
    while self.hasOutgoingFrames():
      frames.append(self.dequeueOutgoingFrame())
    self.enqueueReceivedFrames(frames)
    self.framesWritten.emit(len(frames))
    return len(frames)

  def interpretErrorFrame(self, frame: QCanBusFrame) -> str:
    """Says what a frame of an error means."""
    return 'error %d' % frame.error().value


def frameOf(number: int, data: bytes) -> QCanBusFrame:
  """Gives a frame."""
  return QCanBusFrame(number, QByteArray(data))


class TestOwnDevice(KeptTest):
  """QCanBusDevice."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_opened(self) -> None:
    """It is opened and closed, and tells of it."""
    one, states = Echo(), []
    one.stateChanged.connect(states.append)
    self.assertEqual(one.state(), STATE.UnconnectedState)
    self.assertTrue(one.connectDevice())
    self.assertEqual(one.state(), STATE.ConnectedState)
    self.assertFalse(one.connectDevice())
    self.assertEqual(one.error(), ERROR.ConnectionError)
    self.assertNotEqual(one.errorString(), '')
    one.disconnectDevice()
    self.assertEqual((one.closed, one.state()), (1, STATE.UnconnectedState))
    self.assertEqual(states, [
        STATE.ConnectingState, STATE.ConnectedState, STATE.ClosingState,
        STATE.UnconnectedState])

  def test_not_opened(self) -> None:
    """One that has no bus says so."""
    one, errors = Echo(), []
    one.errorOccurred.connect(errors.append)
    one.canOpen = False
    self.assertFalse(one.connectDevice())
    self.assertEqual(one.state(), STATE.UnconnectedState)
    self.assertEqual(errors, [ERROR.ConnectionError])
    self.assertEqual(one.errorString(), 'no bus')
    one.clearError()
    self.assertEqual(
        (one.error(), one.errorString()), (ERROR.NoError, ''))

  def test_frames(self) -> None:
    """Frames wait to be written, and to be read."""
    one, written, heard = Echo(), [], []
    one.framesWritten.connect(written.append)
    one.framesReceived.connect(lambda: heard.append(one.framesAvailable()))
    self.assertTrue(one.connectDevice())
    for number in (1, 2, 3):
      self.assertTrue(one.writeFrame(frameOf(number, b'ab' * number)))
    self.assertEqual(one.framesToWrite(), 3)
    self.assertTrue(one.hasOutgoingFrames())
    self.assertEqual(one.carry(), 3)
    self.assertFalse(one.hasOutgoingFrames())
    self.assertEqual((written, heard), ([3], [3]))
    self.assertEqual(one.framesAvailable(), 3)
    first = one.readFrame()
    self.assertEqual((first.frameId(), bytes(first.payload())), (1, b'ab'))
    self.assertEqual(
        [each.frameId() for each in one.readAllFrames()], [2, 3])
    self.assertEqual(one.framesAvailable(), 0)
    #  Where nothing waits there is a frame that is none.
    self.assertFalse(one.readFrame().isValid())
    one.writeFrame(frameOf(4, b''))
    one.clear(SIDE.Output)
    self.assertEqual(one.framesToWrite(), 0)
    one.enqueueReceivedFrames([frameOf(5, b'')])
    one.clear(SIDE.Input)
    self.assertEqual(one.framesAvailable(), 0)
    wrong = QCanBusFrame(QCanBusFrame.FrameType.ErrorFrame)
    wrong.setError(QCanBusFrame.FrameError.BusOffError)
    self.assertEqual(one.interpretErrorFrame(wrong), 'error %d' % (
        QCanBusFrame.FrameError.BusOffError.value,))

  def test_settings(self) -> None:
    """What it is told of the bus."""
    one = Echo()
    self.assertEqual([*one.configurationKeys()], [])
    one.setConfigurationParameter(KEY.BitRateKey, QVariant(500000))
    one.setConfigurationParameter(KEY.LoopbackKey, QVariant(True))
    self.assertEqual(
        one.configurationParameter(KEY.BitRateKey).value(), 500000)
    self.assertEqual(
        {*one.configurationKeys()}, {KEY.BitRateKey, KEY.LoopbackKey})
    one.setConfigurationParameter(KEY.LoopbackKey, QVariant())
    self.assertEqual([*one.configurationKeys()], [KEY.BitRateKey])
    self.assertFalse(
        one.configurationParameter(KEY.UserKey).isValid())

  def test_what_it_lacks(self) -> None:
    """What only a device with a real bus can do."""
    one = Echo()
    self.assertFalse(one.hasBusStatus())
    self.assertEqual(
        one.busStatus(), QCanBusDevice.CanBusStatus.Unknown)
    one.resetController()
    self.assertFalse(one.waitForFramesReceived(10))
    self.assertFalse(one.waitForFramesWritten(10))
    self.assertEqual(one.deviceInfo().name(), '')

  def test_info(self) -> None:
    """What a plugin says of a device it found."""
    plain = QCanBusDevice.createDeviceInfo('can0', 'hay', True, False)
    self.assertEqual(
        (plain.plugin(), plain.name(), plain.isVirtual(),
         plain.hasFlexibleDataRate()), ('can0', 'hay', True, False))
    whole = QCanBusDevice.createDeviceInfo(
        'can0', 'hay', '12', 'about', 'other', 3, False, True)
    self.assertEqual(
        (whole.serialNumber(), whole.description(), whole.alias(),
         whole.channel(), whole.isVirtual(), whole.hasFlexibleDataRate()),
        ('12', 'about', 'other', 3, False, True))
