"""
TestStubsByHandG08QtCore tests the stubs of QtCore written by hand on
2026-12-06 in the group g08: 'QtPrivate.ExceptionStore.exception' (a
std::exception_ptr is the exception itself), the functions of
QCborStreamReader giving 'StringResult<Container>' (a tuple, 'data' then
'status') and its private 'preparse' (Qt's code copied, with the
private classes it reads declared once more), 'QChar.fromUcs4' (the
letter as a str), 'QtPrivate.SlotObjSharedPtr.get' (the slot object,
holding a copy of the pointer) and the constructor of
QAssociativeConstIterator from a 'QConstIterator<QMetaAssociation> &&'
(Qt is handed a copy). They run against the real target files. Where a
check stands on a ritual the target files here do not have yet (one
written by hand on 2026-12-06), it is skipped, saying so: the four
horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  An indefinite array of CBOR holding: the text string 'abc', the
#  chunked text string 'ab' 'c', the byte string 01 02 03, the text
#  string 'é😀' and the number 1.
STRINGS = (b'\x9f' + b'\x63abc' + b'\x7f\x62ab\x61c\xff'
           + b'\x43\x01\x02\x03' + b'\x66' + 'é😀'.encode() + b'\x01\xff')

#  An indefinite array of CBOR holding an element of every type and every
#  size of number: 0, 23, 24, 1000, 100000, 2**40, -1, -500, -2**33,
#  -2**64, false, true, null, undefined, simple 32, simple 255, the half
#  1.0, the float 1.5, the double 2.5, a tag 1 on 16, 'abc', a chunked
#  'a', [1, 2], {1: 2} and an empty indefinite array.
ELEMENTS = (b'\x9f\x00\x17\x18\x18\x19\x03\xe8\x1a\x00\x01\x86\xa0'
            b'\x1b\x00\x00\x01\x00\x00\x00\x00\x00\x20\x39\x01\xf3'
            b'\x3b\x00\x00\x00\x01\xff\xff\xff\xff'
            b'\x3b\xff\xff\xff\xff\xff\xff\xff\xff'
            b'\xf4\xf5\xf6\xf7\xf8\x20\xf8\xff'
            b'\xf9\x3c\x00\xfa\x3f\xc0\x00\x00\xfb' + struct.pack('>d', 2.5)
            + b'\xc1\x1a\x00\x00\x00\x10\x63abc\x7f\x61a\xff'
              b'\x82\x01\x02\xa1\x01\x02\x9f\xff\xff')


class TestStubsByHandG08QtCore(BaseTest):
  """The stubs of QtCore written by hand in the group g08."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _walkPreparsed(self, reader: Any) -> List[Tuple[int, int, int]]:
    """Walks the elements of the array the reader is at; at each, spoils
    'type_' and 'value64', has 'preparse' read them again and checks
    they are what Qt's own preparse read when it stepped there. Gives
    (type_, value64, value64 after 'preparse') of each."""
    self.assertTrue(reader.enterContainer())
    walked = []
    while True:
      type_, value64 = reader.type_, reader.value64
      reader.type_ = 0x99
      reader.value64 = 0xDEAD
      self._orSkip(lambda: reader.preparse())
      self.assertEqual(reader.type_, type_)
      walked.append((type_, value64, reader.value64))
      if type_ == 0xff:
        return walked
      self.assertEqual(reader.value64, value64)
      reader.next()

  def test_exception_store_exception(self) -> None:
    """None for none, else a copy Python owns, of the class it is of."""
    from cutienator.QtCore import QException, QUnhandledException
    from cutienator.QtCore.QtPrivate import ExceptionStore
    store = ExceptionStore()
    self.assertIsNone(self._orSkip(lambda: store.exception()))
    store.setException(QException())
    self.assertTrue(store.hasException())
    held = store.exception()
    self.assertIsInstance(held, QException)
    self.assertNotIsInstance(held, QUnhandledException)
    again = store.exception()
    self.assertIsNot(again, held)
    self.assertNotEqual(again._addressOf(again), held._addressOf(held))
    del held
    self.assertTrue(store.hasException())
    self.assertIsInstance(ExceptionStore(store).exception(), QException)
    self.assertIsInstance(again.clone(), QException)

  def test_cbor_read_string(self) -> None:
    """Each chunk, then the end, then the next element."""
    from cutienator.QtCore import QCborStreamReader
    Code = QCborStreamReader.StringResultCode
    Type = QCborStreamReader.Type
    reader = QCborStreamReader(STRINGS)
    self.assertTrue(reader.enterContainer())
    first = self._orSkip(lambda: reader.readString())
    self.assertEqual(first, ('abc', Code.Ok))
    self.assertIsInstance(first[1], Code)
    self.assertEqual(reader.readString(), ('', Code.EndOfString))
    self.assertEqual(reader.type(), Type.TextString)
    self.assertEqual(reader.readString(), ('ab', Code.Ok))
    self.assertEqual(reader.readString(), ('c', Code.Ok))
    self.assertEqual(reader.readString(), ('', Code.EndOfString))
    self.assertEqual(reader.type(), Type.ByteString)
    reader.next()
    self.assertEqual(reader.readString(), ('é😀', Code.Ok))
    self.assertEqual(reader.readString(), ('', Code.EndOfString))
    self.assertEqual(reader.toInteger(), 1)
    broken = QCborStreamReader(b'\x65ab')
    self.assertEqual(broken.readString(), ('', Code.Error))
    self.assertNotEqual(broken.lastError().toString(), '')

  def test_cbor_read_bytes(self) -> None:
    """A byte string and a text string in UTF-8, in cute QByteArrays."""
    from cutienator.QtCore import QByteArray, QCborStreamReader
    Code = QCborStreamReader.StringResultCode
    Type = QCborStreamReader.Type
    reader = QCborStreamReader(STRINGS)
    reader.enterContainer()
    reader.next()
    reader.next()
    data, status = self._orSkip(lambda: reader.readByteArray())
    self.assertIsInstance(data, QByteArray)
    self.assertEqual((bytes(data), status), (b'\x01\x02\x03', Code.Ok))
    data, status = reader.readByteArray()
    self.assertEqual((bytes(data), status), (b'', Code.EndOfString))
    self.assertEqual(reader.type(), Type.TextString)
    data, status = reader.readUtf8String()
    self.assertEqual((bytes(data), status), ('é😀'.encode(), Code.Ok))
    data, status = reader.readUtf8String()
    self.assertEqual((bytes(data), status), (b'', Code.EndOfString))
    self.assertEqual(reader.type(), Type.UnsignedInteger)

  def test_cbor_helpers(self) -> None:
    """The three '_helper' functions give what the public ones give."""
    from cutienator.QtCore import QCborStreamReader
    Code = QCborStreamReader.StringResultCode
    reader = QCborStreamReader(STRINGS)
    reader.enterContainer()
    first = self._orSkip(lambda: reader._readString_helper())
    self.assertEqual(first, ('abc', Code.Ok))
    self.assertEqual(reader._readString_helper(), ('', Code.EndOfString))
    reader.next()
    data, status = reader._readByteArray_helper()
    self.assertEqual((bytes(data), status), (b'\x01\x02\x03', Code.Ok))
    self.assertEqual(reader._readByteArray_helper()[1], Code.EndOfString)
    data, status = reader._readUtf8String_helper()
    self.assertEqual((bytes(data), status), ('é😀'.encode(), Code.Ok))

  def test_cbor_read_string_chunk(self) -> None:
    """Into memory Python gives, as much as fits; None skips."""
    from cutienator.QtCore import QCborStreamReader
    Code = QCborStreamReader.StringResultCode
    Type = QCborStreamReader.Type
    reader = QCborStreamReader(STRINGS)
    reader.enterContainer()
    memory = bytearray(8)
    read = self._orSkip(lambda: reader.readStringChunk(memory, 8))
    self.assertEqual(read, (3, Code.Ok))
    self.assertEqual(bytes(memory), b'abc' + bytes(5))
    self.assertEqual(reader.readStringChunk(memory, 8),
                     (0, Code.EndOfString))
    self.assertEqual(reader.type(), Type.TextString)
    small = memoryview(bytearray(1))
    self.assertEqual(reader.readStringChunk(small, 1), (1, Code.Ok))
    self.assertEqual(bytes(small), b'a')
    self.assertEqual(reader.readStringChunk(None, 0), (0, Code.Ok))
    self.assertEqual(reader.readStringChunk(memory, 8),
                     (0, Code.EndOfString))
    self.assertEqual(reader.type(), Type.ByteString)
    import array
    numbers = array.array('B', bytes(4))
    self.assertEqual(reader.readStringChunk(numbers, 4), (3, Code.Ok))
    self.assertEqual(numbers.tobytes(), b'\x01\x02\x03\x00')

  def test_cbor_read_string_chunk_refused(self) -> None:
    """What would let Qt write past the memory is refused before C++."""
    from cutienator.QtCore import QCborStreamReader
    reader = QCborStreamReader(STRINGS)
    reader.enterContainer()
    with self.assertRaises(ValueError):
      reader.readStringChunk(bytearray(4), 5)
    with self.assertRaises(ValueError):
      reader.readStringChunk(bytearray(4), -1)
    with self.assertRaises(ValueError):
      reader.readStringChunk(None, 1)
    with self.assertRaises(OverflowError):
      reader.readStringChunk(bytearray(4), 2 ** 63)
    with self.assertRaises(TypeError):
      reader.readStringChunk(b'abcd', 2)
    with self.assertRaises(TypeError):
      reader.readStringChunk(12345, 2)
    with self.assertRaises(TypeError):
      reader.readStringChunk('abcd', 2)
    with self.assertRaises(DispatchException):
      reader.readStringChunk(bytearray(4))

  def test_cbor_preparse(self) -> None:
    """Every type and size of element, from memory and from a device."""
    from cutienator.QtCore import (QBuffer, QByteArray, QCborStreamReader,
                                   QIODevice)
    walked = self._walkPreparsed(QCborStreamReader(ELEMENTS))
    self.assertEqual(len(walked), 27)
    self.assertEqual(walked[5][:2], (0x00, 2 ** 40))
    self.assertEqual(walked[9][:2], (0x20, 2 ** 64 - 1))
    self.assertEqual(walked[10][:2], (0xe0, 20))
    self.assertEqual(walked[15][:2], (0xe0, 255))
    self.assertEqual(walked[18][:2],
                     (0xfb, struct.unpack('>Q', struct.pack('>d', 2.5))[0]))
    #  At the end Qt's preparse sets no value64, and neither does this.
    self.assertEqual(walked[-1][0], 0xff)
    self.assertEqual(walked[-1][2], 0xDEAD)
    device = QBuffer()
    device.setData(QByteArray(ELEMENTS))
    self.assertTrue(device.open(QIODevice.OpenModeFlag.ReadOnly))
    fromDevice = self._walkPreparsed(QCborStreamReader(device))
    self.assertEqual(fromDevice, walked)
    broken = QCborStreamReader(b'\x65ab')
    broken.readString()
    broken.type_ = 0x60
    broken.preparse()
    self.assertEqual(broken.type_, 0xff)

  def test_cbor_preparse_mid_string(self) -> None:
    """Refused where Qt's lines would read past the reader's bytes."""
    from cutienator.QtCore import QCborStreamReader
    Code = QCborStreamReader.StringResultCode
    size = 70000
    reader = QCborStreamReader(
        b'\x5a' + struct.pack('>I', size) + bytes(size))
    memory = bytearray(size)
    read = self._orSkip(lambda: reader.readStringChunk(memory, size))
    self.assertEqual(read, (size, Code.Ok))
    reader.type_ = 0x99
    with self.assertRaises(RuntimeError):
      self._orSkip(lambda: reader.preparse())
    self.assertEqual(reader.type_, 0x99)
    reader.type_ = 0x40
    self.assertEqual(reader.readStringChunk(memory, size),
                     (0, Code.EndOfString))
    self.assertEqual(reader.type_, 0xff)

  def test_from_ucs4(self) -> None:
    """The letter as a str, surrogates and numbers past Unicode too."""
    from cutienator.QtCore import QChar
    self.assertEqual(self._orSkip(lambda: QChar.fromUcs4(0x41)), 'A')
    for code in (0, 0x41, 0xE9, 0xFFFF, 0x1F600, 0x10000, 0x10FFFF):
      self.assertEqual(QChar.fromUcs4(code), chr(code))
    self.assertEqual(QChar.fromUcs4(0xD800), '\ud800')
    self.assertEqual(QChar.fromUcs4(0xDFFF), '\udfff')
    for code in (0x110000, 0xFFFFFFFF):
      high = QChar.highSurrogate(code)
      low = QChar.lowSurrogate(code)
      self.assertEqual(QChar.fromUcs4(code), chr(high) + chr(low))
    self.assertEqual(QChar.fromUcs4(0x110000), '\udc00\udc00')
    with self.assertRaises(OverflowError):
      QChar.fromUcs4(-1)
    with self.assertRaises(OverflowError):
      QChar.fromUcs4(2 ** 32)
    with self.assertRaises(DispatchException):
      QChar.fromUcs4('A')

  def test_slot_obj_shared_ptr_get(self) -> None:
    """None where the pointer holds no slot object."""
    from cutienator.QtCore.QtPrivate import SlotObjSharedPtr
    empty = SlotObjSharedPtr()
    self.assertFalse(empty)
    self.assertIsNone(self._orSkip(lambda: empty.get()))
    self.assertIsNone(SlotObjSharedPtr(empty).get())

  def test_associative_const_iterator(self) -> None:
    """Made of either iterator; Python's iterator stays valid."""
    from cutienator.QtCore import (QAssociativeConstIterator,
                                   QAssociativeIterable, QMap,
                                   QMetaAssociation, QMetaType, QVariant)
    from cutienator.QtCore.QtMetaContainerPrivate import Association
    Map = QMap[str, str]
    words = Map()
    words.insert('a', 'x')
    words.insert('b', 'y')
    association = QMetaAssociation.fromContainer(Map)
    metaType = QMetaType.fromType(Map)
    iterable = QAssociativeIterable(
        association, metaType, words._addressOf(words))
    found = iterable.find(QVariant('b'))
    made = self._orSkip(lambda: QAssociativeConstIterator(found))
    self.assertIsInstance(made, QAssociativeConstIterator)
    self.assertEqual(made.key().toString(), 'b')
    self.assertEqual(made.value().toString(), 'y')
    self.assertEqual(found.key().toString(), 'b')
    self.assertEqual(found.value().toString(), 'y')
    meta = Association(association, metaType, words._addressOf(words))
    begin = meta.constBegin()
    other = QAssociativeConstIterator(begin)
    self.assertEqual(other.key().toString(), 'a')
    self.assertEqual(other.value().toString(), 'x')
    self.assertEqual(begin.key().toString(), 'a')
    del made, other
    with self.assertRaises(TypeException):
      QAssociativeConstIterator(5)
    with self.assertRaises(TypeException):
      QAssociativeConstIterator(words)
    with self.assertRaises(TypeError):
      QAssociativeConstIterator()
