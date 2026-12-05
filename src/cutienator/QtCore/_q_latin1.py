"""
QLatin1 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qstringconverter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QLatin1 to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLatin1(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLatin1: a plain Python object standing in front of
  one C++ QLatin1.

  C++ hands a QLatin1 around as a copy, so every C++ QLatin1 behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLatin1 that has a ritual and that Python can call
  so far, 1 name in all: 'convertFromUnicode'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLatin1::~QLatin1()': the destructor: Python removes its C++
    QLatin1 by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 2 leans on 'qt_from_latin1(char16_t*,
  char const*, unsigned long)', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken; 1 takes or gives a type
  that cannot be passed yet.

  What to expect
  --------------

  - The C++ QLatin1 is created at the first use, not by 'QLatin1(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLatin1 back gives a copy the ritual made for Python,
    in a new cute QLatin1.
  - Each name of Qt's QLatin1 that has no cute function yet,
    'convertToUnicode', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(object, str, int)
  @overload(object, str, NoneType)
  def convertFromUnicode(
      out: object,
      in_: str,
      state: Optional[int],
  ) -> Optional[int]:
    """
    Calls Qt's 'char *QLatin1::convertFromUnicode(char *out, QStringView in,
    QStringConverter::State *state)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1.html#convertFromUnicode

    Parameters
    ----------

    out : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    state : Optional[int]
      The address of a 'QStringConverter::State', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QLatin1::convertFromUnicode(char *out, QStringView in,
    #      QStringConverter::State *state)
    out = CuteMixin._memoryOf(out, ctypes.c_char, True)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QLatin118convertFromUnicodeEPc11QStringViewPN20QStringCo'
        'nverterBase5StateE',
        out[0], in_, state,
    )

  @staticmethod
  @overload(object, str)
  def convertFromUnicode(out: object, in_: str) -> Optional[int]:
    """
    Calls Qt's 'char *QLatin1::convertFromUnicode(char *out, QStringView
    in)'.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1.html#convertFromUnicode

    Parameters
    ----------

    out : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QLatin1::convertFromUnicode(char *out, QStringView in)
    out = CuteMixin._memoryOf(out, ctypes.c_char, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QLatin118convertFromUnicodeEPc11QStringView',
        out[0], in_,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLatin1'

  #  Qt's '~QLatin1()'. Naming it makes this a value class: Python owns every
  #  C++ QLatin1 behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QLatin1D1Ev'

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

  def __copy__(self) -> QLatin1:
    """
    Gives a new QLatin1 made by Qt's copy constructor: a C++ QLatin1 of its
    own, which Python owns, holding what this one holds.
    """
    return QLatin1(self)

  def __deepcopy__(self, memo: dict) -> QLatin1:
    """As '__copy__': C++ copies a QLatin1 whole."""
    return QLatin1(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLatin1::QLatin1()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1.html#QLatin1
    """
    #  QLatin1::QLatin1()
    self._noteCreation(QLatin1, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QLatin1C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLatin1) -> None:
    """
    Notes what was given, for Qt's 'QLatin1::QLatin1(const QLatin1 &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlatin1.html#QLatin1

    Parameters
    ----------

    other : QLatin1
      Passed on as a value: Qt reads the C++ QLatin1, which stays Python's
      own.
    """
    #  QLatin1::QLatin1(const QLatin1 &other)
    self._noteCreation(QLatin1, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QLatin1C1ERKS_', self._valueOf(other),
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

  @staticmethod
  def convertToUnicode(*__, **_) -> Never:
    """
    - Qt's 'char16_t *QLatin1::convertToUnicode(char16_t *dst,
      QLatin1StringView in)': takes or gives a type that cannot be passed
      yet: char16_t *.
    - Qt's 'QChar *QLatin1::convertToUnicode(QChar *buffer, QLatin1StringView
      in)': leans on 'qt_from_latin1(char16_t*, char const*, unsigned long)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    - Qt's 'QChar *QLatin1::convertToUnicode(QChar *dst, QByteArrayView in,
      QStringConverter::State *state)': leans on 'qt_from_latin1(char16_t*,
      char const*, unsigned long)', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLatin1.convertToUnicode' has no cute function yet. Qt's "
        "'char16_t *QLatin1::convertToUnicode(char16_t *dst, "
        "QLatin1StringView in)': takes or gives a type that cannot be "
        "passed yet: char16_t *. Qt's 'QChar "
        "*QLatin1::convertToUnicode(QChar *buffer, QLatin1StringView in)': "
        "leans on 'qt_from_latin1(char16_t*, char const*, unsigned long)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken. Qt's 'QChar "
        "*QLatin1::convertToUnicode(QChar *dst, QByteArrayView in, "
        "QStringConverter::State *state)': leans on "
        "'qt_from_latin1(char16_t*, char const*, unsigned long)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
