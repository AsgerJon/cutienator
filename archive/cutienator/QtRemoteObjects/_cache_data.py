"""
CacheData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means CacheData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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

  from . import QAbstractItemModelReplicaImplementation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractItemModelReplicaImplementation = WAIT['QAbstractItemModelReplicaImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CacheData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CacheData: a plain Python object standing in front of
  one C++ CacheData.

  C++ hands a CacheData around as a copy, so every C++ CacheData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's CacheData that has a ritual and that Python can call
  so far, 4 names in all: 'ensureChildren', 'insertChildren',
  'removeChildren', 'clear'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's CacheData that Python can read are
  attributes, 6 in all: 'replicaModel', 'parent', 'cachedRowEntry',
  'hasChildren', 'columnCount', 'rowCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'CacheData::~CacheData()': the destructor: Python removes its C++
    CacheData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ CacheData is created at the first use, not by 'CacheData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a CacheData back gives a copy the ritual made for
    Python, in a new cute CacheData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CacheData'

  #  Qt's '~CacheData()'. Naming it makes this a value class: Python owns
  #  every C++ CacheData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9CacheDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CacheData, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  replicaModel = Field()
  parent = Field()
  cachedRowEntry = Field()
  hasChildren = Field()
  columnCount = Field()
  rowCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @replicaModel.GET
  def _getReplicaModel(
      self,
  ) -> Optional[QAbstractItemModelReplicaImplementation]:
    """
    Reads Qt's data member 'QAbstractItemModelReplicaImplementation *
    CacheData::replicaModel'.
    """
    #  reads the data member QAbstractItemModelReplicaImplementation *
    #      CacheData::replicaModel
    address = self.uglySide.call('ritual_get_9CacheData12replicaModel')
    from . import QAbstractItemModelReplicaImplementation
    return QAbstractItemModelReplicaImplementation._cuteAt(address)

  @parent.GET
  def _getParent(self) -> Optional[CacheData]:
    """
    Reads Qt's data member 'CacheData * CacheData::parent'.
    """
    #  reads the data member CacheData * CacheData::parent
    address = self.uglySide.call('ritual_get_9CacheData6parent')
    return CacheData._cuteAt(address)

  @cachedRowEntry.GET
  def _getCachedRowEntry(self) -> QList[CacheEntry]:
    """
    Reads Qt's data member 'CachedRowEntry CacheData::cachedRowEntry' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CacheData. It keeps this object alive while it is
    held.
    """
    #  reads the data member CachedRowEntry CacheData::cachedRowEntry
    address = self.uglySide.call('ritual_get_9CacheData14cachedRowEntry')
    from . import CacheEntry
    return QList[CacheEntry]._cuteInside(address, self)

  @hasChildren.GET
  def _getHasChildren(self) -> bool:
    """
    Reads Qt's data member 'bool CacheData::hasChildren'.
    """
    #  reads the data member bool CacheData::hasChildren
    return self.uglySide.call('ritual_get_9CacheData11hasChildren')

  @columnCount.GET
  def _getColumnCount(self) -> int:
    """
    Reads Qt's data member 'int CacheData::columnCount'.
    """
    #  reads the data member int CacheData::columnCount
    return self.uglySide.call('ritual_get_9CacheData11columnCount')

  @rowCount.GET
  def _getRowCount(self) -> int:
    """
    Reads Qt's data member 'int CacheData::rowCount'.
    """
    #  reads the data member int CacheData::rowCount
    return self.uglySide.call('ritual_get_9CacheData8rowCount')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @replicaModel.SET
  def _setReplicaModel(
      self,
      value: QAbstractItemModelReplicaImplementation,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractItemModelReplicaImplementation *
    CacheData::replicaModel'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QAbstractItemModelReplicaImplementation
    if not isinstance(value, (QAbstractItemModelReplicaImplementation, NoneType)):
      raise TypeException(
          'replicaModel', value, QAbstractItemModelReplicaImplementation, NoneType)
    #  writes the data member QAbstractItemModelReplicaImplementation *
    #      CacheData::replicaModel
    self.uglySide.call(
        'ritual_set_9CacheData12replicaModel', self._addressOf(value),
    )

  @parent.SET
  def _setParent(self, value: CacheData) -> None:
    """
    Writes Qt's data member 'CacheData * CacheData::parent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (CacheData, NoneType)):
      raise TypeException('parent', value, CacheData, NoneType)
    #  writes the data member CacheData * CacheData::parent
    self.uglySide.call(
        'ritual_set_9CacheData6parent', self._addressOf(value),
    )

  @cachedRowEntry.SET
  def _setCachedRowEntry(self, value: QList[CacheEntry]) -> None:
    """
    Writes Qt's data member 'CachedRowEntry CacheData::cachedRowEntry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import CacheEntry
    if isinstance(value, (list, tuple)):
      value = QList[CacheEntry](value)
    if not isinstance(value, QList[CacheEntry]):
      raise TypeException('cachedRowEntry', value, QList[CacheEntry])
    #  writes the data member CachedRowEntry CacheData::cachedRowEntry
    self.uglySide.call(
        'ritual_set_9CacheData14cachedRowEntry', self._valueOf(value),
    )

  @hasChildren.SET
  def _setHasChildren(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CacheData::hasChildren'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasChildren', value, bool)
    #  writes the data member bool CacheData::hasChildren
    self.uglySide.call('ritual_set_9CacheData11hasChildren', value)

  @columnCount.SET
  def _setColumnCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int CacheData::columnCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('columnCount', value, int)
    #  writes the data member int CacheData::columnCount
    self.uglySide.call('ritual_set_9CacheData11columnCount', value)

  @rowCount.SET
  def _setRowCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int CacheData::rowCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rowCount', value, int)
    #  writes the data member int CacheData::rowCount
    self.uglySide.call('ritual_set_9CacheData8rowCount', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CacheData:
    """
    Gives a new CacheData made by Qt's copy constructor: a C++ CacheData of
    its own, which Python owns, holding what this one holds.
    """
    return CacheData(self)

  def __deepcopy__(self, memo: dict) -> CacheData:
    """As '__copy__': C++ copies a CacheData whole."""
    return CacheData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstractItemModelReplicaImplementation)
  @overload(NoneType)
  @overload(QAbstractItemModelReplicaImplementation, THIS)
  @overload(QAbstractItemModelReplicaImplementation, NoneType)
  @overload(NoneType, THIS)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      model: Optional[QAbstractItemModelReplicaImplementation],
      parentItem: Optional[CacheData] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'CacheData::CacheData(QAbstractItemModelReplicaImplementation *model,
    CacheData *parentItem)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/cachedata.html#CacheData

    Parameters
    ----------

    model : Optional[QAbstractItemModelReplicaImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentItem : Optional[CacheData]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  CacheData::CacheData(QAbstractItemModelReplicaImplementation *model,
    #      CacheData *parentItem)
    self._noteCreation(CacheData, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN9CacheDataC1EP39QAbstractItemModelReplicaImplementationPS'
        '_',
        self._addressOf(model), self._addressOf(parentItem),
    ))

  @overload(THIS)
  def __init__(self, other: CacheData) -> None:
    """
    Notes what was given, for Qt's 'CacheData::CacheData(const CacheData
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/cachedata.html#CacheData

    Parameters
    ----------

    other : CacheData
      Passed on as a value: Qt reads the C++ CacheData, which stays Python's
      own.
    """
    #  CacheData::CacheData(const CacheData &other)
    self._noteCreation(CacheData, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN9CacheDataC1ERKS_',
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

  @overload(int, int)
  def ensureChildren(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void CacheData::ensureChildren(int start, int end)'.

    Qt's own words: https://doc.qt.io/qt-6/cachedata.html#ensureChildren

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void CacheData::ensureChildren(int start, int end)
    self.uglySide.call('ritual_ZN9CacheData14ensureChildrenEii', start, end)

  @overload(int, int)
  def insertChildren(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void CacheData::insertChildren(int start, int end)'.

    Qt's own words: https://doc.qt.io/qt-6/cachedata.html#insertChildren

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void CacheData::insertChildren(int start, int end)
    self.uglySide.call('ritual_ZN9CacheData14insertChildrenEii', start, end)

  @overload(int, int)
  def removeChildren(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void CacheData::removeChildren(int start, int end)'.

    Qt's own words: https://doc.qt.io/qt-6/cachedata.html#removeChildren

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void CacheData::removeChildren(int start, int end)
    self.uglySide.call('ritual_ZN9CacheData14removeChildrenEii', start, end)

  def clear(self) -> None:
    """
    Calls Qt's 'void CacheData::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/cachedata.html#clear
    """
    #  void CacheData::clear()
    self.uglySide.call('ritual_ZN9CacheData5clearEv')
