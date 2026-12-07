"""
QWindowsLocalCodec binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qwindowscodec_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWindowsLocalCodec to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QTextCodec

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QChar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWindowsLocalCodec(QTextCodec):
  """
  The cute side of Qt's QWindowsLocalCodec: a plain Python object standing in
  front of one C++ QWindowsLocalCodec.

  It is built on the cute 'QTextCodec', as Qt's QWindowsLocalCodec is built
  on Qt's QTextCodec, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWindowsLocalCodec that has a ritual and that Python
  can call so far, 4 names in all: 'convertToUnicode', 'convertFromUnicode',
  'name', 'mibEnum'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWindowsLocalCodec::~QWindowsLocalCodec()': the destructor: Python
    never removes a C++ QWindowsLocalCodec.

  What to expect
  --------------

  - The C++ QWindowsLocalCodec is created at the first use, not by
    'QWindowsLocalCodec(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWindowsLocalCodec.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWindowsLocalCodec'

  #  A C++ QWindowsLocalCodec Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWindowsLocalCodec'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bytes, int)
  @overload(bytes, NoneType)
  def convertToUnicode(self, chars: bytes, state: Optional[int]) -> str:
    """
    Calls Qt's 'QString QWindowsLocalCodec::convertToUnicode(const char *a0,
    int a1, ConverterState *a2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowslocalcodec.html#convertToUnicode

    Parameters
    ----------

    chars : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    state : Optional[int]
      The address of a 'QTextCodec::ConverterState', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWindowsLocalCodec::convertToUnicode(const char *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK18QWindowsLocalCodec16convertToUnicodeEPKciPN20QStringCo'
        'nverterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QWindowsLocalCodec16convertToUnicodeEPKciPN20QSt'
          'ringConverterBase5StateE')
    return self.uglySide.call(ritual, chars, len(chars), state)

  @overload(QChar, int, int)
  @overload(QChar, int, NoneType)
  @overload(NoneType, int, int)
  @overload(NoneType, int, NoneType)
  def convertFromUnicode(
      self,
      ch: Optional[QChar],
      uclen: int,
      state: Optional[int],
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QWindowsLocalCodec::convertFromUnicode(const QChar
    *a0, int a1, ConverterState *a2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowslocalcodec.html#convertFromUnicode

    Parameters
    ----------

    ch : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    uclen : int
      Passed on as it is.

    state : Optional[int]
      The address of a 'QTextCodec::ConverterState', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWindowsLocalCodec::convertFromUnicode(const QChar *a0, int
    #      a1, ConverterState *a2) const
    ritual = (
        'ritual_ZNK18QWindowsLocalCodec18convertFromUnicodeEPK5QChariPN20QS'
        'tringConverterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QWindowsLocalCodec18convertFromUnicodeEPK5QChari'
          'PN20QStringConverterBase5StateE')
    address = self.uglySide.call(ritual, self._addressOf(ch), uclen, state)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QWindowsLocalCodec::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowslocalcodec.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWindowsLocalCodec::name() const
    ritual = 'ritual_ZNK18QWindowsLocalCodec4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QWindowsLocalCodec4nameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def mibEnum(self) -> int:
    """
    Calls Qt's 'int QWindowsLocalCodec::mibEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowslocalcodec.html#mibEnum
    """
    #  int QWindowsLocalCodec::mibEnum() const
    ritual = 'ritual_ZNK18QWindowsLocalCodec7mibEnumEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QWindowsLocalCodec7mibEnumEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWindowsLocalCodec::QWindowsLocalCodec()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowslocalcodec.html#QWindowsLocalCodec
    """
    #  QWindowsLocalCodec::QWindowsLocalCodec()
    self._noteCreation(QWindowsLocalCodec, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN18QWindowsLocalCodecC1Ev',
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
