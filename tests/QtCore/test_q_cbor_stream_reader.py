"""
TestQCborStreamReader asks each function of QCborStreamReader what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QCborError
from cutienator.QtCore import QCborStreamReader

from tests.charon_test import CharonTest


class TestQCborStreamReader(CharonTest):
  """The functions of QCborStreamReader."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCborStreamReader(QByteArray(b'Hello World'))
    self.other = QCborStreamReader()

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QIODevice *QCborStreamReader::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_last_error(self) -> None:
    """What 'lastError' answers."""
    one, other = self.one, self.other
    #  QCborError QCborStreamReader::lastError() const
    given = one.lastError()
    self.assertIs(type(given), QCborError)
    given = other.lastError()
    self.assertIs(type(given), QCborError)
    self.assertAnswer(
        given.toString(), 'Unexpected end of input data (more bytes needed)')

  def test_current_offset(self) -> None:
    """What 'currentOffset' answers."""
    one, other = self.one, self.other
    #  qint64 QCborStreamReader::currentOffset() const
    self.assertAnswer(one.currentOffset(), 0)
    self.assertAnswer(other.currentOffset(), 0)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_container_depth(self) -> None:
    """What 'containerDepth' answers."""
    one, other = self.one, self.other
    #  int QCborStreamReader::containerDepth() const
    self.assertAnswer(one.containerDepth(), 0)
    self.assertAnswer(other.containerDepth(), 0)

  def test_parent_container_type(self) -> None:
    """What 'parentContainerType' answers."""
    one, other = self.one, self.other
    #  QCborStreamReader::Type QCborStreamReader::parentContainerType() const
    self.assertAnswer(
        one.parentContainerType(), QCborStreamReader.Type.Invalid)
    self.assertAnswer(
        other.parentContainerType(), QCborStreamReader.Type.Invalid)

  def test_has_next(self) -> None:
    """What 'hasNext' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::hasNext() const
    self.assertAnswer(one.hasNext(), True)
    self.assertAnswer(other.hasNext(), False)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QCborStreamReader::type() const
    self.assertAnswer(one.type(), QCborStreamReader.Type.ByteString)
    self.assertAnswer(other.type(), QCborStreamReader.Type.Invalid)

  def test_is_unsigned_integer(self) -> None:
    """What 'isUnsignedInteger' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isUnsignedInteger() const
    self.assertAnswer(one.isUnsignedInteger(), False)
    self.assertAnswer(other.isUnsignedInteger(), False)

  def test_is_negative_integer(self) -> None:
    """What 'isNegativeInteger' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isNegativeInteger() const
    self.assertAnswer(one.isNegativeInteger(), False)
    self.assertAnswer(other.isNegativeInteger(), False)

  def test_is_integer(self) -> None:
    """What 'isInteger' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isInteger() const
    self.assertAnswer(one.isInteger(), False)
    self.assertAnswer(other.isInteger(), False)

  def test_is_byte_array(self) -> None:
    """What 'isByteArray' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isByteArray() const
    self.assertAnswer(one.isByteArray(), True)
    self.assertAnswer(other.isByteArray(), False)

  def test_is_string(self) -> None:
    """What 'isString' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isString() const
    self.assertAnswer(one.isString(), False)
    self.assertAnswer(other.isString(), False)

  def test_is_array(self) -> None:
    """What 'isArray' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isArray() const
    self.assertAnswer(one.isArray(), False)
    self.assertAnswer(other.isArray(), False)

  def test_is_map(self) -> None:
    """What 'isMap' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isMap() const
    self.assertAnswer(one.isMap(), False)
    self.assertAnswer(other.isMap(), False)

  def test_is_tag(self) -> None:
    """What 'isTag' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isTag() const
    self.assertAnswer(one.isTag(), False)
    self.assertAnswer(other.isTag(), False)

  def test_is_simple_type(self) -> None:
    """What 'isSimpleType' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isSimpleType() const
    self.assertAnswer(one.isSimpleType(), False)
    self.assertAnswer(other.isSimpleType(), False)

  def test_is_float16(self) -> None:
    """What 'isFloat16' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isFloat16() const
    self.assertAnswer(one.isFloat16(), False)
    self.assertAnswer(other.isFloat16(), False)

  def test_is_float(self) -> None:
    """What 'isFloat' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isFloat() const
    self.assertAnswer(one.isFloat(), False)
    self.assertAnswer(other.isFloat(), False)

  def test_is_double(self) -> None:
    """What 'isDouble' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isDouble() const
    self.assertAnswer(one.isDouble(), False)
    self.assertAnswer(other.isDouble(), False)

  def test_is_invalid(self) -> None:
    """What 'isInvalid' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isInvalid() const
    self.assertAnswer(one.isInvalid(), False)
    self.assertAnswer(other.isInvalid(), True)

  def test_is_false(self) -> None:
    """What 'isFalse' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isFalse() const
    self.assertAnswer(one.isFalse(), False)
    self.assertAnswer(other.isFalse(), False)

  def test_is_true(self) -> None:
    """What 'isTrue' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isTrue() const
    self.assertAnswer(one.isTrue(), False)
    self.assertAnswer(other.isTrue(), False)

  def test_is_bool(self) -> None:
    """What 'isBool' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isBool() const
    self.assertAnswer(one.isBool(), False)
    self.assertAnswer(other.isBool(), False)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)

  def test_is_undefined(self) -> None:
    """What 'isUndefined' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isUndefined() const
    self.assertAnswer(one.isUndefined(), False)
    self.assertAnswer(other.isUndefined(), False)

  def test_is_length_known(self) -> None:
    """What 'isLengthKnown' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isLengthKnown() const
    self.assertAnswer(one.isLengthKnown(), True)
    self.assertAnswer(other.isLengthKnown(), True)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  quint64 QCborStreamReader::length() const
    self.assertAnswer(one.length(), 8)
    self.assertAnswer(other.length(), 18446744073709551615)

  def test_is_container(self) -> None:
    """What 'isContainer' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::isContainer() const
    self.assertAnswer(one.isContainer(), False)
    self.assertAnswer(other.isContainer(), False)

  def test_current_string_chunk_size(self) -> None:
    """What 'currentStringChunkSize' answers."""
    one = self.one
    #  qsizetype QCborStreamReader::currentStringChunkSize() const
    self.assertAnswer(one.currentStringChunkSize(), 8)

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QCborStreamReader::setDevice(QIODevice *device)
    device = QBuffer()
    one.setDevice(device)
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(one.hasNext(), False)
    self.assertAnswer(one.type(), QCborStreamReader.Type.Invalid)
    self.assertAnswer(one.isByteArray(), False)
    self.assertAnswer(one.isInvalid(), True)
    self.assertAnswer(one.length(), 18446744073709551615)
    device2 = QBuffer()
    other.setDevice(device2)

  def test_made(self) -> None:
    """What a new QCborStreamReader answers."""
    #  QCborStreamReader::QCborStreamReader()
    made = QCborStreamReader()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.hasNext(), False)
    self.assertAnswer(made.type(), QCborStreamReader.Type.Invalid)
    self.assertAnswer(made.isByteArray(), False)
    self.assertAnswer(made.isInvalid(), True)
    self.assertAnswer(made.length(), 18446744073709551615)
    #  QCborStreamReader::QCborStreamReader(const QByteArray &data)
    made = QCborStreamReader(QByteArray(b'Hello World'))
    made = QCborStreamReader(QByteArray(b'abcdefgh'))
    self.assertAnswer(made.type(), QCborStreamReader.Type.TextString)
    self.assertAnswer(made.isByteArray(), False)
    self.assertAnswer(made.isString(), True)
    self.assertAnswer(made.length(), 1)
    self.assertAnswer(made.currentStringChunkSize(), 1)
    #  QCborStreamReader::QCborStreamReader(QIODevice *device)
    device3 = QBuffer()
    made = QCborStreamReader(device3)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.hasNext(), False)
    self.assertAnswer(made.type(), QCborStreamReader.Type.Invalid)
    self.assertAnswer(made.isByteArray(), False)
    self.assertAnswer(made.isInvalid(), True)
    self.assertAnswer(made.length(), 18446744073709551615)
    device4 = QBuffer()
    made = QCborStreamReader(device4)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.hasNext(), False)
    self.assertAnswer(made.type(), QCborStreamReader.Type.Invalid)
    self.assertAnswer(made.isByteArray(), False)
    self.assertAnswer(made.isInvalid(), True)
    self.assertAnswer(made.length(), 18446744073709551615)

  def test_add_data(self) -> None:
    """What 'addData' answers."""
    one, other = self.one, self.other
    #  void QCborStreamReader::addData(const QByteArray &data)
    one.addData(QByteArray(b'Hello World'))
    other.addData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.hasNext(), True)
    self.assertAnswer(other.type(), QCborStreamReader.Type.TextString)
    self.assertAnswer(other.isString(), True)
    self.assertAnswer(other.isInvalid(), False)
    self.assertAnswer(other.length(), 1)

  def test_reparse(self) -> None:
    """What 'reparse' answers."""
    one, other = self.one, self.other
    #  void QCborStreamReader::reparse()
    one.reparse()
    other.reparse()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QCborStreamReader::clear()
    one.clear()
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(one.hasNext(), False)
    self.assertAnswer(one.type(), QCborStreamReader.Type.Invalid)
    self.assertAnswer(one.isByteArray(), False)
    self.assertAnswer(one.isInvalid(), True)
    self.assertAnswer(one.length(), 18446744073709551615)
    other.clear()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QCborStreamReader::reset()
    one.reset()
    other.reset()

  def test_next(self) -> None:
    """What 'next' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::next(int maxRecursion)
    self.assertAnswer(one.next(2), True)
    self.assertAnswer(one.currentOffset(), 9)
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(one.hasNext(), False)
    self.assertAnswer(one.type(), QCborStreamReader.Type.Invalid)
    self.assertAnswer(one.isByteArray(), False)
    self.assertAnswer(one.isInvalid(), True)
    self.assertAnswer(one.length(), 18446744073709551615)
    self.assertAnswer(other.next(3), False)
    self.assertAnswer(one.next(5), False)
    self.assertAnswer(other.next(7), False)
    self.assertAnswer(one.next(), False)

  def test_leave_container(self) -> None:
    """What 'leaveContainer' answers."""
    one, other = self.one, self.other
    #  bool QCborStreamReader::leaveContainer()
    self.assertAnswer(one.leaveContainer(), False)
    self.assertAnswer(other.leaveContainer(), False)

  def test_read_and_append_to_byte_array(self) -> None:
    """What 'readAndAppendToByteArray' answers."""
    one = self.one
    #  bool QCborStreamReader::readAndAppendToByteArray(QByteArray &dst)
    dst = QByteArray(b'Hello World')
    self.assertAnswer(one.readAndAppendToByteArray(dst), True)
    self.assertAnswer(dst, QByteArray(b'Hello Worldello Wor'))
    self.assertAnswer(one.currentOffset(), 9)
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(one.hasNext(), False)
    self.assertAnswer(one.type(), QCborStreamReader.Type.Invalid)
    self.assertAnswer(one.isByteArray(), False)
    self.assertAnswer(one.isInvalid(), True)
    self.assertAnswer(one.length(), 18446744073709551615)

  def test_read_all_byte_array(self) -> None:
    """What 'readAllByteArray' answers."""
    one = self.one
    #  QByteArray QCborStreamReader::readAllByteArray()
    self.assertAnswer(one.readAllByteArray(), QByteArray(b'ello Wor'))
    self.assertAnswer(one.currentOffset(), 9)
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(one.hasNext(), False)
    self.assertAnswer(one.type(), QCborStreamReader.Type.Invalid)
    self.assertAnswer(one.isByteArray(), False)
    self.assertAnswer(one.isInvalid(), True)
    self.assertAnswer(one.length(), 18446744073709551615)

  def test_read_byte_array(self) -> None:
    """What 'readByteArray' answers."""
    one = self.one
    #  StringResult<QByteArray> QCborStreamReader::readByteArray()
    one.readByteArray()
    self.assertAnswer(one.currentOffset(), 9)
    self.assertAnswer(one.currentStringChunkSize(), 0)
