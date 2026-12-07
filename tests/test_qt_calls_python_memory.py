"""
TestQtCallsPythonMemory tests that Qt calls the Python functions a class
of a program writes in the place of Qt's own where Qt hands raw memory,
memory to fill, bytes to read and a number by its address, written by
hand on 2026-12-07: 'readData', 'readLineData' and 'writeData' of a
class built on QIODevice, and 'nativeEventFilter' of one built on
QAbstractNativeEventFilter. They run against the real target files, and
every call checked is one Qt makes itself.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
import traceback
import types
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional, Tuple


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _fill(written: Any) -> Any:
  """Gives what fills the namespace of a class made by
  'types.new_class', one name at a time, so that the namespace of
  worktoy sees each as a class body would: 'dict.update' passes by
  it."""

  def fill(space: Any) -> None:
    """Puts each function in the namespace."""
    for key, value in written.items():
      space[key] = value

  return fill


def _classes() -> Any:
  """
  Gives the classes of the program the tests run, made once: a device
  over bytes of its own, as Qt's QBuffer is, and a filter of native
  events. They are made here, and not at the top of the file, as the
  cute classes come only with the application.
  """
  found = _classes.__dict__.get('made', None)
  if found is not None:
    return found
  from cutienator.QtCore import QAbstractNativeEventFilter, QIODevice

  class Store(QIODevice):
    """A device over bytes of its own, as Qt's QBuffer is: Qt reads
    them through 'readData' and writes them through 'writeData'."""

    def __init__(self, held: bytes = b'') -> None:
      super().__init__()
      self.held = bytearray(held)
      self.calls = []  # type: List[Tuple[Any, ...]]

    def size(self) -> int:
      """How many bytes the device holds: Qt asks it to find the end."""
      return len(self.held)

    def readData(self, data: memoryview, maxlen: int) -> int:
      """Fills Qt's memory with the bytes from where Qt is."""
      start = self.pos()
      part = self.held[start:start + maxlen]
      data[:len(part)] = part
      self.calls.append(('readData', maxlen, len(part)))
      return len(part)

    def writeData(self, data: bytes) -> int:
      """Keeps the bytes Qt hands, from where Qt is."""
      start = self.pos()
      self.held[start:start + len(data)] = data
      self.calls.append(('writeData', data))
      return len(data)

  class Lines(Store):
    """Reads a line by itself, where Qt would read byte by byte."""

    def readLineData(self, data: memoryview, maxlen: int) -> int:
      """Fills Qt's memory with the bytes up to the end of the line."""
      start = self.pos()
      end = self.held.find(b'\n', start, start + maxlen)
      end = start + maxlen if end < 0 else end + 1
      part = self.held[start:end]
      data[:len(part)] = part
      self.calls.append(('readLineData', maxlen, len(part)))
      return len(part)

  class QtLines(Store):
    """Hands the reading of a line on to Qt's own."""

    def readLineData(self, data: memoryview, maxlen: int) -> int:
      """Notes the call, and has Qt's own read the line."""
      self.calls.append(('readLineData', maxlen))
      return super().readLineData(data, maxlen)

  class Stopper(QAbstractNativeEventFilter):
    """Stops each native event whose first byte is 7, and gives Qt the
    result 4660 and that byte."""

    def __init__(self) -> None:
      super().__init__()
      self.seen = []  # type: List[Tuple[Any, ...]]

    def nativeEventFilter(
        self,
        eventType: Any,
        message: Optional[int],
    ) -> Tuple[bool, int]:
      """Reads the first byte of the event at its address."""
      self.seen.append((bytes(eventType), message))
      if message is None:
        return False, 0
      first = ctypes.c_uint8.from_address(message).value
      if first != 7:
        return False, 0
      return True, 4660 + first

  found = dict(Store=Store, Lines=Lines, QtLines=QtLines, Stopper=Stopper)
  _classes.__dict__['made'] = found
  return found


class TestQtCallsPythonMemory(BaseTest):
  """Qt calls what a program wrote, with memory, bytes and numbers by
  their address."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants, and the classes."""
    cls.app = _app()
    cls.made = _classes()

  def _store(self, held: bytes = b'', name: str = 'Store',
             unbuffered: bool = False) -> Any:
    """Gives a device of the program, opened for reading and writing,
    and without Qt's buffer for reading where asked."""
    from cutienator.QtCore import QIODevice
    device = self.made[name](held)
    mode = QIODevice.OpenModeFlag.ReadWrite
    if unbuffered:
      mode = mode | QIODevice.OpenModeFlag.Unbuffered
    self.assertTrue(device.open(mode))
    return device

  @staticmethod
  def _subclass(name: str, **written: Any) -> Any:
    """Gives a class built on 'Store' that writes the functions given."""
    base = _classes()["Store"]
    return types.new_class(
        name, (base,), exec_body=_fill(written))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QIODevice  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_written_and_read_back(self) -> None:
    """Qt writes through writeData and reads through readData."""
    store = self._store()
    self.assertEqual(store.write(b'first line\nsecond\n'), 18)
    self.assertEqual(
        store.calls, [('writeData', b'first line\nsecond\n')])
    self.assertEqual(bytes(store.held), b'first line\nsecond\n')
    self.assertTrue(store.seek(0))
    self.assertEqual(bytes(store.read(5)), b'first')
    self.assertEqual(bytes(store.readLine()), b' line\n')
    self.assertEqual(bytes(store.readAll()), b'second\n')
    self.assertTrue(store.atEnd())
    reads = [call for call in store.calls if call[0] == 'readData']
    self.assertTrue(reads)
    self.assertEqual(reads[0][2], 18)

  def test_partial_read_and_the_end(self) -> None:
    """A read Qt asks more of than there is, and the end of the data."""
    store = self._store(b'abc', unbuffered=True)
    self.assertEqual(bytes(store.read(10)), b'abc')
    self.assertEqual(store.calls, [('readData', 10, 3)])
    held = bytearray(4)
    self.assertEqual(store.read(held, 4), 0)
    self.assertEqual(store.calls[-1], ('readData', 4, 0))
    self.assertEqual(bytes(store.read(4)), b'')
    self.assertTrue(store.atEnd())

  def test_error_given(self) -> None:
    """-1 from readData is Qt's error, and Qt gives it on."""
    failing = self._subclass(
        'Failing', readData=lambda self, data, maxlen: -1)
    store = failing(b'abc')
    from cutienator.QtCore import QIODevice
    self.assertTrue(store.open(QIODevice.OpenModeFlag.ReadOnly))
    self.assertEqual(store.read(bytearray(4), 4), -1)
    self.assertEqual(bytes(store.read(4)), b'')

  def test_read_line_data(self) -> None:
    """Qt calls the readLineData a program wrote for readLine, and the
    one handing on to Qt's own reads through readData."""
    lines = self._store(b'one\ntwo\n', 'Lines')
    self.assertEqual(bytes(lines.readLine()), b'one\n')
    self.assertEqual(lines.calls[0][0], 'readLineData')
    self.assertEqual(lines.calls[0][2], 4)
    self.assertEqual(bytes(lines.readLine()), b'two\n')
    handing = self._store(b'xy\nz', 'QtLines', unbuffered=True)
    self.assertEqual(bytes(handing.readLine()), b'xy\n')
    names = [call[0] for call in handing.calls]
    self.assertEqual(names[0], 'readLineData')
    self.assertEqual(names[1:], ['readData'] * 3)

  def test_text_stream_and_data_stream(self) -> None:
    """A QTextStream and a QDataStream on the device of the program."""
    from cutienator.QtCore import QByteArray, QDataStream, QTextStream
    store = self._store(b'one\ntwo\n')
    stream = QTextStream(store)
    self.assertEqual(stream.readAll(), 'one\ntwo\n')
    stream << QByteArray(b' three')
    stream.flush()
    self.assertEqual(bytes(store.held), b'one\ntwo\n three')
    self.assertEqual(store.calls[-1], ('writeData', b' three'))
    raw = self._store()
    out = QDataStream(raw)
    self.assertEqual(out.writeRawData(b'\x00\x01raw'), 5)
    self.assertEqual(bytes(raw.held), b'\x00\x01raw')
    self.assertTrue(raw.seek(0))
    back = bytearray(5)
    self.assertEqual(QDataStream(raw).readRawData(back, 5), 5)
    self.assertEqual(bytes(back), b'\x00\x01raw')

  def test_exception_surfaces(self) -> None:
    """What readData raises is raised where Python called Qt, with the
    line of readData in its traceback, and Qt is asked nothing more of
    Python until then."""
    from cutienator.occult import Rituals

    def readData(self: Any, data: memoryview, maxlen: int) -> int:
      """Raises."""
      raise KeyError('inside readData')

    store = self._subclass('Raising', readData=readData)(b'abc')
    from cutienator.QtCore import QIODevice
    self.assertTrue(store.open(QIODevice.OpenModeFlag.ReadOnly))
    #  Caught by hand: 'assertRaises' drops the traceback.
    try:
      store.read(3)
    except KeyError as raised:
      frames = traceback.extract_tb(raised.__traceback__)
    else:
      raise AssertionError('KeyError not raised')
    names = [frame.name for frame in frames]
    self.assertEqual(names[0], 'test_exception_surfaces')
    self.assertEqual(names[-1], 'readData')
    self.assertFalse(Rituals.hasKeptException())

  def test_wrong_things_given_back(self) -> None:
    """What is no number of a qint64 is refused, saying what readData
    and writeData have to give."""
    from cutienator.QtCore import QIODevice
    wordy = self._subclass(
        'Wordy', readData=lambda self, data, maxlen: 'abc')
    store = wordy(b'abc')
    self.assertTrue(store.open(QIODevice.OpenModeFlag.ReadOnly))
    with self.assertRaises(TypeError) as caught:
      store.read(3)
    self.assertIn("'readData' has to give 'int'", str(caught.exception))
    huge = self._subclass(
        'Huge', readData=lambda self, data, maxlen: 2 ** 70)
    store = huge(b'abc')
    self.assertTrue(store.open(QIODevice.OpenModeFlag.ReadOnly))
    with self.assertRaises(OverflowError):
      store.read(3)
    silent = self._subclass(
        'Silent', writeData=lambda self, data: None)
    store = silent()
    self.assertTrue(store.open(QIODevice.OpenModeFlag.WriteOnly))
    with self.assertRaises(TypeError):
      store.write(b'abc')
    past = self._subclass(
        'Past', readData=lambda self, data, maxlen: data.__setitem__(
            maxlen, 1))
    store = past(b'abc')
    self.assertTrue(store.open(QIODevice.OpenModeFlag.ReadOnly))
    with self.assertRaises(IndexError):
      store.read(3)

  def test_view_kept_after_the_call(self) -> None:
    """The memoryview handed to readData is released as it returns: kept,
    it raises at its next use; a view made of it and kept has the call
    refused."""
    from cutienator.QtCore import QIODevice
    kept = []  # type: List[Any]

    def keeping(self: Any, data: memoryview, maxlen: int) -> int:
      """Keeps the view itself."""
      data[:1] = b'k'
      kept.append(data)
      return 1

    store = self._subclass('Keeping', readData=keeping)(b'abc')
    self.assertTrue(store.open(
        QIODevice.OpenModeFlag.ReadOnly | QIODevice.OpenModeFlag.Unbuffered))
    self.assertEqual(bytes(store.read(3)), b'k')
    with self.assertRaises(ValueError):
      kept[0][0]

    def slicing(self: Any, data: memoryview, maxlen: int) -> int:
      """Keeps a view made of the view."""
      kept.append(data[1:])
      return 0

    store = self._subclass('Slicing', readData=slicing)(b'abc')
    self.assertTrue(store.open(QIODevice.OpenModeFlag.ReadOnly))
    with self.assertRaises(BufferError) as caught:
      store.read(3)
    self.assertIn("'readData' kept a view", str(caught.exception))
    #  The view kept reads memory of Python, which it holds alive.
    self.assertEqual(len(kept[-1].tobytes()), len(kept[-1]))

  def test_abstract_method(self) -> None:
    """A device leaving readData unwritten is not made, as Qt makes
    none; Qt's writeData is not there to be handed on to."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtCore import QIODevice
    with self.assertRaises(MissingImplementation):
      QIODevice()
    store = self._store()
    with self.assertRaises(NotImplementedError):
      QIODevice.writeData(store, b'abc')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QAbstractNativeEventFilter   # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_native_event_filter(self) -> None:
    """The event dispatcher hands each native event to the filter, which
    sets the result and stops the event."""
    from cutienator.QtCore import QAbstractEventDispatcher, QByteArray
    dispatcher = QAbstractEventDispatcher.instance()
    stopper = self.made['Stopper']()
    dispatcher.installNativeEventFilter(stopper)
    try:
      event = (ctypes.c_uint8 * 4)(7, 1, 2, 3)
      address = ctypes.addressof(event)
      kind = QByteArray(b'xcb_generic_event_t')
      self.assertEqual(
          dispatcher.filterNativeEvent(kind, address), (True, 4667))
      self.assertEqual(
          stopper.seen, [(b'xcb_generic_event_t', address)])
      other = (ctypes.c_uint8 * 4)(8, 0, 0, 0)
      stopped, _ = dispatcher.filterNativeEvent(
          kind, ctypes.addressof(other))
      self.assertFalse(stopped)
    finally:
      dispatcher.removeNativeEventFilter(stopper)
    stopper.seen.clear()
    dispatcher.filterNativeEvent(kind, address)
    self.assertEqual(stopper.seen, [])

  def test_native_event_filter_places(self) -> None:
    """The result the filter gives back is written where Qt keeps its
    result, whatever was there before; with no message and no place
    for the result the filter is handed None for the message, and what
    it gives back for the result is written nowhere."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QByteArray
    ritual = ('ritual_ZN26QAbstractNativeEventFilter17nativeEventFilterERK10'
              'QByteArrayPvPx')
    stopper = self.made['Stopper']()
    kind = QByteArray(b'windows_generic_MSG')
    event = (ctypes.c_uint8 * 1)(7)
    place = ctypes.c_longlong(-5)
    given = Rituals.callFrom(
        'QtCore', ritual, stopper.uglySide.getAddress(),
        kind.uglySide.getAddress(), ctypes.addressof(event),
        ctypes.addressof(place))
    self.assertTrue(given)
    self.assertEqual(place.value, 4667)
    given = Rituals.callFrom(
        'QtCore', ritual, stopper.uglySide.getAddress(),
        kind.uglySide.getAddress(), None, None)
    self.assertFalse(given)
    self.assertEqual(stopper.seen[-1], (b'windows_generic_MSG', None))

  def test_one_shape(self) -> None:
    """A filter written with Qt's 'qintptr *result' as an argument is
    refused as its class is made: worktoy's ABCMeta holds it to the
    shape of the cute function, '(eventType, message)'. Text as C has
    it is handed as the cute function takes it, a 'str'."""
    from worktoy.waitaminute.meta import WrongImplementation
    from cutienator.cute import CuteMixin
    from cutienator.QtCore import QAbstractNativeEventFilter

    def nativeEventFilter(self: Any, eventType: Any, message: Any,
                          result: Any) -> Any:
      """Takes the result as well, which the cute function does not."""
      return False, 0

    with self.assertRaises(WrongImplementation):
      types.new_class(
          'ThreeArguments', (QAbstractNativeEventFilter,),
          exec_body=_fill(dict(nativeEventFilter=nativeEventFilter)))
    text = ctypes.create_string_buffer('h\xe6'.encode())
    self.assertEqual(CuteMixin._cuteOfHanded(
        'chars', '', ctypes.addressof(text)), 'h\xe6')
    self.assertIsNone(CuteMixin._cuteOfHanded('chars', '', None))

  def test_native_event_filter_refused(self) -> None:
    """A filter giving back no tuple, or a result too large for a
    qintptr, is refused where Python called Qt; no filter is made of
    the class of Qt itself."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtCore import (QAbstractEventDispatcher,
                                   QAbstractNativeEventFilter, QByteArray)
    with self.assertRaises(MissingImplementation):
      QAbstractNativeEventFilter()
    base = self.made['Stopper']
    dispatcher = QAbstractEventDispatcher.instance()
    kind = QByteArray(b'xcb_generic_event_t')
    def answering(answer: Any) -> Any:
      """Gives a nativeEventFilter giving 'answer'."""

      def nativeEventFilter(self: Any, eventType: Any,
                            message: Any) -> Any:
        """Gives the answer."""
        return answer

      return nativeEventFilter

    for answer, error, words in (
        (True, TypeError, "'nativeEventFilter' has to give back 2"),
        ((True, 2 ** 63), OverflowError, 'from -9223372036854775808'),
        ((True, 1.5), TypeError, "a 'int' for its argument 3"),
        ((True, None), TypeError, "a 'int' for its argument 3")):
      written = dict(nativeEventFilter=answering(answer))
      wrong = types.new_class(
          'Wrong', (base,),
          exec_body=_fill(written))()
      dispatcher.installNativeEventFilter(wrong)
      try:
        with self.assertRaises(error) as caught:
          dispatcher.filterNativeEvent(kind, None)
        self.assertIn(words, str(caught.exception))
      finally:
        dispatcher.removeNativeEventFilter(wrong)
