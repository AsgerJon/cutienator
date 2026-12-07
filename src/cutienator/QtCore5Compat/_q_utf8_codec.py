"""
QUtf8Codec binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qutfcodec_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QUtf8Codec to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QTextCodec

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QChar, QString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QUtf8Codec(QTextCodec):
  """
  The cute side of Qt's QUtf8Codec: a plain Python object standing in front
  of one C++ QUtf8Codec.

  It is built on the cute 'QTextCodec', as Qt's QUtf8Codec is built on Qt's
  QTextCodec, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QUtf8Codec that has a ritual and that Python can
  call so far, 4 names in all: 'name', 'mibEnum', 'convertToUnicode',
  'convertFromUnicode'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUtf8Codec::~QUtf8Codec()': the destructor: Python never removes a
    C++ QUtf8Codec.

  What to expect
  --------------

  - The C++ QUtf8Codec is created at the first use, not by 'QUtf8Codec(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QUtf8Codec.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUtf8Codec'

  #  A C++ QUtf8Codec Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QUtf8Codec'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUtf8Codec::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8codec.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QUtf8Codec::name() const
    ritual = 'ritual_ZNK10QUtf8Codec4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QUtf8Codec4nameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def mibEnum(self) -> int:
    """
    Calls Qt's 'int QUtf8Codec::mibEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8codec.html#mibEnum
    """
    #  int QUtf8Codec::mibEnum() const
    ritual = 'ritual_ZNK10QUtf8Codec7mibEnumEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QUtf8Codec7mibEnumEv'
    return self.uglySide.call(ritual)

  @overload(bytes, int)
  @overload(bytes, NoneType)
  def convertToUnicode(self, chars: bytes, state: Optional[int]) -> str:
    """
    Calls Qt's 'QString QUtf8Codec::convertToUnicode(const char *a0, int a1,
    ConverterState *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8codec.html#convertToUnicode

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
    #  QString QUtf8Codec::convertToUnicode(const char *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK10QUtf8Codec16convertToUnicodeEPKciPN20QStringConverterB'
        'ase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10QUtf8Codec16convertToUnicodeEPKciPN20QStringConv'
          'erterBase5StateE')
    return self.uglySide.call(ritual, chars, len(chars), state)

  @overload(QString, bytes, int)
  @overload(QString, bytes, NoneType)
  @overload(NoneType, bytes, int)
  @overload(NoneType, bytes, NoneType)
  def convertToUnicode(
      self,
      target: Optional[QString],
      chars: bytes,
      state: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QUtf8Codec::convertToUnicode(QString *target, const char
    *a1, int a2, ConverterState *a3) const'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8codec.html#convertToUnicode

    Parameters
    ----------

    target : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    chars : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    state : Optional[int]
      The address of a 'QTextCodec::ConverterState', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QUtf8Codec::convertToUnicode(QString *target, const char *a1, int
    #      a2, ConverterState *a3) const
    self.uglySide.call(
        'ritual_ZNK10QUtf8Codec16convertToUnicodeEP7QStringPKciPN20QStringC'
        'onverterBase5StateE',
        self._addressOf(target), chars, len(chars), state,
    )

  @overload(QChar, int, int)
  @overload(QChar, int, NoneType)
  @overload(NoneType, int, int)
  @overload(NoneType, int, NoneType)
  def convertFromUnicode(
      self,
      uc: Optional[QChar],
      len: int,
      state: Optional[int],
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUtf8Codec::convertFromUnicode(const QChar *a0,
    int a1, ConverterState *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8codec.html#convertFromUnicode

    Parameters
    ----------

    uc : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    len : int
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
    #  QByteArray QUtf8Codec::convertFromUnicode(const QChar *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK10QUtf8Codec18convertFromUnicodeEPK5QChariPN20QStringCon'
        'verterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10QUtf8Codec18convertFromUnicodeEPK5QChariPN20QStr'
          'ingConverterBase5StateE')
    address = self.uglySide.call(ritual, self._addressOf(uc), len, state)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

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
    Notes what was given, for Qt's 'QUtf8Codec::QUtf8Codec()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qutf8codec.html#QUtf8Codec
    """
    #  QUtf8Codec::QUtf8Codec()
    self._noteCreation(QUtf8Codec, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QUtf8CodecC1Ev',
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
