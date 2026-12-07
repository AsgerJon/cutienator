"""
QUtf32Codec binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qutfcodec_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QUtf32Codec to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import DataEndianness, QList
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


class QUtf32Codec(QTextCodec):
  """
  The cute side of Qt's QUtf32Codec: a plain Python object standing in front
  of one C++ QUtf32Codec.

  It is built on the cute 'QTextCodec', as Qt's QUtf32Codec is built on Qt's
  QTextCodec, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QUtf32Codec that has a ritual and that Python can
  call so far, 5 names in all: 'name', 'aliases', 'mibEnum',
  'convertToUnicode', 'convertFromUnicode'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QUtf32Codec that Python can
  read are attributes, 1 in all: 'e'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUtf32Codec::~QUtf32Codec()': the destructor: Python never removes
    a C++ QUtf32Codec.

  What to expect
  --------------

  - The C++ QUtf32Codec is created at the first use, not by
    'QUtf32Codec(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QUtf32Codec.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUtf32Codec'

  #  A C++ QUtf32Codec Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QUtf32Codec'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUtf32Codec, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  e = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @e.GET
  def _getE(self) -> DataEndianness:
    """
    Reads Qt's data member 'DataEndianness QUtf32Codec::e'.
    """
    #  reads the data member DataEndianness QUtf32Codec::e
    return DataEndianness(self.uglySide.call('ritual_get_11QUtf32Codec1e'))

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUtf32Codec::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qutf32codec.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QUtf32Codec::name() const
    ritual = 'ritual_ZNK11QUtf32Codec4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QUtf32Codec4nameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def aliases(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QUtf32Codec::aliases() const'.

    Qt's own words: https://doc.qt.io/qt-6/qutf32codec.html#aliases

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QUtf32Codec::aliases() const
    ritual = 'ritual_ZNK11QUtf32Codec7aliasesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QUtf32Codec7aliasesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def mibEnum(self) -> int:
    """
    Calls Qt's 'int QUtf32Codec::mibEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qutf32codec.html#mibEnum
    """
    #  int QUtf32Codec::mibEnum() const
    ritual = 'ritual_ZNK11QUtf32Codec7mibEnumEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QUtf32Codec7mibEnumEv'
    return self.uglySide.call(ritual)

  @overload(bytes, int)
  @overload(bytes, NoneType)
  def convertToUnicode(self, chars: bytes, state: Optional[int]) -> str:
    """
    Calls Qt's 'QString QUtf32Codec::convertToUnicode(const char *a0, int a1,
    ConverterState *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qutf32codec.html#convertToUnicode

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
    #  QString QUtf32Codec::convertToUnicode(const char *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK11QUtf32Codec16convertToUnicodeEPKciPN20QStringConverter'
        'Base5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QUtf32Codec16convertToUnicodeEPKciPN20QStringCon'
          'verterBase5StateE')
    return self.uglySide.call(ritual, chars, len(chars), state)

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
    Calls Qt's 'QByteArray QUtf32Codec::convertFromUnicode(const QChar *a0,
    int a1, ConverterState *a2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qutf32codec.html#convertFromUnicode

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
    #  QByteArray QUtf32Codec::convertFromUnicode(const QChar *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK11QUtf32Codec18convertFromUnicodeEPK5QChariPN20QStringCo'
        'nverterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QUtf32Codec18convertFromUnicodeEPK5QChariPN20QSt'
          'ringConverterBase5StateE')
    address = self.uglySide.call(ritual, self._addressOf(uc), len, state)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @e.SET
  def _setE(self, value: DataEndianness) -> None:
    """
    Writes Qt's data member 'DataEndianness QUtf32Codec::e'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, DataEndianness):
      raise TypeException('e', value, DataEndianness)
    #  writes the data member DataEndianness QUtf32Codec::e
    self.uglySide.call('ritual_set_11QUtf32Codec1e', value.value)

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
    Notes what was given, for Qt's 'QUtf32Codec::QUtf32Codec()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qutf32codec.html#QUtf32Codec
    """
    #  QUtf32Codec::QUtf32Codec()
    self._noteCreation(QUtf32Codec, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN11QUtf32CodecC1Ev',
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
