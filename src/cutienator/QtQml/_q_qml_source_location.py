"""
QQmlSourceLocation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlglobal_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlSourceLocation to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQmlSourceLocation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlSourceLocation: a plain Python object standing in
  front of one C++ QQmlSourceLocation.

  C++ hands a QQmlSourceLocation around as a copy, so every C++
  QQmlSourceLocation behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlSourceLocation yet. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's QQmlSourceLocation that
  Python can read are attributes, 3 in all: 'sourceFile', 'line', 'column';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlSourceLocation::~QQmlSourceLocation()': the destructor: Python
    removes its C++ QQmlSourceLocation by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlSourceLocation is created at the first use, not by
    'QQmlSourceLocation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlSourceLocation back gives a copy the ritual made
    for Python, in a new cute QQmlSourceLocation.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSourceLocation'

  #  Qt's '~QQmlSourceLocation()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlSourceLocation behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQmlSourceLocationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSourceLocation, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sourceFile = Field()
  line = Field()
  column = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceFile.GET
  def _getSourceFile(self) -> str:
    """
    Reads Qt's data member 'QString QQmlSourceLocation::sourceFile'.
    """
    #  reads the data member QString QQmlSourceLocation::sourceFile
    return self.uglySide.call('ritual_get_18QQmlSourceLocation10sourceFile')

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlSourceLocation::line'.
    """
    #  reads the data member quint16 QQmlSourceLocation::line
    return self.uglySide.call('ritual_get_18QQmlSourceLocation4line')

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlSourceLocation::column'.
    """
    #  reads the data member quint16 QQmlSourceLocation::column
    return self.uglySide.call('ritual_get_18QQmlSourceLocation6column')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceFile.SET
  def _setSourceFile(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlSourceLocation::sourceFile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('sourceFile', value, str)
    #  writes the data member QString QQmlSourceLocation::sourceFile
    self.uglySide.call('ritual_set_18QQmlSourceLocation10sourceFile', value)

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlSourceLocation::line'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member quint16 QQmlSourceLocation::line
    self.uglySide.call('ritual_set_18QQmlSourceLocation4line', value)

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlSourceLocation::column'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member quint16 QQmlSourceLocation::column
    self.uglySide.call('ritual_set_18QQmlSourceLocation6column', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlSourceLocation:
    """
    Gives a new QQmlSourceLocation made by Qt's copy constructor: a C++
    QQmlSourceLocation of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlSourceLocation(self)

  def __deepcopy__(self, memo: dict) -> QQmlSourceLocation:
    """As '__copy__': C++ copies a QQmlSourceLocation whole."""
    return QQmlSourceLocation(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSourceLocation::QQmlSourceLocation()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsourcelocation.html#QQmlSourceLocation
    """
    #  QQmlSourceLocation::QQmlSourceLocation()
    self._noteCreation(QQmlSourceLocation, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlSourceLocationC1Ev',
    ))

  @overload(str, int, int)
  def __init__(self, sourceFile: str, line: int, column: int) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSourceLocation::QQmlSourceLocation(const QString &sourceFile,
    quint16 line, quint16 column)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsourcelocation.html#QQmlSourceLocation

    Parameters
    ----------

    sourceFile : str
      Passed on as it is: a QString is made of it for the call.

    line : int
      Passed on as it is.

    column : int
      Passed on as it is.
    """
    #  QQmlSourceLocation::QQmlSourceLocation(const QString &sourceFile,
    #      quint16 line, quint16 column)
    self._noteCreation(QQmlSourceLocation, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlSourceLocationC1ERK7QStringtt',
        sourceFile, line, column,
    ))

  @overload(THIS)
  def __init__(self, other: QQmlSourceLocation) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSourceLocation::QQmlSourceLocation(const QQmlSourceLocation
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsourcelocation.html#QQmlSourceLocation

    Parameters
    ----------

    other : QQmlSourceLocation
      Passed on as a value: Qt reads the C++ QQmlSourceLocation, which stays
      Python's own.
    """
    #  QQmlSourceLocation::QQmlSourceLocation(const QQmlSourceLocation
    #      &other)
    self._noteCreation(QQmlSourceLocation, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlSourceLocationC1ERKS_',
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
