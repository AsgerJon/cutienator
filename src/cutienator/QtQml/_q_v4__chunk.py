"""
QV4::Chunk binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4mmdefs_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::Chunk to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Chunk(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Chunk: a plain Python object standing in front
  of one C++ QV4::Chunk.

  C++ hands a QV4::Chunk around as a copy, so every C++ QV4::Chunk behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::Chunk that has a ritual and that Python can
  call so far, 15 names in all: 'realBase', 'first', 'bitmapIndex',
  'bitForIndex', 'setBit', 'clearBit', 'testBit', 'setBits', 'hasNonZeroBit',
  'lowestNonZeroBit', 'nFreeSlots', 'nUsedSlots', 'resetBlackBits',
  'freeAll', 'sortIntoBins'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Chunk::~Chunk()': the destructor: Python removes its C++
    QV4::Chunk by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 19 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QV4::Chunk is created at the first use, not by 'QV4::Chunk(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Chunk back gives a copy the ritual made for
    Python, in a new cute QV4::Chunk.
  - Each name of Qt's QV4::Chunk that has no cute function yet, 'sweep',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def bitmapIndex(index: int) -> int:
    """
    Calls Qt's 'size_t QV4::Chunk::bitmapIndex(size_t index)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#bitmapIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  size_t QV4::Chunk::bitmapIndex(size_t index)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV45Chunk11bitmapIndexEm', index,
    )

  @staticmethod
  @overload(int)
  def bitForIndex(index: int) -> int:
    """
    Calls Qt's 'quintptr QV4::Chunk::bitForIndex(size_t index)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#bitForIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  quintptr QV4::Chunk::bitForIndex(size_t index)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV45Chunk11bitForIndexEm', index,
    )

  @staticmethod
  @overload(int)
  def setBit(index: int) -> int:
    """
    Calls Qt's 'void QV4::Chunk::setBit(quintptr *bitmap, size_t index)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#setBit

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'bitmap', in that order.
    """
    #  void QV4::Chunk::setBit(quintptr *bitmap, size_t index)
    bitmap = ctypes.c_ulonglong()
    Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV45Chunk6setBitEPym',
        ctypes.addressof(bitmap), index,
    )
    return bitmap.value

  @staticmethod
  @overload(int)
  def clearBit(index: int) -> int:
    """
    Calls Qt's 'void QV4::Chunk::clearBit(quintptr *bitmap, size_t index)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#clearBit

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'bitmap', in that order.
    """
    #  void QV4::Chunk::clearBit(quintptr *bitmap, size_t index)
    bitmap = ctypes.c_ulonglong()
    Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV45Chunk8clearBitEPym',
        ctypes.addressof(bitmap), index,
    )
    return bitmap.value

  @staticmethod
  @overload(int)
  def testBit(index: int) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QV4::Chunk::testBit(quintptr *bitmap, size_t index)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#testBit

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'bitmap'.
    """
    #  bool QV4::Chunk::testBit(quintptr *bitmap, size_t index)
    bitmap = ctypes.c_ulonglong()
    given = Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV45Chunk7testBitEPym',
        ctypes.addressof(bitmap), index,
    )
    return given, bitmap.value

  @staticmethod
  @overload(int, int)
  def setBits(index: int, nBits: int) -> int:
    """
    Calls Qt's 'void QV4::Chunk::setBits(quintptr *bitmap, size_t index,
    size_t nBits)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#setBits

    Parameters
    ----------

    index : int
      Passed on as it is.

    nBits : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'bitmap', in that order.
    """
    #  void QV4::Chunk::setBits(quintptr *bitmap, size_t index, size_t nBits)
    bitmap = ctypes.c_ulonglong()
    Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV45Chunk7setBitsEPymm',
        ctypes.addressof(bitmap), index, nBits,
    )
    return bitmap.value

  @staticmethod
  def hasNonZeroBit() -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QV4::Chunk::hasNonZeroBit(quintptr *bitmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#hasNonZeroBit

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'bitmap'.
    """
    #  bool QV4::Chunk::hasNonZeroBit(quintptr *bitmap)
    bitmap = ctypes.c_ulonglong()
    given = Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV45Chunk13hasNonZeroBitEPy',
        ctypes.addressof(bitmap),
    )
    return given, bitmap.value

  @staticmethod
  def lowestNonZeroBit() -> Tuple[int, int]:
    """
    Calls Qt's 'uint QV4::Chunk::lowestNonZeroBit(quintptr *bitmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#lowestNonZeroBit

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'bitmap'.
    """
    #  uint QV4::Chunk::lowestNonZeroBit(quintptr *bitmap)
    bitmap = ctypes.c_ulonglong()
    given = Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV45Chunk16lowestNonZeroBitEPy',
        ctypes.addressof(bitmap),
    )
    return given, bitmap.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Chunk'

  #  Qt's '~QV4::Chunk()'. Naming it makes this a value class: Python owns
  #  every C++ QV4::Chunk behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV45ChunkD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def nFreeSlots(self) -> int:
    """
    Calls Qt's 'uint QV4::Chunk::nFreeSlots() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#nFreeSlots
    """
    #  uint QV4::Chunk::nFreeSlots() const
    return self.uglySide.call('ritual_ZNK3QV45Chunk10nFreeSlotsEv')

  def nUsedSlots(self) -> int:
    """
    Calls Qt's 'uint QV4::Chunk::nUsedSlots() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#nUsedSlots
    """
    #  uint QV4::Chunk::nUsedSlots() const
    return self.uglySide.call('ritual_ZNK3QV45Chunk10nUsedSlotsEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Chunk:
    """
    Gives a new QV4::Chunk made by Qt's copy constructor: a C++ QV4::Chunk of
    its own, which Python owns, holding what this one holds.
    """
    return Chunk(self)

  def __deepcopy__(self, memo: dict) -> Chunk:
    """As '__copy__': C++ copies a QV4::Chunk whole."""
    return Chunk(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::Chunk::Chunk()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#Chunk
    """
    #  QV4::Chunk::Chunk()
    self._noteCreation(Chunk, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV45ChunkC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Chunk) -> None:
    """
    Notes what was given, for Qt's 'QV4::Chunk::Chunk(const QV4::Chunk
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#Chunk

    Parameters
    ----------

    other : Chunk
      Passed on as a value: Qt reads the C++ QV4::Chunk, which stays Python's
      own.
    """
    #  QV4::Chunk::Chunk(const QV4::Chunk &other)
    self._noteCreation(Chunk, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV45ChunkC1ERKS0_', self._valueOf(other),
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

  def realBase(self) -> Optional[QV4.HeapItem]:
    """
    Calls Qt's 'HeapItem *QV4::Chunk::realBase()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#realBase

    Returns
    -------

    Optional[QV4.HeapItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  HeapItem *QV4::Chunk::realBase()
    address = self.uglySide.call('ritual_ZN3QV45Chunk8realBaseEv')
    return QV4.HeapItem._cuteAt(address)

  def first(self) -> Optional[QV4.HeapItem]:
    """
    Calls Qt's 'HeapItem *QV4::Chunk::first()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#first

    Returns
    -------

    Optional[QV4.HeapItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  HeapItem *QV4::Chunk::first()
    address = self.uglySide.call('ritual_ZN3QV45Chunk5firstEv')
    return QV4.HeapItem._cuteAt(address)

  def resetBlackBits(self) -> None:
    """
    Calls Qt's 'void QV4::Chunk::resetBlackBits()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#resetBlackBits
    """
    #  void QV4::Chunk::resetBlackBits()
    self.uglySide.call('ritual_ZN3QV45Chunk14resetBlackBitsEv')

  @overload(WAIT['QV4.ExecutionEngine'])
  @overload(NoneType)
  def freeAll(self, engine: Optional[QV4.ExecutionEngine]) -> None:
    """
    Calls Qt's 'void QV4::Chunk::freeAll(ExecutionEngine *engine)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#freeAll

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Chunk::freeAll(ExecutionEngine *engine)
    self.uglySide.call(
        'ritual_ZN3QV45Chunk7freeAllEPNS_15ExecutionEngineE',
        self._addressOf(engine),
    )

  @overload(object, int)
  def sortIntoBins(self, bins: object, nBins: int) -> None:
    """
    Calls Qt's 'void QV4::Chunk::sortIntoBins(HeapItem **bins, uint nBins)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-chunk.html#sortIntoBins

    Parameters
    ----------

    bins : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    nBins : int
      Passed on as it is.
    """
    #  void QV4::Chunk::sortIntoBins(HeapItem **bins, uint nBins)
    bins = self._memoryOf(bins, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN3QV45Chunk12sortIntoBinsEPPNS_8HeapItemEj', bins[0], nBins,
    )

  @staticmethod
  def sweep(*__, **_) -> Never:
    """
    Qt's 'bool QV4::Chunk::sweep(ExecutionEngine *engine)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'SDUMP'.
    """
    raise NotImplementedError(
        "'QV4.Chunk.sweep' has no cute function yet. Qt's 'bool "
        "QV4::Chunk::sweep(ExecutionEngine *engine)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'SDUMP'.")
