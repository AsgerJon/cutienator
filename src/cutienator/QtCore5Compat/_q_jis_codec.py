"""
QJisCodec binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qjiscodec_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QJisCodec to be private: it declares the class in a header it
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


class QJisCodec(QTextCodec):
  """
  The cute side of Qt's QJisCodec: a plain Python object standing in front of
  one C++ QJisCodec.

  It is built on the cute 'QTextCodec', as Qt's QJisCodec is built on Qt's
  QTextCodec, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QJisCodec that has a ritual and that Python can call
  so far, 8 names in all: '_name', '_aliases', '_mibEnum', 'name', 'aliases',
  'mibEnum', 'convertToUnicode', 'convertFromUnicode'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QJisCodec that
  Python can read are attributes, 1 in all: 'conv'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJisCodec::~QJisCodec()': the destructor: Python never removes a
    C++ QJisCodec.

  What to expect
  --------------

  - The C++ QJisCodec is created at the first use, not by 'QJisCodec(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QJisCodec.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _name() -> QByteArray:
    """
    Calls Qt's 'QByteArray QJisCodec::_name()'.

    Qt's own words: https://doc.qt.io/qt-6/qjiscodec.html#_name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QJisCodec::_name()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN9QJisCodec5_nameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def _aliases() -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QJisCodec::_aliases()'.

    Qt's own words: https://doc.qt.io/qt-6/qjiscodec.html#_aliases

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QJisCodec::_aliases()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN9QJisCodec8_aliasesEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @staticmethod
  def _mibEnum() -> int:
    """
    Calls Qt's 'int QJisCodec::_mibEnum()'.

    Qt's own words: https://doc.qt.io/qt-6/qjiscodec.html#_mibEnum
    """
    #  int QJisCodec::_mibEnum()
    return Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN9QJisCodec8_mibEnumEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJisCodec'

  #  A C++ QJisCodec Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QJisCodec'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QJisCodec, each read and written by rituals of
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
    Reads Qt's data member 'const QJpUnicodeConv * QJisCodec::conv'.
    """
    #  reads the data member const QJpUnicodeConv * QJisCodec::conv
    address = self.uglySide.call('ritual_get_9QJisCodec4conv')
    from . import QJpUnicodeConv
    return QJpUnicodeConv._cuteAt(address)

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QJisCodec::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjiscodec.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QJisCodec::name() const
    ritual = 'ritual_ZNK9QJisCodec4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QJisCodec4nameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def aliases(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QJisCodec::aliases() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjiscodec.html#aliases

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QJisCodec::aliases() const
    ritual = 'ritual_ZNK9QJisCodec7aliasesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QJisCodec7aliasesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def mibEnum(self) -> int:
    """
    Calls Qt's 'int QJisCodec::mibEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjiscodec.html#mibEnum
    """
    #  int QJisCodec::mibEnum() const
    ritual = 'ritual_ZNK9QJisCodec7mibEnumEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QJisCodec7mibEnumEv'
    return self.uglySide.call(ritual)

  @overload(bytes, int)
  @overload(bytes, NoneType)
  def convertToUnicode(self, chars: bytes, cs: Optional[int]) -> str:
    """
    Calls Qt's 'QString QJisCodec::convertToUnicode(const char *a0, int a1,
    ConverterState *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjiscodec.html#convertToUnicode

    Parameters
    ----------

    chars : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    cs : Optional[int]
      The address of a 'QTextCodec::ConverterState', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJisCodec::convertToUnicode(const char *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK9QJisCodec16convertToUnicodeEPKciPN20QStringConverterBas'
        'e5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9QJisCodec16convertToUnicodeEPKciPN20QStringConver'
          'terBase5StateE')
    return self.uglySide.call(ritual, chars, len(chars), cs)

  @overload(QChar, int, int)
  @overload(QChar, int, NoneType)
  @overload(NoneType, int, int)
  @overload(NoneType, int, NoneType)
  def convertFromUnicode(
      self,
      uc: Optional[QChar],
      len: int,
      cs: Optional[int],
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QJisCodec::convertFromUnicode(const QChar *a0, int
    a1, ConverterState *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjiscodec.html#convertFromUnicode

    Parameters
    ----------

    uc : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    len : int
      Passed on as it is.

    cs : Optional[int]
      The address of a 'QTextCodec::ConverterState', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QJisCodec::convertFromUnicode(const QChar *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK9QJisCodec18convertFromUnicodeEPK5QChariPN20QStringConve'
        'rterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9QJisCodec18convertFromUnicodeEPK5QChariPN20QStrin'
          'gConverterBase5StateE')
    address = self.uglySide.call(ritual, self._addressOf(uc), len, cs)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @conv.SET
  def _setConv(self, value: QJpUnicodeConv) -> None:
    """
    Writes Qt's data member 'const QJpUnicodeConv * QJisCodec::conv'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QJpUnicodeConv
    if not isinstance(value, (QJpUnicodeConv, NoneType)):
      raise TypeException('conv', value, QJpUnicodeConv, NoneType)
    #  writes the data member const QJpUnicodeConv * QJisCodec::conv
    self.uglySide.call('ritual_set_9QJisCodec4conv', self._addressOf(value))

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
    Notes what was given, for Qt's 'QJisCodec::QJisCodec()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjiscodec.html#QJisCodec
    """
    #  QJisCodec::QJisCodec()
    self._noteCreation(QJisCodec, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN9QJisCodecC1Ev',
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
