"""
QFlag binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qflags.h,
#  Qt 6.12.0. Changes made here are lost, save '__index__', '__int__',
#  written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QFlag(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFlag: a plain Python object standing in front of one
  C++ QFlag.

  C++ hands a QFlag around as a copy, so every C++ QFlag behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFlag that has a ritual and that Python can call so
  far, 2 names in all: '__int__', '__index__'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QFlag that Python can read
  are attributes, 1 in all: 'i'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFlag::QFlag(uint value)': takes in Python what 'QFlag::QFlag(int
    value)' takes.
  - Qt's 'QFlag::QFlag(short value)': takes in Python what 'QFlag::QFlag(int
    value)' takes.
  - Qt's 'QFlag::QFlag(ushort value)': takes in Python what 'QFlag::QFlag(int
    value)' takes.
  - Qt's 'uint QFlag::operator unsigned int() const': Python has one whole
    number of an object, '__int__', which gives what 'operator int()' gives;
    the unsigned number of it is 'int(flag) & 0xffffffff'.
  - Qt's 'QFlag::~QFlag()': the destructor: Python removes its C++ QFlag by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QFlag is created at the first use, not by 'QFlag(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFlag back gives a copy the ritual made for Python,
    in a new cute QFlag.
  - Qt's 'operator int()', which C++ calls by itself wherever an int is
    taken, is written by hand: 'int(flag)', and every use of a whole number
    in Python, as 'hex(flag)' or 'range(flag)', give the number of the flag.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFlag'

  #  What C++ makes a QFlag of, unasked, where a QFlag is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QFlag is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QFlag()'. Naming it makes this a value class: Python owns every
  #  C++ QFlag behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QFlagD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFlag, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  i = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @i.GET
  def _getI(self) -> int:
    """
    Reads Qt's data member 'int QFlag::i'.
    """
    #  reads the data member int QFlag::i
    return self.uglySide.call('ritual_get_5QFlag1i')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @i.SET
  def _setI(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFlag::i'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('i', value, int)
    #  writes the data member int QFlag::i
    self.uglySide.call('ritual_set_5QFlag1i', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFlag:
    """
    Gives a new QFlag made by Qt's copy constructor: a C++ QFlag of its own,
    which Python owns, holding what this one holds.
    """
    return QFlag(self)

  def __deepcopy__(self, memo: dict) -> QFlag:
    """As '__copy__': C++ copies a QFlag whole."""
    return QFlag(self)

  def __int__(self) -> int:
    """
    Calls Qt's 'int QFlag::operator int() const', which C++ calls by itself
    wherever an int is taken: 'int(flag)'. Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qflag.html#operator int
    """
    #  int QFlag::operator int() const
    return self.uglySide.call('ritual_ZNK5QFlagcviEv')

  def __index__(self) -> int:
    """
    As '__int__', Qt's 'int QFlag::operator int() const': a QFlag is taken
    wherever Python takes a whole number, as 'hex(flag)'. Written by hand.
    """
    #  int QFlag::operator int() const
    return self.uglySide.call('ritual_ZNK5QFlagcviEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, value: int) -> None:
    """
    Notes what was given, for Qt's 'QFlag::QFlag(int value)', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qflag.html#QFlag

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  QFlag::QFlag(int value)
    self._noteCreation(QFlag, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFlagC1Ei', value,
    ))

  @overload(THIS)
  def __init__(self, other: QFlag) -> None:
    """
    Notes what was given, for Qt's 'QFlag::QFlag(const QFlag &other)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qflag.html#QFlag

    Parameters
    ----------

    other : QFlag
      Passed on as a value: Qt reads the C++ QFlag, which stays Python's own.
    """
    #  QFlag::QFlag(const QFlag &other)
    self._noteCreation(QFlag, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QFlagC1ERKS_', self._valueOf(other),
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
