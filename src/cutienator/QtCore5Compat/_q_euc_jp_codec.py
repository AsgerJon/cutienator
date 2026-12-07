"""
QEucJpCodec binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qeucjpcodec_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QEucJpCodec to be private: it declares the class in a header it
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


class QEucJpCodec(QTextCodec):
  """
  The cute side of Qt's QEucJpCodec: a plain Python object standing in front
  of one C++ QEucJpCodec.

  It is built on the cute 'QTextCodec', as Qt's QEucJpCodec is built on Qt's
  QTextCodec, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QEucJpCodec that has a ritual and that Python can
  call so far, 8 names in all: '_name', '_aliases', '_mibEnum', 'name',
  'aliases', 'mibEnum', 'convertToUnicode', 'convertFromUnicode'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QEucJpCodec that Python can read are attributes, 1 in all: 'conv'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QEucJpCodec::~QEucJpCodec()': the destructor: Python never removes
    a C++ QEucJpCodec.

  What to expect
  --------------

  - The C++ QEucJpCodec is created at the first use, not by
    'QEucJpCodec(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QEucJpCodec.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _name() -> QByteArray:
    """
    Calls Qt's 'QByteArray QEucJpCodec::_name()'.

    Qt's own words: https://doc.qt.io/qt-6/qeucjpcodec.html#_name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QEucJpCodec::_name()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN11QEucJpCodec5_nameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def _aliases() -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QEucJpCodec::_aliases()'.

    Qt's own words: https://doc.qt.io/qt-6/qeucjpcodec.html#_aliases

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QEucJpCodec::_aliases()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN11QEucJpCodec8_aliasesEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @staticmethod
  def _mibEnum() -> int:
    """
    Calls Qt's 'int QEucJpCodec::_mibEnum()'.

    Qt's own words: https://doc.qt.io/qt-6/qeucjpcodec.html#_mibEnum
    """
    #  int QEucJpCodec::_mibEnum()
    return Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN11QEucJpCodec8_mibEnumEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEucJpCodec'

  #  A C++ QEucJpCodec Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QEucJpCodec'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QEucJpCodec, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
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
    Reads Qt's data member 'const QJpUnicodeConv * QEucJpCodec::conv'.
    """
    #  reads the data member const QJpUnicodeConv * QEucJpCodec::conv
    address = self.uglySide.call('ritual_get_11QEucJpCodec4conv')
    from . import QJpUnicodeConv
    return QJpUnicodeConv._cuteAt(address)

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QEucJpCodec::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qeucjpcodec.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QEucJpCodec::name() const
    ritual = 'ritual_ZNK11QEucJpCodec4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QEucJpCodec4nameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def aliases(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QEucJpCodec::aliases() const'.

    Qt's own words: https://doc.qt.io/qt-6/qeucjpcodec.html#aliases

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QEucJpCodec::aliases() const
    ritual = 'ritual_ZNK11QEucJpCodec7aliasesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QEucJpCodec7aliasesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def mibEnum(self) -> int:
    """
    Calls Qt's 'int QEucJpCodec::mibEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qeucjpcodec.html#mibEnum
    """
    #  int QEucJpCodec::mibEnum() const
    ritual = 'ritual_ZNK11QEucJpCodec7mibEnumEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QEucJpCodec7mibEnumEv'
    return self.uglySide.call(ritual)

  @overload(bytes, int)
  @overload(bytes, NoneType)
  def convertToUnicode(self, chars: bytes, state: Optional[int]) -> str:
    """
    Calls Qt's 'QString QEucJpCodec::convertToUnicode(const char *a0, int a1,
    ConverterState *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qeucjpcodec.html#convertToUnicode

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
    #  QString QEucJpCodec::convertToUnicode(const char *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK11QEucJpCodec16convertToUnicodeEPKciPN20QStringConverter'
        'Base5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QEucJpCodec16convertToUnicodeEPKciPN20QStringCon'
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
    Calls Qt's 'QByteArray QEucJpCodec::convertFromUnicode(const QChar *a0,
    int a1, ConverterState *a2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeucjpcodec.html#convertFromUnicode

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
    #  QByteArray QEucJpCodec::convertFromUnicode(const QChar *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK11QEucJpCodec18convertFromUnicodeEPK5QChariPN20QStringCo'
        'nverterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QEucJpCodec18convertFromUnicodeEPK5QChariPN20QSt'
          'ringConverterBase5StateE')
    address = self.uglySide.call(ritual, self._addressOf(uc), len, state)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @conv.SET
  def _setConv(self, value: QJpUnicodeConv) -> None:
    """
    Writes Qt's data member 'const QJpUnicodeConv * QEucJpCodec::conv'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QJpUnicodeConv
    if not isinstance(value, (QJpUnicodeConv, NoneType)):
      raise TypeException('conv', value, QJpUnicodeConv, NoneType)
    #  writes the data member const QJpUnicodeConv * QEucJpCodec::conv
    self.uglySide.call(
        'ritual_set_11QEucJpCodec4conv', self._addressOf(value),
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
    Notes what was given, for Qt's 'QEucJpCodec::QEucJpCodec()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qeucjpcodec.html#QEucJpCodec
    """
    #  QEucJpCodec::QEucJpCodec()
    self._noteCreation(QEucJpCodec, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN11QEucJpCodecC1Ev',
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
