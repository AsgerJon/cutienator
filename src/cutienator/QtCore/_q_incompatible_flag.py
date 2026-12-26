"""
QIncompatibleFlag binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qflags.h,
#  Qt 6.12.0. Changes made here are lost, save '__index__', '__int__',
#  written by hand on 2026-12-07, and '__eq__', '__ne__', written by hand on
#  2026-12-26 (the ledger's P325), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class QIncompatibleFlag(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIncompatibleFlag: a plain Python object standing in
  front of one C++ QIncompatibleFlag.

  C++ hands a QIncompatibleFlag around as a copy, so every C++
  QIncompatibleFlag behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QIncompatibleFlag that has a ritual and that Python
  can call so far, 2 names in all: '__int__', '__index__'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIncompatibleFlag::~QIncompatibleFlag()': the destructor: Python
    removes its C++ QIncompatibleFlag by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QIncompatibleFlag is created at the first use, not by
    'QIncompatibleFlag(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIncompatibleFlag back gives a copy the ritual made
    for Python, in a new cute QIncompatibleFlag.
  - Qt's 'operator int()', which C++ calls by itself wherever an int is
    taken, is written by hand: 'int(flag)', and every use of a whole number
    in Python, as 'hex(flag)', give the number of the flag.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIncompatibleFlag'

  #  Qt's '~QIncompatibleFlag()'. Naming it makes this a value class: Python
  #  owns every C++ QIncompatibleFlag behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QIncompatibleFlagD1Ev'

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

  def __copy__(self) -> QIncompatibleFlag:
    """
    Gives a new QIncompatibleFlag made by Qt's copy constructor: a C++
    QIncompatibleFlag of its own, which Python owns, holding what this one
    holds.
    """
    return QIncompatibleFlag(self)

  def __deepcopy__(self, memo: dict) -> QIncompatibleFlag:
    """As '__copy__': C++ copies a QIncompatibleFlag whole."""
    return QIncompatibleFlag(self)

  def __int__(self) -> int:
    """
    Calls Qt's 'int QIncompatibleFlag::operator int() const', which C++
    calls by itself wherever an int is taken: 'int(flag)'. Written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qincompatibleflag.html#operator int
    """
    #  int QIncompatibleFlag::operator int() const
    return self.uglySide.call('ritual_ZNK17QIncompatibleFlagcviEv')

  def __index__(self) -> int:
    """
    As '__int__', Qt's 'int QIncompatibleFlag::operator int() const': a
    QIncompatibleFlag is taken wherever Python takes a whole number, as
    'hex(flag)'. Written by hand.
    """
    #  int QIncompatibleFlag::operator int() const
    return self.uglySide.call('ritual_ZNK17QIncompatibleFlagcviEv')

  def __eq__(self, other: object) -> Any:
    """Compares the numbers, as C++ does with one of these on either side. By
    hand on 2026-12-26 (the ledger's P325)."""
    if isinstance(other, (int, QIncompatibleFlag)) and not isinstance(other, bool):
      return int(self) == int(other)
    return NotImplemented

  def __ne__(self, other: object) -> Any:
    """As '__eq__', the other way round."""
    if isinstance(other, (int, QIncompatibleFlag)) and not isinstance(other, bool):
      return int(self) != int(other)
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, i: int) -> None:
    """
    Notes what was given, for Qt's 'QIncompatibleFlag::QIncompatibleFlag(int
    i)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qincompatibleflag.html#QIncompatibleFlag

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  QIncompatibleFlag::QIncompatibleFlag(int i)
    self._noteCreation(QIncompatibleFlag, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QIncompatibleFlagC1Ei', i,
    ))

  @overload(THIS)
  def __init__(self, other: QIncompatibleFlag) -> None:
    """
    Calls Qt's 'QIncompatibleFlag::QIncompatibleFlag(const QIncompatibleFlag
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qincompatibleflag.html#QIncompatibleFlag

    Parameters
    ----------

    other : QIncompatibleFlag
      Passed on as a value: Qt reads the C++ QIncompatibleFlag, which stays
      Python's own.
    """
    #  QIncompatibleFlag::QIncompatibleFlag(const QIncompatibleFlag &other)
    self._noteCreation(QIncompatibleFlag, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QIncompatibleFlagC1ERKS_',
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
