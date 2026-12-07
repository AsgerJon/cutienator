"""
QIsciiCodec binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qisciicodec_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QIsciiCodec to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QTextCodec

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QChar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QIsciiCodec(QTextCodec):
  """
  The cute side of Qt's QIsciiCodec: a plain Python object standing in front
  of one C++ QIsciiCodec.

  It is built on the cute 'QTextCodec', as Qt's QIsciiCodec is built on Qt's
  QTextCodec, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QIsciiCodec that has a ritual and that Python can
  call so far, 4 names in all: 'name', 'mibEnum', 'convertToUnicode',
  'convertFromUnicode'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QIsciiCodec that Python can read are attributes, 1
  in all: 'idx'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIsciiCodec::~QIsciiCodec()': the destructor: Python never removes
    a C++ QIsciiCodec.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 leans on 'qTextCodecNameMatch(char
  const*, char const*)', which Qt's source does not mark for use from outside
  Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QIsciiCodec is created at the first use, not by
    'QIsciiCodec(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QIsciiCodec.
  - Each name of Qt's QIsciiCodec that has no cute function yet, 'create',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIsciiCodec'

  #  A C++ QIsciiCodec Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QIsciiCodec'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIsciiCodec, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  idx = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @idx.GET
  def _getIdx(self) -> int:
    """
    Reads Qt's data member 'int QIsciiCodec::idx'.
    """
    #  reads the data member int QIsciiCodec::idx
    return self.uglySide.call('ritual_get_11QIsciiCodec3idx')

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QIsciiCodec::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qisciicodec.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QIsciiCodec::name() const
    ritual = 'ritual_ZNK11QIsciiCodec4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QIsciiCodec4nameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def mibEnum(self) -> int:
    """
    Calls Qt's 'int QIsciiCodec::mibEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qisciicodec.html#mibEnum
    """
    #  int QIsciiCodec::mibEnum() const
    ritual = 'ritual_ZNK11QIsciiCodec7mibEnumEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QIsciiCodec7mibEnumEv'
    return self.uglySide.call(ritual)

  @overload(bytes, int)
  @overload(bytes, NoneType)
  def convertToUnicode(self, chars: bytes, state: Optional[int]) -> str:
    """
    Calls Qt's 'QString QIsciiCodec::convertToUnicode(const char *a0, int a1,
    ConverterState *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qisciicodec.html#convertToUnicode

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
    #  QString QIsciiCodec::convertToUnicode(const char *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK11QIsciiCodec16convertToUnicodeEPKciPN20QStringConverter'
        'Base5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QIsciiCodec16convertToUnicodeEPKciPN20QStringCon'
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
    Calls Qt's 'QByteArray QIsciiCodec::convertFromUnicode(const QChar *a0,
    int a1, ConverterState *a2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qisciicodec.html#convertFromUnicode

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
    #  QByteArray QIsciiCodec::convertFromUnicode(const QChar *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK11QIsciiCodec18convertFromUnicodeEPK5QChariPN20QStringCo'
        'nverterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QIsciiCodec18convertFromUnicodeEPK5QChariPN20QSt'
          'ringConverterBase5StateE')
    address = self.uglySide.call(ritual, self._addressOf(uc), len, state)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @idx.SET
  def _setIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIsciiCodec::idx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('idx', value, int)
    #  writes the data member int QIsciiCodec::idx
    self.uglySide.call('ritual_set_11QIsciiCodec3idx', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, i: int) -> None:
    """
    Notes what was given, for Qt's 'QIsciiCodec::QIsciiCodec(int i)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qisciicodec.html#QIsciiCodec

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  QIsciiCodec::QIsciiCodec(int i)
    self._noteCreation(QIsciiCodec, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN11QIsciiCodecC1Ei', i,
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
  def create(*__, **_) -> Never:
    """
    Qt's 'QTextCodec *QIsciiCodec::create(const char *name)': leans on
    'qTextCodecNameMatch(char const*, char const*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QIsciiCodec.create' has no cute function yet. Qt's 'QTextCodec "
        "*QIsciiCodec::create(const char *name)': leans on "
        "'qTextCodecNameMatch(char const*, char const*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
