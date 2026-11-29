"""
QSqlDriverPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSql/6.12.0/QtSql/private/qsqldriver_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSqlDriverPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QSqlDriver

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSqlDriverPrivate(QObjectPrivate):
  """
  The cute side of Qt's QSqlDriverPrivate: a plain Python object standing in
  front of one C++ QSqlDriverPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QSqlDriverPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSqlDriverPrivate that has a ritual and that Python
  can call so far, 1 name in all: 'q_func'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSqlDriver *QSqlDriverPrivate::q_func() const': takes in
    Python what 'QSqlDriver *QSqlDriverPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QSqlDriverPrivate is created at the first use, not by
    'QSqlDriverPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSqlDriverPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSqlDriverPrivate'

  #  What C++ makes a QSqlDriverPrivate of, unasked, where a
  #  QSqlDriverPrivate is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QSqlDriverPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSqlDriver.DbmsType',)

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QSqlDriver.DbmsType)
  def __init__(
      self,
      type: QSqlDriver.DbmsType = QSqlDriver.DbmsType.UnknownDbms,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSqlDriverPrivate::QSqlDriverPrivate(QSqlDriver::DbmsType type)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqldriverprivate.html#QSqlDriverPrivate

    Parameters
    ----------

    type : QSqlDriver.DbmsType
      Passed on as its number. May be left out, as in Qt: it is then
      QSqlDriver.DbmsType.UnknownDbms.
    """
    #  QSqlDriverPrivate::QSqlDriverPrivate(QSqlDriver::DbmsType type)
    self._noteCreation(QSqlDriverPrivate, lambda: Rituals.call(
        'ritual_ZN17QSqlDriverPrivateC1EN10QSqlDriver8DbmsTypeE', type.value,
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

  def q_func(self) -> Optional[QSqlDriver]:
    """
    Calls Qt's 'QSqlDriver *QSqlDriverPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqldriverprivate.html#q_func

    Returns
    -------

    Optional[QSqlDriver]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSqlDriver *QSqlDriverPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QSqlDriverPrivate6q_funcEv')
    return QSqlDriver._cuteAt(address)
