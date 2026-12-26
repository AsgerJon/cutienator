"""
TestVirtualBus lets two of Qt's own CAN devices speak over the virtual bus
Qt has for a machine without one, and looks at the values that go with a
frame. By hand: Charon opens no device, and has no second object for the
rest. The virtual bus is a socket of this machine alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
import time
from copy import copy
from typing import Any, List, Tuple
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QDataStream
from cutienator.QtCore import QDebug, QIODevice, QString, QVariant

from tests.kept_test import KeptTest

if 'QtSerialBus' not in Rituals.getInstalledParts():
  raise SkipTest('QtSerialBus is not installed here')

from cutienator.QtNetwork import QHostAddress, QTcpServer  # noqa: E402
from cutienator.QtSerialBus import QCanBus, QCanBusDevice  # noqa: E402
from cutienator.QtSerialBus import QCanBusDeviceInfo  # noqa: E402
from cutienator.QtSerialBus import QCanBusFrame  # noqa: E402
from cutienator.QtSerialBus import QCanMessageDescription  # noqa: E402
from cutienator.QtSerialBus import QCanSignalDescription  # noqa: E402
from cutienator.QtSerialBus import QtCanBus  # noqa: E402

STATE, ERROR = QCanBusDevice.CanBusDeviceState, QCanBusDevice.CanBusError
KEY, FRAME = QCanBusDevice.ConfigurationKey, QCanBusFrame.FrameType
RANGE = QCanSignalDescription.MultiplexValueRange


class TestVirtualBus(KeptTest):
  """QCanBus, QCanBusDevice as Qt makes it, and the values of a frame."""

  @classmethod
  def setUpClass(cls) -> None:
    """Finds a port for the bus: Qt opens it once for a program."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    finder = QTcpServer()
    if not finder.listen(QHostAddress('127.0.0.1'), 0):
      raise SkipTest('no socket on this machine')
    cls.port = finder.serverPort()
    finder.close()

  def bus(self) -> QCanBus:
    """Gives what makes the devices."""
    bus = QCanBus.instance()
    if 'virtualcan' not in [str(each) for each in bus.plugins()]:
      raise SkipTest('the virtual bus of Qt is not here')
    return bus

  def pair(self, channel: int) -> Tuple[Any, Any]:
    """Gives two devices of Qt on one channel, both connected."""
    both = []
    for _ in range(2):
      one = self.bus().createDevice(
          'virtualcan', 'tcp://127.0.0.1:%d/can%d' % (self.port, channel))
      self.assertIsInstance(one, QCanBusDevice)
      self.assertTrue(one.connectDevice())
      self.until(lambda: one.state() == STATE.ConnectedState)
      both.append(one)
      self.addCleanup(self.part, one)
    return both[0], both[1]

  def part(self, one: Any) -> None:
    """Closes a device, if it is open."""
    if one.state() == STATE.ConnectedState:
      one.disconnectDevice()
      self.until(lambda: one.state() == STATE.UnconnectedState)

  def test_found(self) -> None:
    """What there is, and what is said where there is nothing."""
    bus = self.bus()
    self.assertIs(QCanBus.instance(), bus)
    text = QString('left from before')
    found = [*bus.availableDevices('virtualcan', text)]
    self.assertEqual(str(text), '')
    #  Qt's docs: the virtual bus has the channels can0 to can9.
    self.assertEqual(
        [(each.plugin(), each.name(), each.channel(), each.isVirtual())
         for each in found],
        [('virtualcan', 'can%d' % at, at, True) for at in range(10)])
    self.assertEqual(
        [each.name() for each in bus.availableDevices('virtualcan')],
        [each.name() for each in found])
    everywhere = [each.plugin() for each in bus.availableDevices(text)]
    self.assertEqual(everywhere.count('virtualcan'), 10)
    self.assertEqual(
        [*bus.availableDevices('needle', text)], [])
    self.assertIn('needle', str(text))
    text = QString()
    self.assertIsNone(bus.createDevice('needle', 'can0', text))
    self.assertIn('needle', str(text))
    #  A channel that is none: the device is made, and says so.
    wrong = bus.createDevice('virtualcan', 'hay')
    self.assertEqual(wrong.error(), ERROR.ConnectionError)
    self.assertIn('hay', wrong.errorString())

  def test_spoken(self) -> None:
    """What one device writes the other hears, and nobody on another
    channel."""
    one, other = self.pair(3)
    far, _ = self.pair(4)
    written, states = [], []
    one.framesWritten.connect(written.append)
    one.stateChanged.connect(states.append)
    self.assertEqual(
        (one.deviceInfo().name(), far.deviceInfo().name()), ('can3', 'can4'))
    frame = QCanBusFrame(0x123, QByteArray(b'\x12\x34\x56'))
    self.assertTrue(one.writeFrame(frame))
    far_away = QCanBusFrame(QCanBusFrame.FrameType.RemoteRequestFrame)
    far_away.setFrameId(0x1ABCDEF)
    self.assertTrue(one.writeFrame(far_away))
    self.assertEqual(written, [1, 1])
    self.until(lambda: other.framesAvailable() == 2)
    first, second = other.readFrame(), other.readFrame()
    self.assertEqual((first.frameId(), bytes(first.payload())),
                     (0x123, b'\x12\x34\x56'))
    self.assertEqual(
        (first.frameType(), first.hasExtendedFrameFormat()),
        (FRAME.DataFrame, False))
    self.assertEqual(second.frameType(), FRAME.RemoteRequestFrame)
    self.assertEqual(
        (second.frameId(), second.hasExtendedFrameFormat()),
        (0x1ABCDEF, True))
    #  It is stamped as it is heard.
    self.assertLess(abs(first.timeStamp().seconds() - time.time()), 600)
    self.assertEqual((one.framesAvailable(), far.framesAvailable()), (0, 0))
    one.disconnectDevice()
    self.until(lambda: one.state() == STATE.UnconnectedState)
    self.assertEqual(states, [STATE.ClosingState, STATE.UnconnectedState])
    self.assertFalse(one.writeFrame(frame))

  def test_waited_for(self) -> None:
    """A program may stand and wait for a frame."""
    one, other = self.pair(5)
    heard = []  # type: List[int]
    other.framesReceived.connect(
        lambda: heard.append(other.framesAvailable()))
    self.assertTrue(one.writeFrame(QCanBusFrame(7, QByteArray(b'a'))))
    #  This bus writes at once: there is nothing left to wait for.
    self.assertFalse(one.waitForFramesWritten(20))
    self.assertEqual(one.error(), ERROR.NoError)
    self.assertTrue(other.waitForFramesReceived(30000))
    self.assertEqual(heard, [1])
    self.assertEqual(other.readFrame().frameId(), 7)
    self.assertFalse(other.waitForFramesReceived(20))
    self.assertEqual(other.error(), ERROR.TimeoutError)
    #  Whoever is not connected waits for nothing, and says so.
    for device, name in ((one, 'waitForFramesWritten'),
                         (other, 'waitForFramesReceived')):
      self.part(device)
      self.assertFalse(getattr(device, name)(20))
      self.assertEqual(device.error(), ERROR.OperationError)

  def test_settings(self) -> None:
    """This bus takes two settings, and lets the others go."""
    one, other = self.pair(6)
    for key in (KEY.ReceiveOwnKey, KEY.CanFdKey, KEY.BitRateKey):
      one.setConfigurationParameter(key, QVariant(1))
    self.assertEqual({*one.configurationKeys()},
                     {KEY.ReceiveOwnKey, KEY.CanFdKey})
    #  Now it hears itself, and says that it is an echo.
    frame = QCanBusFrame(9, QByteArray(b'0123456789ab'))
    frame.setFlexibleDataRateFormat(True)
    self.assertTrue(one.writeFrame(frame))
    echo = one.readFrame()
    self.assertEqual((echo.frameId(), echo.hasLocalEcho()), (9, True))
    self.until(other.framesAvailable)
    heard = other.readFrame()
    self.assertEqual(
        (heard.hasLocalEcho(), heard.hasFlexibleDataRateFormat()),
        (False, True))
    #  The other was not told that frames may be this long.
    self.assertFalse(other.writeFrame(frame))

  def test_what_it_lacks(self) -> None:
    """A bus that is none has no controller, and no state of one."""
    one, _ = self.pair(7)
    errors = []  # type: List[Any]
    one.errorOccurred.connect(errors.append)
    self.assertFalse(one.hasBusStatus())
    self.assertEqual(one.busStatus(), QCanBusDevice.CanBusStatus.Unknown)
    self.assertEqual(errors, [])
    one.resetController()
    self.assertEqual(errors, [ERROR.ConfigurationError])
    self.assertIn('reset', one.errorString())
    self.assertEqual(
        one.interpretErrorFrame(QCanBusFrame(FRAME.ErrorFrame)), '')

  def test_told_by_the_program(self) -> None:
    """A program may have a device of Qt tell what it did not see."""
    one, _ = self.pair(8)
    told = []  # type: List[Any]
    one.errorOccurred.connect(told.append)
    one.stateChanged.connect(told.append)
    one.framesReceived.connect(lambda: told.append('frames'))
    one.errorOccurred.emit(ERROR.ReadError)
    one.stateChanged.emit(STATE.ConnectingState)
    one.framesReceived.emit()
    self.assertEqual(
        told, [ERROR.ReadError, STATE.ConnectingState, 'frames'])
    #  Only told: it is as it was.
    self.assertEqual((one.error(), one.state()),
                     (ERROR.NoError, STATE.ConnectedState))

  def test_info(self) -> None:
    """What is said of a device is copied, and changes place."""
    first = QCanBusDevice.createDeviceInfo('hay', 'one', True, False)
    second = QCanBusDevice.createDeviceInfo('straw', 'two', False, True)
    same = QCanBusDeviceInfo(first)
    first.swap(second)
    said = [(each.plugin(), each.name(), each.isVirtual(),
             each.hasFlexibleDataRate()) for each in (first, second, same)]
    self.assertEqual(said, [
        ('straw', 'two', False, True), ('hay', 'one', True, False),
        ('hay', 'one', True, False)])

  def test_stamp(self) -> None:
    """The time of a frame, in seconds and what is left of one."""
    kind = QCanBusFrame.TimeStamp
    for stamp, wanted in (
        (kind(), (0, 0)), (kind(5), (5, 0)), (kind(5, 250), (5, 250)),
        (kind(kind(7, 8)), (7, 8)), (copy(kind(7, 9)), (7, 9)),
        (kind.fromMicroSeconds(3000004), (3, 4))):
      with self.subTest(wanted=wanted):
        self.assertEqual(
            (stamp.seconds(), stamp.microSeconds()), wanted)
        frame = QCanBusFrame(1, QByteArray(b'x'))
        frame.setTimeStamp(stamp)
        self.assertEqual((frame.timeStamp().seconds(),
                          frame.timeStamp().microSeconds()), wanted)

  def test_streamed(self) -> None:
    """A frame goes into a stream and comes out of it again."""
    frame = QCanBusFrame()
    frame.setFrameType(FRAME.DataFrame)
    #  More than 0x7FF is a frame of the extended format: Qt says so itself.
    frame.setFrameId(0x7FF)
    self.assertFalse(frame.hasExtendedFrameFormat())
    frame.setFrameId(0x800)
    self.assertEqual(
        (frame.frameId(), frame.hasExtendedFrameFormat()), (0x800, True))
    #  29 bits is all there is: more makes no frame.
    frame.setFrameId(0x20000000)
    self.assertFalse(frame.isValid())
    frame.setFrameId(0x800)
    self.assertTrue(frame.isValid())
    frame.setPayload(QByteArray(b'ab'))
    frame.setTimeStamp(QCanBusFrame.TimeStamp(3, 4))
    frame.setLocalEcho(True)
    data = QByteArray()
    stream = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
    self.assertIs(stream << frame, stream)
    #  The number, the type, a version, two marks, the bytes with their
    #  length, the time and three marks more.
    raw = bytes(data)
    self.assertEqual(
        raw[:5], struct.pack('>IB', 0x800, FRAME.DataFrame.value))
    self.assertEqual(raw[6:], struct.pack(
        '>??I2sqq???', True, False, 2, b'ab', 3, 4, False, False, True))
    #  The operator is written at the frame as well.
    again = QByteArray()
    other = QDataStream(again, QIODevice.OpenModeFlag.WriteOnly)
    self.assertIs(frame.__rlshift__(other), other)
    self.assertEqual(bytes(again), raw)
    back = QCanBusFrame()
    QDataStream(data) >> back
    self.assertEqual(back.toString(), frame.toString())
    self.assertEqual((back.frameId(), bytes(back.payload()),
                      back.timeStamp().microSeconds(), back.hasLocalEcho()),
                     (0x800, b'ab', 4, True))

  def test_filter(self) -> None:
    """A filter is equal to one that says the same in all four."""
    kind = QCanBusDevice.Filter
    both = kind.FormatFilter.MatchBaseAndExtendedFormat
    plain = kind()
    self.assertEqual(
        (plain.frameId, plain.frameIdMask, plain.type, plain.format),
        (0, 0, FRAME.InvalidFrame, both))
    self.assertTrue(plain == kind())
    self.assertFalse(plain != kind())
    for name, value in (
        ('frameId', 0x123), ('frameIdMask', 0x7FF),
        ('type', FRAME.DataFrame),
        ('format', kind.FormatFilter.MatchBaseFormat)):
      with self.subTest(name=name):
        other = kind()
        setattr(other, name, value)
        same = kind(other)
        self.assertEqual(getattr(same, name), value)
        self.assertTrue(same == other)
        self.assertFalse(other == plain)
        self.assertTrue(other != plain)
        self.assertFalse(other != same)

  def written(self, one: Any) -> str:
    """Gives what C++ writes of an object to find a fault, asked of what
    writes and of the object."""
    said = []
    for write in (lambda debug: debug << one, one.__rlshift__):
      data = QByteArray()
      debug = QDebug(data)
      write(debug)
      del debug
      said.append(bytes(data).decode().strip())
    self.assertEqual(said[0], said[1])
    return said[0]

  def test_range(self) -> None:
    """The values for which a signal is there."""
    one, other = RANGE(), RANGE()
    self.assertTrue(one == other)
    one.minimum, one.maximum = QVariant(2), QVariant(5)
    self.assertTrue(one != other)
    self.assertFalse(one == other)
    same = RANGE(one)
    self.assertEqual((same.minimum.value(), same.maximum.value()), (2, 5))
    self.assertTrue(same == one)
    self.assertFalse(same != one)
    #  Which of the two it is counts.
    other.minimum, other.maximum = QVariant(5), QVariant(2)
    self.assertFalse(one == other)
    self.assertEqual(
        self.written(one),
        'MultiplexValueRange(QVariant(int, 2), QVariant(int, 5))')

  def test_descriptions(self) -> None:
    """A signal that is only there for some values of another, and what is
    written of it and of its message."""
    one, some = QCanSignalDescription(), RANGE()
    one.setName('speed')
    one.setBitLength(8)
    one.setPhysicalUnit('m/s')
    some.minimum, some.maximum = QVariant(2), QVariant(5)
    one.addMultiplexSignal('mode', [some])
    one.addMultiplexSignal('gear', QVariant(1))
    kept = one.multiplexSignals()
    self.assertEqual({str(each) for each in kept.keys()}, {'mode', 'gear'})
    self.assertEqual(
        [(each.minimum.value(), each.maximum.value())
         for each in kept['mode']], [(2, 5)])
    one.clearMultiplexSignals()
    one.addMultiplexSignal('mode', [some])
    one.setMultiplexState(QtCanBus.MultiplexState.MultiplexedSignal)
    said = self.written(one)
    self.assertTrue(said.startswith('QCanSignalDescription("speed", '), said)
    self.assertIn(', BitLength = 8, Units = "m/s", Factor = ', said)
    self.assertNotIn('Receiver', said)
    self.assertIn('("mode", ', said)
    self.assertIn('MultiplexValueRange(QVariant(int, 2), QVariant(int, 5))',
                  said)
    whole = QCanMessageDescription()
    whole.setName('engine')
    whole.setSize(8)
    whole.setTransmitter('hay')
    whole.addSignalDescription(one)
    text = self.written(whole)
    self.assertTrue(
        text.startswith('QCanMessageDescription("engine", ID = '), text)
    self.assertIn(', Size = 8, Transmitter = "hay"', text)
    self.assertNotIn('Comment', text)
    self.assertIn(said, text)
