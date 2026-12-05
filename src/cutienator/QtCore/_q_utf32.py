"""
QUtf32 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qstringconverter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QUtf32 to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import DataEndianness

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArray, QByteArrayView, QChar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QUtf32(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUtf32: a plain Python object standing in front of
  one C++ QUtf32.

  C++ hands a QUtf32 around as a copy, so every C++ QUtf32 behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QUtf32 that has a ritual and that Python can call so
  far, 2 names in all: 'convertToUnicode', 'convertFromUnicode'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUtf32::~QUtf32()': the destructor: Python removes its C++ QUtf32
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QUtf32 is created at the first use, not by 'QUtf32(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUtf32 back gives a copy the ritual made for Python,
    in a new cute QUtf32.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QChar, QByteArrayView, int, DataEndianness)
  @overload(QChar, QByteArrayView, NoneType, DataEndianness)
  @overload(NoneType, QByteArrayView, int, DataEndianness)
  @overload(NoneType, QByteArrayView, NoneType, DataEndianness)
  def convertToUnicode(
      out: Optional[QChar],
      in_: QByteArrayView,
      state: Optional[int],
      endian: DataEndianness,
  ) -> Optional[QChar]:
    """
    Calls Qt's 'QChar *QUtf32::convertToUnicode(QChar *out, QByteArrayView
    a1, QStringConverter::State *state, DataEndianness endian)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf32.html#convertToUnicode

    Parameters
    ----------

    out : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    in_ : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    state : Optional[int]
      The address of a 'QStringConverter::State', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    endian : DataEndianness
      Passed on as its number.

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QChar *QUtf32::convertToUnicode(QChar *out, QByteArrayView a1,
    #      QStringConverter::State *state, DataEndianness endian)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN6QUtf3216convertToUnicodeEP5QChar14QByteArrayViewPN20QStr'
        'ingConverterBase5StateE14DataEndianness',
        CuteMixin._addressOf(out), CuteMixin._valueOf(in_), state,
        endian.value,
    )
    from . import QChar
    return QChar._cuteAt(address)

  @staticmethod
  @overload(QByteArrayView, int)
  @overload(QByteArrayView, NoneType)
  @overload(QByteArrayView, int, DataEndianness)
  @overload(QByteArrayView, NoneType, DataEndianness)
  def convertToUnicode(
      in_: QByteArrayView,
      state: Optional[int],
      endian: DataEndianness = DataEndianness.DetectEndianness,
  ) -> str:
    """
    Calls Qt's 'QString QUtf32::convertToUnicode(QByteArrayView a0,
    QStringConverter::State *a1, DataEndianness a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf32.html#convertToUnicode

    Parameters
    ----------

    in_ : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    state : Optional[int]
      The address of a 'QStringConverter::State', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    endian : DataEndianness
      Passed on as its number. May be left out, as in Qt: it is then
      DataEndianness.DetectEndianness.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUtf32::convertToUnicode(QByteArrayView a0,
    #      QStringConverter::State *a1, DataEndianness a2)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN6QUtf3216convertToUnicodeE14QByteArrayViewPN20QStringConv'
        'erterBase5StateE14DataEndianness',
        CuteMixin._valueOf(in_), state, endian.value,
    )

  @staticmethod
  @overload(str, int)
  @overload(str, NoneType)
  @overload(str, int, DataEndianness)
  @overload(str, NoneType, DataEndianness)
  def convertFromUnicode(
      in_: str,
      state: Optional[int],
      endian: DataEndianness = DataEndianness.DetectEndianness,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUtf32::convertFromUnicode(QStringView a0,
    QStringConverter::State *a1, DataEndianness a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf32.html#convertFromUnicode

    Parameters
    ----------

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    state : Optional[int]
      The address of a 'QStringConverter::State', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    endian : DataEndianness
      Passed on as its number. May be left out, as in Qt: it is then
      DataEndianness.DetectEndianness.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QUtf32::convertFromUnicode(QStringView a0,
    #      QStringConverter::State *a1, DataEndianness a2)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN6QUtf3218convertFromUnicodeE11QStringViewPN20QStringConve'
        'rterBase5StateE14DataEndianness',
        in_, state, endian.value,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(object, str, int, DataEndianness)
  @overload(object, str, NoneType, DataEndianness)
  def convertFromUnicode(
      out: object,
      in_: str,
      state: Optional[int],
      endian: DataEndianness,
  ) -> Optional[int]:
    """
    Calls Qt's 'char *QUtf32::convertFromUnicode(char *out, QStringView in,
    QStringConverter::State *state, DataEndianness endian)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf32.html#convertFromUnicode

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

    endian : DataEndianness
      Passed on as its number.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QUtf32::convertFromUnicode(char *out, QStringView in,
    #      QStringConverter::State *state, DataEndianness endian)
    out = CuteMixin._memoryOf(out, ctypes.c_char, True)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN6QUtf3218convertFromUnicodeEPc11QStringViewPN20QStringCon'
        'verterBase5StateE14DataEndianness',
        out[0], in_, state, endian.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUtf32'

  #  Qt's '~QUtf32()'. Naming it makes this a value class: Python owns every
  #  C++ QUtf32 behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QUtf32D1Ev'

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

  def __copy__(self) -> QUtf32:
    """
    Gives a new QUtf32 made by Qt's copy constructor: a C++ QUtf32 of its
    own, which Python owns, holding what this one holds.
    """
    return QUtf32(self)

  def __deepcopy__(self, memo: dict) -> QUtf32:
    """As '__copy__': C++ copies a QUtf32 whole."""
    return QUtf32(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QUtf32::QUtf32()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qutf32.html#QUtf32
    """
    #  QUtf32::QUtf32()
    self._noteCreation(QUtf32, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QUtf32C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QUtf32) -> None:
    """
    Notes what was given, for Qt's 'QUtf32::QUtf32(const QUtf32 &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qutf32.html#QUtf32

    Parameters
    ----------

    other : QUtf32
      Passed on as a value: Qt reads the C++ QUtf32, which stays Python's
      own.
    """
    #  QUtf32::QUtf32(const QUtf32 &other)
    self._noteCreation(QUtf32, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QUtf32C1ERKS_', self._valueOf(other),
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
