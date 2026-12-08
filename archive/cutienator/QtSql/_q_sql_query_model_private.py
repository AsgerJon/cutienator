"""
QSqlQueryModelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSql/6.12.0/QtSql/private/qsqlquerymodel_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSqlQueryModelPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QAbstractItemModelPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSqlQueryModel


class QSqlQueryModelPrivate(QAbstractItemModelPrivate):
  """
  The cute side of Qt's QSqlQueryModelPrivate: a plain Python object standing
  in front of one C++ QSqlQueryModelPrivate.

  It is built on the cute 'QAbstractItemModelPrivate', as Qt's
  QSqlQueryModelPrivate is built on Qt's QAbstractItemModelPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSqlQueryModelPrivate that has a ritual and that
  Python can call so far, 4 names in all: 'q_func', 'prefetch',
  'initColOffsets', 'columnInQuery'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QSqlQueryModelPrivate that Python
  can read are attributes, 6 in all: 'query', 'error', 'bottom', 'rec',
  'atEnd', 'nestedResetLevel'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSqlQueryModel *QSqlQueryModelPrivate::q_func() const': takes
    in Python what 'QSqlQueryModel *QSqlQueryModelPrivate::q_func()' takes.
  - Qt's 'QSqlQueryModelPrivate::~QSqlQueryModelPrivate()': the destructor:
    Python never removes a C++ QSqlQueryModelPrivate.

  What to expect
  --------------

  - The C++ QSqlQueryModelPrivate is created at the first use, not by
    'QSqlQueryModelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSqlQueryModelPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSqlQueryModelPrivate'

  #  A C++ QSqlQueryModelPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSqlQueryModelPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSqlQueryModelPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  query = Field()
  error = Field()
  bottom = Field()
  rec = Field()
  atEnd = Field()
  nestedResetLevel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @query.GET
  def _getQuery(self) -> QSqlQuery:
    """
    Reads Qt's data member 'QSqlQuery QSqlQueryModelPrivate::query' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSqlQueryModelPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSqlQuery QSqlQueryModelPrivate::query
    address = self.uglySide.call('ritual_get_21QSqlQueryModelPrivate5query')
    from . import QSqlQuery
    return QSqlQuery._cuteInside(address, self)

  @error.GET
  def _getError(self) -> QSqlError:
    """
    Reads Qt's data member 'QSqlError QSqlQueryModelPrivate::error' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSqlQueryModelPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSqlError QSqlQueryModelPrivate::error
    address = self.uglySide.call('ritual_get_21QSqlQueryModelPrivate5error')
    from . import QSqlError
    return QSqlError._cuteInside(address, self)

  @bottom.GET
  def _getBottom(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex QSqlQueryModelPrivate::bottom' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSqlQueryModelPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QModelIndex QSqlQueryModelPrivate::bottom
    address = self.uglySide.call('ritual_get_21QSqlQueryModelPrivate6bottom')
    from ..QtCore import QModelIndex
    return QModelIndex._cuteInside(address, self)

  @rec.GET
  def _getRec(self) -> QSqlRecord:
    """
    Reads Qt's data member 'QSqlRecord QSqlQueryModelPrivate::rec' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSqlQueryModelPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSqlRecord QSqlQueryModelPrivate::rec
    address = self.uglySide.call('ritual_get_21QSqlQueryModelPrivate3rec')
    from . import QSqlRecord
    return QSqlRecord._cuteInside(address, self)

  @atEnd.GET
  def _getAtEnd(self) -> int:
    """
    Reads Qt's data member 'uint QSqlQueryModelPrivate::atEnd'.
    """
    #  reads the data member uint QSqlQueryModelPrivate::atEnd
    return self.uglySide.call('ritual_get_21QSqlQueryModelPrivate5atEnd')

  @nestedResetLevel.GET
  def _getNestedResetLevel(self) -> int:
    """
    Reads Qt's data member 'int QSqlQueryModelPrivate::nestedResetLevel'.
    """
    #  reads the data member int QSqlQueryModelPrivate::nestedResetLevel
    return self.uglySide.call(
        'ritual_get_21QSqlQueryModelPrivate16nestedResetLevel',
    )

  @overload(int)
  def columnInQuery(self, modelColumn: int) -> int:
    """
    Calls Qt's 'int QSqlQueryModelPrivate::columnInQuery(int modelColumn)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlquerymodelprivate.html#columnInQuery

    Parameters
    ----------

    modelColumn : int
      Passed on as it is.
    """
    #  int QSqlQueryModelPrivate::columnInQuery(int modelColumn) const
    return self.uglySide.call(
        'ritual_ZNK21QSqlQueryModelPrivate13columnInQueryEi', modelColumn,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @query.SET
  def _setQuery(self, value: QSqlQuery) -> None:
    """
    Writes Qt's data member 'QSqlQuery QSqlQueryModelPrivate::query'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSqlQuery
    if not isinstance(value, QSqlQuery):
      raise TypeException('query', value, QSqlQuery)
    #  writes the data member QSqlQuery QSqlQueryModelPrivate::query
    self.uglySide.call(
        'ritual_set_21QSqlQueryModelPrivate5query', self._valueOf(value),
    )

  @error.SET
  def _setError(self, value: QSqlError) -> None:
    """
    Writes Qt's data member 'QSqlError QSqlQueryModelPrivate::error'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSqlError
    if not isinstance(value, QSqlError):
      raise TypeException('error', value, QSqlError)
    #  writes the data member QSqlError QSqlQueryModelPrivate::error
    self.uglySide.call(
        'ritual_set_21QSqlQueryModelPrivate5error', self._valueOf(value),
    )

  @bottom.SET
  def _setBottom(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex QSqlQueryModelPrivate::bottom'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('bottom', value, QModelIndex)
    #  writes the data member QModelIndex QSqlQueryModelPrivate::bottom
    self.uglySide.call(
        'ritual_set_21QSqlQueryModelPrivate6bottom', self._valueOf(value),
    )

  @rec.SET
  def _setRec(self, value: QSqlRecord) -> None:
    """
    Writes Qt's data member 'QSqlRecord QSqlQueryModelPrivate::rec'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSqlRecord
    if not isinstance(value, QSqlRecord):
      raise TypeException('rec', value, QSqlRecord)
    #  writes the data member QSqlRecord QSqlQueryModelPrivate::rec
    self.uglySide.call(
        'ritual_set_21QSqlQueryModelPrivate3rec', self._valueOf(value),
    )

  @atEnd.SET
  def _setAtEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSqlQueryModelPrivate::atEnd'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('atEnd', value, int)
    #  writes the data member uint QSqlQueryModelPrivate::atEnd
    self.uglySide.call('ritual_set_21QSqlQueryModelPrivate5atEnd', value)

  @nestedResetLevel.SET
  def _setNestedResetLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSqlQueryModelPrivate::nestedResetLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nestedResetLevel', value, int)
    #  writes the data member int QSqlQueryModelPrivate::nestedResetLevel
    self.uglySide.call(
        'ritual_set_21QSqlQueryModelPrivate16nestedResetLevel', value,
    )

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
    Notes what was given, for Qt's
    'QSqlQueryModelPrivate::QSqlQueryModelPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlquerymodelprivate.html#QSqlQueryModelPrivate
    """
    #  QSqlQueryModelPrivate::QSqlQueryModelPrivate()
    self._noteCreation(QSqlQueryModelPrivate, lambda: Rituals.callFrom(
        'QtSql', 'ritual_ZN21QSqlQueryModelPrivateC1Ev',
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

  def q_func(self) -> Optional[QSqlQueryModel]:
    """
    Calls Qt's 'QSqlQueryModel *QSqlQueryModelPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlquerymodelprivate.html#q_func

    Returns
    -------

    Optional[QSqlQueryModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSqlQueryModel *QSqlQueryModelPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QSqlQueryModelPrivate6q_funcEv')
    from . import QSqlQueryModel
    return QSqlQueryModel._cuteAt(address)

  @overload(int)
  def prefetch(self, limit: int) -> None:
    """
    Calls Qt's 'void QSqlQueryModelPrivate::prefetch(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlquerymodelprivate.html#prefetch

    Parameters
    ----------

    limit : int
      Passed on as it is.
    """
    #  void QSqlQueryModelPrivate::prefetch(int a0)
    self.uglySide.call('ritual_ZN21QSqlQueryModelPrivate8prefetchEi', limit)

  @overload(int)
  def initColOffsets(self, size: int) -> None:
    """
    Calls Qt's 'void QSqlQueryModelPrivate::initColOffsets(int size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlquerymodelprivate.html#initColOffsets

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QSqlQueryModelPrivate::initColOffsets(int size)
    self.uglySide.call(
        'ritual_ZN21QSqlQueryModelPrivate14initColOffsetsEi', size,
    )
