"""
QArrayData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qarraydata.h, Qt 6.12.0. Changes made here are lost.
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
  from typing import Never, Optional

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
  call so far, 11 names in all: 'allocatedCapacity',
  'constAllocatedCapacity', 'ref', 'deref', 'isShared', 'needsDetach',
  'detachCapacity', 'allocate', 'allocate1', 'allocate2', 'deallocate'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QArrayData that Python can read are attributes, 2 in all: 'flags', 'alloc';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'std::pair<QArrayData *, void *>
    QArrayData::reallocateUnaligned(QArrayData *data, void *dataPointer,
    qsizetype objectSize, qsizetype newCapacity, AllocationOption option)':
    gives a type Python has no way to take yet.

  What to expect
  --------------

  - The C++ QArrayData is created at the first use, not by 'QArrayData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QArrayData.
  - Each name of Qt's QArrayData that has no cute function yet,
    'reallocateUnaligned', holds a function that raises
    'NotImplementedError', and its docstring says why.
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
    """
    #  void *QArrayData::allocate(QArrayData **pdata, qsizetype objectSize,
    #      qsizetype alignment, qsizetype capacity, AllocationOption option)
    pdata = CuteMixin._memoryOf(pdata, ctypes.c_void_p, True)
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
    """
    #  void *QArrayData::allocate1(QArrayData **pdata, qsizetype capacity,
    #      AllocationOption option)
    pdata = CuteMixin._memoryOf(pdata, ctypes.c_void_p, True)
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
    """
    #  void *QArrayData::allocate2(QArrayData **pdata, qsizetype capacity,
    #      AllocationOption option)
    pdata = CuteMixin._memoryOf(pdata, ctypes.c_void_p, True)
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
  def reallocateUnaligned(*__, **_) -> Never:
    """
    Qt's 'std::pair<QArrayData *, void *>
    QArrayData::reallocateUnaligned(QArrayData *data, void *dataPointer,
    qsizetype objectSize, qsizetype newCapacity, AllocationOption option)':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QArrayData.reallocateUnaligned' has no cute function yet. Qt's "
        "'std::pair<QArrayData *, void *> "
        "QArrayData::reallocateUnaligned(QArrayData *data, void "
        "*dataPointer, qsizetype objectSize, qsizetype newCapacity, "
        "AllocationOption option)': gives a type Python has no way to take "
        "yet.")
