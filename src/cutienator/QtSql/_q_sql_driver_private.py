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
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QSql, QSqlDriver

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
  way; see '__init__'. The data members of Qt's QSqlDriverPrivate that Python
  can read are attributes, 6 in all: 'connectionName', 'error',
  'precisionPolicy', 'dbmsType', 'isOpen', 'isOpenError'; see the section
  'NAMESPACE'.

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

  #  A C++ QSqlDriverPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSqlDriverPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSqlDriverPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  connectionName = Field()
  error = Field()
  precisionPolicy = Field()
  dbmsType = Field()
  isOpen = Field()
  isOpenError = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @connectionName.GET
  def _getConnectionName(self) -> str:
    """
    Reads Qt's data member 'QString QSqlDriverPrivate::connectionName'.
    """
    #  reads the data member QString QSqlDriverPrivate::connectionName
    return self.uglySide.call(
        'ritual_get_17QSqlDriverPrivate14connectionName',
    )

  @error.GET
  def _getError(self) -> QSqlError:
    """
    Reads Qt's data member 'QSqlError QSqlDriverPrivate::error' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSqlDriverPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSqlError QSqlDriverPrivate::error
    address = self.uglySide.call('ritual_get_17QSqlDriverPrivate5error')
    from . import QSqlError
    return QSqlError._cuteInside(address, self)

  @precisionPolicy.GET
  def _getPrecisionPolicy(self) -> QSql.NumericalPrecisionPolicy:
    """
    Reads Qt's data member 'QSql::NumericalPrecisionPolicy
    QSqlDriverPrivate::precisionPolicy'.
    """
    #  reads the data member QSql::NumericalPrecisionPolicy
    #      QSqlDriverPrivate::precisionPolicy
    return QSql.NumericalPrecisionPolicy(self.uglySide.call(
        'ritual_get_17QSqlDriverPrivate15precisionPolicy',
    ))

  @dbmsType.GET
  def _getDbmsType(self) -> QSqlDriver.DbmsType:
    """
    Reads Qt's data member 'QSqlDriver::DbmsType
    QSqlDriverPrivate::dbmsType'.
    """
    #  reads the data member QSqlDriver::DbmsType QSqlDriverPrivate::dbmsType
    return QSqlDriver.DbmsType(self.uglySide.call(
        'ritual_get_17QSqlDriverPrivate8dbmsType',
    ))

  @isOpen.GET
  def _getIsOpen(self) -> bool:
    """
    Reads Qt's data member 'bool QSqlDriverPrivate::isOpen'.
    """
    #  reads the data member bool QSqlDriverPrivate::isOpen
    return self.uglySide.call('ritual_get_17QSqlDriverPrivate6isOpen')

  @isOpenError.GET
  def _getIsOpenError(self) -> bool:
    """
    Reads Qt's data member 'bool QSqlDriverPrivate::isOpenError'.
    """
    #  reads the data member bool QSqlDriverPrivate::isOpenError
    return self.uglySide.call('ritual_get_17QSqlDriverPrivate11isOpenError')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @connectionName.SET
  def _setConnectionName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlDriverPrivate::connectionName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('connectionName', value, str)
    #  writes the data member QString QSqlDriverPrivate::connectionName
    self.uglySide.call(
        'ritual_set_17QSqlDriverPrivate14connectionName', value,
    )

  @error.SET
  def _setError(self, value: QSqlError) -> None:
    """
    Writes Qt's data member 'QSqlError QSqlDriverPrivate::error'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSqlError
    if not isinstance(value, QSqlError):
      raise TypeException('error', value, QSqlError)
    #  writes the data member QSqlError QSqlDriverPrivate::error
    self.uglySide.call(
        'ritual_set_17QSqlDriverPrivate5error', self._valueOf(value),
    )

  @precisionPolicy.SET
  def _setPrecisionPolicy(
      self,
      value: QSql.NumericalPrecisionPolicy,
  ) -> None:
    """
    Writes Qt's data member 'QSql::NumericalPrecisionPolicy
    QSqlDriverPrivate::precisionPolicy'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSql.NumericalPrecisionPolicy):
      raise TypeException(
          'precisionPolicy', value, QSql.NumericalPrecisionPolicy)
    #  writes the data member QSql::NumericalPrecisionPolicy
    #      QSqlDriverPrivate::precisionPolicy
    self.uglySide.call(
        'ritual_set_17QSqlDriverPrivate15precisionPolicy', value.value,
    )

  @dbmsType.SET
  def _setDbmsType(self, value: QSqlDriver.DbmsType) -> None:
    """
    Writes Qt's data member 'QSqlDriver::DbmsType
    QSqlDriverPrivate::dbmsType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSqlDriver.DbmsType):
      raise TypeException('dbmsType', value, QSqlDriver.DbmsType)
    #  writes the data member QSqlDriver::DbmsType
    #      QSqlDriverPrivate::dbmsType
    self.uglySide.call(
        'ritual_set_17QSqlDriverPrivate8dbmsType', value.value,
    )

  @isOpen.SET
  def _setIsOpen(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSqlDriverPrivate::isOpen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isOpen', value, bool)
    #  writes the data member bool QSqlDriverPrivate::isOpen
    self.uglySide.call('ritual_set_17QSqlDriverPrivate6isOpen', value)

  @isOpenError.SET
  def _setIsOpenError(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSqlDriverPrivate::isOpenError'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isOpenError', value, bool)
    #  writes the data member bool QSqlDriverPrivate::isOpenError
    self.uglySide.call('ritual_set_17QSqlDriverPrivate11isOpenError', value)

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
    self._noteCreation(QSqlDriverPrivate, lambda: Rituals.callFrom(
        'QtSql', 'ritual_ZN17QSqlDriverPrivateC1EN10QSqlDriver8DbmsTypeE',
        type.value,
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
