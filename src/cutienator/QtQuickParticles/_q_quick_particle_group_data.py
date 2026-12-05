"""
QQuickParticleGroupData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickparticlesystem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickParticleGroupData to be private: it declares the class in a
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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickParticleData, QQuickParticleSystem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickParticleData = WAIT['QQuickParticleData']
  QQuickParticleSystem = WAIT['QQuickParticleSystem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickParticleGroupData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickParticleGroupData: a plain Python object
  standing in front of one C++ QQuickParticleGroupData.

  C++ hands a QQuickParticleGroupData around as a copy, so every C++
  QQuickParticleGroupData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickParticleGroupData that has a ritual and that
  Python can call so far, 9 names in all: 'size', 'isActive', 'name',
  'setSize', 'recycle', 'initList', 'kill', 'newDatum', 'prepareRecycler'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QQuickParticleGroupData that Python can read are attributes, 7 in all:
  'index', 'data', 'freeList', 'dataHeap', 'm_size', 'm_system',
  'm_latestAliveParticles'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickParticleGroupData::~QQuickParticleGroupData()': the
    destructor: Python removes its C++ QQuickParticleGroupData by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QQuickParticleGroupData is created at the first use, not by
    'QQuickParticleGroupData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickParticleGroupData back gives a copy the ritual
    made for Python, in a new cute QQuickParticleGroupData.
  """

  #  The classes Qt writes inside QQuickParticleGroupData, each a class in
  #  here as in C++.

  class FreeList(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickParticleGroupData::FreeList: a plain Python
    object standing in front of one C++ QQuickParticleGroupData::FreeList.

    C++ hands a QQuickParticleGroupData::FreeList around as a copy, so every
    C++ QQuickParticleGroupData::FreeList behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QQuickParticleGroupData::FreeList that has a
    ritual and that Python can call so far, 5 names in all: 'resize', 'free',
    'count', 'hasUnusedEntries', 'alloc'. It can be made from Python, in 2
    ways; see '__init__'. The data members of Qt's
    QQuickParticleGroupData::FreeList that Python can read are attributes, 3
    in all: 'isUnused', 'firstUnused', 'allocated'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickParticleGroupData::FreeList::~FreeList()': the destructor:
      Python removes its C++ QQuickParticleGroupData::FreeList by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuickParticleGroupData::FreeList is created at the first use,
      not by 'QQuickParticleGroupData::FreeList(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickParticleGroupData::FreeList back gives a copy
      the ritual made for Python, in a new cute
      QQuickParticleGroupData::FreeList.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickParticleGroupData::FreeList'

    #  Qt's '~QQuickParticleGroupData::FreeList()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickParticleGroupData::FreeList
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QQuickParticleGroupData8FreeListD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickParticleGroupData::FreeList, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    isUnused = Field()
    firstUnused = Field()
    allocated = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @isUnused.GET
    def _getIsUnused(self) -> QV4.BitVector:
      """
      Reads Qt's data member 'QV4::BitVector
      QQuickParticleGroupData::FreeList::isUnused' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickParticleGroupData::FreeList. It keeps this object alive while it
      is held.
      """
      #  reads the data member QV4::BitVector
      #      QQuickParticleGroupData::FreeList::isUnused
      address = self.uglySide.call(
          'ritual_get_23QQuickParticleGroupData8FreeList8isUnused',
      )
      return QV4.BitVector._cuteInside(address, self)

    @firstUnused.GET
    def _getFirstUnused(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQuickParticleGroupData::FreeList::firstUnused'.
      """
      #  reads the data member unsigned int
      #      QQuickParticleGroupData::FreeList::firstUnused
      return self.uglySide.call(
          'ritual_get_23QQuickParticleGroupData8FreeList11firstUnused',
      )

    @allocated.GET
    def _getAllocated(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickParticleGroupData::FreeList::allocated'.
      """
      #  reads the data member int
      #      QQuickParticleGroupData::FreeList::allocated
      return self.uglySide.call(
          'ritual_get_23QQuickParticleGroupData8FreeList9allocated',
      )

    def count(self) -> int:
      """
      Calls Qt's 'int QQuickParticleGroupData::FreeList::count() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickparticlegroupdata-freelist.html#count
      """
      #  int QQuickParticleGroupData::FreeList::count() const
      return self.uglySide.call(
          'ritual_ZNK23QQuickParticleGroupData8FreeList5countEv',
      )

    def hasUnusedEntries(self) -> bool:
      """
      Calls Qt's 'bool QQuickParticleGroupData::FreeList::hasUnusedEntries()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickparticlegroupdata-freelist.html
      """
      #  bool QQuickParticleGroupData::FreeList::hasUnusedEntries() const
      return self.uglySide.call(
          'ritual_ZNK23QQuickParticleGroupData8FreeList16hasUnusedEntriesEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @isUnused.SET
    def _setIsUnused(self, value: QV4.BitVector) -> None:
      """
      Writes Qt's data member 'QV4::BitVector
      QQuickParticleGroupData::FreeList::isUnused'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QV4.BitVector):
        raise TypeException('isUnused', value, QV4.BitVector)
      #  writes the data member QV4::BitVector
      #      QQuickParticleGroupData::FreeList::isUnused
      self.uglySide.call(
          'ritual_set_23QQuickParticleGroupData8FreeList8isUnused',
          self._valueOf(value),
      )

    @firstUnused.SET
    def _setFirstUnused(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQuickParticleGroupData::FreeList::firstUnused'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('firstUnused', value, int)
      #  writes the data member unsigned int
      #      QQuickParticleGroupData::FreeList::firstUnused
      self.uglySide.call(
          'ritual_set_23QQuickParticleGroupData8FreeList11firstUnused',
          value,
      )

    @allocated.SET
    def _setAllocated(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickParticleGroupData::FreeList::allocated'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('allocated', value, int)
      #  writes the data member int
      #      QQuickParticleGroupData::FreeList::allocated
      self.uglySide.call(
          'ritual_set_23QQuickParticleGroupData8FreeList9allocated', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FreeList:
      """
      Gives a new QQuickParticleGroupData::FreeList made by Qt's copy
      constructor: a C++ QQuickParticleGroupData::FreeList of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickParticleGroupData.FreeList(self)

    def __deepcopy__(self, memo: dict) -> FreeList:
      """As '__copy__': C++ copies a QQuickParticleGroupData::FreeList whole."""
      return QQuickParticleGroupData.FreeList(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickParticleGroupData::FreeList::FreeList()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickparticlegroupdata-freelist.html#FreeList
      """
      #  QQuickParticleGroupData::FreeList::FreeList()
      self._noteCreation(
          QQuickParticleGroupData.FreeList, lambda: Rituals.callFrom(
              'QtQuickParticles',
              'ritual_ZN23QQuickParticleGroupData8FreeListC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickParticleGroupData.FreeList) -> None:
      """
      Notes what was given, for Qt's
      'QQuickParticleGroupData::FreeList::FreeList(const
      QQuickParticleGroupData::FreeList &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickparticlegroupdata-freelist.html#FreeList

      Parameters
      ----------

      other : QQuickParticleGroupData.FreeList
        Passed on as a value: Qt reads the C++
        QQuickParticleGroupData::FreeList, which stays Python's own.
      """
      #  QQuickParticleGroupData::FreeList::FreeList(const
      #      QQuickParticleGroupData::FreeList &other)
      self._noteCreation(
          QQuickParticleGroupData.FreeList, lambda: Rituals.callFrom(
              'QtQuickParticles',
              'ritual_ZN23QQuickParticleGroupData8FreeListC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def resize(self, newSize: int) -> None:
      """
      Calls Qt's 'void QQuickParticleGroupData::FreeList::resize(int
      newSize)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickparticlegroupdata-freelist.html#resize

      Parameters
      ----------

      newSize : int
        Passed on as it is.
      """
      #  void QQuickParticleGroupData::FreeList::resize(int newSize)
      self.uglySide.call(
          'ritual_ZN23QQuickParticleGroupData8FreeList6resizeEi', newSize,
      )

    @overload(int)
    def free(self, index: int) -> None:
      """
      Calls Qt's 'void QQuickParticleGroupData::FreeList::free(int index)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickparticlegroupdata-freelist.html#free

      Parameters
      ----------

      index : int
        Passed on as it is.
      """
      #  void QQuickParticleGroupData::FreeList::free(int index)
      self.uglySide.call(
          'ritual_ZN23QQuickParticleGroupData8FreeList4freeEi', index,
      )

    def alloc(self) -> int:
      """
      Calls Qt's 'int QQuickParticleGroupData::FreeList::alloc()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickparticlegroupdata-freelist.html#alloc
      """
      #  int QQuickParticleGroupData::FreeList::alloc()
      return self.uglySide.call(
          'ritual_ZN23QQuickParticleGroupData8FreeList5allocEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickParticleGroupData'

  #  Qt's '~QQuickParticleGroupData()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickParticleGroupData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QQuickParticleGroupDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickParticleGroupData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  index = Field()
  data = Field()
  freeList = Field()
  dataHeap = Field()
  m_size = Field()
  m_system = Field()
  m_latestAliveParticles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'QQuickParticleGroupData::ID
    QQuickParticleGroupData::index'.
    """
    #  reads the data member const ID QQuickParticleGroupData::index
    return self.uglySide.call('ritual_get_23QQuickParticleGroupData5index')

  @data.GET
  def _getData(self) -> QList[QQuickParticleData]:
    """
    Reads Qt's data member 'QList<QQuickParticleData *>
    QQuickParticleGroupData::data' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickParticleGroupData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickParticleData *>
    #      QQuickParticleGroupData::data
    address = self.uglySide.call('ritual_get_23QQuickParticleGroupData4data')
    from . import QQuickParticleData
    return QList[QQuickParticleData]._cuteInside(address, self)

  @freeList.GET
  def _getFreeList(self) -> FreeList:
    """
    Reads Qt's data member 'QQuickParticleGroupData::FreeList
    QQuickParticleGroupData::freeList' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickParticleGroupData. It keeps this object alive while it is held.
    """
    #  reads the data member FreeList QQuickParticleGroupData::freeList
    address = self.uglySide.call(
        'ritual_get_23QQuickParticleGroupData8freeList',
    )
    return QQuickParticleGroupData.FreeList._cuteInside(address, self)

  @dataHeap.GET
  def _getDataHeap(self) -> QQuickParticleDataHeap:
    """
    Reads Qt's data member 'QQuickParticleDataHeap
    QQuickParticleGroupData::dataHeap' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickParticleGroupData. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickParticleDataHeap
    #      QQuickParticleGroupData::dataHeap
    address = self.uglySide.call(
        'ritual_get_23QQuickParticleGroupData8dataHeap',
    )
    from . import QQuickParticleDataHeap
    return QQuickParticleDataHeap._cuteInside(address, self)

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleGroupData::m_size'.
    """
    #  reads the data member int QQuickParticleGroupData::m_size
    return self.uglySide.call('ritual_get_23QQuickParticleGroupData6m_size')

  @m_system.GET
  def _getM_system(self) -> Optional[QQuickParticleSystem]:
    """
    Reads Qt's data member 'QQuickParticleSystem *
    QQuickParticleGroupData::m_system'.
    """
    #  reads the data member QQuickParticleSystem *
    #      QQuickParticleGroupData::m_system
    address = self.uglySide.call(
        'ritual_get_23QQuickParticleGroupData8m_system',
    )
    from . import QQuickParticleSystem
    return QQuickParticleSystem._cuteAt(address)

  @m_latestAliveParticles.GET
  def _getM_latestAliveParticles(self) -> QList[QQuickParticleData]:
    """
    Reads Qt's data member 'QList<QQuickParticleData *>
    QQuickParticleGroupData::m_latestAliveParticles' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickParticleGroupData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickParticleData *>
    #      QQuickParticleGroupData::m_latestAliveParticles
    address = self.uglySide.call(
        'ritual_get_23QQuickParticleGroupData22m_latestAliveParticles',
    )
    from . import QQuickParticleData
    return QList[QQuickParticleData]._cuteInside(address, self)

  def size(self) -> int:
    """
    Calls Qt's 'int QQuickParticleGroupData::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlegroupdata.html#size
    """
    #  int QQuickParticleGroupData::size() const
    return self.uglySide.call('ritual_ZNK23QQuickParticleGroupData4sizeEv')

  def name(self) -> str:
    """
    Calls Qt's 'QString QQuickParticleGroupData::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlegroupdata.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickParticleGroupData::name() const
    return self.uglySide.call('ritual_ZNK23QQuickParticleGroupData4nameEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: QList[QQuickParticleData]) -> None:
    """
    Writes Qt's data member 'QList<QQuickParticleData *>
    QQuickParticleGroupData::data'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickParticleData
    if isinstance(value, (list, tuple)):
      value = QList[QQuickParticleData](value)
    if not isinstance(value, QList[QQuickParticleData]):
      raise TypeException('data', value, QList[QQuickParticleData])
    #  writes the data member QList<QQuickParticleData *>
    #      QQuickParticleGroupData::data
    self.uglySide.call(
        'ritual_set_23QQuickParticleGroupData4data', self._valueOf(value),
    )

  @freeList.SET
  def _setFreeList(self, value: FreeList) -> None:
    """
    Writes Qt's data member 'QQuickParticleGroupData::FreeList
    QQuickParticleGroupData::freeList'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickParticleGroupData.FreeList):
      raise TypeException(
          'freeList', value, QQuickParticleGroupData.FreeList)
    #  writes the data member FreeList QQuickParticleGroupData::freeList
    self.uglySide.call(
        'ritual_set_23QQuickParticleGroupData8freeList',
        self._valueOf(value),
    )

  @dataHeap.SET
  def _setDataHeap(self, value: QQuickParticleDataHeap) -> None:
    """
    Writes Qt's data member 'QQuickParticleDataHeap
    QQuickParticleGroupData::dataHeap'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickParticleDataHeap
    if not isinstance(value, QQuickParticleDataHeap):
      raise TypeException('dataHeap', value, QQuickParticleDataHeap)
    #  writes the data member QQuickParticleDataHeap
    #      QQuickParticleGroupData::dataHeap
    self.uglySide.call(
        'ritual_set_23QQuickParticleGroupData8dataHeap',
        self._valueOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleGroupData::m_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member int QQuickParticleGroupData::m_size
    self.uglySide.call('ritual_set_23QQuickParticleGroupData6m_size', value)

  @m_system.SET
  def _setM_system(self, value: QQuickParticleSystem) -> None:
    """
    Writes Qt's data member 'QQuickParticleSystem *
    QQuickParticleGroupData::m_system'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickParticleSystem
    if not isinstance(value, (QQuickParticleSystem, NoneType)):
      raise TypeException('m_system', value, QQuickParticleSystem, NoneType)
    #  writes the data member QQuickParticleSystem *
    #      QQuickParticleGroupData::m_system
    self.uglySide.call(
        'ritual_set_23QQuickParticleGroupData8m_system',
        self._addressOf(value),
    )

  @m_latestAliveParticles.SET
  def _setM_latestAliveParticles(
      self,
      value: QList[QQuickParticleData],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQuickParticleData *>
    QQuickParticleGroupData::m_latestAliveParticles'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuickParticleData
    if isinstance(value, (list, tuple)):
      value = QList[QQuickParticleData](value)
    if not isinstance(value, QList[QQuickParticleData]):
      raise TypeException(
          'm_latestAliveParticles', value, QList[QQuickParticleData])
    #  writes the data member QList<QQuickParticleData *>
    #      QQuickParticleGroupData::m_latestAliveParticles
    self.uglySide.call(
        'ritual_set_23QQuickParticleGroupData22m_latestAliveParticles',
        self._valueOf(value),
    )

  @overload(int)
  def setSize(self, newSize: int) -> None:
    """
    Calls Qt's 'void QQuickParticleGroupData::setSize(int newSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlegroupdata.html#setSize

    Parameters
    ----------

    newSize : int
      Passed on as it is.
    """
    #  void QQuickParticleGroupData::setSize(int newSize)
    self.uglySide.call(
        'ritual_ZN23QQuickParticleGroupData7setSizeEi', newSize,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickParticleGroupData:
    """
    Gives a new QQuickParticleGroupData made by Qt's copy constructor: a C++
    QQuickParticleGroupData of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickParticleGroupData(self)

  def __deepcopy__(self, memo: dict) -> QQuickParticleGroupData:
    """As '__copy__': C++ copies a QQuickParticleGroupData whole."""
    return QQuickParticleGroupData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, QQuickParticleSystem)
  @overload(str, NoneType)
  def __init__(self, name: str, sys: Optional[QQuickParticleSystem]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParticleGroupData::QQuickParticleGroupData(const QString &name,
    QQuickParticleSystem *sys)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlegroupdata.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    sys : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickParticleGroupData::QQuickParticleGroupData(const QString &name,
    #      QQuickParticleSystem *sys)
    self._noteCreation(QQuickParticleGroupData, lambda: Rituals.callFrom(
        'QtQuickParticles',
        'ritual_ZN23QQuickParticleGroupDataC1ERK7QStringP20QQuickParticleSy'
        'stem',
        name, self._addressOf(sys),
    ))

  @overload(THIS)
  def __init__(self, other: QQuickParticleGroupData) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParticleGroupData::QQuickParticleGroupData(const
    QQuickParticleGroupData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlegroupdata.html

    Parameters
    ----------

    other : QQuickParticleGroupData
      Passed on as a value: Qt reads the C++ QQuickParticleGroupData, which
      stays Python's own.
    """
    #  QQuickParticleGroupData::QQuickParticleGroupData(const
    #      QQuickParticleGroupData &other)
    self._noteCreation(QQuickParticleGroupData, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN23QQuickParticleGroupDataC1ERKS_',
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

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QQuickParticleGroupData::isActive()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlegroupdata.html#isActive
    """
    #  bool QQuickParticleGroupData::isActive()
    return self.uglySide.call(
        'ritual_ZN23QQuickParticleGroupData8isActiveEv',
    )

  def recycle(self) -> bool:
    """
    Calls Qt's 'bool QQuickParticleGroupData::recycle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlegroupdata.html#recycle
    """
    #  bool QQuickParticleGroupData::recycle()
    return self.uglySide.call('ritual_ZN23QQuickParticleGroupData7recycleEv')

  def initList(self) -> None:
    """
    Calls Qt's 'void QQuickParticleGroupData::initList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlegroupdata.html#initList
    """
    #  void QQuickParticleGroupData::initList()
    self.uglySide.call('ritual_ZN23QQuickParticleGroupData8initListEv')

  @overload(QQuickParticleData)
  @overload(NoneType)
  def kill(self, d: Optional[QQuickParticleData]) -> None:
    """
    Calls Qt's 'void QQuickParticleGroupData::kill(QQuickParticleData *d)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlegroupdata.html#kill

    Parameters
    ----------

    d : Optional[QQuickParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleGroupData::kill(QQuickParticleData *d)
    self.uglySide.call(
        'ritual_ZN23QQuickParticleGroupData4killEP18QQuickParticleData',
        self._addressOf(d),
    )

  @overload(bool)
  def newDatum(self, respectsLimits: bool) -> Optional[QQuickParticleData]:
    """
    Calls Qt's 'QQuickParticleData *QQuickParticleGroupData::newDatum(bool
    respectsLimits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlegroupdata.html#newDatum

    Parameters
    ----------

    respectsLimits : bool
      Passed on as it is.

    Returns
    -------

    Optional[QQuickParticleData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickParticleData *QQuickParticleGroupData::newDatum(bool
    #      respectsLimits)
    address = self.uglySide.call(
        'ritual_ZN23QQuickParticleGroupData8newDatumEb', respectsLimits,
    )
    from . import QQuickParticleData
    return QQuickParticleData._cuteAt(address)

  @overload(QQuickParticleData)
  @overload(NoneType)
  def prepareRecycler(self, d: Optional[QQuickParticleData]) -> None:
    """
    Calls Qt's 'void
    QQuickParticleGroupData::prepareRecycler(QQuickParticleData *d)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlegroupdata.html#prepareRecycler

    Parameters
    ----------

    d : Optional[QQuickParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleGroupData::prepareRecycler(QQuickParticleData *d)
    self.uglySide.call(
        'ritual_ZN23QQuickParticleGroupData15prepareRecyclerEP18QQuickParti'
        'cleData',
        self._addressOf(d),
    )
