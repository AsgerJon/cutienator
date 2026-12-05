"""
QV4::BlockAllocator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::BlockAllocator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BlockAllocator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::BlockAllocator: a plain Python object standing
  in front of one C++ QV4::BlockAllocator.

  C++ hands a QV4::BlockAllocator around as a copy, so every C++
  QV4::BlockAllocator behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::BlockAllocator that has a ritual and that
  Python can call so far, 5 names in all: 'binForSlots', 'totalSlots',
  'allocatedMem', 'usedMem', 'resetBlackBits'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QV4::BlockAllocator that
  Python can read are attributes, 4 in all: 'nextFree', 'nFree',
  'usedSlotsAfterLastSweep', 'engine'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::BlockAllocator::~BlockAllocator()': the destructor: Python
    removes its C++ QV4::BlockAllocator by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 the
  compiler refuses its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QV4::BlockAllocator is created at the first use, not by
    'QV4::BlockAllocator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::BlockAllocator back gives a copy the ritual made
    for Python, in a new cute QV4::BlockAllocator.
  - Each name of Qt's QV4::BlockAllocator that has no cute function yet,
    'allocate', 'freeAll', 'sweep', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def binForSlots(nSlots: int) -> int:
    """
    Calls Qt's 'size_t QV4::BlockAllocator::binForSlots(size_t nSlots)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-blockallocator.html#binForSlots

    Parameters
    ----------

    nSlots : int
      Passed on as it is.
    """
    #  size_t QV4::BlockAllocator::binForSlots(size_t nSlots)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV414BlockAllocator11binForSlotsEm', nSlots,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::BlockAllocator'

  #  Qt's '~QV4::BlockAllocator()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::BlockAllocator behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV414BlockAllocatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::BlockAllocator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  nextFree = Field()
  nFree = Field()
  usedSlotsAfterLastSweep = Field()
  engine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nextFree.GET
  def _getNextFree(self) -> Optional[QV4.HeapItem]:
    """
    Reads Qt's data member 'QV4::HeapItem * QV4::BlockAllocator::nextFree'.
    """
    #  reads the data member HeapItem * QV4::BlockAllocator::nextFree
    address = self.uglySide.call('ritual_get_3QV414BlockAllocator8nextFree')
    return QV4.HeapItem._cuteAt(address)

  @nFree.GET
  def _getNFree(self) -> int:
    """
    Reads Qt's data member 'size_t QV4::BlockAllocator::nFree'.
    """
    #  reads the data member size_t QV4::BlockAllocator::nFree
    return self.uglySide.call('ritual_get_3QV414BlockAllocator5nFree')

  @usedSlotsAfterLastSweep.GET
  def _getUsedSlotsAfterLastSweep(self) -> int:
    """
    Reads Qt's data member 'size_t
    QV4::BlockAllocator::usedSlotsAfterLastSweep'.
    """
    #  reads the data member size_t
    #      QV4::BlockAllocator::usedSlotsAfterLastSweep
    return self.uglySide.call(
        'ritual_get_3QV414BlockAllocator23usedSlotsAfterLastSweep',
    )

  @engine.GET
  def _getEngine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine *
    QV4::BlockAllocator::engine'.
    """
    #  reads the data member ExecutionEngine * QV4::BlockAllocator::engine
    address = self.uglySide.call('ritual_get_3QV414BlockAllocator6engine')
    return QV4.ExecutionEngine._cuteAt(address)

  def totalSlots(self) -> int:
    """
    Calls Qt's 'size_t QV4::BlockAllocator::totalSlots() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-blockallocator.html#totalSlots
    """
    #  size_t QV4::BlockAllocator::totalSlots() const
    return self.uglySide.call('ritual_ZNK3QV414BlockAllocator10totalSlotsEv')

  def allocatedMem(self) -> int:
    """
    Calls Qt's 'size_t QV4::BlockAllocator::allocatedMem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-blockallocator.html#allocatedMem
    """
    #  size_t QV4::BlockAllocator::allocatedMem() const
    return self.uglySide.call(
        'ritual_ZNK3QV414BlockAllocator12allocatedMemEv',
    )

  def usedMem(self) -> int:
    """
    Calls Qt's 'size_t QV4::BlockAllocator::usedMem() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-blockallocator.html#usedMem
    """
    #  size_t QV4::BlockAllocator::usedMem() const
    return self.uglySide.call('ritual_ZNK3QV414BlockAllocator7usedMemEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nextFree.SET
  def _setNextFree(self, value: QV4.HeapItem) -> None:
    """
    Writes Qt's data member 'QV4::HeapItem * QV4::BlockAllocator::nextFree'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.HeapItem, NoneType)):
      raise TypeException('nextFree', value, QV4.HeapItem, NoneType)
    #  writes the data member HeapItem * QV4::BlockAllocator::nextFree
    self.uglySide.call(
        'ritual_set_3QV414BlockAllocator8nextFree', self._addressOf(value),
    )

  @nFree.SET
  def _setNFree(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QV4::BlockAllocator::nFree'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nFree', value, int)
    #  writes the data member size_t QV4::BlockAllocator::nFree
    self.uglySide.call('ritual_set_3QV414BlockAllocator5nFree', value)

  @usedSlotsAfterLastSweep.SET
  def _setUsedSlotsAfterLastSweep(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t
    QV4::BlockAllocator::usedSlotsAfterLastSweep'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('usedSlotsAfterLastSweep', value, int)
    #  writes the data member size_t
    #      QV4::BlockAllocator::usedSlotsAfterLastSweep
    self.uglySide.call(
        'ritual_set_3QV414BlockAllocator23usedSlotsAfterLastSweep', value,
    )

  @engine.SET
  def _setEngine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QV4::BlockAllocator::engine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member ExecutionEngine * QV4::BlockAllocator::engine
    self.uglySide.call(
        'ritual_set_3QV414BlockAllocator6engine', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BlockAllocator:
    """
    Gives a new QV4::BlockAllocator made by Qt's copy constructor: a C++
    QV4::BlockAllocator of its own, which Python owns, holding what this one
    holds.
    """
    return BlockAllocator(self)

  def __deepcopy__(self, memo: dict) -> BlockAllocator:
    """As '__copy__': C++ copies a QV4::BlockAllocator whole."""
    return BlockAllocator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: BlockAllocator) -> None:
    """
    Notes what was given, for Qt's 'QV4::BlockAllocator::BlockAllocator(const
    QV4::BlockAllocator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-blockallocator.html#BlockAllocator

    Parameters
    ----------

    other : BlockAllocator
      Passed on as a value: Qt reads the C++ QV4::BlockAllocator, which stays
      Python's own.
    """
    #  QV4::BlockAllocator::BlockAllocator(const QV4::BlockAllocator &other)
    self._noteCreation(BlockAllocator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV414BlockAllocatorC1ERKS0_',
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

  def resetBlackBits(self) -> None:
    """
    Calls Qt's 'void QV4::BlockAllocator::resetBlackBits()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-blockallocator.html#resetBlackBits
    """
    #  void QV4::BlockAllocator::resetBlackBits()
    self.uglySide.call('ritual_ZN3QV414BlockAllocator14resetBlackBitsEv')

  @staticmethod
  def allocate(*__, **_) -> Never:
    """
    Qt's 'HeapItem *QV4::BlockAllocator::allocate(size_t size, bool
    forceAllocation)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: member access into
    incomplete type 'ChunkAllocator'.
    """
    raise NotImplementedError(
        "'QV4.BlockAllocator.allocate' has no cute function yet. Qt's "
        "'HeapItem *QV4::BlockAllocator::allocate(size_t size, bool "
        "forceAllocation)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: member access "
        "into incomplete type 'ChunkAllocator'.")

  @staticmethod
  def freeAll(*__, **_) -> Never:
    """
    Qt's 'void QV4::BlockAllocator::freeAll()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file:
    member access into incomplete type 'ChunkAllocator'.
    """
    raise NotImplementedError(
        "'QV4.BlockAllocator.freeAll' has no cute function yet. Qt's 'void "
        "QV4::BlockAllocator::freeAll()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "member access into incomplete type 'ChunkAllocator'.")

  @staticmethod
  def sweep(*__, **_) -> Never:
    """
    Qt's 'void QV4::BlockAllocator::sweep()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file:
    member access into incomplete type 'ChunkAllocator'.
    """
    raise NotImplementedError(
        "'QV4.BlockAllocator.sweep' has no cute function yet. Qt's 'void "
        "QV4::BlockAllocator::sweep()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "member access into incomplete type 'ChunkAllocator'.")
