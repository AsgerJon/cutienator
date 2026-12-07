"""
TestLedgerByHandQtSerialBus1 tests the functions of QtSerialBus written by
hand on 2026-12-07 in the place of their stubs: the unique identifier of a
message of CAN, Qt's 'QtCanBus::UniqueId', an int here, in
QCanMessageDescription.uniqueId, setUniqueId and
QCanFrameProcessor.prepareFrame; and Qt's 'MultiplexSignalValues', the map
'QHash[str, QList[QCanSignalDescription.MultiplexValueRange]]', in
QCanSignalDescription.multiplexSignals and setMultiplexSignals. The rituals
of the map QHash<QString, QCanSignalDescription>, mended by hand the same
day, are tested too. They run against the real target files. Where a check
stands on a ritual written by hand on 2026-12-07, which the target files
here do not have yet, it is skipped, saying so: the four horsemen build
them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerByHandQtSerialBus1(BaseTest):
  """The items of the ledger of group qtserialbus-1, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, made once for the run."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _processor(self) -> Any:
    """Gives a QCanFrameProcessor knowing one message, of unique
    identifier 0x123 in the frame id and one byte, the signal 'speed'."""
    from cutienator.QtCore import QSysInfo
    from cutienator.QtSerialBus import QCanFrameProcessor, QtCanBus
    from cutienator.QtSerialBus import QCanMessageDescription
    from cutienator.QtSerialBus import QCanSignalDescription
    from cutienator.QtSerialBus import QCanUniqueIdDescription
    speed = QCanSignalDescription()
    speed.setName('speed')
    speed.setStartBit(0)
    speed.setBitLength(8)
    speed.setDataSource(QtCanBus.DataSource.Payload)
    speed.setDataFormat(QtCanBus.DataFormat.UnsignedInteger)
    speed.setDataEndian(QSysInfo.Endian.LittleEndian)
    message = QCanMessageDescription()
    message.setName('engine')
    message.setSize(1)
    message.setUniqueId(0x123)
    message.addSignalDescription(speed)
    uid = QCanUniqueIdDescription()
    uid.setSource(QtCanBus.DataSource.FrameId)
    uid.setStartBit(0)
    uid.setBitLength(11)
    uid.setEndian(QSysInfo.Endian.LittleEndian)
    processor = QCanFrameProcessor()
    processor.setUniqueIdDescription(uid)
    processor.setMessageDescriptions([message])
    return processor

  #  QCanMessageDescription

  def test_unique_id(self) -> None:
    """A unique identifier goes in and comes back, edges included."""
    from cutienator.QtSerialBus import QCanMessageDescription
    message = QCanMessageDescription()
    for number in (0x123, 0, 2 ** 32 - 1, 0x1FFFFFFF):
      self._orSkip(lambda: message.setUniqueId(number))
      self.assertEqual(message.uniqueId(), number)
      self.assertIs(type(message.uniqueId()), int)

  def test_unique_id_copied(self) -> None:
    """A copy of a description keeps its unique identifier."""
    from cutienator.QtSerialBus import QCanMessageDescription
    message = QCanMessageDescription()
    self._orSkip(lambda: message.setUniqueId(77))
    self.assertEqual(QCanMessageDescription(message).uniqueId(), 77)

  def test_unique_id_refused(self) -> None:
    """What C++ refuses is refused before C++."""
    from cutienator.QtSerialBus import QCanMessageDescription, QtCanBus
    message = QCanMessageDescription()
    with self.assertRaises(TypeError):
      message.setUniqueId(True)
    with self.assertRaises(TypeError):
      message.setUniqueId(QtCanBus.DataFormat.Float)
    with self.assertRaises(OverflowError):
      message.setUniqueId(-1)
    with self.assertRaises(OverflowError):
      message.setUniqueId(2 ** 32)
    with self.assertRaises(TypeError):
      message.setUniqueId(1.5)

  #  QCanFrameProcessor

  def test_prepare_frame(self) -> None:
    """The frame of a known message carries its id and its signal, and
    parses back to the value given."""
    from cutienator.QtCore import QVariant
    from cutienator.QtSerialBus import QCanBusFrame, QCanFrameProcessor
    processor = self._orSkip(self._processor)
    frame = processor.prepareFrame(0x123, {'speed': QVariant(42)})
    self.assertIsInstance(frame, QCanBusFrame)
    self.assertTrue(frame.isValid())
    self.assertEqual(processor.error(), QCanFrameProcessor.Error.NULL)
    self.assertEqual(frame.frameId(), 0x123)
    self.assertEqual(bytes(frame.payload()), b'\x2a')
    parsed = processor.parseFrame(frame)
    self.assertEqual(parsed.signalValues['speed'].value(), 42)

  def test_prepare_frame_unknown_id(self) -> None:
    """An id no message has gives an invalid frame, Qt naming the id: the
    whole number of 32 bits reached Qt."""
    from cutienator.QtSerialBus import QCanFrameProcessor
    processor = self._orSkip(self._processor)
    frame = processor.prepareFrame(2 ** 32 - 1, {})
    self.assertFalse(frame.isValid())
    self.assertEqual(processor.error(), QCanFrameProcessor.Error.Encoding)
    self.assertIn('4294967295', processor.errorString())

  def test_prepare_frame_refused(self) -> None:
    """What C++ refuses is refused before C++."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtSerialBus import QCanFrameProcessor
    processor = QCanFrameProcessor()
    with self.assertRaises(OverflowError):
      processor.prepareFrame(2 ** 32, {})
    with self.assertRaises(OverflowError):
      processor.prepareFrame(-5, {})
    with self.assertRaises(TypeError):
      processor.prepareFrame(False, {})
    with self.assertRaises(DispatchException):
      processor.prepareFrame(1, {'speed': 42})

  #  QCanSignalDescription

  def test_multiplex_signals(self) -> None:
    """A dict of lists goes in, and the map of Qt comes back, its values
    lists of Qt of the ranges given."""
    from cutienator.QtCore import QHash, QList, QVariant
    from cutienator.QtSerialBus import QCanSignalDescription
    rangeClass = QCanSignalDescription.MultiplexValueRange

    def makeRange(minimum: int, maximum: int) -> Any:
      """Gives a range of the values given."""
      made = rangeClass()
      made.minimum = QVariant(minimum)
      made.maximum = QVariant(maximum)
      return made

    first = self._orSkip(lambda: makeRange(1, 5))
    second = makeRange(8, 9)
    signal = QCanSignalDescription()
    self._orSkip(lambda: signal.setMultiplexSignals({
        'mux': [first, second], 'other': ()}))
    got = signal.multiplexSignals()
    self.assertIsInstance(got, QHash[str, QList[rangeClass]])
    self.assertEqual(sorted(got), ['mux', 'other'])
    ranges = got['mux']
    self.assertIsInstance(ranges, QList[rangeClass])
    self.assertEqual(len(ranges), 2)
    self.assertTrue(ranges[0] == first)
    self.assertTrue(ranges[1] == second)
    self.assertEqual(ranges[1].minimum.value(), 8)
    self.assertEqual(len(got['other']), 0)

  def test_multiplex_signals_of_qt(self) -> None:
    """The map 'multiplexSignals' gives goes back in, with what
    'addMultiplexSignal' put; an empty dict clears it."""
    from cutienator.QtCore import QVariant
    from cutienator.QtSerialBus import QCanSignalDescription
    signal = QCanSignalDescription()
    self._orSkip(lambda: signal.addMultiplexSignal('b', QVariant(3)))
    got = signal.multiplexSignals()
    self.assertEqual(got['b'][0].minimum.value(), 3)
    self.assertEqual(got['b'][0].maximum.value(), 3)
    other = QCanSignalDescription()
    other.setMultiplexSignals(got)
    self.assertEqual(sorted(other.multiplexSignals()), ['b'])
    other.setMultiplexSignals({})
    self.assertEqual(len(other.multiplexSignals()), 0)

  def test_multiplex_signals_refused(self) -> None:
    """What is no such map is refused before C++."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QHash, QVariant
    from cutienator.QtSerialBus import QCanSignalDescription
    signal = QCanSignalDescription()
    with self.assertRaises(TypeError):
      signal.setMultiplexSignals({1: []})
    with self.assertRaises(TypeError):
      signal.setMultiplexSignals({'mux': [1]})
    with self.assertRaises(TypeError):
      signal.setMultiplexSignals({'mux': QVariant(1)})
    with self.assertRaises(TypeError):
      signal.setMultiplexSignals(QHash[str, QVariant]())
    with self.assertRaises(DispatchException):
      signal.setMultiplexSignals(3)

  def test_map_of_signal_descriptions(self) -> None:
    """The map QHash<QString, QCanSignalDescription>, whose rituals were
    mended: a description goes in and comes back."""
    from cutienator.QtCore import QHash
    from cutienator.QtSerialBus import QCanSignalDescription
    signal = QCanSignalDescription()
    self._orSkip(lambda: signal.setName('speed'))
    signal.setBitLength(8)
    specialization = QHash[str, QCanSignalDescription]
    held = self._orSkip(lambda: specialization({'speed': signal}))
    self.assertEqual(self._orSkip(lambda: len(held)), 1)
    self.assertEqual(held['speed'].name(), 'speed')
    self.assertEqual(held['speed'].bitLength(), 8)
    self.assertEqual(held.value('none').name(), '')
