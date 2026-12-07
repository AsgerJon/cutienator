"""
TestStubsByHandG05QtCore tests the stubs of QtCore written by hand on
2026-12-06 in the group g05: QMessageAuthenticationCode.hashInto (a QSpan
Qt writes), QFileDevice.map (raw memory), QMessageLogger.noDebug and
QBitArray.inverted_inplace (single odd cases). They run against the real
target files. Where a check stands on a ritual the target files here do
not have yet (one written by hand on 2026-12-06), it is skipped, saying
so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import gc
import hashlib
import hmac
import os
import sys
import tempfile
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _view(data: bytes) -> Any:
  """Gives a cute QByteArrayView of 'data', which it holds."""
  from cutienator.QtCore import QByteArrayView
  return QByteArrayView.fromArray(data)


class TestStubsByHandG05QtCore(BaseTest):
  """The stubs of group g05 of QtCore, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QFile wants, and QByteArrayView brought
    in first: 'hashInto' names it by a WAIT, and a call reads the
    function before its arguments make the first view."""
    cls.app = _app()
    from cutienator.QtCore import QByteArrayView
    cls.viewClass = QByteArrayView

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _tempFile(self, data: bytes) -> str:
    """Gives the path of a new file holding 'data', removed after the
    test."""
    handle, path = tempfile.mkstemp(prefix='cute_map_')
    with os.fdopen(handle, 'wb') as written:
      written.write(data)
    self.addCleanup(os.remove, path)
    return path

  #  QMessageAuthenticationCode.hashInto

  def test_hash_into_one_message(self) -> None:
    """The code is written into the memory, as Python's hmac has it, and
    the view shows those bytes of it."""
    from cutienator.QtCore import (QCryptographicHash,
                                   QMessageAuthenticationCode)
    sha256 = QCryptographicHash.Algorithm.Sha256
    expected = hmac.new(b'key', b'the message', hashlib.sha256).digest()
    buffer = bytearray(40)
    view = self._orSkip(lambda: QMessageAuthenticationCode.hashInto(
        buffer, _view(b'the message'), _view(b'key'), sha256))
    self.assertEqual(view.size(), 32)
    self.assertEqual(bytes(buffer[:32]), expected)
    self.assertEqual(bytes(buffer[32:]), bytes(8))
    self.assertEqual(bytes(view.toByteArray()), expected)
    self.assertEqual(view.data(), ctypes.addressof(
        (ctypes.c_char * 40).from_buffer(buffer)))
    same = QMessageAuthenticationCode.hash(
        _view(b'the message'), _view(b'key'), sha256)
    self.assertEqual(bytes(same), expected)

  def test_hash_into_memory_of_all_sorts(self) -> None:
    """Any writable row of single bytes takes the code."""
    from cutienator.QtCore import (QCryptographicHash,
                                   QMessageAuthenticationCode)
    md5 = QCryptographicHash.Algorithm.Md5
    expected = hmac.new(b'k', b'm', hashlib.md5).digest()
    for buffer in (array.array('B', bytes(16)), (ctypes.c_ubyte * 20)(),
                   (ctypes.c_char * 16)(), memoryview(bytearray(17)),
                   array.array('b', bytes(16))):
      view = self._orSkip(lambda: QMessageAuthenticationCode.hashInto(
          buffer, _view(b'm'), _view(b'k'), md5))
      self.assertEqual(bytes(buffer)[:16], expected)
      self.assertEqual(bytes(view.toByteArray()), expected)

  def test_hash_into_too_small(self) -> None:
    """Memory too small for the code gives a null view and is not
    written."""
    from cutienator.QtCore import (QCryptographicHash,
                                   QMessageAuthenticationCode)
    sha256 = QCryptographicHash.Algorithm.Sha256
    buffer = bytearray(b'x' * 31)
    view = self._orSkip(lambda: QMessageAuthenticationCode.hashInto(
        buffer, _view(b'm'), _view(b'k'), sha256))
    self.assertTrue(view.isNull())
    self.assertEqual(bytes(buffer), b'x' * 31)
    empty = QMessageAuthenticationCode.hashInto(
        bytearray(), _view(b'm'), _view(b'k'), sha256)
    self.assertTrue(empty.isNull())

  def test_hash_into_view_holds_the_memory(self) -> None:
    """The view holds the memory it shows, and a bytearray keeps its
    length while it lives."""
    from cutienator.QtCore import (QCryptographicHash,
                                   QMessageAuthenticationCode)
    sha1 = QCryptographicHash.Algorithm.Sha1
    expected = hmac.new(b'k', b'm', hashlib.sha1).digest()
    buffer = bytearray(20)
    view = self._orSkip(lambda: QMessageAuthenticationCode.hashInto(
        buffer, _view(b'm'), _view(b'k'), sha1))
    with self.assertRaises(BufferError):
      buffer.extend(b'more')
    del buffer
    gc.collect()
    self.assertEqual(bytes(view.toByteArray()), expected)

  def test_hash_into_parts(self) -> None:
    """The code of the parts is that of the parts one after the other;
    any iterable of views is taken, an empty one too."""
    from cutienator.QtCore import (QCryptographicHash,
                                   QMessageAuthenticationCode)
    sha256 = QCryptographicHash.Algorithm.Sha256
    expected = hmac.new(b'key', b'abcdef', hashlib.sha256).digest()
    buffer = bytearray(32)
    parts = [_view(b'ab'), _view(b'cd'), _view(b'ef')]
    view = self._orSkip(lambda: QMessageAuthenticationCode.hashInto(
        buffer, parts, _view(b'key'), sha256))
    self.assertEqual(bytes(buffer), expected)
    self.assertEqual(bytes(view.toByteArray()), expected)
    again = bytearray(32)
    QMessageAuthenticationCode.hashInto(
        again, (part for part in parts), _view(b'key'), sha256)
    self.assertEqual(bytes(again), expected)
    nothing = bytearray(32)
    QMessageAuthenticationCode.hashInto(
        nothing, [], _view(b'key'), sha256)
    self.assertEqual(
        bytes(nothing), hmac.new(b'key', b'', hashlib.sha256).digest())

  def test_hash_into_refusals(self) -> None:
    """What Qt's QSpan of single bytes, written by Qt, cannot be is
    refused before C++, and so is a part that is no QByteArrayView."""
    from cutienator.QtCore import (QCryptographicHash,
                                   QMessageAuthenticationCode)
    sha256 = QCryptographicHash.Algorithm.Sha256
    for buffer in (b'read only' * 4, [0] * 32, 'x' * 32, None, 32,
                   array.array('i', [0] * 8)):
      with self.assertRaises(TypeError):
        QMessageAuthenticationCode.hashInto(
            buffer, _view(b'm'), _view(b'k'), sha256)
    with self.assertRaises(ValueError):
      QMessageAuthenticationCode.hashInto(
          memoryview(bytearray(64))[::2], _view(b'm'), _view(b'k'),
          sha256)
    buffer = bytearray(32)
    with self.assertRaises(TypeException):
      QMessageAuthenticationCode.hashInto(
          buffer, [_view(b'm'), b'bytes'], _view(b'k'), sha256)
    with self.assertRaises(TypeException):
      QMessageAuthenticationCode.hashInto(
          buffer, 7, _view(b'k'), sha256)
    #  One message of another type is refused as the message, not read
    #  as parts, as 'hash' refuses it.
    from cutienator.QtCore import QByteArray
    for message in (b'm', 'm', bytearray(b'm'), QByteArray(b'm')):
      with self.assertRaises(TypeException):
        QMessageAuthenticationCode.hashInto(
            buffer, message, _view(b'k'), sha256)
    self.assertEqual(bytes(buffer), bytes(32))

  #  QFileDevice.map

  def test_map_read_only(self) -> None:
    """A file open for reading gives a memoryview that is read only."""
    from cutienator.QtCore import QFile, QIODevice
    path = self._tempFile(b'hello world')
    file = QFile(path)
    self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadOnly))
    view = file.map(6, 5)
    self.assertIsInstance(view, memoryview)
    self.assertTrue(view.readonly)
    self.assertEqual(view.format, 'B')
    self.assertEqual(view.nbytes, 5)
    self.assertEqual(bytes(view), b'world')
    whole = file.map(0, file.size())
    self.assertEqual(bytes(whole), b'hello world')
    del view, whole
    file.close()

  def test_map_private(self) -> None:
    """A private map can be written, and the file stays as it was."""
    from cutienator.QtCore import QFile, QFileDevice, QIODevice
    path = self._tempFile(b'hello world')
    file = QFile(path)
    self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadOnly))
    view = file.map(0, 5, QFileDevice.MemoryMapFlag.MapPrivateOption)
    self.assertFalse(view.readonly)
    view[0] = ord('J')
    self.assertEqual(bytes(view), b'Jello')
    del view
    file.close()
    with open(path, 'rb') as read:
      self.assertEqual(read.read(), b'hello world')

  def test_map_read_write(self) -> None:
    """A file open for writing gives a view that writes the file, and
    'NoOptions' is what is left out."""
    from cutienator.QtCore import QFile, QFileDevice, QIODevice
    path = self._tempFile(b'hello world')
    file = QFile(path)
    self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadWrite))
    view = file.map(0, 5, QFileDevice.MemoryMapFlag.NoOptions)
    self.assertFalse(view.readonly)
    view[0:5] = b'HELLO'
    del view
    file.close()
    with open(path, 'rb') as read:
      self.assertEqual(read.read(), b'HELLO world')

  def test_map_holds_the_file(self) -> None:
    """The view holds the cute file, and lets go of it when it goes."""
    from cutienator.QtCore import QFile, QIODevice
    path = self._tempFile(b'abc')
    file = QFile(path)
    file.open(QIODevice.OpenModeFlag.ReadOnly)
    view = file.map(0, 3)
    held = weakref.ref(file)
    del file
    gc.collect()
    self.assertIsNotNone(held())
    self.assertEqual(bytes(view), b'abc')
    del view
    gc.collect()
    self.assertIsNone(held())

  def test_map_no_address(self) -> None:
    """None where Qt gives no address; a number no qint64 holds is
    refused before C++."""
    from cutienator.QtCore import QFile, QIODevice
    path = self._tempFile(b'abc')
    file = QFile(path)
    self.assertIsNone(file.map(0, 3))
    file.open(QIODevice.OpenModeFlag.ReadOnly)
    self.assertIsNone(file.map(0, 0))
    self.assertIsNone(file.map(-1, 3))
    self.assertNotEqual(file.error(), QFile.FileError.NoError)
    with self.assertRaises(OverflowError):
      file.map(2 ** 63, 1)
    with self.assertRaises(OverflowError):
      file.map(0, -2 ** 63 - 1)
    file.close()

  #  QMessageLogger.noDebug

  def test_no_debug_with_text(self) -> None:
    """With None or text first, nothing is written, and None comes
    back."""
    from cutienator.QtCore import QMessageLogger
    logger = QMessageLogger()
    self.assertIsNone(logger.noDebug('%d items', 3))
    self.assertIsNone(logger.noDebug('text alone'))
    self.assertIsNone(logger.noDebug(b'bytes %s', b'x'))
    self.assertIsNone(logger.noDebug(bytearray(b'a bytearray')))
    self.assertIsNone(logger.noDebug(None))

  def test_no_debug_gives_no_debug(self) -> None:
    """With nothing, or anything else first, a QNoDebug comes back, which
    takes what is written into it and does nothing."""
    from cutienator.QtCore import QMessageLogger, QNoDebug
    logger = QMessageLogger()
    found = self._orSkip(logger.noDebug)
    self.assertIsInstance(found, QNoDebug)
    self.assertIsInstance(found.space().nospace(), QNoDebug)
    self.assertIsInstance(logger.noDebug(5, 'x'), QNoDebug)

  #  QBitArray.inverted_inplace

  def test_inverted_inplace(self) -> None:
    """The bits turned over, as '~' gives them, and the array stays as
    it is."""
    from cutienator.QtCore import QBitArray
    bits = QBitArray(10)
    bits.setBit(1)
    bits.setBit(9)
    turned = bits.inverted_inplace()
    self.assertIsInstance(turned, QBitArray)
    self.assertEqual(turned.size(), 10)
    self.assertEqual(
        [turned.testBit(i) for i in range(10)],
        [True, False] + [True] * 7 + [False])
    self.assertTrue(turned == ~bits)
    self.assertEqual(bits.count(True), 2)
    self.assertTrue(bits.testBit(1))
    self.assertEqual(QBitArray().inverted_inplace().size(), 0)
    full = QBitArray(13, True)
    self.assertEqual(full.inverted_inplace().count(True), 0)
    self.assertEqual(full.count(True), 13)
