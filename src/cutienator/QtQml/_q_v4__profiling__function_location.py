"""
QV4::Profiling::FunctionLocation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4profiling_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Profiling::FunctionLocation to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class FunctionLocation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Profiling::FunctionLocation: a plain Python
  object standing in front of one C++ QV4::Profiling::FunctionLocation.

  C++ hands a QV4::Profiling::FunctionLocation around as a copy, so every C++
  QV4::Profiling::FunctionLocation behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::Profiling::FunctionLocation that has a ritual
  and that Python can call so far, 1 name in all: 'isValid'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Profiling::FunctionLocation that Python can read are attributes, 4 in
  all: 'name', 'file', 'line', 'column'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Profiling::FunctionLocation::~FunctionLocation()': the
    destructor: Python removes its C++ QV4::Profiling::FunctionLocation by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Profiling::FunctionLocation is created at the first use, not
    by 'QV4::Profiling::FunctionLocation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Profiling::FunctionLocation back gives a copy
    the ritual made for Python, in a new cute
    QV4::Profiling::FunctionLocation.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Profiling::FunctionLocation'

  #  What C++ makes a QV4::Profiling::FunctionLocation of, unasked, where a
  #  QV4::Profiling::FunctionLocation is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QV4::Profiling::FunctionLocation is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Qt's '~QV4::Profiling::FunctionLocation()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Profiling::FunctionLocation behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV49Profiling16FunctionLocationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Profiling::FunctionLocation, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  file = Field()
  line = Field()
  column = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Profiling::FunctionLocation::name'.
    """
    #  reads the data member QString QV4::Profiling::FunctionLocation::name
    return self.uglySide.call(
        'ritual_get_3QV49Profiling16FunctionLocation4name',
    )

  @file.GET
  def _getFile(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Profiling::FunctionLocation::file'.
    """
    #  reads the data member QString QV4::Profiling::FunctionLocation::file
    return self.uglySide.call(
        'ritual_get_3QV49Profiling16FunctionLocation4file',
    )

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'int QV4::Profiling::FunctionLocation::line'.
    """
    #  reads the data member int QV4::Profiling::FunctionLocation::line
    return self.uglySide.call(
        'ritual_get_3QV49Profiling16FunctionLocation4line',
    )

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'int QV4::Profiling::FunctionLocation::column'.
    """
    #  reads the data member int QV4::Profiling::FunctionLocation::column
    return self.uglySide.call(
        'ritual_get_3QV49Profiling16FunctionLocation6column',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Profiling::FunctionLocation::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QV4::Profiling::FunctionLocation::name
    self.uglySide.call(
        'ritual_set_3QV49Profiling16FunctionLocation4name', value,
    )

  @file.SET
  def _setFile(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Profiling::FunctionLocation::file'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('file', value, str)
    #  writes the data member QString QV4::Profiling::FunctionLocation::file
    self.uglySide.call(
        'ritual_set_3QV49Profiling16FunctionLocation4file', value,
    )

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Profiling::FunctionLocation::line'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member int QV4::Profiling::FunctionLocation::line
    self.uglySide.call(
        'ritual_set_3QV49Profiling16FunctionLocation4line', value,
    )

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Profiling::FunctionLocation::column'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member int QV4::Profiling::FunctionLocation::column
    self.uglySide.call(
        'ritual_set_3QV49Profiling16FunctionLocation6column', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FunctionLocation:
    """
    Gives a new QV4::Profiling::FunctionLocation made by Qt's copy
    constructor: a C++ QV4::Profiling::FunctionLocation of its own, which
    Python owns, holding what this one holds.
    """
    return FunctionLocation(self)

  def __deepcopy__(self, memo: dict) -> FunctionLocation:
    """As '__copy__': C++ copies a QV4::Profiling::FunctionLocation whole."""
    return FunctionLocation(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(str)
  @overload(str, str)
  @overload(str, str, int)
  @overload(str, str, int, int)
  def __init__(
      self,
      name: str = '',
      file: str = '',
      line: int = -1,
      column: int = -1,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Profiling::FunctionLocation::FunctionLocation(const QString &name,
    const QString &file, int line, int column)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functionlocation.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    file : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    line : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    column : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  QV4::Profiling::FunctionLocation::FunctionLocation(const QString
    #      &name, const QString &file, int line, int column)
    self._noteCreation(FunctionLocation, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV49Profiling16FunctionLocationC1ERK7QStringS4_ii',
        name, file, line, column,
    ))

  @overload(THIS)
  def __init__(self, other: FunctionLocation) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Profiling::FunctionLocation::FunctionLocation(const
    QV4::Profiling::FunctionLocation &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functionlocation.html

    Parameters
    ----------

    other : FunctionLocation
      Passed on as a value: Qt reads the C++
      QV4::Profiling::FunctionLocation, which stays Python's own.
    """
    #  QV4::Profiling::FunctionLocation::FunctionLocation(const
    #      QV4::Profiling::FunctionLocation &other)
    self._noteCreation(FunctionLocation, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49Profiling16FunctionLocationC1ERKS1_',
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

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QV4::Profiling::FunctionLocation::isValid()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-profiling-functionlocation.html#isValid
    """
    #  bool QV4::Profiling::FunctionLocation::isValid()
    return self.uglySide.call(
        'ritual_ZN3QV49Profiling16FunctionLocation7isValidEv',
    )
