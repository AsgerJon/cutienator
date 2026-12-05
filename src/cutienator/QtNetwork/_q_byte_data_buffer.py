"""
QByteDataBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qbytedatabuffer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QByteDataBuffer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QByteArrayView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QByteDataBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QByteDataBuffer: a plain Python object standing in
  front of one C++ QByteDataBuffer.

  C++ hands a QByteDataBuffer around as a copy, so every C++ QByteDataBuffer
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QByteDataBuffer that has a ritual and that Python
  can call so far, 17 names in all: 'popFront', 'squeezeFirst', 'append',
  'prepend', 'read', 'readAll', 'readPointer', 'advanceReadPointer',
  'getChar', 'clear', 'byteAmount', 'bufferCount', 'isEmpty',
  'sizeNextBlock', '__getitem__', 'canReadLine', 'last'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QByteDataBuffer
  that Python can read are attributes, 3 in all: 'buffers',
  'bufferCompleteSize', 'firstPos'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QByteDataBuffer::append(QByteDataBuffer &&other)': takes a
    type Python has no way to hand over yet.
  - Qt's 'void QByteDataBuffer::append(QByteArray &&bd)': takes a type Python
    has no way to hand over yet.
  - Qt's 'void QByteDataBuffer::prepend(QByteArray &&bd)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QByteDataBuffer::~QByteDataBuffer()': the destructor: Python
    removes its C++ QByteDataBuffer by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QByteDataBuffer is created at the first use, not by
    'QByteDataBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QByteDataBuffer back gives a copy the ritual made for
    Python, in a new cute QByteDataBuffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArray, int)
  def popFront(ba: QByteArray, n: int) -> None:
    """
    Calls Qt's 'void QByteDataBuffer::popFront(QByteArray &ba, qint64 n)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#popFront

    Parameters
    ----------

    ba : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    n : int
      Passed on as it is.
    """
    #  void QByteDataBuffer::popFront(QByteArray &ba, qint64 n)
    Rituals.callFrom(
        'QtNetwork', 'ritual_ZN15QByteDataBuffer8popFrontER10QByteArrayx',
        CuteMixin._addressOf(ba), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QByteDataBuffer'

  #  Qt's '~QByteDataBuffer()'. Naming it makes this a value class: Python
  #  owns every C++ QByteDataBuffer behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QByteDataBufferD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QByteDataBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  buffers = Field()
  bufferCompleteSize = Field()
  firstPos = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buffers.GET
  def _getBuffers(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QList<QByteArray> QByteDataBuffer::buffers' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QByteDataBuffer. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QByteArray> QByteDataBuffer::buffers
    address = self.uglySide.call('ritual_get_15QByteDataBuffer7buffers')
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @bufferCompleteSize.GET
  def _getBufferCompleteSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QByteDataBuffer::bufferCompleteSize'.
    """
    #  reads the data member qint64 QByteDataBuffer::bufferCompleteSize
    return self.uglySide.call(
        'ritual_get_15QByteDataBuffer18bufferCompleteSize',
    )

  @firstPos.GET
  def _getFirstPos(self) -> int:
    """
    Reads Qt's data member 'qint64 QByteDataBuffer::firstPos'.
    """
    #  reads the data member qint64 QByteDataBuffer::firstPos
    return self.uglySide.call('ritual_get_15QByteDataBuffer8firstPos')

  def readPointer(self) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QByteDataBuffer::readPointer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#readPointer

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayView QByteDataBuffer::readPointer() const
    address = self.uglySide.call(
        'ritual_ZNK15QByteDataBuffer11readPointerEv',
    )
    from ..QtCore import QByteArrayView
    return QByteArrayView._cuteOwning(address)

  def byteAmount(self) -> int:
    """
    Calls Qt's 'qint64 QByteDataBuffer::byteAmount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#byteAmount
    """
    #  qint64 QByteDataBuffer::byteAmount() const
    return self.uglySide.call('ritual_ZNK15QByteDataBuffer10byteAmountEv')

  def bufferCount(self) -> int:
    """
    Calls Qt's 'qsizetype QByteDataBuffer::bufferCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#bufferCount
    """
    #  qsizetype QByteDataBuffer::bufferCount() const
    return self.uglySide.call('ritual_ZNK15QByteDataBuffer11bufferCountEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QByteDataBuffer::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#isEmpty
    """
    #  bool QByteDataBuffer::isEmpty() const
    return self.uglySide.call('ritual_ZNK15QByteDataBuffer7isEmptyEv')

  def sizeNextBlock(self) -> int:
    """
    Calls Qt's 'qint64 QByteDataBuffer::sizeNextBlock() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#sizeNextBlock
    """
    #  qint64 QByteDataBuffer::sizeNextBlock() const
    return self.uglySide.call('ritual_ZNK15QByteDataBuffer13sizeNextBlockEv')

  def canReadLine(self) -> bool:
    """
    Calls Qt's 'bool QByteDataBuffer::canReadLine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#canReadLine
    """
    #  bool QByteDataBuffer::canReadLine() const
    return self.uglySide.call('ritual_ZNK15QByteDataBuffer11canReadLineEv')

  def last(self) -> QByteArray:
    """
    Calls Qt's 'const QByteArray &QByteDataBuffer::last() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#last

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  const QByteArray &QByteDataBuffer::last() const
    address = self.uglySide.call('ritual_ZNK15QByteDataBuffer4lastEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buffers.SET
  def _setBuffers(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QList<QByteArray> QByteDataBuffer::buffers'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('buffers', value, QList[QByteArray])
    #  writes the data member QList<QByteArray> QByteDataBuffer::buffers
    self.uglySide.call(
        'ritual_set_15QByteDataBuffer7buffers', self._valueOf(value),
    )

  @bufferCompleteSize.SET
  def _setBufferCompleteSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QByteDataBuffer::bufferCompleteSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bufferCompleteSize', value, int)
    #  writes the data member qint64 QByteDataBuffer::bufferCompleteSize
    self.uglySide.call(
        'ritual_set_15QByteDataBuffer18bufferCompleteSize', value,
    )

  @firstPos.SET
  def _setFirstPos(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QByteDataBuffer::firstPos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstPos', value, int)
    #  writes the data member qint64 QByteDataBuffer::firstPos
    self.uglySide.call('ritual_set_15QByteDataBuffer8firstPos', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QByteDataBuffer:
    """
    Gives a new QByteDataBuffer made by Qt's copy constructor: a C++
    QByteDataBuffer of its own, which Python owns, holding what this one
    holds.
    """
    return QByteDataBuffer(self)

  def __deepcopy__(self, memo: dict) -> QByteDataBuffer:
    """As '__copy__': C++ copies a QByteDataBuffer whole."""
    return QByteDataBuffer(self)

  @overload(int)
  def __getitem__(self, i: int) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteDataBuffer::operator[](qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#operator[]

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteDataBuffer::operator[](qsizetype i)
    address = self.uglySide.call('ritual_ZN15QByteDataBufferixEx', i)
    from ..QtCore import QByteArray
    return QByteArray._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QByteDataBuffer::QByteDataBuffer()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbytedatabuffer.html#QByteDataBuffer
    """
    #  QByteDataBuffer::QByteDataBuffer()
    self._noteCreation(QByteDataBuffer, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN15QByteDataBufferC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QByteDataBuffer) -> None:
    """
    Notes what was given, for Qt's 'QByteDataBuffer::QByteDataBuffer(const
    QByteDataBuffer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbytedatabuffer.html#QByteDataBuffer

    Parameters
    ----------

    other : QByteDataBuffer
      Passed on as a value: Qt reads the C++ QByteDataBuffer, which stays
      Python's own.
    """
    #  QByteDataBuffer::QByteDataBuffer(const QByteDataBuffer &other)
    self._noteCreation(QByteDataBuffer, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN15QByteDataBufferC1ERKS_',
        self._valueOf(other),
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

  def squeezeFirst(self) -> None:
    """
    Calls Qt's 'void QByteDataBuffer::squeezeFirst()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#squeezeFirst
    """
    #  void QByteDataBuffer::squeezeFirst()
    self.uglySide.call('ritual_ZN15QByteDataBuffer12squeezeFirstEv')

  @overload(THIS)
  def append(self, other: QByteDataBuffer) -> None:
    """
    Calls Qt's 'void QByteDataBuffer::append(const QByteDataBuffer &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#append

    Parameters
    ----------

    other : QByteDataBuffer
      Passed on as a value: Qt reads the C++ QByteDataBuffer, which stays
      Python's own.
    """
    #  void QByteDataBuffer::append(const QByteDataBuffer &other)
    self.uglySide.call(
        'ritual_ZN15QByteDataBuffer6appendERKS_', self._valueOf(other),
    )

  @overload(QByteArray)
  def append(self, bd: QByteArray) -> None:
    """
    Calls Qt's 'void QByteDataBuffer::append(const QByteArray &bd)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#append

    Parameters
    ----------

    bd : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QByteDataBuffer::append(const QByteArray &bd)
    self.uglySide.call(
        'ritual_ZN15QByteDataBuffer6appendERK10QByteArray',
        self._valueOf(bd),
    )

  @overload(QByteArray)
  def prepend(self, bd: QByteArray) -> None:
    """
    Calls Qt's 'void QByteDataBuffer::prepend(const QByteArray &bd)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#prepend

    Parameters
    ----------

    bd : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QByteDataBuffer::prepend(const QByteArray &bd)
    self.uglySide.call(
        'ritual_ZN15QByteDataBuffer7prependERK10QByteArray',
        self._valueOf(bd),
    )

  @overload()
  def read(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteDataBuffer::read()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#read

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteDataBuffer::read()
    address = self.uglySide.call('ritual_ZN15QByteDataBuffer4readEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int)
  def read(self, amount: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteDataBuffer::read(qint64 amount)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#read

    Parameters
    ----------

    amount : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteDataBuffer::read(qint64 amount)
    address = self.uglySide.call('ritual_ZN15QByteDataBuffer4readEx', amount)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(object, int)
  def read(self, dst: object, amount: int) -> int:
    """
    Calls Qt's 'qint64 QByteDataBuffer::read(char *dst, qint64 amount)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#read

    Parameters
    ----------

    dst : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    amount : int
      Passed on as it is.
    """
    #  qint64 QByteDataBuffer::read(char *dst, qint64 amount)
    dst = self._memoryOf(dst, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN15QByteDataBuffer4readEPcx', dst[0], amount,
    )

  def readAll(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteDataBuffer::readAll()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#readAll

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteDataBuffer::readAll()
    address = self.uglySide.call('ritual_ZN15QByteDataBuffer7readAllEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int)
  def advanceReadPointer(self, distance: int) -> None:
    """
    Calls Qt's 'void QByteDataBuffer::advanceReadPointer(qint64 distance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbytedatabuffer.html#advanceReadPointer

    Parameters
    ----------

    distance : int
      Passed on as it is.
    """
    #  void QByteDataBuffer::advanceReadPointer(qint64 distance)
    self.uglySide.call(
        'ritual_ZN15QByteDataBuffer18advanceReadPointerEx', distance,
    )

  def getChar(self) -> str:
    """
    Calls Qt's 'char QByteDataBuffer::getChar()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#getChar

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.
    """
    #  char QByteDataBuffer::getChar()
    letter = self.uglySide.call('ritual_ZN15QByteDataBuffer7getCharEv')
    return letter.decode('latin-1')

  def clear(self) -> None:
    """
    Calls Qt's 'void QByteDataBuffer::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytedatabuffer.html#clear
    """
    #  void QByteDataBuffer::clear()
    self.uglySide.call('ritual_ZN15QByteDataBuffer5clearEv')
