"""
QSjisCodec binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qsjiscodec_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSjisCodec to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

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


class QSjisCodec(QTextCodec):
  """
  The cute side of Qt's QSjisCodec: a plain Python object standing in front
  of one C++ QSjisCodec.

  It is built on the cute 'QTextCodec', as Qt's QSjisCodec is built on Qt's
  QTextCodec, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSjisCodec that has a ritual and that Python can
  call so far, 8 names in all: '_name', '_aliases', '_mibEnum', 'name',
  'aliases', 'mibEnum', 'convertToUnicode', 'convertFromUnicode'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSjisCodec that Python can read are attributes, 1 in all: 'conv'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSjisCodec::~QSjisCodec()': the destructor: Python never removes a
    C++ QSjisCodec.

  What to expect
  --------------

  - The C++ QSjisCodec is created at the first use, not by 'QSjisCodec(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSjisCodec.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _name() -> QByteArray:
    """
    Calls Qt's 'QByteArray QSjisCodec::_name()'.

    Qt's own words: https://doc.qt.io/qt-6/qsjiscodec.html#_name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSjisCodec::_name()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QSjisCodec5_nameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def _aliases() -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QSjisCodec::_aliases()'.

    Qt's own words: https://doc.qt.io/qt-6/qsjiscodec.html#_aliases

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QSjisCodec::_aliases()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QSjisCodec8_aliasesEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @staticmethod
  def _mibEnum() -> int:
    """
    Calls Qt's 'int QSjisCodec::_mibEnum()'.

    Qt's own words: https://doc.qt.io/qt-6/qsjiscodec.html#_mibEnum
    """
    #  int QSjisCodec::_mibEnum()
    return Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QSjisCodec8_mibEnumEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSjisCodec'

  #  A C++ QSjisCodec Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSjisCodec'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSjisCodec, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  conv = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @conv.GET
  def _getConv(self) -> Optional[QJpUnicodeConv]:
    """
    Reads Qt's data member 'const QJpUnicodeConv * QSjisCodec::conv'.
    """
    #  reads the data member const QJpUnicodeConv * QSjisCodec::conv
    address = self.uglySide.call('ritual_get_10QSjisCodec4conv')
    from . import QJpUnicodeConv
    return QJpUnicodeConv._cuteAt(address)

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSjisCodec::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsjiscodec.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSjisCodec::name() const
    ritual = 'ritual_ZNK10QSjisCodec4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QSjisCodec4nameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def aliases(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QSjisCodec::aliases() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsjiscodec.html#aliases

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QSjisCodec::aliases() const
    ritual = 'ritual_ZNK10QSjisCodec7aliasesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QSjisCodec7aliasesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def mibEnum(self) -> int:
    """
    Calls Qt's 'int QSjisCodec::mibEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsjiscodec.html#mibEnum
    """
    #  int QSjisCodec::mibEnum() const
    ritual = 'ritual_ZNK10QSjisCodec7mibEnumEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QSjisCodec7mibEnumEv'
    return self.uglySide.call(ritual)

  @overload(bytes, int)
  @overload(bytes, NoneType)
  def convertToUnicode(self, chars: bytes, state: Optional[int]) -> str:
    """
    Calls Qt's 'QString QSjisCodec::convertToUnicode(const char *a0, int a1,
    ConverterState *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsjiscodec.html#convertToUnicode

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
    #  QString QSjisCodec::convertToUnicode(const char *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK10QSjisCodec16convertToUnicodeEPKciPN20QStringConverterB'
        'ase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10QSjisCodec16convertToUnicodeEPKciPN20QStringConv'
          'erterBase5StateE')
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
    Calls Qt's 'QByteArray QSjisCodec::convertFromUnicode(const QChar *a0,
    int a1, ConverterState *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsjiscodec.html#convertFromUnicode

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
    #  QByteArray QSjisCodec::convertFromUnicode(const QChar *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK10QSjisCodec18convertFromUnicodeEPK5QChariPN20QStringCon'
        'verterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10QSjisCodec18convertFromUnicodeEPK5QChariPN20QStr'
          'ingConverterBase5StateE')
    address = self.uglySide.call(ritual, self._addressOf(uc), len, state)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @conv.SET
  def _setConv(self, value: QJpUnicodeConv) -> None:
    """
    Writes Qt's data member 'const QJpUnicodeConv * QSjisCodec::conv'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QJpUnicodeConv
    if not isinstance(value, (QJpUnicodeConv, NoneType)):
      raise TypeException('conv', value, QJpUnicodeConv, NoneType)
    #  writes the data member const QJpUnicodeConv * QSjisCodec::conv
    self.uglySide.call(
        'ritual_set_10QSjisCodec4conv', self._addressOf(value),
    )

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
    Notes what was given, for Qt's 'QSjisCodec::QSjisCodec()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsjiscodec.html#QSjisCodec
    """
    #  QSjisCodec::QSjisCodec()
    self._noteCreation(QSjisCodec, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QSjisCodecC1Ev',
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
