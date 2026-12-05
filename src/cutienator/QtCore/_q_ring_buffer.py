"""
QRingBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qringbuffer_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QRingBuffer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QRingBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRingBuffer: a plain Python object standing in front
  of one C++ QRingBuffer.

  What exists
  -----------

  Every function of Qt's QRingBuffer that has a ritual and that Python can
  call so far, 24 names in all: 'setChunkSize', 'chunkSize',
  'nextDataBlockSize', 'readPointer', 'readPointerAtPosition', 'free',
  'reserve', 'reserveFront', 'truncate', 'chop', 'isEmpty', 'getChar',
  'putChar', 'ungetChar', 'size', 'clear', 'indexOf', 'read', 'peek',
  'append', 'skip', 'readLineWithoutTerminatingNull', 'readLine',
  'canReadLine'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QRingBuffer that Python can read are attributes, 3 in
  all: 'buffers', 'bufferSize', 'basicBlockSize'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRingBuffer::QRingBuffer(QRingBuffer &&a0)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QRingBuffer &QRingBuffer::operator=(QRingBuffer &&a0)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'void QRingBuffer::append(QByteArray &&qba)': takes a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 33 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QRingBuffer is created at the first use, not by
    'QRingBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRingBuffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRingBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRingBuffer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  buffers = Field()
  bufferSize = Field()
  basicBlockSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buffers.GET
  def _getBuffers(self) -> QList[QRingChunk]:
    """
    Reads Qt's data member 'QList<QRingChunk> QRingBuffer::buffers' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRingBuffer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QRingChunk> QRingBuffer::buffers
    address = self.uglySide.call('ritual_get_11QRingBuffer7buffers')
    from . import QRingChunk
    return QList[QRingChunk]._cuteInside(address, self)

  @bufferSize.GET
  def _getBufferSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QRingBuffer::bufferSize'.
    """
    #  reads the data member qint64 QRingBuffer::bufferSize
    return self.uglySide.call('ritual_get_11QRingBuffer10bufferSize')

  @basicBlockSize.GET
  def _getBasicBlockSize(self) -> int:
    """
    Reads Qt's data member 'int QRingBuffer::basicBlockSize'.
    """
    #  reads the data member int QRingBuffer::basicBlockSize
    return self.uglySide.call('ritual_get_11QRingBuffer14basicBlockSize')

  def chunkSize(self) -> int:
    """
    Calls Qt's 'int QRingBuffer::chunkSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#chunkSize
    """
    #  int QRingBuffer::chunkSize() const
    return self.uglySide.call('ritual_ZNK11QRingBuffer9chunkSizeEv')

  def nextDataBlockSize(self) -> int:
    """
    Calls Qt's 'qint64 QRingBuffer::nextDataBlockSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#nextDataBlockSize
    """
    #  qint64 QRingBuffer::nextDataBlockSize() const
    return self.uglySide.call('ritual_ZNK11QRingBuffer17nextDataBlockSizeEv')

  def readPointer(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QRingBuffer::readPointer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#readPointer

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QRingBuffer::readPointer() const
    chars = self.uglySide.call('ritual_ZNK11QRingBuffer11readPointerEv')
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(int, int)
  def readPointerAtPosition(
      self,
      pos: int,
      length: int,
  ) -> Tuple[Optional[str], int]:
    """
    Calls Qt's 'const char *QRingBuffer::readPointerAtPosition(qint64 pos,
    qint64 &length) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qringbuffer.html#readPointerAtPosition

    Parameters
    ----------

    pos : int
      Passed on as it is.

    length : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[Optional[str], int]
      The text Qt gave back. None when Qt gave back no text. Then what Qt
      left in 'length'.
    """
    #  const char *QRingBuffer::readPointerAtPosition(qint64 pos, qint64
    #      &length) const
    length = ctypes.c_longlong(length)
    chars = self.uglySide.call(
        'ritual_ZNK11QRingBuffer21readPointerAtPositionExRx',
        pos, ctypes.addressof(length),
    )
    given = None if not chars else ctypes.string_at(chars).decode()
    return given, length.value

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QRingBuffer::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#isEmpty
    """
    #  bool QRingBuffer::isEmpty() const
    return self.uglySide.call('ritual_ZNK11QRingBuffer7isEmptyEv')

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QRingBuffer::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#size
    """
    #  qint64 QRingBuffer::size() const
    return self.uglySide.call('ritual_ZNK11QRingBuffer4sizeEv')

  @overload(str)
  def indexOf(self, c: str) -> int:
    """
    Calls Qt's 'qint64 QRingBuffer::indexOf(char c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#indexOf

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  qint64 QRingBuffer::indexOf(char c) const
    return self.uglySide.call(
        'ritual_ZNK11QRingBuffer7indexOfEc', c.encode('latin-1'),
    )

  @overload(str, int)
  @overload(str, int, int)
  def indexOf(self, c: str, maxLength: int, pos: int = 0) -> int:
    """
    Calls Qt's 'qint64 QRingBuffer::indexOf(char c, qint64 maxLength, qint64
    pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#indexOf

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.

    maxLength : int
      Passed on as it is.

    pos : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qint64 QRingBuffer::indexOf(char c, qint64 maxLength, qint64 pos)
    #      const
    return self.uglySide.call(
        'ritual_ZNK11QRingBuffer7indexOfEcxx',
        c.encode('latin-1'), maxLength, pos,
    )

  @overload(object, int)
  @overload(object, int, int)
  def peek(self, data: object, maxLength: int, pos: int = 0) -> int:
    """
    Calls Qt's 'qint64 QRingBuffer::peek(char *data, qint64 maxLength, qint64
    pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#peek

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxLength : int
      Passed on as it is.

    pos : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qint64 QRingBuffer::peek(char *data, qint64 maxLength, qint64 pos)
    #      const
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZNK11QRingBuffer4peekEPcxx', data[0], maxLength, pos,
    )

  def canReadLine(self) -> bool:
    """
    Calls Qt's 'bool QRingBuffer::canReadLine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#canReadLine
    """
    #  bool QRingBuffer::canReadLine() const
    return self.uglySide.call('ritual_ZNK11QRingBuffer11canReadLineEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buffers.SET
  def _setBuffers(self, value: QList[QRingChunk]) -> None:
    """
    Writes Qt's data member 'QList<QRingChunk> QRingBuffer::buffers'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRingChunk
    if isinstance(value, (list, tuple)):
      value = QList[QRingChunk](value)
    if not isinstance(value, QList[QRingChunk]):
      raise TypeException('buffers', value, QList[QRingChunk])
    #  writes the data member QList<QRingChunk> QRingBuffer::buffers
    self.uglySide.call(
        'ritual_set_11QRingBuffer7buffers', self._valueOf(value),
    )

  @bufferSize.SET
  def _setBufferSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QRingBuffer::bufferSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bufferSize', value, int)
    #  writes the data member qint64 QRingBuffer::bufferSize
    self.uglySide.call('ritual_set_11QRingBuffer10bufferSize', value)

  @basicBlockSize.SET
  def _setBasicBlockSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRingBuffer::basicBlockSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('basicBlockSize', value, int)
    #  writes the data member int QRingBuffer::basicBlockSize
    self.uglySide.call('ritual_set_11QRingBuffer14basicBlockSize', value)

  @overload(int)
  def setChunkSize(self, size: int) -> None:
    """
    Calls Qt's 'void QRingBuffer::setChunkSize(int size)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#setChunkSize

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QRingBuffer::setChunkSize(int size)
    self.uglySide.call('ritual_ZN11QRingBuffer12setChunkSizeEi', size)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, growth: int = 4096) -> None:
    """
    Notes what was given, for Qt's 'QRingBuffer::QRingBuffer(int growth)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#QRingBuffer

    Parameters
    ----------

    growth : int
      Passed on as it is. May be left out, as in Qt: it is then 4096.
    """
    #  QRingBuffer::QRingBuffer(int growth)
    self._noteCreation(QRingBuffer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QRingBufferC1Ei', growth,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def free(self, bytes: int) -> None:
    """
    Calls Qt's 'void QRingBuffer::free(qint64 bytes)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#free

    Parameters
    ----------

    bytes : int
      Passed on as it is.
    """
    #  void QRingBuffer::free(qint64 bytes)
    self.uglySide.call('ritual_ZN11QRingBuffer4freeEx', bytes)

  @overload(int)
  def reserve(self, bytes: int) -> Optional[int]:
    """
    Calls Qt's 'char *QRingBuffer::reserve(qint64 bytes)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#reserve

    Parameters
    ----------

    bytes : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QRingBuffer::reserve(qint64 bytes)
    return self.uglySide.call('ritual_ZN11QRingBuffer7reserveEx', bytes)

  @overload(int)
  def reserveFront(self, bytes: int) -> Optional[int]:
    """
    Calls Qt's 'char *QRingBuffer::reserveFront(qint64 bytes)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#reserveFront

    Parameters
    ----------

    bytes : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QRingBuffer::reserveFront(qint64 bytes)
    return self.uglySide.call(
        'ritual_ZN11QRingBuffer12reserveFrontEx', bytes,
    )

  @overload(int)
  def truncate(self, pos: int) -> None:
    """
    Calls Qt's 'void QRingBuffer::truncate(qint64 pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#truncate

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  void QRingBuffer::truncate(qint64 pos)
    self.uglySide.call('ritual_ZN11QRingBuffer8truncateEx', pos)

  @overload(int)
  def chop(self, bytes: int) -> None:
    """
    Calls Qt's 'void QRingBuffer::chop(qint64 bytes)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#chop

    Parameters
    ----------

    bytes : int
      Passed on as it is.
    """
    #  void QRingBuffer::chop(qint64 bytes)
    self.uglySide.call('ritual_ZN11QRingBuffer4chopEx', bytes)

  def getChar(self) -> int:
    """
    Calls Qt's 'int QRingBuffer::getChar()'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#getChar
    """
    #  int QRingBuffer::getChar()
    return self.uglySide.call('ritual_ZN11QRingBuffer7getCharEv')

  @overload(str)
  def putChar(self, c: str) -> None:
    """
    Calls Qt's 'void QRingBuffer::putChar(char c)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#putChar

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  void QRingBuffer::putChar(char c)
    self.uglySide.call(
        'ritual_ZN11QRingBuffer7putCharEc', c.encode('latin-1'),
    )

  @overload(str)
  def ungetChar(self, c: str) -> None:
    """
    Calls Qt's 'void QRingBuffer::ungetChar(char c)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#ungetChar

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  void QRingBuffer::ungetChar(char c)
    self.uglySide.call(
        'ritual_ZN11QRingBuffer9ungetCharEc', c.encode('latin-1'),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QRingBuffer::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#clear
    """
    #  void QRingBuffer::clear()
    self.uglySide.call('ritual_ZN11QRingBuffer5clearEv')

  @overload()
  def read(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRingBuffer::read()'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#read

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRingBuffer::read()
    address = self.uglySide.call('ritual_ZN11QRingBuffer4readEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(object, int)
  def read(self, data: object, maxLength: int) -> int:
    """
    Calls Qt's 'qint64 QRingBuffer::read(char *data, qint64 maxLength)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#read

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxLength : int
      Passed on as it is.
    """
    #  qint64 QRingBuffer::read(char *data, qint64 maxLength)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN11QRingBuffer4readEPcx', data[0], maxLength,
    )

  @overload(bytes)
  def append(self, data: bytes) -> None:
    """
    Calls Qt's 'void QRingBuffer::append(const char *data, qint64 size)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#append

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  void QRingBuffer::append(const char *data, qint64 size)
    self.uglySide.call('ritual_ZN11QRingBuffer6appendEPKcx', data, len(data))

  @overload(QByteArray)
  def append(self, qba: QByteArray) -> None:
    """
    Calls Qt's 'void QRingBuffer::append(const QByteArray &qba)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#append

    Parameters
    ----------

    qba : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QRingBuffer::append(const QByteArray &qba)
    self.uglySide.call(
        'ritual_ZN11QRingBuffer6appendERK10QByteArray', self._valueOf(qba),
    )

  @overload(int)
  def skip(self, length: int) -> int:
    """
    Calls Qt's 'qint64 QRingBuffer::skip(qint64 length)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#skip

    Parameters
    ----------

    length : int
      Passed on as it is.
    """
    #  qint64 QRingBuffer::skip(qint64 length)
    return self.uglySide.call('ritual_ZN11QRingBuffer4skipEx', length)

  @overload(object, int)
  def readLineWithoutTerminatingNull(
      self,
      data: object,
      maxLength: int,
  ) -> int:
    """
    Calls Qt's 'qint64 QRingBuffer::readLineWithoutTerminatingNull(char
    *data, qint64 maxLength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qringbuffer.html#readLineWithoutTerminatingNull

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxLength : int
      Passed on as it is.
    """
    #  qint64 QRingBuffer::readLineWithoutTerminatingNull(char *data, qint64
    #      maxLength)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN11QRingBuffer30readLineWithoutTerminatingNullEPcx',
        data[0], maxLength,
    )

  @overload(object, int)
  def readLine(self, data: object, maxLength: int) -> int:
    """
    Calls Qt's 'qint64 QRingBuffer::readLine(char *data, qint64 maxLength)'.

    Qt's own words: https://doc.qt.io/qt-6/qringbuffer.html#readLine

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxLength : int
      Passed on as it is.
    """
    #  qint64 QRingBuffer::readLine(char *data, qint64 maxLength)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN11QRingBuffer8readLineEPcx', data[0], maxLength,
    )
