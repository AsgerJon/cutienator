"""
QTextCodec binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/qtextcodec.h, Qt 6.12.0. Changes made here are lost, save
#  'fromUnicode', 'convertFromUnicode', written by hand on 2026-12-17, and
#  'makeDecoder', 'makeEncoder', written by hand on 2026-12-17, and
#  'ConversionFlags', 'ConverterState', 'ConvertInvalidToNull',
#  'DefaultConversion', 'IgnoreHeader', written by hand on 2026-12-17, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringConverterBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QChar
  from . import QTextDecoder, QTextEncoder
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextCodec(QStringConverterBase):
  """
  The cute side of Qt's QTextCodec: a plain Python object standing in front
  of one C++ QTextCodec.

  It is built on the cute 'QStringConverterBase', as Qt's QTextCodec is built
  on Qt's QStringConverterBase, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTextCodec that has a ritual and that Python can
  call so far, 19 names in all: 'codecForName', 'codecForMib',
  'availableCodecs', 'availableMibs', 'codecForLocale', 'setCodecForLocale',
  'codecForTr', 'codecForHtml', 'codecForUtfText', 'canEncode', 'toUnicode',
  'fromUnicode', 'makeDecoder', 'makeEncoder', 'name', 'aliases', 'mibEnum',
  'convertToUnicode', 'convertFromUnicode'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QTextCodec::canEncode(QStringView a0) const': takes in Python
    what 'bool QTextCodec::canEncode(const QString &a0) const' takes.
  - Qt's 'QByteArray QTextCodec::fromUnicode(QStringView uc) const': takes in
    Python what 'QByteArray QTextCodec::fromUnicode(const QString &uc) const'
    takes.
  - Qt's 'QTextCodec::~QTextCodec()': the destructor: Python never removes a
    C++ QTextCodec.

  What has no ritual
  ------------------

  2 of the 32 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QTextCodec is created at the first use, not by 'QTextCodec(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTextCodec.
  - A class of a program built on QTextCodec writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  Qt's names here for two classes of QStringConverterBase: 'using
  #  ConversionFlags = QStringConverterBase::Flags;' and 'using
  #  ConverterState = QStringConverterBase::State;'.
  ConversionFlags = QStringConverterBase.Flags
  ConverterState = QStringConverterBase.State

  #  Three flags by the names they had in Qt 5, as Qt writes them out.
  ConvertInvalidToNull = QStringConverterBase.Flag.ConvertInvalidToNull
  DefaultConversion = QStringConverterBase.Flag.WriteBom
  IgnoreHeader = QStringConverterBase.Flag.ConvertInitialBom

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArray)
  def codecForName(name: QByteArray) -> Optional[QTextCodec]:
    """
    Calls Qt's 'QTextCodec *QTextCodec::codecForName(const QByteArray
    &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#codecForName

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QTextCodec]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextCodec *QTextCodec::codecForName(const QByteArray &name)
    address = Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN10QTextCodec12codecForNameERK10QByteArray',
        CuteMixin._valueOf(name),
    )
    return QTextCodec._cuteAt(address)

  @staticmethod
  @overload(str)
  @overload(NoneType)
  def codecForName(name: Optional[str]) -> Optional[QTextCodec]:
    """
    Calls Qt's 'QTextCodec *QTextCodec::codecForName(const char *name)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#codecForName

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[QTextCodec]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextCodec *QTextCodec::codecForName(const char *name)
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QTextCodec12codecForNameEPKc',
        CuteMixin._bytesOf(name),
    )
    return QTextCodec._cuteAt(address)

  @staticmethod
  @overload(int)
  def codecForMib(mib: int) -> Optional[QTextCodec]:
    """
    Calls Qt's 'QTextCodec *QTextCodec::codecForMib(int mib)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#codecForMib

    Parameters
    ----------

    mib : int
      Passed on as it is.

    Returns
    -------

    Optional[QTextCodec]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextCodec *QTextCodec::codecForMib(int mib)
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QTextCodec11codecForMibEi', mib,
    )
    return QTextCodec._cuteAt(address)

  @staticmethod
  def availableCodecs() -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QTextCodec::availableCodecs()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#availableCodecs

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QTextCodec::availableCodecs()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QTextCodec15availableCodecsEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @staticmethod
  def availableMibs() -> QList[int]:
    """
    Calls Qt's 'QList<int> QTextCodec::availableMibs()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#availableMibs

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QTextCodec::availableMibs()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QTextCodec13availableMibsEv',
    )
    return QList[int]._cuteOwning(address)

  @staticmethod
  def codecForLocale() -> Optional[QTextCodec]:
    """
    Calls Qt's 'QTextCodec *QTextCodec::codecForLocale()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#codecForLocale

    Returns
    -------

    Optional[QTextCodec]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextCodec *QTextCodec::codecForLocale()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QTextCodec14codecForLocaleEv',
    )
    return QTextCodec._cuteAt(address)

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def setCodecForLocale(c: Optional[QTextCodec]) -> None:
    """
    Calls Qt's 'void QTextCodec::setCodecForLocale(QTextCodec *c)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#setCodecForLocale

    Parameters
    ----------

    c : Optional[QTextCodec]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextCodec::setCodecForLocale(QTextCodec *c)
    Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QTextCodec17setCodecForLocaleEPS_',
        CuteMixin._addressOf(c),
    )

  @staticmethod
  def codecForTr() -> Optional[QTextCodec]:
    """
    Calls Qt's 'QTextCodec *QTextCodec::codecForTr()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#codecForTr

    Returns
    -------

    Optional[QTextCodec]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextCodec *QTextCodec::codecForTr()
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QTextCodec10codecForTrEv',
    )
    return QTextCodec._cuteAt(address)

  @staticmethod
  @overload(QByteArray)
  def codecForHtml(ba: QByteArray) -> Optional[QTextCodec]:
    """
    Calls Qt's 'QTextCodec *QTextCodec::codecForHtml(const QByteArray &ba)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#codecForHtml

    Parameters
    ----------

    ba : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QTextCodec]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextCodec *QTextCodec::codecForHtml(const QByteArray &ba)
    address = Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN10QTextCodec12codecForHtmlERK10QByteArray',
        CuteMixin._valueOf(ba),
    )
    return QTextCodec._cuteAt(address)

  @staticmethod
  @overload(QByteArray, THIS)
  @overload(QByteArray, NoneType)
  def codecForHtml(
      ba: QByteArray,
      defaultCodec: Optional[QTextCodec],
  ) -> Optional[QTextCodec]:
    """
    Calls Qt's 'QTextCodec *QTextCodec::codecForHtml(const QByteArray &ba,
    QTextCodec *defaultCodec)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#codecForHtml

    Parameters
    ----------

    ba : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    defaultCodec : Optional[QTextCodec]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QTextCodec]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextCodec *QTextCodec::codecForHtml(const QByteArray &ba, QTextCodec
    #      *defaultCodec)
    address = Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN10QTextCodec12codecForHtmlERK10QByteArrayPS_',
        CuteMixin._valueOf(ba), CuteMixin._addressOf(defaultCodec),
    )
    return QTextCodec._cuteAt(address)

  @staticmethod
  @overload(QByteArray)
  def codecForUtfText(ba: QByteArray) -> Optional[QTextCodec]:
    """
    Calls Qt's 'QTextCodec *QTextCodec::codecForUtfText(const QByteArray
    &ba)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#codecForUtfText

    Parameters
    ----------

    ba : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QTextCodec]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextCodec *QTextCodec::codecForUtfText(const QByteArray &ba)
    address = Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN10QTextCodec15codecForUtfTextERK10QByteArray',
        CuteMixin._valueOf(ba),
    )
    return QTextCodec._cuteAt(address)

  @staticmethod
  @overload(QByteArray, THIS)
  @overload(QByteArray, NoneType)
  def codecForUtfText(
      ba: QByteArray,
      defaultCodec: Optional[QTextCodec],
  ) -> Optional[QTextCodec]:
    """
    Calls Qt's 'QTextCodec *QTextCodec::codecForUtfText(const QByteArray &ba,
    QTextCodec *defaultCodec)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#codecForUtfText

    Parameters
    ----------

    ba : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    defaultCodec : Optional[QTextCodec]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QTextCodec]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextCodec *QTextCodec::codecForUtfText(const QByteArray &ba,
    #      QTextCodec *defaultCodec)
    address = Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN10QTextCodec15codecForUtfTextERK10QByteArrayPS_',
        CuteMixin._valueOf(ba), CuteMixin._addressOf(defaultCodec),
    )
    return QTextCodec._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextCodec'

  #  A C++ QTextCodec Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTextCodec'

  #  The functions Qt calls itself that QTextCodec is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'name': (
          ('_ZNK10QTextCodec4nameEv',
           ('address', 'value', 'QtCore:QByteArray'),
           ()),
      ),
      'aliases': (
          ('_ZNK10QTextCodec7aliasesEv',
           ('address', 'list', 'QList|QtCore:QByteArray'),
           ()),
      ),
      'mibEnum': (
          ('_ZNK10QTextCodec7mibEnumEv',
           ('int', 'number', ''),
           ()),
      ),
      'convertToUnicode': (
          ('_ZNK10QTextCodec16convertToUnicodeEPKciPN20QStringConverterBase'
           '5StateE',
           ('address', 'text', ''),
           (
               ('address', 'bytes', '1'),
               ('int', 'length', ''),
               ('address', 'memory', ''),
           )),
      ),
      'convertFromUnicode': (
          ('_ZNK10QTextCodec18convertFromUnicodeEPK5QChariPN20QStringConver'
           'terBase5StateE',
           ('address', 'value', 'QtCore:QByteArray'),
           (
               ('address', 'address', 'QtCore:QChar'),
               ('int', 'number', ''),
               ('address', 'memory', ''),
           )),
      ),
  }

  #  Python never removes a C++ QTextCodec. The ritual of the class it is
  #  built on removes an object of that class alone, and is not inherited.
  __delete_ritual__ = None

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QChar)
  def canEncode(self, a0: QChar) -> bool:
    """
    Calls Qt's 'bool QTextCodec::canEncode(QChar a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#canEncode

    Parameters
    ----------

    a0 : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool QTextCodec::canEncode(QChar a0) const
    return self.uglySide.call(
        'ritual_ZNK10QTextCodec9canEncodeE5QChar', self._valueOf(a0),
    )

  @overload(str)
  def canEncode(self, a0: str) -> bool:
    """
    Calls Qt's 'bool QTextCodec::canEncode(const QString &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#canEncode

    Parameters
    ----------

    a0 : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QTextCodec::canEncode(const QString &a0) const
    return self.uglySide.call(
        'ritual_ZNK10QTextCodec9canEncodeERK7QString', a0,
    )

  @overload(QByteArray)
  def toUnicode(self, a0: QByteArray) -> str:
    """
    Calls Qt's 'QString QTextCodec::toUnicode(const QByteArray &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#toUnicode

    Parameters
    ----------

    a0 : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextCodec::toUnicode(const QByteArray &a0) const
    return self.uglySide.call(
        'ritual_ZNK10QTextCodec9toUnicodeERK10QByteArray', self._valueOf(a0),
    )

  @overload(str)
  @overload(NoneType)
  def toUnicode(self, chars: Optional[str]) -> str:
    """
    Calls Qt's 'QString QTextCodec::toUnicode(const char *chars) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#toUnicode

    Parameters
    ----------

    chars : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextCodec::toUnicode(const char *chars) const
    return self.uglySide.call(
        'ritual_ZNK10QTextCodec9toUnicodeEPKc', self._bytesOf(chars),
    )

  @overload(bytes)
  @overload(bytes, int)
  @overload(bytes, NoneType)
  def toUnicode(self, in_: bytes, state: Optional[int] = None) -> str:
    """
    Calls Qt's 'QString QTextCodec::toUnicode(const char *in, int length,
    ConverterState *state) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#toUnicode

    Parameters
    ----------

    in_ : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    state : Optional[int]
      The address of a 'QTextCodec::ConverterState', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address. May be left out, as in Qt: it is then None.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextCodec::toUnicode(const char *in, int length,
    #      ConverterState *state) const
    return self.uglySide.call(
        'ritual_ZNK10QTextCodec9toUnicodeEPKciPN20QStringConverterBase5Stat'
        'eE',
        in_, len(in_), self._anAddress(state),
    )

  @overload(str)
  def fromUnicode(self, uc: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray QTextCodec::fromUnicode(const QString &uc) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#fromUnicode

    Parameters
    ----------

    uc : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QTextCodec::fromUnicode(const QString &uc) const
    address = self.uglySide.call(
        'ritual_ZNK10QTextCodec11fromUnicodeERK7QString', uc,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QChar, int)
  @overload(NoneType, int)
  @overload(QChar, int, int)
  @overload(QChar, int, NoneType)
  @overload(NoneType, int, int)
  @overload(NoneType, int, NoneType)
  def fromUnicode(
      self,
      in_: Optional[QChar],
      length: int,
      state: Optional[int] = None,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QTextCodec::fromUnicode(const QChar *in, int
    length, ConverterState *state) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#fromUnicode

    Parameters
    ----------

    in_ : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    length : int
      Passed on as it is.

    state : Optional[int]
      The address of a 'QTextCodec::ConverterState', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address. May be left out, as in Qt: it is then None.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QTextCodec::fromUnicode(const QChar *in, int length,
    #      ConverterState *state) const
    from ..QtCore import QChar as letters
    address = self.uglySide.call(
        'ritual_ZNK10QTextCodec11fromUnicodeEPK5QChariPN20QStringConverterB'
        'ase5StateE',
        letters._oneAt(in_, length), length, self._anAddress(state),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload()
  @overload(QStringConverterBase.Flags)
  def makeDecoder(
      self,
      flags: QStringConverterBase.Flags = QStringConverterBase.Flag.WriteBom,
  ) -> Optional[QTextDecoder]:
    """
    Calls Qt's 'QTextDecoder *QTextCodec::makeDecoder(ConversionFlags flags)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#makeDecoder

    Parameters
    ----------

    flags : QStringConverterBase.Flags
      Passed on as its number. May be left out, as in Qt: it is then
      'WriteBom', which Qt calls 'DefaultConversion' here.

    Returns
    -------

    Optional[QTextDecoder]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextDecoder *QTextCodec::makeDecoder(ConversionFlags flags) const
    address = self.uglySide.call(
        'ritual_ZNK10QTextCodec11makeDecoderE6QFlagsIN20QStringConverterBas'
        'e4FlagEE',
        flags.value,
    )
    from . import QTextDecoder
    return QTextDecoder._cuteAt(address)

  @overload()
  @overload(QStringConverterBase.Flags)
  def makeEncoder(
      self,
      flags: QStringConverterBase.Flags = QStringConverterBase.Flag.WriteBom,
  ) -> Optional[QTextEncoder]:
    """
    Calls Qt's 'QTextEncoder *QTextCodec::makeEncoder(ConversionFlags flags)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#makeEncoder

    Parameters
    ----------

    flags : QStringConverterBase.Flags
      Passed on as its number. May be left out, as in Qt: it is then
      'WriteBom', which Qt calls 'DefaultConversion' here.

    Returns
    -------

    Optional[QTextEncoder]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextEncoder *QTextCodec::makeEncoder(ConversionFlags flags) const
    address = self.uglySide.call(
        'ritual_ZNK10QTextCodec11makeEncoderE6QFlagsIN20QStringConverterBas'
        'e4FlagEE',
        flags.value,
    )
    from . import QTextEncoder
    return QTextEncoder._cuteAt(address)

  @AbstractCute
  def name(self) -> QByteArray:
    """
    Qt's 'QByteArray QTextCodec::name() const', an abstract method: a class
    built on QTextCodec writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QTextCodec, as
      'super().name()': Qt has no 'name' of its own to run.
    """
    #  QByteArray QTextCodec::name() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextCodec has no 'name' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK10QTextCodec4nameEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def aliases(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QTextCodec::aliases() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#aliases

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QTextCodec::aliases() const
    ritual = 'ritual_ZNK10QTextCodec7aliasesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QTextCodec7aliasesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @AbstractCute
  def mibEnum(self) -> int:
    """
    Qt's 'int QTextCodec::mibEnum() const', an abstract method: a class built
    on QTextCodec writes it, and Qt calls what it wrote. No object is made of
    a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#mibEnum

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QTextCodec, as
      'super().mibEnum()': Qt has no 'mibEnum' of its own to run.
    """
    #  int QTextCodec::mibEnum() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextCodec has no 'mibEnum' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK10QTextCodec7mibEnumEv')

  @overload(bytes, int)
  @overload(bytes, NoneType)
  @AbstractCute
  def convertToUnicode(self, in_: bytes, state: Optional[int]) -> str:
    """
    Qt's 'QString QTextCodec::convertToUnicode(const char *in, int length,
    ConverterState *state) const', an abstract method: a class built on
    QTextCodec writes it, and Qt calls what it wrote. No object is made of a
    class that leaves it unwritten; see 'AbstractCute'. Called on an eldritch
    object, one Qt made of a class of its own that writes the method in C++,
    it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#convertToUnicode

    Parameters
    ----------

    in_ : bytes
      The bytes Qt hands, a copy of all of them.

    state : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QTextCodec, as
      'super().convertToUnicode(in_, state)': Qt has no 'convertToUnicode' of
      its own to run.
    """
    #  QString QTextCodec::convertToUnicode(const char *in, int length,
    #      ConverterState *state) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextCodec has no 'convertToUnicode' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK10QTextCodec16convertToUnicodeEPKciPN20QStringConverterB'
        'ase5StateE',
        in_, len(in_), state,
    )

  @overload(object, int, int)
  @overload(object, int, NoneType)
  @AbstractCute
  def convertFromUnicode(
      self,
      in_: Optional[QChar],
      length: int,
      state: Optional[int],
  ) -> QByteArray:
    """
    Qt's 'QByteArray QTextCodec::convertFromUnicode(const QChar *in, int
    length, ConverterState *state) const', an abstract method: a class built
    on QTextCodec writes it, and Qt calls what it wrote. No object is made of
    a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#convertFromUnicode

    Parameters
    ----------

    in_ : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    length : int
      Passed on as it is.

    state : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QTextCodec, as
      'super().convertFromUnicode(in_, length, state)': Qt has no
      'convertFromUnicode' of its own to run.
    """
    #  QByteArray QTextCodec::convertFromUnicode(const QChar *in, int length,
    #      ConverterState *state) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextCodec has no 'convertFromUnicode' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    from ..QtCore import QChar as letters
    address = self.uglySide.call(
        'ritual_ZNK10QTextCodec18convertFromUnicodeEPK5QChariPN20QStringCon'
        'verterBase5StateE',
        letters._oneAt(in_, length), length, state,
    )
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
    Notes what was given, for Qt's 'QTextCodec::QTextCodec()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextcodec.html#QTextCodec
    """
    #  QTextCodec::QTextCodec()
    self._noteCreation(QTextCodec, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QTextCodecC1Ev',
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
