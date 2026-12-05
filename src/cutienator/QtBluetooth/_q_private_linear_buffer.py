"""
QPrivateLinearBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qprivatelinearbuffer_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPrivateLinearBuffer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray


class QPrivateLinearBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPrivateLinearBuffer: a plain Python object standing
  in front of one C++ QPrivateLinearBuffer.

  What exists
  -----------

  Every function of Qt's QPrivateLinearBuffer that has a ritual and that
  Python can call so far, 14 names in all: 'clear', 'size', 'isEmpty',
  'skip', 'getChar', 'read', 'reserve', 'chop', 'readAll', 'readLine',
  'canReadLine', 'ungetChar', 'ungetBlock', 'makeSpace'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QPrivateLinearBuffer that Python can read are attributes, 4 in all: 'len',
  'first', 'buf', 'capacity'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPrivateLinearBuffer::~QPrivateLinearBuffer()': the destructor:
    Python never removes a C++ QPrivateLinearBuffer.
  - Qt's 'writes the data member char * QPrivateLinearBuffer::first': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member char * QPrivateLinearBuffer::buf': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QPrivateLinearBuffer is created at the first use, not by
    'QPrivateLinearBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPrivateLinearBuffer.
  """

  #  The enums Qt writes inside QPrivateLinearBuffer, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class FreeSpacePos(CuteNum):
    """
    The enum 'QPrivateLinearBuffer::FreeSpacePos' of Qt, with the 2 names Qt
    gives in it.
    """

    freeSpaceAtStart = Kee[int](0)
    freeSpaceAtEnd = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPrivateLinearBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPrivateLinearBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  len = Field()
  first = Field()
  buf = Field()
  capacity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @len.GET
  def _getLen(self) -> int:
    """
    Reads Qt's data member 'qsizetype QPrivateLinearBuffer::len'.
    """
    #  reads the data member qsizetype QPrivateLinearBuffer::len
    return self.uglySide.call('ritual_get_20QPrivateLinearBuffer3len')

  @first.GET
  def _getFirst(self) -> Optional[int]:
    """
    Reads Qt's data member 'char * QPrivateLinearBuffer::first'.
    """
    #  reads the data member char * QPrivateLinearBuffer::first
    return self.uglySide.call('ritual_get_20QPrivateLinearBuffer5first')

  @buf.GET
  def _getBuf(self) -> Optional[int]:
    """
    Reads Qt's data member 'char * QPrivateLinearBuffer::buf'.
    """
    #  reads the data member char * QPrivateLinearBuffer::buf
    return self.uglySide.call('ritual_get_20QPrivateLinearBuffer3buf')

  @capacity.GET
  def _getCapacity(self) -> int:
    """
    Reads Qt's data member 'size_t QPrivateLinearBuffer::capacity'.
    """
    #  reads the data member size_t QPrivateLinearBuffer::capacity
    return self.uglySide.call('ritual_get_20QPrivateLinearBuffer8capacity')

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QPrivateLinearBuffer::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprivatelinearbuffer.html#size
    """
    #  qsizetype QPrivateLinearBuffer::size() const
    return self.uglySide.call('ritual_ZNK20QPrivateLinearBuffer4sizeEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QPrivateLinearBuffer::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprivatelinearbuffer.html#isEmpty
    """
    #  bool QPrivateLinearBuffer::isEmpty() const
    return self.uglySide.call('ritual_ZNK20QPrivateLinearBuffer7isEmptyEv')

  def canReadLine(self) -> bool:
    """
    Calls Qt's 'bool QPrivateLinearBuffer::canReadLine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprivatelinearbuffer.html#canReadLine
    """
    #  bool QPrivateLinearBuffer::canReadLine() const
    return self.uglySide.call(
        'ritual_ZNK20QPrivateLinearBuffer11canReadLineEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @len.SET
  def _setLen(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QPrivateLinearBuffer::len'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('len', value, int)
    #  writes the data member qsizetype QPrivateLinearBuffer::len
    self.uglySide.call('ritual_set_20QPrivateLinearBuffer3len', value)

  @capacity.SET
  def _setCapacity(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QPrivateLinearBuffer::capacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('capacity', value, int)
    #  writes the data member size_t QPrivateLinearBuffer::capacity
    self.uglySide.call('ritual_set_20QPrivateLinearBuffer8capacity', value)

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPrivateLinearBuffer::QPrivateLinearBuffer()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qprivatelinearbuffer.html#QPrivateLinearBuffer
    """
    #  QPrivateLinearBuffer::QPrivateLinearBuffer()
    self._noteCreation(QPrivateLinearBuffer, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN20QPrivateLinearBufferC1Ev',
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QPrivateLinearBuffer::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qprivatelinearbuffer.html#clear
    """
    #  void QPrivateLinearBuffer::clear()
    self.uglySide.call('ritual_ZN20QPrivateLinearBuffer5clearEv')

  @overload(int)
  def skip(self, n: int) -> None:
    """
    Calls Qt's 'void QPrivateLinearBuffer::skip(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qprivatelinearbuffer.html#skip

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  void QPrivateLinearBuffer::skip(qsizetype n)
    self.uglySide.call('ritual_ZN20QPrivateLinearBuffer4skipEx', n)

  def getChar(self) -> int:
    """
    Calls Qt's 'int QPrivateLinearBuffer::getChar()'.

    Qt's own words: https://doc.qt.io/qt-6/qprivatelinearbuffer.html#getChar
    """
    #  int QPrivateLinearBuffer::getChar()
    return self.uglySide.call('ritual_ZN20QPrivateLinearBuffer7getCharEv')

  @overload(object, int)
  def read(self, target: object, size: int) -> int:
    """
    Calls Qt's 'qsizetype QPrivateLinearBuffer::read(char *target, qsizetype
    size)'.

    Qt's own words: https://doc.qt.io/qt-6/qprivatelinearbuffer.html#read

    Parameters
    ----------

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    size : int
      Passed on as it is.
    """
    #  qsizetype QPrivateLinearBuffer::read(char *target, qsizetype size)
    target = self._memoryOf(target, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN20QPrivateLinearBuffer4readEPcx', target[0], size,
    )

  @overload(int)
  def reserve(self, size: int) -> Optional[int]:
    """
    Calls Qt's 'char *QPrivateLinearBuffer::reserve(qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qprivatelinearbuffer.html#reserve

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QPrivateLinearBuffer::reserve(qsizetype size)
    return self.uglySide.call(
        'ritual_ZN20QPrivateLinearBuffer7reserveEx', size,
    )

  @overload(int)
  def chop(self, size: int) -> None:
    """
    Calls Qt's 'void QPrivateLinearBuffer::chop(qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qprivatelinearbuffer.html#chop

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QPrivateLinearBuffer::chop(qsizetype size)
    self.uglySide.call('ritual_ZN20QPrivateLinearBuffer4chopEx', size)

  def readAll(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QPrivateLinearBuffer::readAll()'.

    Qt's own words: https://doc.qt.io/qt-6/qprivatelinearbuffer.html#readAll

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QPrivateLinearBuffer::readAll()
    address = self.uglySide.call('ritual_ZN20QPrivateLinearBuffer7readAllEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(object, int)
  def readLine(self, target: object, size: int) -> int:
    """
    Calls Qt's 'qsizetype QPrivateLinearBuffer::readLine(char *target,
    qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qprivatelinearbuffer.html#readLine

    Parameters
    ----------

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    size : int
      Passed on as it is.
    """
    #  qsizetype QPrivateLinearBuffer::readLine(char *target, qsizetype size)
    target = self._memoryOf(target, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN20QPrivateLinearBuffer8readLineEPcx', target[0], size,
    )

  @overload(str)
  def ungetChar(self, c: str) -> None:
    """
    Calls Qt's 'void QPrivateLinearBuffer::ungetChar(char c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprivatelinearbuffer.html#ungetChar

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  void QPrivateLinearBuffer::ungetChar(char c)
    self.uglySide.call(
        'ritual_ZN20QPrivateLinearBuffer9ungetCharEc', c.encode('latin-1'),
    )

  @overload(bytes)
  def ungetBlock(self, block: bytes) -> None:
    """
    Calls Qt's 'void QPrivateLinearBuffer::ungetBlock(const char *block,
    qsizetype size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprivatelinearbuffer.html#ungetBlock

    Parameters
    ----------

    block : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  void QPrivateLinearBuffer::ungetBlock(const char *block, qsizetype
    #      size)
    self.uglySide.call(
        'ritual_ZN20QPrivateLinearBuffer10ungetBlockEPKcx',
        block, len(block),
    )

  @overload(int, FreeSpacePos)
  def makeSpace(self, required: int, where: FreeSpacePos) -> None:
    """
    Calls Qt's 'void QPrivateLinearBuffer::makeSpace(size_t required,
    FreeSpacePos where)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprivatelinearbuffer.html#makeSpace

    Parameters
    ----------

    required : int
      Passed on as it is.

    where : FreeSpacePos
      Passed on as its number.
    """
    #  void QPrivateLinearBuffer::makeSpace(size_t required, FreeSpacePos
    #      where)
    self.uglySide.call(
        'ritual_ZN20QPrivateLinearBuffer9makeSpaceEmNS_12FreeSpacePosE',
        required, where.value,
    )
