"""
QSqlRelation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSql/qsqlrelationaltablemodel.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSqlRelation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSqlRelation: a plain Python object standing in front
  of one C++ QSqlRelation.

  C++ hands a QSqlRelation around as a copy, so every C++ QSqlRelation behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSqlRelation that has a ritual and that Python can
  call so far, 5 names in all: 'swap', 'tableName', 'indexColumn',
  'displayColumn', 'isValid'. It can be made from Python, in 3 ways; see
  '__init__'. The data members of Qt's QSqlRelation that Python can read are
  attributes, 3 in all: 'tName', 'iColumn', 'dColumn'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSqlRelation::~QSqlRelation()': the destructor: Python removes its
    C++ QSqlRelation by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSqlRelation is created at the first use, not by
    'QSqlRelation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSqlRelation back gives a copy the ritual made for
    Python, in a new cute QSqlRelation.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSqlRelation'

  #  Qt's '~QSqlRelation()'. Naming it makes this a value class: Python owns
  #  every C++ QSqlRelation behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QSqlRelationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSqlRelation, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  tName = Field()
  iColumn = Field()
  dColumn = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tName.GET
  def _getTName(self) -> str:
    """
    Reads Qt's data member 'QString QSqlRelation::tName'.
    """
    #  reads the data member QString QSqlRelation::tName
    return self.uglySide.call('ritual_get_12QSqlRelation5tName')

  @iColumn.GET
  def _getIColumn(self) -> str:
    """
    Reads Qt's data member 'QString QSqlRelation::iColumn'.
    """
    #  reads the data member QString QSqlRelation::iColumn
    return self.uglySide.call('ritual_get_12QSqlRelation7iColumn')

  @dColumn.GET
  def _getDColumn(self) -> str:
    """
    Reads Qt's data member 'QString QSqlRelation::dColumn'.
    """
    #  reads the data member QString QSqlRelation::dColumn
    return self.uglySide.call('ritual_get_12QSqlRelation7dColumn')

  def tableName(self) -> str:
    """
    Calls Qt's 'QString QSqlRelation::tableName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlrelation.html#tableName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlRelation::tableName() const
    return self.uglySide.call('ritual_ZNK12QSqlRelation9tableNameEv')

  def indexColumn(self) -> str:
    """
    Calls Qt's 'QString QSqlRelation::indexColumn() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlrelation.html#indexColumn

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlRelation::indexColumn() const
    return self.uglySide.call('ritual_ZNK12QSqlRelation11indexColumnEv')

  def displayColumn(self) -> str:
    """
    Calls Qt's 'QString QSqlRelation::displayColumn() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlrelation.html#displayColumn

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlRelation::displayColumn() const
    return self.uglySide.call('ritual_ZNK12QSqlRelation13displayColumnEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSqlRelation::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlrelation.html#isValid
    """
    #  bool QSqlRelation::isValid() const
    return self.uglySide.call('ritual_ZNK12QSqlRelation7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tName.SET
  def _setTName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlRelation::tName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('tName', value, str)
    #  writes the data member QString QSqlRelation::tName
    self.uglySide.call('ritual_set_12QSqlRelation5tName', value)

  @iColumn.SET
  def _setIColumn(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlRelation::iColumn'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('iColumn', value, str)
    #  writes the data member QString QSqlRelation::iColumn
    self.uglySide.call('ritual_set_12QSqlRelation7iColumn', value)

  @dColumn.SET
  def _setDColumn(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlRelation::dColumn'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('dColumn', value, str)
    #  writes the data member QString QSqlRelation::dColumn
    self.uglySide.call('ritual_set_12QSqlRelation7dColumn', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSqlRelation:
    """
    Gives a new QSqlRelation made by Qt's copy constructor: a C++
    QSqlRelation of its own, which Python owns, holding what this one holds.
    """
    return QSqlRelation(self)

  def __deepcopy__(self, memo: dict) -> QSqlRelation:
    """As '__copy__': C++ copies a QSqlRelation whole."""
    return QSqlRelation(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSqlRelation::QSqlRelation()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsqlrelation.html#QSqlRelation
    """
    #  QSqlRelation::QSqlRelation()
    self._noteCreation(QSqlRelation, lambda: Rituals.callFrom(
        'QtSql', 'ritual_ZN12QSqlRelationC1Ev',
    ))

  @overload(str, str, str)
  def __init__(
      self,
      aTableName: str,
      indexCol: str,
      displayCol: str,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSqlRelation::QSqlRelation(const QString
    &aTableName, const QString &indexCol, const QString &displayCol)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsqlrelation.html#QSqlRelation

    Parameters
    ----------

    aTableName : str
      Passed on as it is: a QString is made of it for the call.

    indexCol : str
      Passed on as it is: a QString is made of it for the call.

    displayCol : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QSqlRelation::QSqlRelation(const QString &aTableName, const QString
    #      &indexCol, const QString &displayCol)
    self._noteCreation(QSqlRelation, lambda: Rituals.callFrom(
        'QtSql', 'ritual_ZN12QSqlRelationC1ERK7QStringS2_S2_',
        aTableName, indexCol, displayCol,
    ))

  @overload(THIS)
  def __init__(self, other: QSqlRelation) -> None:
    """
    Notes what was given, for Qt's 'QSqlRelation::QSqlRelation(const
    QSqlRelation &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsqlrelation.html#QSqlRelation

    Parameters
    ----------

    other : QSqlRelation
      Passed on as a value: Qt reads the C++ QSqlRelation, which stays
      Python's own.
    """
    #  QSqlRelation::QSqlRelation(const QSqlRelation &other)
    self._noteCreation(QSqlRelation, lambda: Rituals.callFrom(
        'QtSql', 'ritual_ZN12QSqlRelationC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QSqlRelation) -> None:
    """
    Calls Qt's 'void QSqlRelation::swap(QSqlRelation &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlrelation.html#swap

    Parameters
    ----------

    other : QSqlRelation
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSqlRelation::swap(QSqlRelation &other)
    self.uglySide.call(
        'ritual_ZN12QSqlRelation4swapERS_', self._addressOf(other),
    )
