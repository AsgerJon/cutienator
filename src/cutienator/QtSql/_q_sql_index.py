"""
QSqlIndex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSql/qsqlindex.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSqlRecord

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QSqlField
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSqlField = WAIT['QSqlField']


class QSqlIndex(QSqlRecord):
  """
  The cute side of Qt's QSqlIndex: a plain Python object standing in front of
  one C++ QSqlIndex.

  It is built on the cute 'QSqlRecord', as Qt's QSqlIndex is built on Qt's
  QSqlRecord, and has everything that class has.

  C++ hands a QSqlIndex around as a copy, so every C++ QSqlIndex behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSqlIndex that has a ritual and that Python can call
  so far, 8 names in all: 'swap', 'setCursorName', 'cursorName', 'setName',
  'name', 'append', 'isDescending', 'setDescending'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QSqlIndex that
  Python can read are attributes, 3 in all: 'cursor', 'nm', 'sorts'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSqlIndex::QSqlIndex(QSqlIndex &&other)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QSqlIndex::~QSqlIndex()': the destructor: Python removes its C++
    QSqlIndex by it, and has no other use for it.
  - Qt's 'QSqlIndex &QSqlIndex::operator=(const QSqlIndex &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QSqlIndex &QSqlIndex::operator=(QSqlIndex &&other)': assignment:
    Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  3 of the 18 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QSqlIndex is created at the first use, not by 'QSqlIndex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSqlIndex back gives a copy the ritual made for
    Python, in a new cute QSqlIndex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSqlIndex'

  #  Qt's '~QSqlIndex()'. Naming it makes this a value class: Python owns
  #  every C++ QSqlIndex behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QSqlIndexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSqlIndex, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  cursor = Field()
  nm = Field()
  sorts = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cursor.GET
  def _getCursor(self) -> str:
    """
    Reads Qt's data member 'QString QSqlIndex::cursor'.
    """
    #  reads the data member QString QSqlIndex::cursor
    return self.uglySide.call('ritual_get_9QSqlIndex6cursor')

  @nm.GET
  def _getNm(self) -> str:
    """
    Reads Qt's data member 'QString QSqlIndex::nm'.
    """
    #  reads the data member QString QSqlIndex::nm
    return self.uglySide.call('ritual_get_9QSqlIndex2nm')

  @sorts.GET
  def _getSorts(self) -> QList['bool']:
    """
    Reads Qt's data member 'QList<bool> QSqlIndex::sorts' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSqlIndex. It keeps this object alive while it is held.
    """
    #  reads the data member QList<bool> QSqlIndex::sorts
    address = self.uglySide.call('ritual_get_9QSqlIndex5sorts')
    return QList['bool']._cuteInside(address, self)

  def cursorName(self) -> str:
    """
    Calls Qt's 'QString QSqlIndex::cursorName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#cursorName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlIndex::cursorName() const
    return self.uglySide.call('ritual_ZNK9QSqlIndex10cursorNameEv')

  def name(self) -> str:
    """
    Calls Qt's 'QString QSqlIndex::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlIndex::name() const
    return self.uglySide.call('ritual_ZNK9QSqlIndex4nameEv')

  @overload(int)
  def isDescending(self, i: int) -> bool:
    """
    Calls Qt's 'bool QSqlIndex::isDescending(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#isDescending

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  bool QSqlIndex::isDescending(int i) const
    return self.uglySide.call('ritual_ZNK9QSqlIndex12isDescendingEi', i)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cursor.SET
  def _setCursor(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlIndex::cursor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('cursor', value, str)
    #  writes the data member QString QSqlIndex::cursor
    self.uglySide.call('ritual_set_9QSqlIndex6cursor', value)

  @nm.SET
  def _setNm(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlIndex::nm'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('nm', value, str)
    #  writes the data member QString QSqlIndex::nm
    self.uglySide.call('ritual_set_9QSqlIndex2nm', value)

  @sorts.SET
  def _setSorts(self, value: QList['bool']) -> None:
    """
    Writes Qt's data member 'QList<bool> QSqlIndex::sorts'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['bool'](value)
    if not isinstance(value, QList['bool']):
      raise TypeException('sorts', value, QList['bool'])
    #  writes the data member QList<bool> QSqlIndex::sorts
    self.uglySide.call('ritual_set_9QSqlIndex5sorts', self._valueOf(value))

  @overload(str)
  def setCursorName(self, cursorName: str) -> None:
    """
    Calls Qt's 'void QSqlIndex::setCursorName(const QString &cursorName)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#setCursorName

    Parameters
    ----------

    cursorName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSqlIndex::setCursorName(const QString &cursorName)
    self.uglySide.call(
        'ritual_ZN9QSqlIndex13setCursorNameERK7QString', cursorName,
    )

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QSqlIndex::setName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSqlIndex::setName(const QString &name)
    self.uglySide.call('ritual_ZN9QSqlIndex7setNameERK7QString', name)

  @overload(int, bool)
  def setDescending(self, i: int, desc: bool) -> None:
    """
    Calls Qt's 'void QSqlIndex::setDescending(int i, bool desc)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#setDescending

    Parameters
    ----------

    i : int
      Passed on as it is.

    desc : bool
      Passed on as it is.
    """
    #  void QSqlIndex::setDescending(int i, bool desc)
    self.uglySide.call('ritual_ZN9QSqlIndex13setDescendingEib', i, desc)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSqlIndex:
    """
    Gives a new QSqlIndex made by Qt's copy constructor: a C++ QSqlIndex of
    its own, which Python owns, holding what this one holds.
    """
    return QSqlIndex(self)

  def __deepcopy__(self, memo: dict) -> QSqlIndex:
    """As '__copy__': C++ copies a QSqlIndex whole."""
    return QSqlIndex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(str)
  @overload(str, str)
  def __init__(self, cursorName: str = '', name: str = '') -> None:
    """
    Notes what was given, for Qt's 'QSqlIndex::QSqlIndex(const QString
    &cursorName, const QString &name)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#QSqlIndex

    Parameters
    ----------

    cursorName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    name : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  QSqlIndex::QSqlIndex(const QString &cursorName, const QString &name)
    self._noteCreation(QSqlIndex, lambda: Rituals.callFrom(
        'QtSql', 'ritual_ZN9QSqlIndexC1ERK7QStringS2_', cursorName, name,
    ))

  @overload(THIS)
  def __init__(self, other: QSqlIndex) -> None:
    """
    Notes what was given, for Qt's 'QSqlIndex::QSqlIndex(const QSqlIndex
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#QSqlIndex

    Parameters
    ----------

    other : QSqlIndex
      Passed on as a value: Qt reads the C++ QSqlIndex, which stays Python's
      own.
    """
    #  QSqlIndex::QSqlIndex(const QSqlIndex &other)
    self._noteCreation(QSqlIndex, lambda: Rituals.callFrom(
        'QtSql', 'ritual_ZN9QSqlIndexC1ERKS_', self._valueOf(other),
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
  def swap(self, other: QSqlIndex) -> None:
    """
    Calls Qt's 'void QSqlIndex::swap(QSqlIndex &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#swap

    Parameters
    ----------

    other : QSqlIndex
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSqlIndex::swap(QSqlIndex &other)
    self.uglySide.call(
        'ritual_ZN9QSqlIndex4swapERS_', self._addressOf(other),
    )

  @overload(QSqlField)
  def append(self, field: QSqlField) -> None:
    """
    Calls Qt's 'void QSqlIndex::append(const QSqlField &field)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#append

    Parameters
    ----------

    field : QSqlField
      Passed on as a value: Qt reads the C++ QSqlField, which stays Python's
      own.
    """
    #  void QSqlIndex::append(const QSqlField &field)
    self.uglySide.call(
        'ritual_ZN9QSqlIndex6appendERK9QSqlField', self._valueOf(field),
    )

  @overload(QSqlField, bool)
  def append(self, field: QSqlField, desc: bool) -> None:
    """
    Calls Qt's 'void QSqlIndex::append(const QSqlField &field, bool desc)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlindex.html#append

    Parameters
    ----------

    field : QSqlField
      Passed on as a value: Qt reads the C++ QSqlField, which stays Python's
      own.

    desc : bool
      Passed on as it is.
    """
    #  void QSqlIndex::append(const QSqlField &field, bool desc)
    self.uglySide.call(
        'ritual_ZN9QSqlIndex6appendERK9QSqlFieldb',
        self._valueOf(field), desc,
    )
