"""
QBig5hkscsCodec binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qbig5codec_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QBig5hkscsCodec to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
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


class QBig5hkscsCodec(QTextCodec):
  """
  The cute side of Qt's QBig5hkscsCodec: a plain Python object standing in
  front of one C++ QBig5hkscsCodec.

  It is built on the cute 'QTextCodec', as Qt's QBig5hkscsCodec is built on
  Qt's QTextCodec, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBig5hkscsCodec that has a ritual and that Python
  can call so far, 8 names in all: '_name', '_aliases', '_mibEnum', 'name',
  'aliases', 'mibEnum', 'convertToUnicode', 'convertFromUnicode'. It can be
  made from Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ QBig5hkscsCodec is created at the first use, not by
    'QBig5hkscsCodec(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBig5hkscsCodec.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _name() -> QByteArray:
    """
    Calls Qt's 'QByteArray QBig5hkscsCodec::_name()'.

    Qt's own words: https://doc.qt.io/qt-6/qbig5hkscscodec.html#_name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QBig5hkscsCodec::_name()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN15QBig5hkscsCodec5_nameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def _aliases() -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QBig5hkscsCodec::_aliases()'.

    Qt's own words: https://doc.qt.io/qt-6/qbig5hkscscodec.html#_aliases

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QBig5hkscsCodec::_aliases()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN15QBig5hkscsCodec8_aliasesEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @staticmethod
  def _mibEnum() -> int:
    """
    Calls Qt's 'int QBig5hkscsCodec::_mibEnum()'.

    Qt's own words: https://doc.qt.io/qt-6/qbig5hkscscodec.html#_mibEnum
    """
    #  int QBig5hkscsCodec::_mibEnum()
    return Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN15QBig5hkscsCodec8_mibEnumEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBig5hkscsCodec'

  #  A C++ QBig5hkscsCodec Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBig5hkscsCodec'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QBig5hkscsCodec::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbig5hkscscodec.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QBig5hkscsCodec::name() const
    ritual = 'ritual_ZNK15QBig5hkscsCodec4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QBig5hkscsCodec4nameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def aliases(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QBig5hkscsCodec::aliases() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbig5hkscscodec.html#aliases

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QBig5hkscsCodec::aliases() const
    ritual = 'ritual_ZNK15QBig5hkscsCodec7aliasesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QBig5hkscsCodec7aliasesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def mibEnum(self) -> int:
    """
    Calls Qt's 'int QBig5hkscsCodec::mibEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbig5hkscscodec.html#mibEnum
    """
    #  int QBig5hkscsCodec::mibEnum() const
    ritual = 'ritual_ZNK15QBig5hkscsCodec7mibEnumEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QBig5hkscsCodec7mibEnumEv'
    return self.uglySide.call(ritual)

  @overload(bytes, int)
  @overload(bytes, NoneType)
  def convertToUnicode(self, chars: bytes, state: Optional[int]) -> str:
    """
    Calls Qt's 'QString QBig5hkscsCodec::convertToUnicode(const char *a0, int
    a1, ConverterState *a2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbig5hkscscodec.html#convertToUnicode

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
    #  QString QBig5hkscsCodec::convertToUnicode(const char *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK15QBig5hkscsCodec16convertToUnicodeEPKciPN20QStringConve'
        'rterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QBig5hkscsCodec16convertToUnicodeEPKciPN20QStrin'
          'gConverterBase5StateE')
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
    Calls Qt's 'QByteArray QBig5hkscsCodec::convertFromUnicode(const QChar
    *a0, int a1, ConverterState *a2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbig5hkscscodec.html#convertFromUnicode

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
    #  QByteArray QBig5hkscsCodec::convertFromUnicode(const QChar *a0, int
    #      a1, ConverterState *a2) const
    ritual = (
        'ritual_ZNK15QBig5hkscsCodec18convertFromUnicodeEPK5QChariPN20QStri'
        'ngConverterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QBig5hkscsCodec18convertFromUnicodeEPK5QChariPN2'
          '0QStringConverterBase5StateE')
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
    Notes what was given, for Qt's 'QBig5hkscsCodec::QBig5hkscsCodec()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbig5hkscscodec.html#QBig5hkscsCodec
    """
    #  QBig5hkscsCodec::QBig5hkscsCodec()
    self._noteCreation(QBig5hkscsCodec, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN15QBig5hkscsCodecC1Ev',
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
