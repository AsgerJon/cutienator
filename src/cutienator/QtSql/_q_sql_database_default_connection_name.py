"""
QSqlDatabaseDefaultConnectionName binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSql/qsqldatabase.h, Qt 6.12.0. Changes made here are lost, save
#  'defaultConnection', written by hand on 2026-12-17 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSqlDatabaseDefaultConnectionName(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSqlDatabaseDefaultConnectionName: a plain Python
  object standing in front of one C++ QSqlDatabaseDefaultConnectionName.

  C++ hands a QSqlDatabaseDefaultConnectionName around as a copy, so every
  C++ QSqlDatabaseDefaultConnectionName behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QSqlDatabaseDefaultConnectionName that has a ritual
  and that Python can call so far, 1 name in all: 'defaultConnectionName'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QSqlDatabaseDefaultConnectionName::~QSqlDatabaseDefaultConnectionName(
    )': the destructor: Python removes its C++
    QSqlDatabaseDefaultConnectionName by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSqlDatabaseDefaultConnectionName is created by
    'QSqlDatabaseDefaultConnectionName(...)' at once where it is handed a
    cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSqlDatabaseDefaultConnectionName back gives a copy
    the ritual made for Python, in a new cute
    QSqlDatabaseDefaultConnectionName.
  """

  #  The name a connection has where a program gives it none: 'static
  #  constexpr const char defaultConnection[]'.
  defaultConnection = 'qt_sql_default_connection'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def defaultConnectionName() -> str:
    """
    Calls Qt's 'QString
    QSqlDatabaseDefaultConnectionName::defaultConnectionName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqldatabasedefaultconnectionname.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlDatabaseDefaultConnectionName::defaultConnectionName()
    return Rituals.callFrom(
        'QtSql',
        'ritual_ZN33QSqlDatabaseDefaultConnectionName21defaultConnectionNam'
        'eEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSqlDatabaseDefaultConnectionName'

  #  Qt's '~QSqlDatabaseDefaultConnectionName()'. Naming it makes this a
  #  value class: Python owns every C++ QSqlDatabaseDefaultConnectionName
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QSqlDatabaseDefaultConnectionNameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSqlDatabaseDefaultConnectionName:
    """
    Gives a new QSqlDatabaseDefaultConnectionName made by Qt's copy
    constructor: a C++ QSqlDatabaseDefaultConnectionName of its own, which
    Python owns, holding what this one holds.
    """
    return QSqlDatabaseDefaultConnectionName(self)

  def __deepcopy__(self, memo: dict) -> QSqlDatabaseDefaultConnectionName:
    """As '__copy__': C++ copies a QSqlDatabaseDefaultConnectionName whole."""
    return QSqlDatabaseDefaultConnectionName(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSqlDatabaseDefaultConnectionName::QSqlDatabaseDefaultConnectionName()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqldatabasedefaultconnectionname.html
    """
    #  QSqlDatabaseDefaultConnectionName::QSqlDatabaseDefaultConnectionName()
    self._noteCreation(
        QSqlDatabaseDefaultConnectionName, lambda: Rituals.callFrom(
            'QtSql', 'ritual_ZN33QSqlDatabaseDefaultConnectionNameC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSqlDatabaseDefaultConnectionName) -> None:
    """
    Calls Qt's
    'QSqlDatabaseDefaultConnectionName::QSqlDatabaseDefaultConnectionName(
    const QSqlDatabaseDefaultConnectionName &other)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqldatabasedefaultconnectionname.html

    Parameters
    ----------

    other : QSqlDatabaseDefaultConnectionName
      Passed on as a value: Qt reads the C++
      QSqlDatabaseDefaultConnectionName, which stays Python's own.
    """
    #  QSqlDatabaseDefaultConnectionName::
    #      QSqlDatabaseDefaultConnectionName(const
    #      QSqlDatabaseDefaultConnectionName &other)
    self._noteCreation(
        QSqlDatabaseDefaultConnectionName, lambda: Rituals.callFrom(
            'QtSql', 'ritual_ZN33QSqlDatabaseDefaultConnectionNameC1ERKS_',
            self._valueOf(other),
        ))
    self._getUglySide()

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
