"""
QtPrivate::ResultStoreBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qresultstore.h, Qt 6.12.0. Changes made here are lost.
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
  from typing import Never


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
  - Each name of Qt's QtPrivate::ResultStoreBase that has no cute function
    yet, 'addCanceledResults', 'clear', 'emplaceResult', 'moveResult', holds
    a function that raises 'NotImplementedError', and its docstring says why.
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

  @staticmethod
  def addCanceledResults(*__, **_) -> Never:
    """
    Qt's 'QtPrivate::ResultStoreBase::addCanceledResults': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QtPrivate.ResultStoreBase.addCanceledResults' has no cute "
        "function yet. Qt's "
        "'QtPrivate::ResultStoreBase::addCanceledResults': a template: a "
        "pattern and no single function.")

  @staticmethod
  def clear(*__, **_) -> Never:
    """
    Qt's 'QtPrivate::ResultStoreBase::clear': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QtPrivate.ResultStoreBase.clear' has no cute function yet. Qt's "
        "'QtPrivate::ResultStoreBase::clear': a template: a pattern and no "
        "single function.")

  @staticmethod
  def emplaceResult(*__, **_) -> Never:
    """
    Qt's 'QtPrivate::ResultStoreBase::emplaceResult': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QtPrivate.ResultStoreBase.emplaceResult' has no cute function "
        "yet. Qt's 'QtPrivate::ResultStoreBase::emplaceResult': a template: "
        "a pattern and no single function.")

  @staticmethod
  def moveResult(*__, **_) -> Never:
    """
    Qt's 'QtPrivate::ResultStoreBase::moveResult': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'QtPrivate.ResultStoreBase.moveResult' has no cute function yet. "
        "Qt's 'QtPrivate::ResultStoreBase::moveResult': a template: a "
        "pattern and no single function.")
