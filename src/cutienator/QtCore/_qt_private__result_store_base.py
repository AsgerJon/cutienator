"""
QtPrivate::ResultStoreBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qresultstore.h, Qt 6.12.0. Changes made here are lost, save
#  '_clearBy', '_refuseWide', 'addCanceledResults', 'clear', 'emplaceResult',
#  'moveResult', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never


class ResultStoreBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::ResultStoreBase: a plain Python object
  standing in front of one C++ QtPrivate::ResultStoreBase.

  C++ hands a QtPrivate::ResultStoreBase around as a copy, so every C++
  QtPrivate::ResultStoreBase behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::ResultStoreBase that has a ritual and
  that Python can call so far, 17 names in all: 'setFilterMode',
  'filterMode', 'addResult', 'addResults', 'begin', 'end', 'hasNextResult',
  'resultAt', 'contains', 'count', 'insertResultItem',
  'insertResultItemIfValid', 'containsValidResultItem', 'syncPendingResults',
  'syncResultCount', 'updateInsertIndex', 'addCanceledResult'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtPrivate::ResultStoreBase that Python can read are attributes, 4 in all:
  'insertIndex', 'resultCount', 'm_filterMode', 'filteredResults'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::ResultStoreBase::~ResultStoreBase()': the destructor:
    Python removes its C++ QtPrivate::ResultStoreBase by it, and has no other
    use for it.

  What has no ritual
  ------------------

  8 of the 28 functions Qt declares: 8 a template.

  What to expect
  --------------

  - The C++ QtPrivate::ResultStoreBase is created at the first use, not by
    'QtPrivate::ResultStoreBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::ResultStoreBase back gives a copy the
    ritual made for Python, in a new cute QtPrivate::ResultStoreBase.
  - Qt's templates choosing a type at the call, 'addCanceledResults',
    'clear', are written by hand: the type is an argument, as 'clear<QUrl>()'
    is 'clear(QUrl)'.
  - Qt's template choosing a type at the call and taking any number of
    arguments, 'emplaceResult', is written by hand, on 'moveResult': the
    class comes after the arguments it is made of, as
    'emplaceResult<QUrl>(0, text)' is 'emplaceResult(0, text, QUrl)' and
    'emplaceResult<int>(0)' is 'emplaceResult(0, int)'.
  - Qt's template taking the type from the argument, 'moveResult', is
    written by hand: the type is that of the class of the value given, as
    C++ takes it, so 'moveResult(0, 5)' is 'moveResult<int>(0, 5)', which
    'resultAt(0).value(int)' reads and 'clear(int)' removes.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::ResultStoreBase'

  #  Qt's '~QtPrivate::ResultStoreBase()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::ResultStoreBase behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate15ResultStoreBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::ResultStoreBase, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  insertIndex = Field()
  resultCount = Field()
  m_filterMode = Field()
  filteredResults = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @insertIndex.GET
  def _getInsertIndex(self) -> int:
    """
    Reads Qt's data member 'int QtPrivate::ResultStoreBase::insertIndex'.
    """
    #  reads the data member int QtPrivate::ResultStoreBase::insertIndex
    return self.uglySide.call(
        'ritual_get_9QtPrivate15ResultStoreBase11insertIndex',
    )

  @resultCount.GET
  def _getResultCount(self) -> int:
    """
    Reads Qt's data member 'int QtPrivate::ResultStoreBase::resultCount'.
    """
    #  reads the data member int QtPrivate::ResultStoreBase::resultCount
    return self.uglySide.call(
        'ritual_get_9QtPrivate15ResultStoreBase11resultCount',
    )

  @m_filterMode.GET
  def _getM_filterMode(self) -> bool:
    """
    Reads Qt's data member 'bool QtPrivate::ResultStoreBase::m_filterMode'.
    """
    #  reads the data member bool QtPrivate::ResultStoreBase::m_filterMode
    return self.uglySide.call(
        'ritual_get_9QtPrivate15ResultStoreBase12m_filterMode',
    )

  @filteredResults.GET
  def _getFilteredResults(self) -> int:
    """
    Reads Qt's data member 'int QtPrivate::ResultStoreBase::filteredResults'.
    """
    #  reads the data member int QtPrivate::ResultStoreBase::filteredResults
    return self.uglySide.call(
        'ritual_get_9QtPrivate15ResultStoreBase15filteredResults',
    )

  def filterMode(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ResultStoreBase::filterMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#filterMode
    """
    #  bool QtPrivate::ResultStoreBase::filterMode() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate15ResultStoreBase10filterModeEv',
    )

  def begin(self) -> QtPrivate.ResultIteratorBase:
    """
    Calls Qt's 'ResultIteratorBase QtPrivate::ResultStoreBase::begin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#begin

    Returns
    -------

    QtPrivate.ResultIteratorBase
      A new cute QtPrivate::ResultIteratorBase around the copy Qt gave back.
      Python owns it.
    """
    #  ResultIteratorBase QtPrivate::ResultStoreBase::begin() const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate15ResultStoreBase5beginEv',
    )
    return QtPrivate.ResultIteratorBase._cuteOwning(address)

  def end(self) -> QtPrivate.ResultIteratorBase:
    """
    Calls Qt's 'ResultIteratorBase QtPrivate::ResultStoreBase::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#end

    Returns
    -------

    QtPrivate.ResultIteratorBase
      A new cute QtPrivate::ResultIteratorBase around the copy Qt gave back.
      Python owns it.
    """
    #  ResultIteratorBase QtPrivate::ResultStoreBase::end() const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate15ResultStoreBase3endEv',
    )
    return QtPrivate.ResultIteratorBase._cuteOwning(address)

  def hasNextResult(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ResultStoreBase::hasNextResult() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#hasNextResult
    """
    #  bool QtPrivate::ResultStoreBase::hasNextResult() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate15ResultStoreBase13hasNextResultEv',
    )

  @overload(int)
  def resultAt(self, index: int) -> QtPrivate.ResultIteratorBase:
    """
    Calls Qt's 'ResultIteratorBase QtPrivate::ResultStoreBase::resultAt(int
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#resultAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QtPrivate.ResultIteratorBase
      A new cute QtPrivate::ResultIteratorBase around the copy Qt gave back.
      Python owns it.
    """
    #  ResultIteratorBase QtPrivate::ResultStoreBase::resultAt(int index)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate15ResultStoreBase8resultAtEi', index,
    )
    return QtPrivate.ResultIteratorBase._cuteOwning(address)

  @overload(int)
  def contains(self, index: int) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ResultStoreBase::contains(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#contains

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QtPrivate::ResultStoreBase::contains(int index) const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate15ResultStoreBase8containsEi', index,
    )

  def count(self) -> int:
    """
    Calls Qt's 'int QtPrivate::ResultStoreBase::count() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#count
    """
    #  int QtPrivate::ResultStoreBase::count() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate15ResultStoreBase5countEv',
    )

  @overload(int)
  def containsValidResultItem(self, index: int) -> bool:
    """
    Calls Qt's 'bool QtPrivate::ResultStoreBase::containsValidResultItem(int
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QtPrivate::ResultStoreBase::containsValidResultItem(int index)
    #      const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate15ResultStoreBase23containsValidResultItemEi',
        index,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @insertIndex.SET
  def _setInsertIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtPrivate::ResultStoreBase::insertIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('insertIndex', value, int)
    #  writes the data member int QtPrivate::ResultStoreBase::insertIndex
    self.uglySide.call(
        'ritual_set_9QtPrivate15ResultStoreBase11insertIndex', value,
    )

  @resultCount.SET
  def _setResultCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtPrivate::ResultStoreBase::resultCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('resultCount', value, int)
    #  writes the data member int QtPrivate::ResultStoreBase::resultCount
    self.uglySide.call(
        'ritual_set_9QtPrivate15ResultStoreBase11resultCount', value,
    )

  @m_filterMode.SET
  def _setM_filterMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtPrivate::ResultStoreBase::m_filterMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_filterMode', value, bool)
    #  writes the data member bool QtPrivate::ResultStoreBase::m_filterMode
    self.uglySide.call(
        'ritual_set_9QtPrivate15ResultStoreBase12m_filterMode', value,
    )

  @filteredResults.SET
  def _setFilteredResults(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QtPrivate::ResultStoreBase::filteredResults'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('filteredResults', value, int)
    #  writes the data member int QtPrivate::ResultStoreBase::filteredResults
    self.uglySide.call(
        'ritual_set_9QtPrivate15ResultStoreBase15filteredResults', value,
    )

  @overload(bool)
  def setFilterMode(self, enable: bool) -> None:
    """
    Calls Qt's 'void QtPrivate::ResultStoreBase::setFilterMode(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#setFilterMode

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QtPrivate::ResultStoreBase::setFilterMode(bool enable)
    self.uglySide.call(
        'ritual_ZN9QtPrivate15ResultStoreBase13setFilterModeEb', enable,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ResultStoreBase:
    """
    Gives a new QtPrivate::ResultStoreBase made by Qt's copy constructor: a
    C++ QtPrivate::ResultStoreBase of its own, which Python owns, holding
    what this one holds.
    """
    return ResultStoreBase(self)

  def __deepcopy__(self, memo: dict) -> ResultStoreBase:
    """As '__copy__': C++ copies a QtPrivate::ResultStoreBase whole."""
    return ResultStoreBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::ResultStoreBase::ResultStoreBase()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#ResultStoreBase
    """
    #  QtPrivate::ResultStoreBase::ResultStoreBase()
    self._noteCreation(ResultStoreBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15ResultStoreBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ResultStoreBase) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::ResultStoreBase::ResultStoreBase(const
    QtPrivate::ResultStoreBase &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#ResultStoreBase

    Parameters
    ----------

    other : ResultStoreBase
      Passed on as a value: Qt reads the C++ QtPrivate::ResultStoreBase,
      which stays Python's own.
    """
    #  QtPrivate::ResultStoreBase::ResultStoreBase(const
    #      QtPrivate::ResultStoreBase &other)
    self._noteCreation(ResultStoreBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15ResultStoreBaseC1ERKS0_',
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

  @overload(int, object)
  def addResult(self, index: int, result: object) -> int:
    """
    Calls Qt's 'int QtPrivate::ResultStoreBase::addResult(int index, const
    void *result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#addResult

    Parameters
    ----------

    index : int
      Passed on as it is.

    result : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  int QtPrivate::ResultStoreBase::addResult(int index, const void
    #      *result)
    result = self._memoryOf(result, None, False)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate15ResultStoreBase9addResultEiPKv',
        index, result[0],
    )

  @overload(int, object, int, int)
  def addResults(
      self,
      index: int,
      results: object,
      vectorSize: int,
      logicalCount: int,
  ) -> int:
    """
    Calls Qt's 'int QtPrivate::ResultStoreBase::addResults(int index, const
    void *results, int vectorSize, int logicalCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#addResults

    Parameters
    ----------

    index : int
      Passed on as it is.

    results : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    vectorSize : int
      Passed on as it is.

    logicalCount : int
      Passed on as it is.
    """
    #  int QtPrivate::ResultStoreBase::addResults(int index, const void
    #      *results, int vectorSize, int logicalCount)
    results = self._memoryOf(results, None, False)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate15ResultStoreBase10addResultsEiPKvii',
        index, results[0], vectorSize, logicalCount,
    )

  @overload(int, WAIT['QtPrivate.ResultItem'])
  def insertResultItem(
      self,
      index: int,
      resultItem: QtPrivate.ResultItem,
  ) -> int:
    """
    Calls Qt's 'int QtPrivate::ResultStoreBase::insertResultItem(int index,
    ResultItem &resultItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#insertResultItem

    Parameters
    ----------

    index : int
      Passed on as it is.

    resultItem : QtPrivate.ResultItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  int QtPrivate::ResultStoreBase::insertResultItem(int index, ResultItem
    #      &resultItem)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate15ResultStoreBase16insertResultItemEiRNS_10Resu'
        'ltItemE',
        index, self._addressOf(resultItem),
    )

  @overload(int, WAIT['QtPrivate.ResultItem'])
  def insertResultItemIfValid(
      self,
      index: int,
      resultItem: QtPrivate.ResultItem,
  ) -> None:
    """
    Calls Qt's 'void QtPrivate::ResultStoreBase::insertResultItemIfValid(int
    index, ResultItem &resultItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    resultItem : QtPrivate.ResultItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtPrivate::ResultStoreBase::insertResultItemIfValid(int index,
    #      ResultItem &resultItem)
    self.uglySide.call(
        'ritual_ZN9QtPrivate15ResultStoreBase23insertResultItemIfValidEiRNS'
        '_10ResultItemE',
        index, self._addressOf(resultItem),
    )

  def syncPendingResults(self) -> None:
    """
    Calls Qt's 'void QtPrivate::ResultStoreBase::syncPendingResults()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#syncPendingResults
    """
    #  void QtPrivate::ResultStoreBase::syncPendingResults()
    self.uglySide.call(
        'ritual_ZN9QtPrivate15ResultStoreBase18syncPendingResultsEv',
    )

  def syncResultCount(self) -> None:
    """
    Calls Qt's 'void QtPrivate::ResultStoreBase::syncResultCount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#syncResultCount
    """
    #  void QtPrivate::ResultStoreBase::syncResultCount()
    self.uglySide.call(
        'ritual_ZN9QtPrivate15ResultStoreBase15syncResultCountEv',
    )

  @overload(int, int)
  def updateInsertIndex(self, index: int, _count: int) -> int:
    """
    Calls Qt's 'int QtPrivate::ResultStoreBase::updateInsertIndex(int index,
    int _count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#updateInsertIndex

    Parameters
    ----------

    index : int
      Passed on as it is.

    _count : int
      Passed on as it is.
    """
    #  int QtPrivate::ResultStoreBase::updateInsertIndex(int index, int
    #      _count)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate15ResultStoreBase17updateInsertIndexEii',
        index, _count,
    )

  @overload(int)
  def addCanceledResult(self, index: int) -> int:
    """
    Calls Qt's 'int QtPrivate::ResultStoreBase::addCanceledResult(int
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-resultstorebase.html#addCanceledResult

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QtPrivate::ResultStoreBase::addCanceledResult(int index)
    return self.uglySide.call(
        'ritual_ZN9QtPrivate15ResultStoreBase17addCanceledResultEi', index,
    )

  @overload(int, int, type)
  def addCanceledResults(self, index: int, _count: int, cls: type) -> int:
    """
    Adds results that were canceled, as Qt's template 'int
    QtPrivate::ResultStoreBase::addCanceledResults<T>(int index, int
    _count)': 'addCanceledResults<QUrl>(i, n)' is 'addCanceledResults(i,
    n, QUrl)'. Written by hand, as Qt's: -1 where a valid result is at
    'index' already; else a new empty 'QList<T>' ('QList[cls]', made by
    its QMetaType) handed to 'addResults', or no list where the store
    filters and results are counted.

    Qt's own words: Qt documents no private class.

    Raises
    ------

    TypeError
      cutienator has no specialization 'QList[cls]'.
    """
    from . import QList, QMetaType
    if self.containsValidResultItem(index):
      return -1
    if self.filterMode() and _count:
      return self.addResults(index, None, 0, _count)
    made = QMetaType.fromType(QList[cls]).create()
    return self.addResults(index, made, 0, _count)

  @overload(type)
  def clear(self, cls: type) -> None:
    """
    Removes every result of the store and its pending results, as Qt's
    template 'void QtPrivate::ResultStoreBase::clear<T>()':
    'clear<QUrl>()' is 'clear(QUrl)'. Written by hand: each result is
    removed as Qt's 'delete' removes a 'T' or a 'QList<T>', by their
    QMetaTypes ('QMetaType.fromType'), by a ritual written by hand.

    Raises
    ------

    TypeError
      The store holds a list of results and cutienator has no
      specialization 'QList[cls]' to remove it by; nothing is removed.
    """
    self._clearBy('ritual_cute_result_store_clear_all',
                  CuteMixin._valueOf(self), cls)

  @overload(object, type)
  def clear(self, store: object, cls: type) -> None:
    """
    Removes every result of a map of results, as Qt's template 'static
    void QtPrivate::ResultStoreBase::clear<T>(QMap<int, ResultItem>
    &store)': the map by its address. Written by hand, as the one taking
    no map.
    """
    self._clearBy('ritual_cute_result_store_clear', store, cls)

  def _clearBy(self, ritualName: str, held: Any, cls: type) -> None:
    """Runs one of the two rituals of 'clear' with the QMetaTypes of T
    and, where cutienator has the specialization, of QList<T>. For a
    QObject class T is 'QObject *', as 'value' reads it and 'moveResult'
    adds it: the address is removed, never the object. Written by
    hand."""
    from . import QList, QMetaType, QObject, QVariant
    if isinstance(cls, type) and issubclass(cls, QObject):
      metaType = QMetaType(QVariant.__qobject_star__)
    else:
      metaType = QMetaType.fromType(cls)
    try:
      listType = QMetaType.fromType(QList[cls])
    except (TypeError, KeyError, NotImplementedError):
      listType = None
    done = Rituals.callFrom(
        'QtCore', ritualName, held, CuteMixin._valueOf(metaType),
        None if listType is None else CuteMixin._valueOf(listType))
    if not done:
      infoSpec = """The store holds a list of results, and cutienator has
      no 'QList[%s]' to remove it by: nothing is removed."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))

  def emplaceResult(self, index: int, *args: Any) -> int:
    """
    Adds at an index a new result made of the arguments given, as Qt's
    template 'int QtPrivate::ResultStoreBase::emplaceResult<T,
    Args...>(int index, Args &&...args)'. The class C++ writes in angle
    brackets comes last, after the arguments the result is made of:
    'emplaceResult<QUrl>(0, text)' is 'emplaceResult(0, text, QUrl)', and
    'emplaceResult<int>(0)' is 'emplaceResult(0, int)'. Written by hand,
    as Qt's: the value is made as C++ makes 'new T(args...)', and
    'moveResult' adds it, which gives -1 where a valid result is at
    'index' already. So 'resultAt(index).value(cls)' reads the result and
    'clear(cls)' removes it.

    Qt's own words: Qt documents no private class.

    How the value is made
    ---------------------

    - A value class of Qt, as QUrl or QVariant: 'cls(*args)', so the
      arguments are those of one of its constructors.
    - bool, int, float, str, bytes, list, dict: without an argument the
      empty one, as 0 and ''; with one, that value as the class, where
      worktoy's 'typeCast' makes it so without loss, as 5 for a float
      and not 2.5 for an int.
    - A QObject class: C++'s 'T' is then the address, 'cls *', and the
      one argument an object of the class: 'emplaceResult(0, timer,
      QTimer)'. A new QObject in the store itself is not made: Qt could
      neither copy it out nor read it.

    Parameters
    ----------

    index : int
      An 'int' of C++: a whole number, -1 for the next index, as Qt
      takes it. A bool or a float is refused, as is a number no 'int' of
      C++ holds, before anything is made.

    *args : Any
      What the result is made of, and after it the class.

    Returns
    -------

    int
      The index the result is at, or -1 where a valid result was at
      'index' already, as Qt says. The value is made either way, where
      C++ makes none for -1.

    Raises
    ------

    TypeException
      'index' is no whole number, as a bool or a float.

    TypeError
      No class comes last, or the arguments make no value of it, or
      'moveResult' has no way to add a value of the class; see there.

    OverflowError
      'index' is a number no 'int' of C++ holds. Or as 'moveResult'
      raises it: a result that is an int no 'int' of C++ holds.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from worktoy.
    from worktoy.utilities import typeCast
    from . import QObject
    #  The index goes to Qt as an 'int' of C++, which would take a bool
    #  or a float as another number, and cut what it cannot hold.
    if isinstance(index, bool) or not isinstance(index, int):
      raise TypeException('index', index, int)
    if not -2 ** 31 <= index < 2 ** 31:
      infoSpec = """The index of a result is an 'int' of C++, which holds
      -2147483648 to 2147483647, not %d."""
      raise OverflowError(' '.join((infoSpec % index).split()))
    if not args or not isinstance(args[-1], type):
      infoSpec = """Qt's 'emplaceResult<T>(index, args...)' is
      'emplaceResult(index, *args, T)' in Python: the class comes last,
      and %s is none."""
      last = repr(args[-1]) if args else 'nothing'
      raise TypeError(' '.join((infoSpec % last).split()))
    given, cls = args[:-1], args[-1]
    if issubclass(cls, QObject):
      if len(given) != 1 or not isinstance(given[0], cls):
        infoSpec = """A QObject is a result by its address, C++'s '%s
        *': 'emplaceResult(index, object, %s)' takes one object of the
        class, not %s."""
        shown = ', '.join(type(each).__name__ for each in given)
        info = infoSpec % (cls.__name__, cls.__name__, shown or 'nothing')
        raise TypeError(' '.join(info.split()))
      made = given[0]
    elif isinstance(getattr(cls, '__qt_class__', None), str):
      made = cls(*given)
    elif not given:
      made = cls()
    elif len(given) == 1:
      made = typeCast(cls, given[0])
      if type(made) is not cls:
        #  A bool for an int stays a bool with 'typeCast', and the store
        #  would keep it as C++'s 'bool'.
        made = cls(made)
    else:
      infoSpec = """A '%s' is made of one value or of none, not of %d
      arguments."""
      info = infoSpec % (cls.__name__, len(given))
      raise TypeError(' '.join(info.split()))
    return self.moveResult(index, made)

  @overload(int, object)
  def moveResult(self, index: int, result: object) -> int:
    """
    Adds a result at an index, as Qt's template 'int
    QtPrivate::ResultStoreBase::moveResult<T>(int index, T &&result)'.
    Written by hand, as Qt's: -1 where a valid result is at 'index'
    already; else a new 'T' made of the value by its QMetaType
    ('QMetaType.create'), handed to 'addResult'. C++ takes 'T' from the
    argument, and so does Python: it is the class of the value given, so
    'moveResult(0, 5)' is 'moveResult<int>(0, 5)'. The store keeps no
    type beside a result, so the class says the type the same way where
    the result is read and removed: what 'moveResult(0, value)' adds,
    'resultAt(0).value(type(value))' reads and 'clear(type(value))'
    removes. Where C++ moves the value into the store, Python hands the
    store a copy and keeps its own.

    Qt's own words: Qt documents no private class.

    What the result is taken as
    ---------------------------

    The type 'QMetaType.fromType' gives for its class:

    - bool, int, float, str, bytes: 'bool', 'int', 'double', 'QString',
      'QByteArray'. An int is C++'s 'int' whatever its size, so one that
      no 'int' holds is refused.
    - A list and a dict with text keys: 'QVariantList' and 'QVariantMap',
      a list of text alone too; a QStringList says 'QStringList'.
    - A value of a class of Qt, a QVariant too: its class.
    - A QObject: 'QObject *', the address of the object, as
      'resultAt(0).value(cls)' reads it for a QObject class.

    Parameters
    ----------

    index : int
      Passed on as it is.

    result : object
      The result.

    Raises
    ------

    TypeError
      Qt has no QMetaType for the class of the result, or no QVariant of
      the result: so for None, a tuple, a member of an enum and one of
      cutienator's sized numbers, which 'value' and 'clear' could not
      name either. Or Qt cannot copy a value of its class, and Python has
      no way to move one.

    OverflowError
      The result is an int that no 'int' of C++ holds, or holds, in a
      list or a dict, an int that no 'qlonglong' holds.
    """
    from . import QMetaType, QObject, QVariant
    qtClass = getattr(type(result), '__qt_class__', None)
    if isinstance(result, QObject):
      held = QVariant.fromValue(result)
      target, place = held.metaType(), held.constData()
    elif isinstance(qtClass, str):
      #  A value of a class of Qt is copied from where it is.
      held = result
      target = QMetaType.fromType(type(result))
      place = result._addressAs(qtClass)
    else:
      target = QMetaType.fromType(type(result))
      if type(result) is int and not -2 ** 31 <= result < 2 ** 31:
        infoSpec = """A result that is an int is stored as an 'int' of
        C++, which holds -2147483648 to 2147483647, not %d."""
        raise OverflowError(' '.join((infoSpec % result).split()))
      ResultStoreBase._refuseWide(result)
      #  The QVariant is held until Qt has copied what is in it. A list
      #  of text alone comes as a 'QStringList', and is made the
      #  'QVariantList' a list is read as.
      held = QVariant.fromValue(result)
      if held.typeId() != target.id() and not held.convert(target):
        infoSpec = """Qt cannot make a '%s' of the '%s' given."""
        info = infoSpec % (target.name(), type(result).__name__)
        raise TypeError(' '.join(info.split()))
      place = held.constData()
    if self.containsValidResultItem(index):
      return -1
    made = target.create(place)
    if made is None:
      infoSpec = """Qt cannot copy a '%s', and Python has no way to move
      one into the store."""
      info = infoSpec % type(result).__name__
      raise TypeError(' '.join(info.split()))
    return self.addResult(index, made)

  @staticmethod
  def _refuseWide(value: Any) -> None:
    """Refuses an int that no 'qlonglong' holds, the value itself or one
    in a list, a tuple or a dict in it: 'QVariant.fromValue' takes such
    an int as another number. Written by hand, for 'moveResult'.

    Raises
    ------

    OverflowError
      There is such an int."""
    from ..cute import CuteNumber, qint64
    if isinstance(value, dict):
      value = [*value.values()]
    if isinstance(value, (list, tuple)):
      for each in value:
        ResultStoreBase._refuseWide(each)
    elif isinstance(value, int) and not isinstance(
        value, (bool, CuteNumber)):
      qint64(value)
