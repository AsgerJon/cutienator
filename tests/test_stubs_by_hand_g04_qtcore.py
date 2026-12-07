"""
TestStubsByHandG04QtCore tests the stubs of QtCore written by hand on
2026-12-06, group g04: 'QDataStream.readBytes', the four functions of
'QtPrivate::QTypeNormalizer' moving a 'const char *&' and the six forms
of 'QCryptographicHash.hashInto'. They run against the real target
files. Where a check stands on a ritual the target files here do not
have yet (one written by hand on 2026-12-06), it is skipped, saying so:
the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import gc
import hashlib
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


class TestStubsByHandG04QtCore(BaseTest):
  """The stubs of group g04, written by hand."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  @staticmethod
  def _written(*chunks: bytes) -> Any:
    """Gives a QByteArray holding each chunk as 'writeBytes' writes it."""
    from cutienator.QtCore import QByteArray, QDataStream, QIODeviceBase
    held = QByteArray()
    stream = QDataStream(held, QIODeviceBase.OpenModeFlag.WriteOnly)
    for chunk in chunks:
      stream.writeBytes(chunk)
    return held

  #  QDataStream.readBytes

  def test_read_bytes_round_trip(self) -> None:
    """What 'writeBytes' wrote comes back, zero bytes included, with the
    count of the type asked for and the stream itself."""
    from cutienator.QtCore import QDataStream
    from cutienator.cute import qint64, quint32
    held = self._written(b'hel\x00lo', b'second', b'third')
    stream = QDataStream(held)
    got = self._orSkip(lambda: stream.readBytes())
    self.assertIs(got[0], stream)
    self.assertEqual(got[1], b'hel\x00lo')
    self.assertEqual(got[2], 6)
    self.assertIsInstance(got[2], qint64)
    same, data, length = stream.readBytes(quint32)
    self.assertIs(same, stream)
    self.assertEqual(data, b'second')
    self.assertIsInstance(length, quint32)
    _, data, length = stream.readBytes(qint64)
    self.assertEqual((data, length), (b'third', 5))
    self.assertEqual(stream.status(), QDataStream.Status.Ok)

  def test_read_bytes_none_and_end(self) -> None:
    """An empty chunk gives None and 0, as Qt gives no address; reading
    past the end gives None and sets the status."""
    from cutienator.QtCore import QDataStream
    held = self._written(b'')
    stream = QDataStream(held)
    self.assertEqual(self._orSkip(lambda: stream.readBytes())[1:],
                     (None, 0))
    self.assertEqual(stream.status(), QDataStream.Status.Ok)
    self.assertEqual(stream.readBytes()[1:], (None, 0))
    self.assertEqual(stream.status(), QDataStream.Status.ReadPastEnd)

  def test_read_bytes_large(self) -> None:
    """A chunk larger than Qt's first step is read whole."""
    from cutienator.QtCore import QDataStream
    chunk = bytes(range(256)) * 5000
    stream = QDataStream(self._written(chunk))
    self.assertEqual(self._orSkip(lambda: stream.readBytes())[1], chunk)

  def test_read_bytes_broken_streams(self) -> None:
    """Qt's null marker, a count larger than what follows and a count
    cut short give None and 0 in both forms, and Qt's status."""
    from cutienator.QtCore import QByteArray, QDataStream
    from cutienator.cute import qint64, quint32
    status = QDataStream.Status
    cases = [
      (b'\xff\xff\xff\xff', status.SizeLimitExceeded),
      (b'\x00\x00\x10\x00ab', status.ReadPastEnd),
      (b'\xff\xff\xff\xfe' + (2 ** 40).to_bytes(8, 'big') + b'abc',
       status.ReadPastEnd),
      (b'\x00\x00', status.ReadPastEnd),
    ]
    for raw, expected in cases:
      for cls in (qint64, quint32):
        stream = QDataStream(QByteArray(raw))
        got = self._orSkip(lambda: stream.readBytes(cls))
        self.assertEqual(got[1:], (None, 0))
        self.assertEqual(stream.status(), expected)

  def test_read_bytes_refusals(self) -> None:
    """A type Qt writes no count in, and anything but a type."""
    from cutienator.QtCore import QDataStream
    from cutienator.cute import qint32, quint64
    stream = QDataStream(self._written(b'x'))
    for cls in (int, qint32, quint64, bytes):
      with self.assertRaises(TypeError):
        stream.readBytes(cls)
    with self.assertRaises(TypeError):
      stream.readBytes(5)

  #  QtPrivate::QTypeNormalizer

  def test_skip_token(self) -> None:
    """The word and the spaces after it are skipped; a longer word or a
    missing one leaves the text as it is."""
    from cutienator.QtCore._qt_private__q_type_normalizer import (
      QTypeNormalizer)
    skip = QTypeNormalizer.skipToken
    self.assertEqual(skip('const  int', 'const'), (True, 'int'))
    self.assertEqual(skip('constant', 'const'), (False, 'constant'))
    self.assertEqual(skip('const', 'const'), (True, ''))
    self.assertEqual(skip('const*', 'const', True), (True, '*'))
    self.assertEqual(skip('int', 'const'), (False, 'int'))
    self.assertEqual(skip('', ''), (True, ''))
    self.assertEqual(skip('été x', 'été'), (True, 'x'))
    #  worktoy hands bytes on as the str they spell, as for every
    #  function of cutienator taking text.
    self.assertEqual(skip(b'const int', 'const'), (True, 'int'))
    with self.assertRaises(TypeError):
      skip('const', None)
    with self.assertRaises(TypeError):
      skip(5, 'const')

  def test_normalize_integer_types(self) -> None:
    """Qt's short names, counted in 'len' and 'last' of a normalizer
    with no output, and the rest of the text."""
    from cutienator.QtCore._qt_private__q_type_normalizer import (
      QTypeNormalizer)
    cases = {
      'unsigned long int *x': ('*x', 'ulong'),
      'unsigned long long': ('', 'qulonglong'),
      'signed char': ('', 'signed char'),
      'short int, y': (', y', 'short'),
      'unsigned': ('', 'uint'),
      'QString': ('QString', ''),
    }
    for text, (rest, short) in cases.items():
      normalizer = QTypeNormalizer()
      self.assertEqual(normalizer.normalizeIntegerTypes(text), rest)
      self.assertEqual(normalizer.len, len(short))
      if short:
        self.assertEqual(normalizer.last, short[-1])
    with self.assertRaises(TypeError):
      QTypeNormalizer().normalizeIntegerTypes(None)

  def test_skip_struct_and_namespace(self) -> None:
    """'struct', 'class' and 'enum' are skipped as words; Qt built in no
    namespace of its own skips none."""
    from cutienator.QtCore._qt_private__q_type_normalizer import (
      QTypeNormalizer)
    normalizer = QTypeNormalizer()
    self.assertEqual(normalizer.skipStructClassOrEnum('struct  Foo'), 'Foo')
    self.assertEqual(normalizer.skipStructClassOrEnum('class Bar'), 'Bar')
    self.assertEqual(normalizer.skipStructClassOrEnum('enum E'), 'E')
    self.assertEqual(
      normalizer.skipStructClassOrEnum('structure'), 'structure')
    self.assertEqual(normalizer.skipQtNamespace('Qt::X'), 'Qt::X')
    self.assertEqual(normalizer.len, 0)

  #  QCryptographicHash.hashInto

  def test_hash_into_one_view(self) -> None:
    """The hash is written at the start of the memory, the view shows
    it, and it is Python's own hash of the bytes."""
    from cutienator.QtCore import QByteArrayView, QCryptographicHash
    algorithm = QCryptographicHash.Algorithm
    data = QByteArrayView.fromArray(b'abc')
    buffer = bytearray(40)
    view = self._orSkip(
      lambda: QCryptographicHash.hashInto(buffer, data, algorithm.Sha256))
    expected = hashlib.sha256(b'abc').digest()
    self.assertEqual(view.size(), 32)
    self.assertEqual(bytes(view.toByteArray()), expected)
    self.assertEqual(bytes(buffer[:32]), expected)
    self.assertEqual(bytes(buffer[32:]), bytes(8))
    self.assertEqual(view.data(), ctypes.addressof(
      (ctypes.c_char * 40).from_buffer(buffer)))

  def test_hash_into_kinds_of_memory(self) -> None:
    """Memory of 'char' and of 'uchar' alike; the view holds it."""
    from cutienator.QtCore import QByteArrayView, QCryptographicHash
    md5 = QCryptographicHash.Algorithm.Md5
    data = QByteArrayView.fromArray(b'cute')
    expected = hashlib.md5(b'cute').digest()
    memories = [
      (ctypes.c_char * 16)(), (ctypes.c_ubyte * 16)(),
      array.array('b', bytes(16)), array.array('B', bytes(16)),
      memoryview(bytearray(16)),
      memoryview(bytearray(16)).cast('B', (4, 4)),
    ]
    for memory in memories:
      view = self._orSkip(
        lambda: QCryptographicHash.hashInto(memory, data, md5))
      self.assertEqual(bytes(view.toByteArray()), expected)
      self.assertEqual(bytes(memoryview(memory).cast('B')), expected)
    view = QCryptographicHash.hashInto(bytearray(16), data, md5)
    gc.collect()
    self.assertEqual(bytes(view.toByteArray()), expected)

  def test_hash_into_too_small(self) -> None:
    """Memory smaller than the hash gives a null view and stays as it
    was."""
    from cutienator.QtCore import QByteArrayView, QCryptographicHash
    sha1 = QCryptographicHash.Algorithm.Sha1
    data = QByteArrayView.fromArray(b'abc')
    buffer = bytearray(b'\x07' * 19)
    view = self._orSkip(
      lambda: QCryptographicHash.hashInto(buffer, data, sha1))
    self.assertTrue(view.isNull())
    self.assertEqual(buffer, bytearray(b'\x07' * 19))
    self.assertTrue(
      QCryptographicHash.hashInto(bytearray(), data, sha1).isNull())

  def test_hash_into_parts(self) -> None:
    """Several views are hashed one after the other; none gives the
    hash of no bytes."""
    from cutienator.QtCore import QByteArrayView, QCryptographicHash
    sha512 = QCryptographicHash.Algorithm.Sha512
    parts = [QByteArrayView.fromArray(b) for b in (b'ab', b'', b'cd')]
    buffer = bytearray(64)
    view = self._orSkip(
      lambda: QCryptographicHash.hashInto(buffer, parts, sha512))
    self.assertEqual(
      bytes(view.toByteArray()), hashlib.sha512(b'abcd').digest())
    view = QCryptographicHash.hashInto(
      bytearray(64), (p for p in parts), sha512)
    self.assertEqual(
      bytes(view.toByteArray()), hashlib.sha512(b'abcd').digest())
    view = QCryptographicHash.hashInto(bytearray(64), [], sha512)
    self.assertEqual(
      bytes(view.toByteArray()), hashlib.sha512(b'').digest())

  def test_hash_into_refusals(self) -> None:
    """Memory Qt cannot write single bytes into, and views that are
    none, are refused before C++."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtCore import QByteArrayView, QCryptographicHash
    md5 = QCryptographicHash.Algorithm.Md5
    data = QByteArrayView.fromArray(b'abc')
    for buffer in (b'x' * 16, 'x' * 16, [0] * 16, 16, None,
                   array.array('i', [0] * 4),
                   memoryview(bytes(16))):
      with self.assertRaises(TypeError):
        QCryptographicHash.hashInto(buffer, data, md5)
    with self.assertRaises(ValueError):
      QCryptographicHash.hashInto(
        memoryview(bytearray(32))[::2], data, md5)
    for parts in (5, [b'abc'], [data, 'x']):
      with self.assertRaises(TypeException):
        QCryptographicHash.hashInto(bytearray(16), parts, md5)
