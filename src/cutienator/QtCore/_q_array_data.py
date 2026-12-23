"""
QArrayData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qarraydata.h, Qt 6.12.0. Changes made here are lost, save
#  'reallocateUnaligned', written by hand on 2026-12-06, and 'allocate',
#  'allocate1', 'allocate2', written by hand on 2026-12-18, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QArrayData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QArrayData: a plain Python object standing in front
  of one C++ QArrayData.

  What exists
  -----------

  Every function of Qt's QArrayData that has a ritual and that Python can
  call so far, 12 names in all: 'allocatedCapacity',
  'constAllocatedCapacity', 'ref', 'deref', 'isShared', 'needsDetach',
  'detachCapacity', 'allocate', 'allocate1', 'allocate2',
  'reallocateUnaligned', 'deallocate'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QArrayData that Python can read are attributes, 2 in all: 'flags', 'alloc';
  see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QArrayData is created at the first use, not by 'QArrayData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QArrayData.
  - Qt's function giving a std::pair, 'reallocateUnaligned', is written
    by hand, on its ritual of 2026-11-25: the pair is a tuple, of the
    header, a cute QArrayData, and the address where the elements begin,
    a number as 'allocate' gives it.
  """

  #  The enums Qt writes inside QArrayData, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class AllocationOption(CuteNum):
    """
    The enum 'QArrayData::AllocationOption' of Qt, with the 2 names Qt gives
    in it.
    """

    Grow = Kee[int](0)
    KeepSize = Kee[int](1)

  class ArrayOption(CuteFlags):
    """
    The flags enum 'QArrayData::ArrayOption' of Qt, with the 2 names Qt gives
    in it. Qt names the type of its combinations 'QArrayData::ArrayOptions'.
    """

    ArrayOptionDefault = 0x0
    CapacityReserved = 0x1

  ArrayOptions = ArrayOption

  class GrowthPosition(CuteNum):
    """
    The enum 'QArrayData::GrowthPosition' of Qt, with the 2 names Qt gives in
    it.
    """

    GrowsAtEnd = Kee[int](0)
    GrowsAtBeginning = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(object, int, int, int)
  @overload(object, int, int, int, AllocationOption)
  def allocate(
      pdata: object,
      objectSize: int,
      alignment: int,
      capacity: int,
      option: AllocationOption = AllocationOption.KeepSize,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QArrayData::allocate(QArrayData **pdata, qsizetype
    objectSize, qsizetype alignment, qsizetype capacity, AllocationOption
    option)'.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#allocate

    Parameters
    ----------

    pdata : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    objectSize : int
      Passed on as it is.

    alignment : int
      Passed on as it is.

    capacity : int
      Passed on as it is.

    option : AllocationOption
      Passed on as its number. May be left out, as in Qt: it is then
      AllocationOption.KeepSize.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    ValueError
      The memory holds less than one address, which Qt writes there, or None
      is given.
    """
    #  void *QArrayData::allocate(QArrayData **pdata, qsizetype objectSize,
    #      qsizetype alignment, qsizetype capacity, AllocationOption option)
    pdata = CuteMixin._memoryOf(pdata, ctypes.c_void_p, True)
    CuteMixin._memoryHolds(
        pdata, 1, ctypes.sizeof(ctypes.c_void_p), 'QArrayData::allocate')
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN10QArrayData8allocateEPPS_xxxNS_16AllocationOptionE',
        pdata[0], objectSize, alignment, capacity, option.value,
    )

  @staticmethod
  @overload(object, int)
  @overload(object, int, AllocationOption)
  def allocate1(
      pdata: object,
      capacity: int,
      option: AllocationOption = AllocationOption.KeepSize,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QArrayData::allocate1(QArrayData **pdata, qsizetype
    capacity, AllocationOption option)'.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#allocate1

    Parameters
    ----------

    pdata : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    capacity : int
      Passed on as it is.

    option : AllocationOption
      Passed on as its number. May be left out, as in Qt: it is then
      AllocationOption.KeepSize.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    ValueError
      The memory holds less than one address, which Qt writes there, or None
      is given.
    """
    #  void *QArrayData::allocate1(QArrayData **pdata, qsizetype capacity,
    #      AllocationOption option)
    pdata = CuteMixin._memoryOf(pdata, ctypes.c_void_p, True)
    CuteMixin._memoryHolds(
        pdata, 1, ctypes.sizeof(ctypes.c_void_p), 'QArrayData::allocate1')
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN10QArrayData9allocate1EPPS_xNS_16AllocationOptionE',
        pdata[0], capacity, option.value,
    )

  @staticmethod
  @overload(object, int)
  @overload(object, int, AllocationOption)
  def allocate2(
      pdata: object,
      capacity: int,
      option: AllocationOption = AllocationOption.KeepSize,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QArrayData::allocate2(QArrayData **pdata, qsizetype
    capacity, AllocationOption option)'.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#allocate2

    Parameters
    ----------

    pdata : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    capacity : int
      Passed on as it is.

    option : AllocationOption
      Passed on as its number. May be left out, as in Qt: it is then
      AllocationOption.KeepSize.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    ValueError
      The memory holds less than one address, which Qt writes there, or None
      is given.
    """
    #  void *QArrayData::allocate2(QArrayData **pdata, qsizetype capacity,
    #      AllocationOption option)
    pdata = CuteMixin._memoryOf(pdata, ctypes.c_void_p, True)
    CuteMixin._memoryHolds(
        pdata, 1, ctypes.sizeof(ctypes.c_void_p), 'QArrayData::allocate2')
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN10QArrayData9allocate2EPPS_xNS_16AllocationOptionE',
        pdata[0], capacity, option.value,
    )

  @staticmethod
  @overload(THIS, int, int)
  @overload(NoneType, int, int)
  def deallocate(
      data: Optional[QArrayData],
      objectSize: int,
      alignment: int,
  ) -> None:
    """
    Calls Qt's 'void QArrayData::deallocate(QArrayData *data, qsizetype
    objectSize, qsizetype alignment)'.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#deallocate

    Parameters
    ----------

    data : Optional[QArrayData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    objectSize : int
      Passed on as it is.

    alignment : int
      Passed on as it is.
    """
    #  void QArrayData::deallocate(QArrayData *data, qsizetype objectSize,
    #      qsizetype alignment)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN10QArrayData10deallocateEPS_xx',
        CuteMixin._addressOf(data), objectSize, alignment,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QArrayData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QArrayData, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  flags = Field()
  alloc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flags.GET
  def _getFlags(self) -> ArrayOptions:
    """
    Reads Qt's data member 'QArrayData::ArrayOptions QArrayData::flags'.
    """
    #  reads the data member ArrayOptions QArrayData::flags
    return QArrayData.ArrayOptions(self.uglySide.call(
        'ritual_get_10QArrayData5flags',
    ))

  @alloc.GET
  def _getAlloc(self) -> int:
    """
    Reads Qt's data member 'qsizetype QArrayData::alloc'.
    """
    #  reads the data member qsizetype QArrayData::alloc
    return self.uglySide.call('ritual_get_10QArrayData5alloc')

  def constAllocatedCapacity(self) -> int:
    """
    Calls Qt's 'qsizetype QArrayData::constAllocatedCapacity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qarraydata.html#constAllocatedCapacity
    """
    #  qsizetype QArrayData::constAllocatedCapacity() const
    return self.uglySide.call(
        'ritual_ZNK10QArrayData22constAllocatedCapacityEv',
    )

  def isShared(self) -> bool:
    """
    Calls Qt's 'bool QArrayData::isShared() const'.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#isShared
    """
    #  bool QArrayData::isShared() const
    return self.uglySide.call('ritual_ZNK10QArrayData8isSharedEv')

  @overload(int)
  def detachCapacity(self, newSize: int) -> int:
    """
    Calls Qt's 'qsizetype QArrayData::detachCapacity(qsizetype newSize)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#detachCapacity

    Parameters
    ----------

    newSize : int
      Passed on as it is.
    """
    #  qsizetype QArrayData::detachCapacity(qsizetype newSize) const
    return self.uglySide.call(
        'ritual_ZNK10QArrayData14detachCapacityEx', newSize,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flags.SET
  def _setFlags(self, value: ArrayOptions) -> None:
    """
    Writes Qt's data member 'QArrayData::ArrayOptions QArrayData::flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QArrayData.ArrayOptions):
      raise TypeException('flags', value, QArrayData.ArrayOptions)
    #  writes the data member ArrayOptions QArrayData::flags
    self.uglySide.call('ritual_set_10QArrayData5flags', value.value)

  @alloc.SET
  def _setAlloc(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QArrayData::alloc'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('alloc', value, int)
    #  writes the data member qsizetype QArrayData::alloc
    self.uglySide.call('ritual_set_10QArrayData5alloc', value)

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
    Notes what was given, for Qt's 'QArrayData::QArrayData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#QArrayData
    """
    #  QArrayData::QArrayData()
    self._noteCreation(QArrayData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QArrayDataC1Ev',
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

  def allocatedCapacity(self) -> int:
    """
    Calls Qt's 'qsizetype QArrayData::allocatedCapacity()'.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#allocatedCapacity
    """
    #  qsizetype QArrayData::allocatedCapacity()
    return self.uglySide.call('ritual_ZN10QArrayData17allocatedCapacityEv')

  def ref(self) -> bool:
    """
    Calls Qt's 'bool QArrayData::ref()'.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#ref
    """
    #  bool QArrayData::ref()
    return self.uglySide.call('ritual_ZN10QArrayData3refEv')

  def deref(self) -> bool:
    """
    Calls Qt's 'bool QArrayData::deref()'.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#deref
    """
    #  bool QArrayData::deref()
    return self.uglySide.call('ritual_ZN10QArrayData5derefEv')

  def needsDetach(self) -> bool:
    """
    Calls Qt's 'bool QArrayData::needsDetach()'.

    Qt's own words: https://doc.qt.io/qt-6/qarraydata.html#needsDetach
    """
    #  bool QArrayData::needsDetach()
    return self.uglySide.call('ritual_ZN10QArrayData11needsDetachEv')

  @staticmethod
  @overload(THIS, int, int, int, AllocationOption)
  @overload(THIS, NoneType, int, int, AllocationOption)
  @overload(NoneType, NoneType, int, int, AllocationOption)
  def reallocateUnaligned(
      data: Optional[QArrayData],
      dataPointer: Optional[int],
      objectSize: int,
      newCapacity: int,
      option: AllocationOption,
  ) -> Tuple[Optional[QArrayData], Optional[int]]:
    """
    Makes the block of a header room for 'newCapacity' elements, moving
    it where it has to, as Qt's 'std::pair<QArrayData *, void *>
    QArrayData::reallocateUnaligned(QArrayData *data, void *dataPointer,
    qsizetype objectSize, qsizetype newCapacity, AllocationOption
    option)' does: 'header, begin = QArrayData.reallocateUnaligned(header,
    begin, 4, 100, QArrayData.AllocationOption.Grow)'. Written by hand,
    on the ritual of 2026-11-25, which gives the pair as a new C++ pair:
    Python reads its two addresses, which lie in a pair as in any struct
    of two pointers on every system, and removes it by the ritual of
    2026-11-25 that removes such a pair.

    'data' is a header Qt's 'allocate', 'allocate1', 'allocate2' or this
    function gave, or None for a new block; 'dataPointer' where the
    elements begin in it, as 'allocate' gives it, or None for right
    after the header. Qt hands the block to C's 'realloc', as C++
    callers do: after the call the old header and the old address are
    no more, unless they are the ones given back.

    Qt's own words:
    https://doc.qt.io/qt-6/qarraydata.html#reallocateUnaligned

    Parameters
    ----------

    data : Optional[QArrayData]
      The header, held once, as Qt asserts: its count is 1 ('isShared'
      gives False), as for a header 'allocate' made; or None for a new
      block. A header this function made of None has the count 0, and
      is counted once by 'ref' before it is handed back here.

    dataPointer : Optional[int]
      The address where the elements begin in the block of 'data', a
      number as 'allocate' gives it, past the header; or None for right
      after the header. None where 'data' is None.

    objectSize : int
      The size of one element, in bytes; not 0.

    newCapacity : int
      How many elements the block makes room for.

    option : AllocationOption
      Passed on as its number: 'Grow' makes room for more, as Qt does
      for a list that grows.

    Returns
    -------

    Tuple[Optional[QArrayData], Optional[int]]
      The header and where the elements begin, as Qt gave them: a cute
      QArrayData standing for the header, which Python never removes
      (Qt's 'deallocate' does), and the address as a number. (None, None)
      where Qt could not make the room: the block given then stays as it
      was.

    Raises
    ------

    ValueError
      What Qt asserts is not so: 'data' is shared, 'dataPointer' does
      not lie past the header of 'data', or 'objectSize' is 0. Nothing
      reaches C++ then. A 'dataPointer' without a 'data' is refused
      with 'DispatchException', a TypeError.

    OverflowError
      'objectSize' or 'newCapacity' is too large for C++'s 'qsizetype',
      or 'dataPointer' is no address of this machine: below 0, or too
      large. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    for name, number in (
        ('objectSize', objectSize), ('newCapacity', newCapacity)):
      if not -(1 << 63) <= number < (1 << 63):
        infoSpec = """Qt's 'QArrayData::reallocateUnaligned' takes
        '%s' as a 'qsizetype', and %d does not fit one."""
        raise OverflowError(' '.join((infoSpec % (name, number)).split()))
    if dataPointer is not None and dataPointer >> (
        8 * ctypes.sizeof(ctypes.c_void_p)):
      #  Below 0 or too large: ctypes would cut it to the bits of an
      #  address without a word.
      infoSpec = """Qt's 'QArrayData::reallocateUnaligned' takes
      'dataPointer' as an address, and %d does not fit one on this
      machine."""
      raise OverflowError(' '.join((infoSpec % dataPointer).split()))
    if not objectSize:
      infoSpec = """Qt's 'QArrayData::reallocateUnaligned' asserts that
      'objectSize' is not 0."""
      raise ValueError(' '.join(infoSpec.split()))
    header = None
    if data is not None:
      header = CuteMixin._valueOf(data, 'QArrayData')
    if data is not None and data.isShared():
      infoSpec = """Qt's 'QArrayData::reallocateUnaligned' asserts that
      the header 'data' is not shared, and this one is."""
      raise ValueError(' '.join(infoSpec.split()))
    if dataPointer is not None and dataPointer <= header:
      infoSpec = """Qt's 'QArrayData::reallocateUnaligned' asserts that
      'dataPointer' lies past the header 'data' in its block: %#x does
      not lie past the header at %#x."""
      info = infoSpec % (dataPointer, header)
      raise ValueError(' '.join(info.split()))
    #  std::pair<QArrayData *, void *>
    #      QArrayData::reallocateUnaligned(QArrayData *data, void
    #      *dataPointer, qsizetype objectSize, qsizetype newCapacity,
    #      AllocationOption option)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN10QArrayData19reallocateUnalignedEPS_PvxxNS_16Allocati'
        'onOptionE',
        header, dataPointer, objectSize, newCapacity, option.value,
    )
    try:
      made = (ctypes.c_void_p * 2).from_address(address)
      first, second = made[0], made[1]
    finally:
      Rituals.callFrom(
          'QtCore', 'ritual_drop_QArrayData__std_pair_QArrayData_void',
          address)
    return QArrayData._cuteAt(first), second
