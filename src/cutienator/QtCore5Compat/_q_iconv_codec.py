"""
QIconvCodec binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qiconvcodec_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QIconvCodec to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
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


class QIconvCodec(QTextCodec):
  """
  The cute side of Qt's QIconvCodec: a plain Python object standing in front
  of one C++ QIconvCodec.

  It is built on the cute 'QTextCodec', as Qt's QIconvCodec is built on Qt's
  QTextCodec, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QIconvCodec that has a ritual and that Python can
  call so far, 5 names in all: 'convertToUnicode', 'convertFromUnicode',
  'name', 'mibEnum', 'init'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QIconvCodec that Python can read are
  attributes, 1 in all: 'utf16Codec'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIconvCodec::~QIconvCodec()': the destructor: Python never removes
    a C++ QIconvCodec.
  - Qt's 'libiconv_t QIconvCodec::createIconv_t(const char *to, const char
    *from) const': gives a type Python has no way to take yet.

  What to expect
  --------------

  - The C++ QIconvCodec is created at the first use, not by
    'QIconvCodec(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QIconvCodec.
  - Each name of Qt's QIconvCodec that has no cute function yet,
    'createIconv_t', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QIconvCodec, each a class in here as in
  #  C++.

  class IconvState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QIconvCodec::IconvState: a plain Python object
    standing in front of one C++ QIconvCodec::IconvState.

    What exists
    -----------

    Every function of Qt's QIconvCodec::IconvState that has a ritual and that
    Python can call so far, 1 name in all: 'saveChars'. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QIconvCodec::IconvState that Python can read are attributes, 3 in all:
    'buffer', 'bufferLen', 'cd'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QIconvCodec::IconvState::~IconvState()': the destructor: Python
      never removes a C++ QIconvCodec::IconvState.
    - Qt's 'writes the data member char * QIconvCodec::IconvState::buffer': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member libiconv_t QIconvCodec::IconvState::cd': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QIconvCodec::IconvState is created at the first use, not by
      'QIconvCodec::IconvState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QIconvCodec::IconvState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QIconvCodec::IconvState'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QIconvCodec::IconvState, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    buffer = Field()
    bufferLen = Field()
    cd = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @buffer.GET
    def _getBuffer(self) -> Optional[int]:
      """
      Reads Qt's data member 'char * QIconvCodec::IconvState::buffer'.
      """
      #  reads the data member char * QIconvCodec::IconvState::buffer
      return self.uglySide.call(
          'ritual_get_11QIconvCodec10IconvState6buffer',
      )

    @bufferLen.GET
    def _getBufferLen(self) -> int:
      """
      Reads Qt's data member 'int QIconvCodec::IconvState::bufferLen'.
      """
      #  reads the data member int QIconvCodec::IconvState::bufferLen
      return self.uglySide.call(
          'ritual_get_11QIconvCodec10IconvState9bufferLen',
      )

    @cd.GET
    def _getCd(self) -> Optional[int]:
      """
      Reads Qt's data member 'libiconv_t QIconvCodec::IconvState::cd'.
      """
      #  reads the data member libiconv_t QIconvCodec::IconvState::cd
      return self.uglySide.call('ritual_get_11QIconvCodec10IconvState2cd')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @bufferLen.SET
    def _setBufferLen(self, value: int) -> None:
      """
      Writes Qt's data member 'int QIconvCodec::IconvState::bufferLen'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bufferLen', value, int)
      #  writes the data member int QIconvCodec::IconvState::bufferLen
      self.uglySide.call(
          'ritual_set_11QIconvCodec10IconvState9bufferLen', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(object)
    def __init__(self, x: object) -> None:
      """
      Notes what was given, for Qt's
      'QIconvCodec::IconvState::IconvState(libiconv_t x)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qiconvcodec-iconvstate.html#IconvState

      Parameters
      ----------

      x : object
        Memory Qt writes: a writable object with the buffer protocol, as a
        bytearray, a writable memoryview or an array.array, as large as Qt
        needs: Python cannot know how much Qt writes there. Qt is handed
        where it begins. An int is taken as an address and passed on as it
        is, and None as no address.
      """
      #  QIconvCodec::IconvState::IconvState(libiconv_t x)
      x = self._memoryOf(x, None, True)
      self._noteCreation(QIconvCodec.IconvState, lambda: Rituals.callFrom(
          'QtCore5Compat', 'ritual_ZN11QIconvCodec10IconvStateC1EPv', x[0],
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(str, int)
    @overload(NoneType, int)
    def saveChars(self, c: Optional[str], count: int) -> None:
      """
      Calls Qt's 'void QIconvCodec::IconvState::saveChars(const char *c, int
      count)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qiconvcodec-iconvstate.html#saveChars

      Parameters
      ----------

      c : Optional[str]
        Passed on as the bytes of the text. None is passed on as no text.

      count : int
        Passed on as it is.
      """
      #  void QIconvCodec::IconvState::saveChars(const char *c, int count)
      self.uglySide.call(
          'ritual_ZN11QIconvCodec10IconvState9saveCharsEPKci',
          self._bytesOf(c), count,
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIconvCodec'

  #  A C++ QIconvCodec Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QIconvCodec'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIconvCodec, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  utf16Codec = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @utf16Codec.GET
  def _getUtf16Codec(self) -> Optional[QTextCodec]:
    """
    Reads Qt's data member 'QTextCodec * QIconvCodec::utf16Codec'.
    """
    #  reads the data member QTextCodec * QIconvCodec::utf16Codec
    address = self.uglySide.call('ritual_get_11QIconvCodec10utf16Codec')
    return QTextCodec._cuteAt(address)

  @overload(bytes, int)
  @overload(bytes, NoneType)
  def convertToUnicode(self, chars: bytes, convState: Optional[int]) -> str:
    """
    Calls Qt's 'QString QIconvCodec::convertToUnicode(const char *a0, int a1,
    ConverterState *a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconvcodec.html#convertToUnicode

    Parameters
    ----------

    chars : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    convState : Optional[int]
      The address of a 'QTextCodec::ConverterState', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QIconvCodec::convertToUnicode(const char *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK11QIconvCodec16convertToUnicodeEPKciPN20QStringConverter'
        'Base5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QIconvCodec16convertToUnicodeEPKciPN20QStringCon'
          'verterBase5StateE')
    return self.uglySide.call(ritual, chars, len(chars), convState)

  @overload(QChar, int, int)
  @overload(QChar, int, NoneType)
  @overload(NoneType, int, int)
  @overload(NoneType, int, NoneType)
  def convertFromUnicode(
      self,
      uc: Optional[QChar],
      len: int,
      convState: Optional[int],
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QIconvCodec::convertFromUnicode(const QChar *a0,
    int a1, ConverterState *a2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiconvcodec.html#convertFromUnicode

    Parameters
    ----------

    uc : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    len : int
      Passed on as it is.

    convState : Optional[int]
      The address of a 'QTextCodec::ConverterState', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QIconvCodec::convertFromUnicode(const QChar *a0, int a1,
    #      ConverterState *a2) const
    ritual = (
        'ritual_ZNK11QIconvCodec18convertFromUnicodeEPK5QChariPN20QStringCo'
        'nverterBase5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QIconvCodec18convertFromUnicodeEPK5QChariPN20QSt'
          'ringConverterBase5StateE')
    address = self.uglySide.call(ritual, self._addressOf(uc), len, convState)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QIconvCodec::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconvcodec.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QIconvCodec::name() const
    ritual = 'ritual_ZNK11QIconvCodec4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QIconvCodec4nameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def mibEnum(self) -> int:
    """
    Calls Qt's 'int QIconvCodec::mibEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconvcodec.html#mibEnum
    """
    #  int QIconvCodec::mibEnum() const
    ritual = 'ritual_ZNK11QIconvCodec7mibEnumEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QIconvCodec7mibEnumEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @utf16Codec.SET
  def _setUtf16Codec(self, value: QTextCodec) -> None:
    """
    Writes Qt's data member 'QTextCodec * QIconvCodec::utf16Codec'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QTextCodec, NoneType)):
      raise TypeException('utf16Codec', value, QTextCodec, NoneType)
    #  writes the data member QTextCodec * QIconvCodec::utf16Codec
    self.uglySide.call(
        'ritual_set_11QIconvCodec10utf16Codec', self._addressOf(value),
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
    Notes what was given, for Qt's 'QIconvCodec::QIconvCodec()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qiconvcodec.html#QIconvCodec
    """
    #  QIconvCodec::QIconvCodec()
    self._noteCreation(QIconvCodec, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN11QIconvCodecC1Ev',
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

  def init(self) -> None:
    """
    Calls Qt's 'void QIconvCodec::init() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconvcodec.html#init
    """
    #  void QIconvCodec::init() const
    self.uglySide.call('ritual_ZNK11QIconvCodec4initEv')

  @staticmethod
  def createIconv_t(*__, **_) -> Never:
    """
    Qt's 'libiconv_t QIconvCodec::createIconv_t(const char *to, const char
    *from) const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QIconvCodec.createIconv_t' has no cute function yet. Qt's "
        "'libiconv_t QIconvCodec::createIconv_t(const char *to, const char "
        "*from) const': gives a type Python has no way to take yet.")
