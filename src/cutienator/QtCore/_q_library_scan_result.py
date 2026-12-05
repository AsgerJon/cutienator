"""
QLibraryScanResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qlibrary_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QLibraryScanResult to be private: it declares the class in a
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


class QLibraryScanResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLibraryScanResult: a plain Python object standing in
  front of one C++ QLibraryScanResult.

  C++ hands a QLibraryScanResult around as a copy, so every C++
  QLibraryScanResult behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QLibraryScanResult yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QLibraryScanResult that
  Python can read are attributes, 2 in all: 'pos', 'length'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLibraryScanResult::~QLibraryScanResult()': the destructor: Python
    removes its C++ QLibraryScanResult by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QLibraryScanResult is created at the first use, not by
    'QLibraryScanResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLibraryScanResult back gives a copy the ritual made
    for Python, in a new cute QLibraryScanResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLibraryScanResult'

  #  Qt's '~QLibraryScanResult()'. Naming it makes this a value class: Python
  #  owns every C++ QLibraryScanResult behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QLibraryScanResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLibraryScanResult, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pos = Field()
  length = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pos.GET
  def _getPos(self) -> int:
    """
    Reads Qt's data member 'qsizetype QLibraryScanResult::pos'.
    """
    #  reads the data member qsizetype QLibraryScanResult::pos
    return self.uglySide.call('ritual_get_18QLibraryScanResult3pos')

  @length.GET
  def _getLength(self) -> int:
    """
    Reads Qt's data member 'qsizetype QLibraryScanResult::length'.
    """
    #  reads the data member qsizetype QLibraryScanResult::length
    return self.uglySide.call('ritual_get_18QLibraryScanResult6length')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pos.SET
  def _setPos(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QLibraryScanResult::pos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pos', value, int)
    #  writes the data member qsizetype QLibraryScanResult::pos
    self.uglySide.call('ritual_set_18QLibraryScanResult3pos', value)

  @length.SET
  def _setLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QLibraryScanResult::length'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('length', value, int)
    #  writes the data member qsizetype QLibraryScanResult::length
    self.uglySide.call('ritual_set_18QLibraryScanResult6length', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLibraryScanResult:
    """
    Gives a new QLibraryScanResult made by Qt's copy constructor: a C++
    QLibraryScanResult of its own, which Python owns, holding what this one
    holds.
    """
    return QLibraryScanResult(self)

  def __deepcopy__(self, memo: dict) -> QLibraryScanResult:
    """As '__copy__': C++ copies a QLibraryScanResult whole."""
    return QLibraryScanResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QLibraryScanResult::QLibraryScanResult()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlibraryscanresult.html#QLibraryScanResult
    """
    #  QLibraryScanResult::QLibraryScanResult()
    self._noteCreation(QLibraryScanResult, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QLibraryScanResultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLibraryScanResult) -> None:
    """
    Notes what was given, for Qt's
    'QLibraryScanResult::QLibraryScanResult(const QLibraryScanResult
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlibraryscanresult.html#QLibraryScanResult

    Parameters
    ----------

    other : QLibraryScanResult
      Passed on as a value: Qt reads the C++ QLibraryScanResult, which stays
      Python's own.
    """
    #  QLibraryScanResult::QLibraryScanResult(const QLibraryScanResult
    #      &other)
    self._noteCreation(QLibraryScanResult, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QLibraryScanResultC1ERKS_',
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
