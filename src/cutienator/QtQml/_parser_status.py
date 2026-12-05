"""
ParserStatus binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means ParserStatus to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ParserStatus(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ParserStatus: a plain Python object standing in front
  of one C++ ParserStatus.

  C++ hands a ParserStatus around as a copy, so every C++ ParserStatus behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's ParserStatus yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's ParserStatus that Python can
  read are attributes, 2 in all: 'objectIndex', 'parserStatusCast'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ParserStatus::~ParserStatus()': the destructor: Python removes its
    C++ ParserStatus by it, and has no other use for it.

  What to expect
  --------------

  - The C++ ParserStatus is created at the first use, not by
    'ParserStatus(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ParserStatus back gives a copy the ritual made for
    Python, in a new cute ParserStatus.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ParserStatus'

  #  Qt's '~ParserStatus()'. Naming it makes this a value class: Python owns
  #  every C++ ParserStatus behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12ParserStatusD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ParserStatus, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  objectIndex = Field()
  parserStatusCast = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @objectIndex.GET
  def _getObjectIndex(self) -> int:
    """
    Reads Qt's data member 'size_t ParserStatus::objectIndex'.
    """
    #  reads the data member size_t ParserStatus::objectIndex
    return self.uglySide.call('ritual_get_12ParserStatus11objectIndex')

  @parserStatusCast.GET
  def _getParserStatusCast(self) -> int:
    """
    Reads Qt's data member 'int ParserStatus::parserStatusCast'.
    """
    #  reads the data member int ParserStatus::parserStatusCast
    return self.uglySide.call('ritual_get_12ParserStatus16parserStatusCast')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @objectIndex.SET
  def _setObjectIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t ParserStatus::objectIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('objectIndex', value, int)
    #  writes the data member size_t ParserStatus::objectIndex
    self.uglySide.call('ritual_set_12ParserStatus11objectIndex', value)

  @parserStatusCast.SET
  def _setParserStatusCast(self, value: int) -> None:
    """
    Writes Qt's data member 'int ParserStatus::parserStatusCast'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('parserStatusCast', value, int)
    #  writes the data member int ParserStatus::parserStatusCast
    self.uglySide.call('ritual_set_12ParserStatus16parserStatusCast', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ParserStatus:
    """
    Gives a new ParserStatus made by Qt's copy constructor: a C++
    ParserStatus of its own, which Python owns, holding what this one holds.
    """
    return ParserStatus(self)

  def __deepcopy__(self, memo: dict) -> ParserStatus:
    """As '__copy__': C++ copies a ParserStatus whole."""
    return ParserStatus(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'ParserStatus::ParserStatus()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/parserstatus.html#ParserStatus
    """
    #  ParserStatus::ParserStatus()
    self._noteCreation(ParserStatus, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN12ParserStatusC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ParserStatus) -> None:
    """
    Notes what was given, for Qt's 'ParserStatus::ParserStatus(const
    ParserStatus &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/parserstatus.html#ParserStatus

    Parameters
    ----------

    other : ParserStatus
      Passed on as a value: Qt reads the C++ ParserStatus, which stays
      Python's own.
    """
    #  ParserStatus::ParserStatus(const ParserStatus &other)
    self._noteCreation(ParserStatus, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN12ParserStatusC1ERKS_', self._valueOf(other),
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
