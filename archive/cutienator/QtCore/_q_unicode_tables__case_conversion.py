"""
QUnicodeTables::CaseConversion binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qunicodetables_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QUnicodeTables::CaseConversion to be private: it declares the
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


class CaseConversion(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUnicodeTables::CaseConversion: a plain Python object
  standing in front of one C++ QUnicodeTables::CaseConversion.

  C++ hands a QUnicodeTables::CaseConversion around as a copy, so every C++
  QUnicodeTables::CaseConversion behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QUnicodeTables::CaseConversion yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QUnicodeTables::CaseConversion that Python can read are attributes, 2 in
  all: 'special', 'diff'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUnicodeTables::CaseConversion::~CaseConversion()': the destructor:
    Python removes its C++ QUnicodeTables::CaseConversion by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QUnicodeTables::CaseConversion is created at the first use, not
    by 'QUnicodeTables::CaseConversion(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUnicodeTables::CaseConversion back gives a copy the
    ritual made for Python, in a new cute QUnicodeTables::CaseConversion.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUnicodeTables::CaseConversion'

  #  Qt's '~QUnicodeTables::CaseConversion()'. Naming it makes this a value
  #  class: Python owns every C++ QUnicodeTables::CaseConversion behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN14QUnicodeTables14CaseConversionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUnicodeTables::CaseConversion, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  special = Field()
  diff = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @special.GET
  def _getSpecial(self) -> int:
    """
    Reads Qt's data member 'ushort QUnicodeTables::CaseConversion::special'.
    """
    #  reads the data member ushort QUnicodeTables::CaseConversion::special
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables14CaseConversion7special',
    )

  @diff.GET
  def _getDiff(self) -> int:
    """
    Reads Qt's data member 'short QUnicodeTables::CaseConversion::diff'.
    """
    #  reads the data member short QUnicodeTables::CaseConversion::diff
    return self.uglySide.call(
        'ritual_get_14QUnicodeTables14CaseConversion4diff',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @special.SET
  def _setSpecial(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUnicodeTables::CaseConversion::special'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('special', value, int)
    #  writes the data member ushort QUnicodeTables::CaseConversion::special
    self.uglySide.call(
        'ritual_set_14QUnicodeTables14CaseConversion7special', value,
    )

  @diff.SET
  def _setDiff(self, value: int) -> None:
    """
    Writes Qt's data member 'short QUnicodeTables::CaseConversion::diff'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('diff', value, int)
    #  writes the data member short QUnicodeTables::CaseConversion::diff
    self.uglySide.call(
        'ritual_set_14QUnicodeTables14CaseConversion4diff', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CaseConversion:
    """
    Gives a new QUnicodeTables::CaseConversion made by Qt's copy constructor:
    a C++ QUnicodeTables::CaseConversion of its own, which Python owns,
    holding what this one holds.
    """
    return CaseConversion(self)

  def __deepcopy__(self, memo: dict) -> CaseConversion:
    """As '__copy__': C++ copies a QUnicodeTables::CaseConversion whole."""
    return CaseConversion(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QUnicodeTables::CaseConversion::CaseConversion()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qunicodetables-caseconversion.html#CaseConversion
    """
    #  QUnicodeTables::CaseConversion::CaseConversion()
    self._noteCreation(CaseConversion, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QUnicodeTables14CaseConversionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CaseConversion) -> None:
    """
    Notes what was given, for Qt's
    'QUnicodeTables::CaseConversion::CaseConversion(const
    QUnicodeTables::CaseConversion &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qunicodetables-caseconversion.html#CaseConversion

    Parameters
    ----------

    other : CaseConversion
      Passed on as a value: Qt reads the C++ QUnicodeTables::CaseConversion,
      which stays Python's own.
    """
    #  QUnicodeTables::CaseConversion::CaseConversion(const
    #      QUnicodeTables::CaseConversion &other)
    self._noteCreation(CaseConversion, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QUnicodeTables14CaseConversionC1ERKS0_',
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
