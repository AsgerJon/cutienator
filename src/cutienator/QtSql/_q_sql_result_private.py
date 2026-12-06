"""
QSqlResultPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSql/6.12.0/QtSql/private/qsqlresult_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSqlResultPrivate to be private: it declares the class in a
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
from . import QSql, QSqlResult

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from . import QSqlDriver
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSqlDriver = WAIT['QSqlDriver']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSqlResultPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSqlResultPrivate: a plain Python object standing in
  front of one C++ QSqlResultPrivate.

  C++ hands a QSqlResultPrivate around as a copy, so every C++
  QSqlResultPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSqlResultPrivate that has a ritual and that Python
  can call so far, 10 names in all: 'q_func', 'clearValues',
  'resetBindCount', 'clearIndex', 'clear', 'fieldSerial',
  'positionalToNamedBinding', 'namedToPositionalBinding', 'holderAt',
  'isVariantNull'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QSqlResultPrivate that Python can read are attributes,
  14 in all: 'q_ptr', 'sqldriver', 'sql', 'error', 'executedQuery', 'values',
  'binds', 'precisionPolicy', 'idx', 'bindCount', 'active', 'isSel',
  'forwardOnly', 'positionalBindingEnabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSqlResult *QSqlResultPrivate::q_func() const': takes in
    Python what 'QSqlResult *QSqlResultPrivate::q_func()' takes.
  - Qt's 'QSqlResultPrivate::~QSqlResultPrivate()': the destructor: Python
    removes its C++ QSqlResultPrivate by it, and has no other use for it.
  - Qt's 'writes the data member QPointer<QSqlDriver>
    QSqlResultPrivate::sqldriver': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'reads the data member QHolderVector QSqlResultPrivate::holders': a
    list of 'QHolder', whose class has no rituals of that list, so its cute
    class makes no kind of list of it.

  What to expect
  --------------

  - The C++ QSqlResultPrivate is created at the first use, not by
    'QSqlResultPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSqlResultPrivate back gives a copy the ritual made
    for Python, in a new cute QSqlResultPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QVariant)
  def isVariantNull(variant: QVariant) -> bool:
    """
    Calls Qt's 'bool QSqlResultPrivate::isVariantNull(const QVariant
    &variant)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresultprivate.html#isVariantNull

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QSqlResultPrivate::isVariantNull(const QVariant &variant)
    return Rituals.callFrom(
        'QtSql', 'ritual_ZN17QSqlResultPrivate13isVariantNullERK8QVariant',
        CuteMixin._valueOf(variant),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSqlResultPrivate'

  #  A C++ QSqlResultPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSqlResultPrivate'

  #  The functions Qt calls itself that QSqlResultPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'fieldSerial': (
          ('_ZNK17QSqlResultPrivate11fieldSerialEx',
           ('address', 'text', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
  }

  #  Qt's '~QSqlResultPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QSqlResultPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSqlResultPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSqlResultPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  sqldriver = Field()
  sql = Field()
  error = Field()
  executedQuery = Field()
  values = Field()
  binds = Field()
  precisionPolicy = Field()
  idx = Field()
  bindCount = Field()
  active = Field()
  isSel = Field()
  forwardOnly = Field()
  positionalBindingEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QSqlResult]:
    """
    Reads Qt's data member 'QSqlResult * QSqlResultPrivate::q_ptr'.
    """
    #  reads the data member QSqlResult * QSqlResultPrivate::q_ptr
    address = self.uglySide.call('ritual_get_17QSqlResultPrivate5q_ptr')
    return QSqlResult._cuteAt(address)

  @sqldriver.GET
  def _getSqldriver(self) -> Optional[QSqlDriver]:
    """
    Reads Qt's data member 'QPointer<QSqlDriver>
    QSqlResultPrivate::sqldriver'.
    """
    #  reads the data member QPointer<QSqlDriver>
    #      QSqlResultPrivate::sqldriver
    address = self.uglySide.call('ritual_get_17QSqlResultPrivate9sqldriver')
    from . import QSqlDriver
    return QSqlDriver._cuteAt(address)

  @sql.GET
  def _getSql(self) -> str:
    """
    Reads Qt's data member 'QString QSqlResultPrivate::sql'.
    """
    #  reads the data member QString QSqlResultPrivate::sql
    return self.uglySide.call('ritual_get_17QSqlResultPrivate3sql')

  @error.GET
  def _getError(self) -> QSqlError:
    """
    Reads Qt's data member 'QSqlError QSqlResultPrivate::error' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSqlResultPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSqlError QSqlResultPrivate::error
    address = self.uglySide.call('ritual_get_17QSqlResultPrivate5error')
    from . import QSqlError
    return QSqlError._cuteInside(address, self)

  @executedQuery.GET
  def _getExecutedQuery(self) -> str:
    """
    Reads Qt's data member 'QString QSqlResultPrivate::executedQuery'.
    """
    #  reads the data member QString QSqlResultPrivate::executedQuery
    return self.uglySide.call(
        'ritual_get_17QSqlResultPrivate13executedQuery',
    )

  @values.GET
  def _getValues(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QList<QVariant> QSqlResultPrivate::values' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSqlResultPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QVariant> QSqlResultPrivate::values
    address = self.uglySide.call('ritual_get_17QSqlResultPrivate6values')
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  @binds.GET
  def _getBinds(self) -> QSqlResult.BindingSyntax:
    """
    Reads Qt's data member 'QSqlResult::BindingSyntax
    QSqlResultPrivate::binds'.
    """
    #  reads the data member QSqlResult::BindingSyntax
    #      QSqlResultPrivate::binds
    return QSqlResult.BindingSyntax(self.uglySide.call(
        'ritual_get_17QSqlResultPrivate5binds',
    ))

  @precisionPolicy.GET
  def _getPrecisionPolicy(self) -> QSql.NumericalPrecisionPolicy:
    """
    Reads Qt's data member 'QSql::NumericalPrecisionPolicy
    QSqlResultPrivate::precisionPolicy'.
    """
    #  reads the data member QSql::NumericalPrecisionPolicy
    #      QSqlResultPrivate::precisionPolicy
    return QSql.NumericalPrecisionPolicy(self.uglySide.call(
        'ritual_get_17QSqlResultPrivate15precisionPolicy',
    ))

  @idx.GET
  def _getIdx(self) -> int:
    """
    Reads Qt's data member 'int QSqlResultPrivate::idx'.
    """
    #  reads the data member int QSqlResultPrivate::idx
    return self.uglySide.call('ritual_get_17QSqlResultPrivate3idx')

  @bindCount.GET
  def _getBindCount(self) -> int:
    """
    Reads Qt's data member 'int QSqlResultPrivate::bindCount'.
    """
    #  reads the data member int QSqlResultPrivate::bindCount
    return self.uglySide.call('ritual_get_17QSqlResultPrivate9bindCount')

  @active.GET
  def _getActive(self) -> bool:
    """
    Reads Qt's data member 'bool QSqlResultPrivate::active'.
    """
    #  reads the data member bool QSqlResultPrivate::active
    return self.uglySide.call('ritual_get_17QSqlResultPrivate6active')

  @isSel.GET
  def _getIsSel(self) -> bool:
    """
    Reads Qt's data member 'bool QSqlResultPrivate::isSel'.
    """
    #  reads the data member bool QSqlResultPrivate::isSel
    return self.uglySide.call('ritual_get_17QSqlResultPrivate5isSel')

  @forwardOnly.GET
  def _getForwardOnly(self) -> bool:
    """
    Reads Qt's data member 'bool QSqlResultPrivate::forwardOnly'.
    """
    #  reads the data member bool QSqlResultPrivate::forwardOnly
    return self.uglySide.call('ritual_get_17QSqlResultPrivate11forwardOnly')

  @positionalBindingEnabled.GET
  def _getPositionalBindingEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSqlResultPrivate::positionalBindingEnabled'.
    """
    #  reads the data member bool QSqlResultPrivate::positionalBindingEnabled
    return self.uglySide.call(
        'ritual_get_17QSqlResultPrivate24positionalBindingEnabled',
    )

  @overload(int)
  def fieldSerial(self, i: int) -> str:
    """
    Calls Qt's 'QString QSqlResultPrivate::fieldSerial(qsizetype a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresultprivate.html#fieldSerial

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlResultPrivate::fieldSerial(qsizetype a0) const
    ritual = 'ritual_ZNK17QSqlResultPrivate11fieldSerialEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QSqlResultPrivate11fieldSerialEx'
    return self.uglySide.call(ritual, i)

  @overload(str)
  def positionalToNamedBinding(self, query: str) -> str:
    """
    Calls Qt's 'QString QSqlResultPrivate::positionalToNamedBinding(const
    QString &query) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresultprivate.html#positionalToNamedBinding

    Parameters
    ----------

    query : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlResultPrivate::positionalToNamedBinding(const QString
    #      &query) const
    return self.uglySide.call(
        'ritual_ZNK17QSqlResultPrivate24positionalToNamedBindingERK7QString',
        query,
    )

  @overload(int)
  def holderAt(self, index: int) -> str:
    """
    Calls Qt's 'QString QSqlResultPrivate::holderAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresultprivate.html#holderAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlResultPrivate::holderAt(int index) const
    return self.uglySide.call(
        'ritual_ZNK17QSqlResultPrivate8holderAtEi', index,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QSqlResult) -> None:
    """
    Writes Qt's data member 'QSqlResult * QSqlResultPrivate::q_ptr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSqlResult, NoneType)):
      raise TypeException('q_ptr', value, QSqlResult, NoneType)
    #  writes the data member QSqlResult * QSqlResultPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_17QSqlResultPrivate5q_ptr', self._addressOf(value),
    )

  @sql.SET
  def _setSql(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlResultPrivate::sql'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('sql', value, str)
    #  writes the data member QString QSqlResultPrivate::sql
    self.uglySide.call('ritual_set_17QSqlResultPrivate3sql', value)

  @error.SET
  def _setError(self, value: QSqlError) -> None:
    """
    Writes Qt's data member 'QSqlError QSqlResultPrivate::error'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSqlError
    if not isinstance(value, QSqlError):
      raise TypeException('error', value, QSqlError)
    #  writes the data member QSqlError QSqlResultPrivate::error
    self.uglySide.call(
        'ritual_set_17QSqlResultPrivate5error', self._valueOf(value),
    )

  @executedQuery.SET
  def _setExecutedQuery(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlResultPrivate::executedQuery'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('executedQuery', value, str)
    #  writes the data member QString QSqlResultPrivate::executedQuery
    self.uglySide.call(
        'ritual_set_17QSqlResultPrivate13executedQuery', value,
    )

  @values.SET
  def _setValues(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QList<QVariant> QSqlResultPrivate::values'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('values', value, QList[QVariant])
    #  writes the data member QList<QVariant> QSqlResultPrivate::values
    self.uglySide.call(
        'ritual_set_17QSqlResultPrivate6values', self._valueOf(value),
    )

  @binds.SET
  def _setBinds(self, value: QSqlResult.BindingSyntax) -> None:
    """
    Writes Qt's data member 'QSqlResult::BindingSyntax
    QSqlResultPrivate::binds'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSqlResult.BindingSyntax):
      raise TypeException('binds', value, QSqlResult.BindingSyntax)
    #  writes the data member QSqlResult::BindingSyntax
    #      QSqlResultPrivate::binds
    self.uglySide.call('ritual_set_17QSqlResultPrivate5binds', value.value)

  @precisionPolicy.SET
  def _setPrecisionPolicy(
      self,
      value: QSql.NumericalPrecisionPolicy,
  ) -> None:
    """
    Writes Qt's data member 'QSql::NumericalPrecisionPolicy
    QSqlResultPrivate::precisionPolicy'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSql.NumericalPrecisionPolicy):
      raise TypeException(
          'precisionPolicy', value, QSql.NumericalPrecisionPolicy)
    #  writes the data member QSql::NumericalPrecisionPolicy
    #      QSqlResultPrivate::precisionPolicy
    self.uglySide.call(
        'ritual_set_17QSqlResultPrivate15precisionPolicy', value.value,
    )

  @idx.SET
  def _setIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSqlResultPrivate::idx'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('idx', value, int)
    #  writes the data member int QSqlResultPrivate::idx
    self.uglySide.call('ritual_set_17QSqlResultPrivate3idx', value)

  @bindCount.SET
  def _setBindCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSqlResultPrivate::bindCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bindCount', value, int)
    #  writes the data member int QSqlResultPrivate::bindCount
    self.uglySide.call('ritual_set_17QSqlResultPrivate9bindCount', value)

  @active.SET
  def _setActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSqlResultPrivate::active'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('active', value, bool)
    #  writes the data member bool QSqlResultPrivate::active
    self.uglySide.call('ritual_set_17QSqlResultPrivate6active', value)

  @isSel.SET
  def _setIsSel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSqlResultPrivate::isSel'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isSel', value, bool)
    #  writes the data member bool QSqlResultPrivate::isSel
    self.uglySide.call('ritual_set_17QSqlResultPrivate5isSel', value)

  @forwardOnly.SET
  def _setForwardOnly(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSqlResultPrivate::forwardOnly'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('forwardOnly', value, bool)
    #  writes the data member bool QSqlResultPrivate::forwardOnly
    self.uglySide.call('ritual_set_17QSqlResultPrivate11forwardOnly', value)

  @positionalBindingEnabled.SET
  def _setPositionalBindingEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSqlResultPrivate::positionalBindingEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('positionalBindingEnabled', value, bool)
    #  writes the data member bool
    #      QSqlResultPrivate::positionalBindingEnabled
    self.uglySide.call(
        'ritual_set_17QSqlResultPrivate24positionalBindingEnabled', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSqlResultPrivate:
    """
    Gives a new QSqlResultPrivate made by Qt's copy constructor: a C++
    QSqlResultPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QSqlResultPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSqlResultPrivate:
    """As '__copy__': C++ copies a QSqlResultPrivate whole."""
    return QSqlResultPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSqlResult, QSqlDriver)
  @overload(QSqlResult, NoneType)
  @overload(NoneType, QSqlDriver)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      q: Optional[QSqlResult],
      drv: Optional[QSqlDriver],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSqlResultPrivate::QSqlResultPrivate(QSqlResult *q, const QSqlDriver
    *drv)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresultprivate.html#QSqlResultPrivate

    Parameters
    ----------

    q : Optional[QSqlResult]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    drv : Optional[QSqlDriver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSqlResultPrivate::QSqlResultPrivate(QSqlResult *q, const QSqlDriver
    #      *drv)
    self._noteCreation(QSqlResultPrivate, lambda: Rituals.callFrom(
        'QtSql',
        'ritual_ZN17QSqlResultPrivateC1EP10QSqlResultPK10QSqlDriver',
        self._addressOf(q), self._addressOf(drv),
    ))

  @overload(THIS)
  def __init__(self, other: QSqlResultPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSqlResultPrivate::QSqlResultPrivate(const QSqlResultPrivate &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresultprivate.html#QSqlResultPrivate

    Parameters
    ----------

    other : QSqlResultPrivate
      Passed on as a value: Qt reads the C++ QSqlResultPrivate, which stays
      Python's own.
    """
    #  QSqlResultPrivate::QSqlResultPrivate(const QSqlResultPrivate &other)
    self._noteCreation(QSqlResultPrivate, lambda: Rituals.callFrom(
        'QtSql', 'ritual_ZN17QSqlResultPrivateC1ERKS_', self._valueOf(other),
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

  def q_func(self) -> Optional[QSqlResult]:
    """
    Calls Qt's 'QSqlResult *QSqlResultPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresultprivate.html#q_func

    Returns
    -------

    Optional[QSqlResult]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSqlResult *QSqlResultPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QSqlResultPrivate6q_funcEv')
    return QSqlResult._cuteAt(address)

  def clearValues(self) -> None:
    """
    Calls Qt's 'void QSqlResultPrivate::clearValues()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresultprivate.html#clearValues
    """
    #  void QSqlResultPrivate::clearValues()
    self.uglySide.call('ritual_ZN17QSqlResultPrivate11clearValuesEv')

  def resetBindCount(self) -> None:
    """
    Calls Qt's 'void QSqlResultPrivate::resetBindCount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresultprivate.html#resetBindCount
    """
    #  void QSqlResultPrivate::resetBindCount()
    self.uglySide.call('ritual_ZN17QSqlResultPrivate14resetBindCountEv')

  def clearIndex(self) -> None:
    """
    Calls Qt's 'void QSqlResultPrivate::clearIndex()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresultprivate.html#clearIndex
    """
    #  void QSqlResultPrivate::clearIndex()
    self.uglySide.call('ritual_ZN17QSqlResultPrivate10clearIndexEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QSqlResultPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresultprivate.html#clear
    """
    #  void QSqlResultPrivate::clear()
    self.uglySide.call('ritual_ZN17QSqlResultPrivate5clearEv')

  @overload(str)
  def namedToPositionalBinding(self, query: str) -> str:
    """
    Calls Qt's 'QString QSqlResultPrivate::namedToPositionalBinding(const
    QString &query)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresultprivate.html#namedToPositionalBinding

    Parameters
    ----------

    query : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlResultPrivate::namedToPositionalBinding(const QString
    #      &query)
    return self.uglySide.call(
        'ritual_ZN17QSqlResultPrivate24namedToPositionalBindingERK7QString',
        query,
    )
