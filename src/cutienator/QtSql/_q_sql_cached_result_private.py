"""
QSqlCachedResultPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSql/6.12.0/QtSql/private/qsqlcachedresult_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSqlCachedResultPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QSqlResultPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSqlCachedResult


class QSqlCachedResultPrivate(QSqlResultPrivate):
  """
  The cute side of Qt's QSqlCachedResultPrivate: a plain Python object
  standing in front of one C++ QSqlCachedResultPrivate.

  It is built on the cute 'QSqlResultPrivate', as Qt's
  QSqlCachedResultPrivate is built on Qt's QSqlResultPrivate, and has
  everything that class has.

  C++ hands a QSqlCachedResultPrivate around as a copy, so every C++
  QSqlCachedResultPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSqlCachedResultPrivate that has a ritual and that
  Python can call so far, 7 names in all: 'q_func', 'canSeek', 'cacheCount',
  'init', 'cleanup', 'nextIndex', 'revertLast'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QSqlCachedResultPrivate
  that Python can read are attributes, 4 in all: 'cache', 'rowCacheEnd',
  'colCount', 'atEnd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSqlCachedResult *QSqlCachedResultPrivate::q_func() const':
    takes in Python what 'QSqlCachedResult
    *QSqlCachedResultPrivate::q_func()' takes.
  - Qt's 'QSqlCachedResultPrivate::~QSqlCachedResultPrivate()': the
    destructor: Python removes its C++ QSqlCachedResultPrivate by it, and has
    no other use for it.

  What has no ritual
  ------------------

  1 of the 11 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QSqlCachedResultPrivate is created at the first use, not by
    'QSqlCachedResultPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSqlCachedResultPrivate back gives a copy the ritual
    made for Python, in a new cute QSqlCachedResultPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSqlCachedResultPrivate'

  #  A C++ QSqlCachedResultPrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSqlCachedResultPrivate'

  #  Qt's '~QSqlCachedResultPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QSqlCachedResultPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QSqlCachedResultPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSqlCachedResultPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  cache = Field()
  rowCacheEnd = Field()
  colCount = Field()
  atEnd = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cache.GET
  def _getCache(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QSqlCachedResult::ValueCache
    QSqlCachedResultPrivate::cache' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSqlCachedResultPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSqlCachedResult::ValueCache
    #      QSqlCachedResultPrivate::cache
    address = self.uglySide.call(
        'ritual_get_23QSqlCachedResultPrivate5cache',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  @rowCacheEnd.GET
  def _getRowCacheEnd(self) -> int:
    """
    Reads Qt's data member 'int QSqlCachedResultPrivate::rowCacheEnd'.
    """
    #  reads the data member int QSqlCachedResultPrivate::rowCacheEnd
    return self.uglySide.call(
        'ritual_get_23QSqlCachedResultPrivate11rowCacheEnd',
    )

  @colCount.GET
  def _getColCount(self) -> int:
    """
    Reads Qt's data member 'int QSqlCachedResultPrivate::colCount'.
    """
    #  reads the data member int QSqlCachedResultPrivate::colCount
    return self.uglySide.call(
        'ritual_get_23QSqlCachedResultPrivate8colCount',
    )

  @atEnd.GET
  def _getAtEnd(self) -> bool:
    """
    Reads Qt's data member 'bool QSqlCachedResultPrivate::atEnd'.
    """
    #  reads the data member bool QSqlCachedResultPrivate::atEnd
    return self.uglySide.call('ritual_get_23QSqlCachedResultPrivate5atEnd')

  @overload(int)
  def canSeek(self, i: int) -> bool:
    """
    Calls Qt's 'bool QSqlCachedResultPrivate::canSeek(int i) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlcachedresultprivate.html#canSeek

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  bool QSqlCachedResultPrivate::canSeek(int i) const
    return self.uglySide.call(
        'ritual_ZNK23QSqlCachedResultPrivate7canSeekEi', i,
    )

  def cacheCount(self) -> int:
    """
    Calls Qt's 'int QSqlCachedResultPrivate::cacheCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlcachedresultprivate.html#cacheCount
    """
    #  int QSqlCachedResultPrivate::cacheCount() const
    return self.uglySide.call(
        'ritual_ZNK23QSqlCachedResultPrivate10cacheCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cache.SET
  def _setCache(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QSqlCachedResult::ValueCache
    QSqlCachedResultPrivate::cache'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('cache', value, QList[QVariant])
    #  writes the data member QSqlCachedResult::ValueCache
    #      QSqlCachedResultPrivate::cache
    self.uglySide.call(
        'ritual_set_23QSqlCachedResultPrivate5cache', self._valueOf(value),
    )

  @rowCacheEnd.SET
  def _setRowCacheEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSqlCachedResultPrivate::rowCacheEnd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rowCacheEnd', value, int)
    #  writes the data member int QSqlCachedResultPrivate::rowCacheEnd
    self.uglySide.call(
        'ritual_set_23QSqlCachedResultPrivate11rowCacheEnd', value,
    )

  @colCount.SET
  def _setColCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSqlCachedResultPrivate::colCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('colCount', value, int)
    #  writes the data member int QSqlCachedResultPrivate::colCount
    self.uglySide.call(
        'ritual_set_23QSqlCachedResultPrivate8colCount', value,
    )

  @atEnd.SET
  def _setAtEnd(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSqlCachedResultPrivate::atEnd'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('atEnd', value, bool)
    #  writes the data member bool QSqlCachedResultPrivate::atEnd
    self.uglySide.call('ritual_set_23QSqlCachedResultPrivate5atEnd', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSqlCachedResultPrivate:
    """
    Gives a new QSqlCachedResultPrivate made by Qt's copy constructor: a C++
    QSqlCachedResultPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QSqlCachedResultPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSqlCachedResultPrivate:
    """As '__copy__': C++ copies a QSqlCachedResultPrivate whole."""
    return QSqlCachedResultPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSqlCachedResultPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSqlCachedResultPrivate::QSqlCachedResultPrivate(const
    QSqlCachedResultPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlcachedresultprivate.html

    Parameters
    ----------

    other : QSqlCachedResultPrivate
      Passed on as a value: Qt reads the C++ QSqlCachedResultPrivate, which
      stays Python's own.
    """
    #  QSqlCachedResultPrivate::QSqlCachedResultPrivate(const
    #      QSqlCachedResultPrivate &other)
    self._noteCreation(QSqlCachedResultPrivate, lambda: Rituals.call(
        'ritual_ZN23QSqlCachedResultPrivateC1ERKS_', self._valueOf(other),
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

  def q_func(self) -> Optional[QSqlCachedResult]:
    """
    Calls Qt's 'QSqlCachedResult *QSqlCachedResultPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlcachedresultprivate.html#q_func

    Returns
    -------

    Optional[QSqlCachedResult]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSqlCachedResult *QSqlCachedResultPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QSqlCachedResultPrivate6q_funcEv',
    )
    from . import QSqlCachedResult
    return QSqlCachedResult._cuteAt(address)

  @overload(int, bool)
  def init(self, count: int, fo: bool) -> None:
    """
    Calls Qt's 'void QSqlCachedResultPrivate::init(int count, bool fo)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlcachedresultprivate.html#init

    Parameters
    ----------

    count : int
      Passed on as it is.

    fo : bool
      Passed on as it is.
    """
    #  void QSqlCachedResultPrivate::init(int count, bool fo)
    self.uglySide.call(
        'ritual_ZN23QSqlCachedResultPrivate4initEib', count, fo,
    )

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QSqlCachedResultPrivate::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlcachedresultprivate.html#cleanup
    """
    #  void QSqlCachedResultPrivate::cleanup()
    self.uglySide.call('ritual_ZN23QSqlCachedResultPrivate7cleanupEv')

  def nextIndex(self) -> int:
    """
    Calls Qt's 'int QSqlCachedResultPrivate::nextIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlcachedresultprivate.html#nextIndex
    """
    #  int QSqlCachedResultPrivate::nextIndex()
    return self.uglySide.call(
        'ritual_ZN23QSqlCachedResultPrivate9nextIndexEv',
    )

  def revertLast(self) -> None:
    """
    Calls Qt's 'void QSqlCachedResultPrivate::revertLast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlcachedresultprivate.html#revertLast
    """
    #  void QSqlCachedResultPrivate::revertLast()
    self.uglySide.call('ritual_ZN23QSqlCachedResultPrivate10revertLastEv')
