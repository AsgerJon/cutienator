"""
QLatin1Char binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qchar.h,
#  Qt 6.12.0. Changes made here are lost, save '__index__', '__int__',
#  written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QLatin1Char(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLatin1Char: a plain Python object standing in front
  of one C++ QLatin1Char.

  C++ hands a QLatin1Char around as a copy, so every C++ QLatin1Char behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLatin1Char that has a ritual and that Python can
  call so far, 10 names in all: 'toLatin1', 'unicode', '__eq__', '__ne__',
  '__lt__', '__gt__', '__le__', '__ge__', '__int__', '__index__'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QLatin1Char that Python can read are attributes, 1 in all: 'ch'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool operator==(const char &lhs, const QLatin1Char &rhs)': takes in
    Python what 'bool operator==(const QLatin1Char &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator!=(const char &lhs, const QLatin1Char &rhs)': takes in
    Python what 'bool operator!=(const QLatin1Char &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator<(const char &lhs, const QLatin1Char &rhs)': takes in
    Python what 'bool operator>(const QLatin1Char &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator>(const char &lhs, const QLatin1Char &rhs)': takes in
    Python what 'bool operator<(const QLatin1Char &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator<=(const char &lhs, const QLatin1Char &rhs)': takes in
    Python what 'bool operator>=(const QLatin1Char &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator>=(const char &lhs, const QLatin1Char &rhs)': takes in
    Python what 'bool operator<=(const QLatin1Char &lhs, const char &rhs)'
    takes.
  - Qt's 'QLatin1Char::~QLatin1Char()': the destructor: Python removes its
    C++ QLatin1Char by it, and has no other use for it.
  - Qt's 'writes the data member char QLatin1Char::ch': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QLatin1Char is created at the first use, not by
    'QLatin1Char(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLatin1Char back gives a copy the ritual made for
    Python, in a new cute QLatin1Char.
  - Qt's conversion operator 'operator char16_t()', which C++ calls by
    itself wherever a char16_t is taken, is written by hand: it is
    '__int__' and '__index__', as 'int(QLatin1Char("a"))' gives 97, the
    number Qt's 'unicode' gives. Python takes the letter wherever a whole
    number is taken, as C++ takes it where a char16_t is.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLatin1Char'

  #  Qt's '~QLatin1Char()'. Naming it makes this a value class: Python owns
  #  every C++ QLatin1Char behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QLatin1CharD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLatin1Char, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  ch = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ch.GET
  def _getCh(self) -> str:
    """
    Reads Qt's data member 'char QLatin1Char::ch'.
    """
    #  reads the data member char QLatin1Char::ch
    letter = self.uglySide.call('ritual_get_11QLatin1Char2ch')
    return letter.decode('latin-1')

  def toLatin1(self) -> str:
    """
    Calls Qt's 'char QLatin1Char::toLatin1() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#toLatin1

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.
    """
    #  char QLatin1Char::toLatin1() const
    letter = self.uglySide.call('ritual_ZNK11QLatin1Char8toLatin1Ev')
    return letter.decode('latin-1')

  def unicode(self) -> int:
    """
    Calls Qt's 'char16_t QLatin1Char::unicode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#unicode
    """
    #  char16_t QLatin1Char::unicode() const
    return self.uglySide.call('ritual_ZNK11QLatin1Char7unicodeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLatin1Char:
    """
    Gives a new QLatin1Char made by Qt's copy constructor: a C++ QLatin1Char
    of its own, which Python owns, holding what this one holds.
    """
    return QLatin1Char(self)

  def __deepcopy__(self, memo: dict) -> QLatin1Char:
    """As '__copy__': C++ copies a QLatin1Char whole."""
    return QLatin1Char(self)

  def __int__(self) -> int:
    """
    Calls Qt's 'char16_t QLatin1Char::operator char16_t() const', which C++
    calls by itself wherever a char16_t is taken: the number of the letter
    in UTF-16, as 'int(QLatin1Char("a"))' gives 97. Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html

    Returns
    -------

    int
      The number, from 0 to 255: a letter of Latin-1 has the same number
      in UTF-16.
    """
    #  char16_t QLatin1Char::operator char16_t() const
    return self.uglySide.call('ritual_ZNK11QLatin1CharcvDsEv')

  def __index__(self) -> int:
    """
    As '__int__', for Python's places taking a whole number and nothing
    else, as 'hex(QLatin1Char("a"))' or 'range(QLatin1Char("a"))': C++
    takes the letter wherever a char16_t is taken. Written by hand.
    """
    #  char16_t QLatin1Char::operator char16_t() const
    return self.uglySide.call('ritual_ZNK11QLatin1CharcvDsEv')

  @overload(THIS)
  def __eq__(self, rhs: QLatin1Char) -> bool:
    """
    Calls Qt's 'bool operator==(const QLatin1Char &lhs, const QLatin1Char
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator==

    Parameters
    ----------

    rhs : QLatin1Char
      Passed on as a value: Qt reads the C++ QLatin1Char, which stays
      Python's own.
    """
    #  bool operator==(const QLatin1Char &lhs, const QLatin1Char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK11QLatin1CharS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __eq__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator==(const QLatin1Char &lhs, const char &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator==

    Parameters
    ----------

    rhs : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  bool operator==(const QLatin1Char &lhs, const char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK11QLatin1CharRKc',
        CuteMixin._valueOf(self), rhs.encode('latin-1'),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QLatin1Char) -> bool:
    """
    Calls Qt's 'bool operator!=(const QLatin1Char &lhs, const QLatin1Char
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator!=

    Parameters
    ----------

    rhs : QLatin1Char
      Passed on as a value: Qt reads the C++ QLatin1Char, which stays
      Python's own.
    """
    #  bool operator!=(const QLatin1Char &lhs, const QLatin1Char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK11QLatin1CharS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __ne__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator!=(const QLatin1Char &lhs, const char &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator!=

    Parameters
    ----------

    rhs : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  bool operator!=(const QLatin1Char &lhs, const char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK11QLatin1CharRKc',
        CuteMixin._valueOf(self), rhs.encode('latin-1'),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, rhs: QLatin1Char) -> bool:
    """
    Calls Qt's 'bool operator<(const QLatin1Char &lhs, const QLatin1Char
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator<

    Parameters
    ----------

    rhs : QLatin1Char
      Passed on as a value: Qt reads the C++ QLatin1Char, which stays
      Python's own.
    """
    #  bool operator<(const QLatin1Char &lhs, const QLatin1Char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK11QLatin1CharS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __lt__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator<(const QLatin1Char &lhs, const char &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator<

    Parameters
    ----------

    rhs : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  bool operator<(const QLatin1Char &lhs, const char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK11QLatin1CharRKc',
        CuteMixin._valueOf(self), rhs.encode('latin-1'),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QLatin1Char) -> bool:
    """
    Calls Qt's 'bool operator>(const QLatin1Char &lhs, const QLatin1Char
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator>

    Parameters
    ----------

    rhs : QLatin1Char
      Passed on as a value: Qt reads the C++ QLatin1Char, which stays
      Python's own.
    """
    #  bool operator>(const QLatin1Char &lhs, const QLatin1Char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK11QLatin1CharS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __gt__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator>(const QLatin1Char &lhs, const char &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator>

    Parameters
    ----------

    rhs : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  bool operator>(const QLatin1Char &lhs, const char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK11QLatin1CharRKc',
        CuteMixin._valueOf(self), rhs.encode('latin-1'),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QLatin1Char) -> bool:
    """
    Calls Qt's 'bool operator<=(const QLatin1Char &lhs, const QLatin1Char
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator<=

    Parameters
    ----------

    rhs : QLatin1Char
      Passed on as a value: Qt reads the C++ QLatin1Char, which stays
      Python's own.
    """
    #  bool operator<=(const QLatin1Char &lhs, const QLatin1Char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK11QLatin1CharS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __le__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator<=(const QLatin1Char &lhs, const char &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator<=

    Parameters
    ----------

    rhs : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  bool operator<=(const QLatin1Char &lhs, const char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK11QLatin1CharRKc',
        CuteMixin._valueOf(self), rhs.encode('latin-1'),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QLatin1Char) -> bool:
    """
    Calls Qt's 'bool operator>=(const QLatin1Char &lhs, const QLatin1Char
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator>=

    Parameters
    ----------

    rhs : QLatin1Char
      Passed on as a value: Qt reads the C++ QLatin1Char, which stays
      Python's own.
    """
    #  bool operator>=(const QLatin1Char &lhs, const QLatin1Char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK11QLatin1CharS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __ge__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator>=(const QLatin1Char &lhs, const char &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#operator>=

    Parameters
    ----------

    rhs : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  bool operator>=(const QLatin1Char &lhs, const char &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK11QLatin1CharRKc',
        CuteMixin._valueOf(self), rhs.encode('latin-1'),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, c: str) -> None:
    """
    Notes what was given, for Qt's 'QLatin1Char::QLatin1Char(char c)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#QLatin1Char

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  QLatin1Char::QLatin1Char(char c)
    self._noteCreation(QLatin1Char, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QLatin1CharC1Ec', c.encode('latin-1'),
    ))

  @overload(THIS)
  def __init__(self, other: QLatin1Char) -> None:
    """
    Notes what was given, for Qt's 'QLatin1Char::QLatin1Char(const
    QLatin1Char &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1char.html#QLatin1Char

    Parameters
    ----------

    other : QLatin1Char
      Passed on as a value: Qt reads the C++ QLatin1Char, which stays
      Python's own.
    """
    #  QLatin1Char::QLatin1Char(const QLatin1Char &other)
    self._noteCreation(QLatin1Char, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QLatin1CharC1ERKS_', self._valueOf(other),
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
