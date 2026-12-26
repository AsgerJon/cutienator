"""
QTextStream binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qtextstream.h, Qt 6.12.0. Changes made here are lost, save
#  '__lshift__', '__doc__', written by hand on 2026-12-12 (the first again on
#  2026-12-15 and 2026-12-16), and 'setString', written by hand on
#  2026-12-15, and '__rshift__' and '_runInside', written by hand on
#  2026-12-16 (the first again on 2026-12-17), and 'setDevice', '__init__',
#  written by hand on 2026-12-15, and 'setIntegerBase', written by hand on
#  2026-12-18, and '__lshift__' and '__rshift__' on 2026-12-26 (the ledger's
#  P340 and P342), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from . import QIODeviceBase, QStringConverter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Optional

  from . import QByteArray, QChar, QIODevice, QLatin1String, QLocale, QString
  from . import QTextStreamManipulator, qfloat16
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QChar = WAIT['QChar']
  QIODevice = WAIT['QIODevice']
  QLatin1String = WAIT['QLatin1String']
  QLocale = WAIT['QLocale']
  QString = WAIT['QString']
  QTextStreamManipulator = WAIT['QTextStreamManipulator']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextStream(QIODeviceBase):
  """
  The cute side of Qt's QTextStream: a plain Python object standing in front
  of one C++ QTextStream.

  It is built on the cute 'QIODeviceBase', as Qt's QTextStream is built on
  Qt's QIODeviceBase, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTextStream that has a ritual and that Python can
  call so far, 42 names in all: 'setEncoding', 'encoding',
  'setAutoDetectUnicode', 'autoDetectUnicode', 'setGenerateByteOrderMark',
  'generateByteOrderMark', 'setLocale', 'locale', 'setDevice', 'device',
  'setString', 'string', 'status', 'setStatus', 'resetStatus', 'atEnd',
  'reset', 'flush', 'seek', 'pos', 'skipWhiteSpace', 'readLine',
  'readLineInto', 'readAll', 'read', 'setFieldAlignment', 'fieldAlignment',
  'setPadChar', 'padChar', 'setFieldWidth', 'fieldWidth', 'setNumberFlags',
  'numberFlags', 'setIntegerBase', 'integerBase', 'setRealNumberNotation',
  'realNumberNotation', 'setRealNumberPrecision', 'realNumberPrecision',
  '__rshift__', '__lshift__', '__bool__'. It can be made from Python, in 5
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextStream::QTextStream(const QByteArray &array, OpenMode
    openMode)': takes in Python what 'QTextStream::QTextStream(QByteArray
    *array, OpenMode openMode)' takes.
  - Qt's 'QTextStream::~QTextStream()': the destructor: Python never removes
    a C++ QTextStream.
  - Qt's 'QTextStream &QTextStream::operator>>(char &ch)': names 'char',
    which has no cute class yet.
  - Qt's 'QTextStream &QTextStream::operator>>(char16_t &ch)': takes in
    Python what 'QTextStream &QTextStream::operator>>(QChar &ch)' takes.
  - Qt's 'QTextStream &QTextStream::operator>>(short &i)': takes in Python
    what 'QTextStream &QTextStream::operator>>(qlonglong &i)' takes.
  - Qt's 'QTextStream &QTextStream::operator>>(unsigned short &i)': takes in
    Python what 'QTextStream &QTextStream::operator>>(qlonglong &i)' takes.
  - Qt's 'QTextStream &QTextStream::operator>>(int &i)': takes in Python what
    'QTextStream &QTextStream::operator>>(qlonglong &i)' takes.
  - Qt's 'QTextStream &QTextStream::operator>>(unsigned int &i)': takes in
    Python what 'QTextStream &QTextStream::operator>>(qlonglong &i)' takes.
  - Qt's 'QTextStream &QTextStream::operator>>(long &i)': takes in Python
    what 'QTextStream &QTextStream::operator>>(qlonglong &i)' takes.
  - Qt's 'QTextStream &QTextStream::operator>>(unsigned long &i)': takes in
    Python what 'QTextStream &QTextStream::operator>>(qulonglong &i)' takes.
  - Qt's 'QTextStream &QTextStream::operator>>(float &f)': takes in Python
    what 'QTextStream &QTextStream::operator>>(double &f)' takes.
  - Qt's 'QTextStream &QTextStream::operator<<(char16_t ch)': a letter is
    handed over as a QChar or as text: an int is written in figures.
  - Qt's 'QTextStream &QTextStream::operator<<(short i)': takes in Python
    what 'QTextStream &QTextStream::operator<<(qlonglong i)' takes.
  - Qt's 'QTextStream &QTextStream::operator<<(unsigned short i)': takes in
    Python what 'QTextStream &QTextStream::operator<<(qlonglong i)' takes.
  - Qt's 'QTextStream &QTextStream::operator<<(int i)': takes in Python what
    'QTextStream &QTextStream::operator<<(qlonglong i)' takes.
  - Qt's 'QTextStream &QTextStream::operator<<(unsigned int i)': takes in
    Python what 'QTextStream &QTextStream::operator<<(qlonglong i)' takes.
  - Qt's 'QTextStream &QTextStream::operator<<(long i)': takes in Python what
    'QTextStream &QTextStream::operator<<(qlonglong i)' takes.
  - Qt's 'QTextStream &QTextStream::operator<<(unsigned long i)': takes in
    Python what 'QTextStream &QTextStream::operator<<(qlonglong i)' takes.
  - Qt's 'QTextStream &QTextStream::operator<<(float f)': takes in Python
    what 'QTextStream &QTextStream::operator<<(double f)' takes.
  - Qt's 'QTextStream &QTextStream::operator<<(char ch)': takes in Python
    what 'QTextStream &QTextStream::operator<<(const QString &s)' takes
    (written by hand on 2026-12-12: a str is text, as Qt writes a QString).
  - Qt's 'QTextStream &QTextStream::operator<<(QStringView s)': takes in
    Python what 'QTextStream &QTextStream::operator<<(const QString &s)'
    takes.

  What has no ritual
  ------------------

  4 of the 86 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QTextStream is created at the first use, not by
    'QTextStream(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTextStream.
  - Qt's functions and manipulators are put into the stream as in C++,
    written by hand: 'stream << Qt.hex << 255 << Qt.endl', 'stream <<
    qSetFieldWidth(8) << 42' and 'stream >> Qt.ws'.
  """

  #  The enums Qt writes inside QTextStream, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class FieldAlignment(CuteNum):
    """
    The enum 'QTextStream::FieldAlignment' of Qt, with the 4 names Qt gives
    in it.
    """

    AlignLeft = Kee[int](0)
    AlignRight = Kee[int](1)
    AlignCenter = Kee[int](2)
    AlignAccountingStyle = Kee[int](3)

  class NumberFlag(CuteFlags):
    """
    The flags enum 'QTextStream::NumberFlag' of Qt, with the 5 names Qt gives
    in it. Qt names the type of its combinations 'QTextStream::NumberFlags'.
    """

    ShowBase = 0x1
    ForcePoint = 0x2
    ForceSign = 0x4
    UppercaseBase = 0x8
    UppercaseDigits = 0x10

  NumberFlags = NumberFlag

  class RealNumberNotation(CuteNum):
    """
    The enum 'QTextStream::RealNumberNotation' of Qt, with the 3 names Qt
    gives in it.
    """

    SmartNotation = Kee[int](0)
    FixedNotation = Kee[int](1)
    ScientificNotation = Kee[int](2)

  class Status(CuteNum):
    """
    The enum 'QTextStream::Status' of Qt, with the 4 names Qt gives in it.
    """

    Ok = Kee[int](0)
    ReadPastEnd = Kee[int](1)
    ReadCorruptData = Kee[int](2)
    WriteFailed = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextStream'

  #  Qt's '~QTextStream()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QTextStream behind a cute one a
  #  program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN11QTextStreamD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def encoding(self) -> QStringConverter.Encoding:
    """
    Calls Qt's 'QStringConverter::Encoding QTextStream::encoding() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#encoding

    Returns
    -------

    QStringConverter.Encoding
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QStringConverter.Encoding(number)' gives.
    """
    #  QStringConverter::Encoding QTextStream::encoding() const
    return QStringConverter.Encoding(self.uglySide.call(
        'ritual_ZNK11QTextStream8encodingEv',
    ))

  def autoDetectUnicode(self) -> bool:
    """
    Calls Qt's 'bool QTextStream::autoDetectUnicode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#autoDetectUnicode
    """
    #  bool QTextStream::autoDetectUnicode() const
    return self.uglySide.call('ritual_ZNK11QTextStream17autoDetectUnicodeEv')

  def generateByteOrderMark(self) -> bool:
    """
    Calls Qt's 'bool QTextStream::generateByteOrderMark() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#generateByteOrderMark
    """
    #  bool QTextStream::generateByteOrderMark() const
    return self.uglySide.call(
        'ritual_ZNK11QTextStream21generateByteOrderMarkEv',
    )

  def locale(self) -> QLocale:
    """
    Calls Qt's 'QLocale QTextStream::locale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  QLocale QTextStream::locale() const
    address = self.uglySide.call('ritual_ZNK11QTextStream6localeEv')
    from . import QLocale
    return QLocale._cuteOwning(address)

  def device(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QTextStream::device() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#device

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QTextStream::device() const
    address = self.uglySide.call('ritual_ZNK11QTextStream6deviceEv')
    from . import QIODevice
    return QIODevice._cuteAt(address)

  def string(self) -> Optional[QString]:
    """
    Calls Qt's 'QString *QTextStream::string() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#string

    Returns
    -------

    Optional[QString]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QString *QTextStream::string() const
    address = self.uglySide.call('ritual_ZNK11QTextStream6stringEv')
    from . import QString
    return QString._cuteAt(address)

  def status(self) -> Status:
    """
    Calls Qt's 'Status QTextStream::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status QTextStream::status() const
    return QTextStream.Status(self.uglySide.call(
        'ritual_ZNK11QTextStream6statusEv',
    ))

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QTextStream::atEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#atEnd
    """
    #  bool QTextStream::atEnd() const
    return self.uglySide.call('ritual_ZNK11QTextStream5atEndEv')

  def pos(self) -> int:
    """
    Calls Qt's 'qint64 QTextStream::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#pos
    """
    #  qint64 QTextStream::pos() const
    return self.uglySide.call('ritual_ZNK11QTextStream3posEv')

  def fieldAlignment(self) -> FieldAlignment:
    """
    Calls Qt's 'FieldAlignment QTextStream::fieldAlignment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#fieldAlignment

    Returns
    -------

    FieldAlignment
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'FieldAlignment(number)'
      gives.
    """
    #  FieldAlignment QTextStream::fieldAlignment() const
    return QTextStream.FieldAlignment(self.uglySide.call(
        'ritual_ZNK11QTextStream14fieldAlignmentEv',
    ))

  def padChar(self) -> QChar:
    """
    Calls Qt's 'QChar QTextStream::padChar() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#padChar

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QTextStream::padChar() const
    address = self.uglySide.call('ritual_ZNK11QTextStream7padCharEv')
    from . import QChar
    return QChar._cuteOwning(address)

  def fieldWidth(self) -> int:
    """
    Calls Qt's 'int QTextStream::fieldWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#fieldWidth
    """
    #  int QTextStream::fieldWidth() const
    return self.uglySide.call('ritual_ZNK11QTextStream10fieldWidthEv')

  def numberFlags(self) -> NumberFlags:
    """
    Calls Qt's 'NumberFlags QTextStream::numberFlags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#numberFlags

    Returns
    -------

    NumberFlags
      The value standing for the combination Qt gave back.
    """
    #  NumberFlags QTextStream::numberFlags() const
    return QTextStream.NumberFlags(self.uglySide.call(
        'ritual_ZNK11QTextStream11numberFlagsEv',
    ))

  def integerBase(self) -> int:
    """
    Calls Qt's 'int QTextStream::integerBase() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#integerBase
    """
    #  int QTextStream::integerBase() const
    return self.uglySide.call('ritual_ZNK11QTextStream11integerBaseEv')

  def realNumberNotation(self) -> RealNumberNotation:
    """
    Calls Qt's 'RealNumberNotation QTextStream::realNumberNotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#realNumberNotation

    Returns
    -------

    RealNumberNotation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'RealNumberNotation(number)' gives.
    """
    #  RealNumberNotation QTextStream::realNumberNotation() const
    return QTextStream.RealNumberNotation(self.uglySide.call(
        'ritual_ZNK11QTextStream18realNumberNotationEv',
    ))

  def realNumberPrecision(self) -> int:
    """
    Calls Qt's 'int QTextStream::realNumberPrecision() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#realNumberPrecision
    """
    #  int QTextStream::realNumberPrecision() const
    return self.uglySide.call(
        'ritual_ZNK11QTextStream19realNumberPrecisionEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QStringConverter.Encoding)
  def setEncoding(self, encoding: QStringConverter.Encoding) -> None:
    """
    Calls Qt's 'void QTextStream::setEncoding(QStringConverter::Encoding
    encoding)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#setEncoding

    Parameters
    ----------

    encoding : QStringConverter.Encoding
      Passed on as its number.
    """
    #  void QTextStream::setEncoding(QStringConverter::Encoding encoding)
    self.uglySide.call(
        'ritual_ZN11QTextStream11setEncodingEN16QStringConverter8EncodingE',
        encoding.value,
    )

  @overload(bool)
  def setAutoDetectUnicode(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QTextStream::setAutoDetectUnicode(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#setAutoDetectUnicode

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QTextStream::setAutoDetectUnicode(bool enabled)
    self.uglySide.call(
        'ritual_ZN11QTextStream20setAutoDetectUnicodeEb', enabled,
    )

  @overload(bool)
  def setGenerateByteOrderMark(self, generate: bool) -> None:
    """
    Calls Qt's 'void QTextStream::setGenerateByteOrderMark(bool generate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#setGenerateByteOrderMark

    Parameters
    ----------

    generate : bool
      Passed on as it is.
    """
    #  void QTextStream::setGenerateByteOrderMark(bool generate)
    self.uglySide.call(
        'ritual_ZN11QTextStream24setGenerateByteOrderMarkEb', generate,
    )

  @overload(QLocale)
  def setLocale(self, locale: QLocale) -> None:
    """
    Calls Qt's 'void QTextStream::setLocale(const QLocale &locale)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#setLocale

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QTextStream::setLocale(const QLocale &locale)
    self.uglySide.call(
        'ritual_ZN11QTextStream9setLocaleERK7QLocale', self._valueOf(locale),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def setDevice(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QTextStream::setDevice(QIODevice *device)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#setDevice

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt goes on using: it
      stays Python's own, and the QTextStream holds it until it is handed
      another one or None, or goes. None is passed on as no object.
    """
    #  void QTextStream::setDevice(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN11QTextStream9setDeviceEP9QIODevice',
        self._heldAddressOf(device),
    )
    self._holdDevice(device)

  @overload(QString)
  @overload(NoneType)
  @overload(QString, QIODeviceBase.OpenMode)
  @overload(NoneType, QIODeviceBase.OpenMode)
  def setString(
      self,
      string: Optional[QString],
      openMode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.ReadWrite,
  ) -> None:
    """
    Calls Qt's 'void QTextStream::setString(QString *string, OpenMode
    openMode)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#setString

    Parameters
    ----------

    string : Optional[QString]
      Passed on as the address of its C++ object, which the stream keeps: it
      holds the QString for as long as it lives. None is passed on as no
      object.

    openMode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.ReadWrite.
    """
    #  void QTextStream::setString(QString *string, OpenMode openMode)
    self.uglySide.call(
        'ritual_ZN11QTextStream9setStringEP7QString6QFlagsIN13QIODeviceBase'
        '12OpenModeFlagEE',
        self._keptAddressOf(string), openMode.value,
    )

  @overload(Status)
  def setStatus(self, status: Status) -> None:
    """
    Calls Qt's 'void QTextStream::setStatus(Status status)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#setStatus

    Parameters
    ----------

    status : Status
      Passed on as its number.
    """
    #  void QTextStream::setStatus(Status status)
    self.uglySide.call(
        'ritual_ZN11QTextStream9setStatusENS_6StatusE', status.value,
    )

  @overload(FieldAlignment)
  def setFieldAlignment(self, alignment: FieldAlignment) -> None:
    """
    Calls Qt's 'void QTextStream::setFieldAlignment(FieldAlignment
    alignment)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#setFieldAlignment

    Parameters
    ----------

    alignment : FieldAlignment
      Passed on as its number.
    """
    #  void QTextStream::setFieldAlignment(FieldAlignment alignment)
    self.uglySide.call(
        'ritual_ZN11QTextStream17setFieldAlignmentENS_14FieldAlignmentE',
        alignment.value,
    )

  @overload(QChar)
  def setPadChar(self, ch: QChar) -> None:
    """
    Calls Qt's 'void QTextStream::setPadChar(QChar ch)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#setPadChar

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  void QTextStream::setPadChar(QChar ch)
    self.uglySide.call(
        'ritual_ZN11QTextStream10setPadCharE5QChar', self._valueOf(ch),
    )

  @overload(int)
  def setFieldWidth(self, width: int) -> None:
    """
    Calls Qt's 'void QTextStream::setFieldWidth(int width)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#setFieldWidth

    Parameters
    ----------

    width : int
      Passed on as it is.
    """
    #  void QTextStream::setFieldWidth(int width)
    self.uglySide.call('ritual_ZN11QTextStream13setFieldWidthEi', width)

  @overload(NumberFlags)
  def setNumberFlags(self, flags: NumberFlags) -> None:
    """
    Calls Qt's 'void QTextStream::setNumberFlags(NumberFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#setNumberFlags

    Parameters
    ----------

    flags : NumberFlags
      Passed on as its number.
    """
    #  void QTextStream::setNumberFlags(NumberFlags flags)
    self.uglySide.call(
        'ritual_ZN11QTextStream14setNumberFlagsE6QFlagsINS_10NumberFlagEE',
        flags.value,
    )

  @overload(int)
  def setIntegerBase(self, base: int) -> None:
    """
    Calls Qt's 'void QTextStream::setIntegerBase(int base)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#setIntegerBase

    Parameters
    ----------

    base : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's writing of the next
      number ends the program.
    """
    #  void QTextStream::setIntegerBase(int base)
    self._readBaseOf(base, 'QTextStream::setIntegerBase')
    self.uglySide.call('ritual_ZN11QTextStream14setIntegerBaseEi', base)

  @overload(RealNumberNotation)
  def setRealNumberNotation(self, notation: RealNumberNotation) -> None:
    """
    Calls Qt's 'void QTextStream::setRealNumberNotation(RealNumberNotation
    notation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#setRealNumberNotation

    Parameters
    ----------

    notation : RealNumberNotation
      Passed on as its number.
    """
    #  void QTextStream::setRealNumberNotation(RealNumberNotation notation)
    self.uglySide.call(
        'ritual_ZN11QTextStream21setRealNumberNotationENS_18RealNumberNotat'
        'ionE',
        notation.value,
    )

  @overload(int)
  def setRealNumberPrecision(self, precision: int) -> None:
    """
    Calls Qt's 'void QTextStream::setRealNumberPrecision(int precision)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#setRealNumberPrecision

    Parameters
    ----------

    precision : int
      Passed on as it is.
    """
    #  void QTextStream::setRealNumberPrecision(int precision)
    self.uglySide.call(
        'ritual_ZN11QTextStream22setRealNumberPrecisionEi', precision,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(type)
  def __rshift__(self, cls: type) -> Any:
    """
    Reads a new value of a type and gives it, as 'number = stream >> int'
    and 'word = stream >> str'. C++ fills a variable, 'int x; stream >> x;',
    and picks by its type which of Qt's 'operator>>' reads; a number of
    Python cannot be filled, so its type is named. Written by hand on
    2026-12-17.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator>>

    Parameters
    ----------

    cls : type
      One of these, or a class of a program built on one:

      - int: a whole number from -2 ** 63 to 2 ** 63 - 1, as C++'s
        'qlonglong', in figures of the 'integerBase';
      - a sized number of 'cutienator.cute', as quint16; quint64 is the one
        for a number from 2 ** 63 on, and reads -1 as 2 ** 64 - 1, as C++;
      - float, C++'s 'double';
      - str and QString, the next word; bytes and QByteArray, its bytes in
        UTF-8. A word ends where the next space does; the space before it is
        left out;
      - QChar, the next letter, a space too; qfloat16.

    Returns
    -------

    Any
      The value. Where the text ends before it, or holds no number there, it
      is 0, or an empty word, as in C++: 'status' tells, as ReadPastEnd or
      ReadCorruptData.

    Raises
    ------

    TypeError
      Qt reads no value of the type from a QTextStream, as a bool.

    OverflowError
      The number read does not fit the sized number named. C++ cuts it down
      without a word.
    """
    from ..cute import CuteNumber
    from . import QByteArray, QChar, QString, qfloat16
    #  QTextStream &QTextStream::operator>>(qlonglong &i)
    #  QTextStream &QTextStream::operator>>(qulonglong &i)
    #  QTextStream &QTextStream::operator>>(double &f)
    number = CuteNumber.readForm(cls, {
        'qlonglong': 'ritual_ZN11QTextStreamrsERx',
        'qulonglong': 'ritual_ZN11QTextStreamrsERy',
        'double': 'ritual_ZN11QTextStreamrsERd',
    }, 'qlonglong', self.uglySide.call)
    if number is not NotImplemented:
      return number
    if issubclass(cls, str):
      word = QString()
      self >> word
      return cls(word)
    if issubclass(cls, bytes):
      word = QByteArray()
      self >> word
      return cls(bytes(word))
    if issubclass(cls, (QString, QByteArray, QChar, qfloat16)):
      made = cls()
      self >> made
      return made
    infoSpec = """A QTextStream reads no '%s': what follows '>>' is int, a
    sized number, as quint16, float, str, bytes, QString, QByteArray, QChar
    or qfloat16."""
    raise TypeError(' '.join((infoSpec % cls.__name__).split()))

  @overload(QString)
  def __rshift__(self, word: QString) -> QTextStream:
    """
    Calls Qt's 'QTextStream &QTextStream::operator>>(QString &str)', which
    reads the next word into the QString. Written by hand on 2026-12-17.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator>>

    Parameters
    ----------

    word : QString
      Filled: the change is seen in the object.

    Returns
    -------

    QTextStream
      This stream.
    """
    #  QTextStream &QTextStream::operator>>(QString &str)
    self.uglySide.call(
        'ritual_ZN11QTextStreamrsER7QString', self._valueOf(word),
    )
    return self

  @overload(WAIT['qfloat16'])
  def __rshift__(self, number: qfloat16) -> QTextStream:
    """
    Calls Qt's 'QTextStream &operator>>(QTextStream &ts, qfloat16 &f)'.
    Written by hand on 2026-12-17.

    Qt's own words: https://doc.qt.io/qt-6/qfloat16.html#operator-gt-gt-2

    Parameters
    ----------

    number : qfloat16
      Filled: the change is seen in the object.

    Returns
    -------

    QTextStream
      This stream.
    """
    #  QTextStream &operator>>(QTextStream &ts, qfloat16 &f)
    Rituals.callFrom(
        'QtCore', 'ritual_ZrsR11QTextStreamR8qfloat16',
        self._lentAddressOf(self), self._valueOf(number),
    )
    return self

  @overload(QChar)
  def __rshift__(self, ch: QChar) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream &QTextStream::operator>>(QChar &ch)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator>>

    Parameters
    ----------

    ch : QChar
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTextStream &QTextStream::operator>>(QChar &ch)
    address = self.uglySide.call(
        'ritual_ZN11QTextStreamrsER5QChar', self._lentAddressOf(ch),
    )
    return QTextStream._cuteAt(address)

  @overload(QByteArray)
  def __rshift__(self, array: QByteArray) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream &QTextStream::operator>>(QByteArray &array)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator>>

    Parameters
    ----------

    array : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTextStream &QTextStream::operator>>(QByteArray &array)
    address = self.uglySide.call(
        'ritual_ZN11QTextStreamrsER10QByteArray', self._addressOf(array),
    )
    return QTextStream._cuteAt(address)

  @overload(object)
  def __rshift__(self, c: object) -> Optional[QTextStream]:
    """
    Reads the next word into memory of Python, as Qt's 'QTextStream
    &QTextStream::operator>>(char *c)' does, which Qt deprecates since 6.12
    as it cannot know how large the memory is; and a function taking the
    stream and giving it back with the stream, as 'stream >> Qt.ws': Qt's
    'QTextStream &operator>>(QTextStream &s, QTextStreamFunction f)'. By hand
    again on 2026-12-17: the word is read as a QByteArray and copied where it
    fits.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator>>

    Parameters
    ----------

    c : object
      A writable object with the buffer protocol, as a bytearray, a writable
      memoryview or an array.array: the word goes there in UTF-8, with a zero
      after it.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    TypeError
      The object holds no memory Qt could write, as a number or a str, which
      cannot be filled.

    ValueError
      The word and the zero after it are longer than the memory, which is
      left as it was. The word is read all the same.
    """
    if callable(c):
      #  QTextStream &operator>>(QTextStream &s, QTextStreamFunction f)
      return self._runInside(c)
    if c is None or isinstance(c, (int, float, str)):
      infoSpec = """A QTextStream cannot fill a '%s': name the type for a new
      value, as 'number = stream >> int' or 'word = stream >> str'."""
      raise TypeError(' '.join((infoSpec % type(c).__name__).split()))
    memory = self._memoryOf(c, ctypes.c_char, True)
    from . import QByteArray
    word = QByteArray()
    self >> word
    data = bytes(word) + b'\0'
    room = memoryview(c).nbytes
    if len(data) > room:
      infoSpec = """The word of %d bytes, and the zero after it, do not fit
      the %d bytes of memory given: 'word = stream >> bytes' has no such
      bound."""
      info = infoSpec % (len(data) - 1, room)
      raise ValueError(' '.join(info.split()))
    ctypes.memmove(memory[0], data, len(data))
    return self

  @overload.fallback
  def __rshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QChar)
  def __lshift__(self, ch: QChar) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream &QTextStream::operator<<(QChar ch)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator<<

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTextStream &QTextStream::operator<<(QChar ch)
    address = self.uglySide.call(
        'ritual_ZN11QTextStreamlsE5QChar', self._valueOf(ch),
    )
    return QTextStream._cuteAt(address)

  @overload(str)
  def __lshift__(self, s: str) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream &QTextStream::operator<<(const QString &s)'.
    Written by hand on 2026-12-12: a str is text, of any length, as Qt
    writes a QString; it called Qt's 'operator<<(char ch)', which takes one
    byte, and text of more than one letter was refused.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator<<

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTextStream &QTextStream::operator<<(const QString &s)
    address = self.uglySide.call('ritual_ZN11QTextStreamlsERK7QString', s)
    return QTextStream._cuteAt(address)

  @overload(int)
  def __lshift__(self, i: int) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream &QTextStream::operator<<(qlonglong i)': the
    number is written in figures, in the base and with the signs the stream
    was told, as C++ writes an int. A letter is a QChar or a str. Python's
    int has no size: the number goes to the form for a 'qlonglong', and one
    above 2 ** 63 - 1 to the form for a 'qulonglong'. Qt writes the same
    figures by its narrower forms. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator<<

    Parameters
    ----------

    i : int
      Passed on as it is; a bool is written as 1 or 0, as in C++.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    OverflowError
      The number is below -2 ** 63 or above 2 ** 64 - 1, which no form of Qt
      holds.
    """
    #  QTextStream &QTextStream::operator<<(qlonglong i)
    #  QTextStream &QTextStream::operator<<(qulonglong i)
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(i, {
        'qlonglong': 'ritual_ZN11QTextStreamlsEx',
        'qulonglong': 'ritual_ZN11QTextStreamlsEy',
    })
    address = self.uglySide.call(ritual, i)
    return QTextStream._cuteAt(address)

  @overload(float)
  def __lshift__(self, f: float) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream &QTextStream::operator<<(double f)'. A float of
    Python is a 'double', of which Qt's form for a 'float' keeps seven
    digits. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator<<

    Parameters
    ----------

    f : float
      Passed on as it is.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTextStream &QTextStream::operator<<(double f)
    address = self.uglySide.call('ritual_ZN11QTextStreamlsEd', f)
    return QTextStream._cuteAt(address)

  @overload(QLatin1String)
  def __lshift__(self, s: QLatin1String) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream &QTextStream::operator<<(QLatin1StringView s)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator<<

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTextStream &QTextStream::operator<<(QLatin1StringView s)
    address = self.uglySide.call(
        'ritual_ZN11QTextStreamlsE13QLatin1String', self._valueOf(s),
    )
    return QTextStream._cuteAt(address)

  @overload(QByteArray)
  def __lshift__(self, array: QByteArray) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream &QTextStream::operator<<(const QByteArray
    &array)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator<<

    Parameters
    ----------

    array : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTextStream &QTextStream::operator<<(const QByteArray &array)
    address = self.uglySide.call(
        'ritual_ZN11QTextStreamlsERK10QByteArray', self._valueOf(array),
    )
    return QTextStream._cuteAt(address)

  @overload(QTextStreamManipulator)
  def __lshift__(self, m: QTextStreamManipulator) -> QTextStream:
    """
    Calls Qt's 'QTextStream &operator<<(QTextStream &s,
    QTextStreamManipulator m)': 'stream << qSetFieldWidth(8) << 42'. Written
    by hand on 2026-12-16.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#qtextstream-manipulators

    Parameters
    ----------

    m : QTextStreamManipulator
      Passed on as a value: Qt reads the C++ QTextStreamManipulator, which
      stays Python's own.

    Returns
    -------

    QTextStream
      This stream.
    """
    #  QTextStream &operator<<(QTextStream &s, QTextStreamManipulator m)
    m.exec(self)
    return self

  @overload(NoneType)
  def __lshift__(self, c: Optional[str]) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream &QTextStream::operator<<(const char *c)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator<<

    Parameters
    ----------

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTextStream &QTextStream::operator<<(const char *c)
    address = self.uglySide.call(
        'ritual_ZN11QTextStreamlsEPKc', self._bytesOf(c),
    )
    return QTextStream._cuteAt(address)

  @overload(object)
  def __lshift__(self, ptr: object) -> Optional[QTextStream]:
    """
    Puts into the stream what its other forms do not name:

    - A function taking the stream and giving it back is called with it, as
      'stream << Qt.hex << 255 << Qt.endl': Qt's 'QTextStream
      &operator<<(QTextStream &s, QTextStreamFunction f)'. One a program
      wrote is taken as well.
    - A member of an enumerating class is written as its number, as in C++,
      where the class is not a scoped one.
    - bytes and a bytearray are a QByteArray, a QString and a QStringView
      are their text, a QLatin1Char is a QChar.
    - A value of a class that has Qt's operator itself, as a qfloat16 and a
      QDomNode, is written by it.
    - Of any other object with the buffer protocol, as an array.array, the
      address is written: Qt's 'QTextStream &QTextStream::operator<<(const
      void *ptr)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator<<

    Parameters
    ----------

    ptr : object
      One of these.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    if isinstance(ptr, (bytes, bytearray)):
      #  Python's bytes are a QByteArray, and not where memory begins.
      from . import QByteArray
      return self << QByteArray(bytes(ptr))
    from ..cute import CuteJoin, CuteMixin
    if isinstance(ptr, CuteMixin):
      from . import QChar, QLatin1Char, QString, QStringView
      if isinstance(ptr, QString):
        return self << str(ptr)
      if isinstance(ptr, QStringView):
        return self << ptr.toString()
      if isinstance(ptr, QLatin1Char):
        return self << QChar(ptr)
      if hasattr(ptr, '__rlshift__'):
        #  The class of the value has Qt's operator, as qfloat16 and QDomNode
        #  have; Python asks it only where this one gives 'NotImplemented'.
        answer = ptr.__rlshift__(self)
        if answer is not NotImplemented:
          return answer
      infoSpec = """Qt has no operator writing a '%s' to a QTextStream."""
      raise TypeError(infoSpec % type(ptr).__name__)
    if isinstance(ptr, (CuteNum, CuteFlags, CuteJoin)):
      if not isinstance(ptr, CuteJoin) and type(ptr).isScoped():
        infoSpec = """A QTextStream takes a member of an enumerating class as
        its number, but not of a scoped one ('enum class'), as '%s': give
        its number, as 'member.value'."""
        info = infoSpec % type(ptr).__name__
        raise TypeError(' '.join(info.split()))
      return self << ptr.value
    if callable(ptr):
      #  QTextStream &operator<<(QTextStream &s, QTextStreamFunction f)
      return self._runInside(ptr)
    #  QTextStream &QTextStream::operator<<(const void *ptr)
    ptr = self._memoryOf(ptr, None, False)
    address = self.uglySide.call('ritual_ZN11QTextStreamlsEPKv', ptr[0])
    return QTextStream._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  def _runInside(self, function: Callable) -> QTextStream:
    """
    Calls a function put into the stream, as 'Qt.endl', with the stream, as
    Qt's 'operator<<' and 'operator>>' for a QTextStreamFunction do, and
    gives what it gives. Written by hand on 2026-12-16.

    Raises
    ------

    TypeError
      The function gives something else than a QTextStream, which the next
      '<<' could not write into.
    """
    stream = function(self)
    if isinstance(stream, QTextStream):
      return stream
    infoSpec = """A function put into a QTextStream takes the stream and
    gives it back: '%s' gave '%r'."""
    name = getattr(function, '__name__', type(function).__name__)
    raise TypeError(' '.join((infoSpec % (name, stream)).split()))

  def __bool__(self) -> bool:
    """
    Calls Qt's 'bool QTextStream::operator bool() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#operator bool
    """
    #  bool QTextStream::operator bool() const
    return self.uglySide.call('ritual_ZNK11QTextStreamcvbEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextStream::QTextStream()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#QTextStream
    """
    #  QTextStream::QTextStream()
    self._noteCreation(QTextStream, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QTextStreamC1Ev',
    ))

  @overload(QIODevice)
  @overload(NoneType)
  def __init__(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'QTextStream::QTextStream(QIODevice *device)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#QTextStream

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt goes on using: it
      stays Python's own, and the QTextStream holds it until it is handed
      another one or None, or goes. None is passed on as no object.
    """
    #  QTextStream::QTextStream(QIODevice *device)
    self._noteCreation(QTextStream, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QTextStreamC1EP9QIODevice',
        self._lentAddressOf(device),
    ))
    self._getUglySide()
    self._holdDevice(device)

  @overload(QString)
  @overload(QString, QIODeviceBase.OpenMode)
  @overload(NoneType, QIODeviceBase.OpenMode)
  def __init__(
      self,
      string: Optional[QString],
      openMode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.ReadWrite,
  ) -> None:
    """
    Calls Qt's 'QTextStream::QTextStream(QString *string, OpenMode openMode)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#QTextStream

    Parameters
    ----------

    string : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    openMode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.ReadWrite.
    """
    #  QTextStream::QTextStream(QString *string, OpenMode openMode)
    self._noteCreation(QTextStream, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QTextStreamC1EP7QString6QFlagsIN13QIODeviceBase12OpenMo'
        'deFlagEE',
        self._addressOf(string), openMode.value,
    ))
    self._getUglySide()

  @overload(QByteArray)
  @overload(QByteArray, QIODeviceBase.OpenMode)
  def __init__(
      self,
      array: Optional[QByteArray],
      openMode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.ReadWrite,
  ) -> None:
    """
    Calls Qt's 'QTextStream::QTextStream(QByteArray *array, OpenMode
    openMode)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#QTextStream

    Parameters
    ----------

    array : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    openMode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.ReadWrite.
    """
    #  QTextStream::QTextStream(QByteArray *array, OpenMode openMode)
    self._noteCreation(QTextStream, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QTextStreamC1EP10QByteArray6QFlagsIN13QIODeviceBase12Op'
        'enModeFlagEE',
        self._addressOf(array), openMode.value,
    ))
    self._getUglySide()

  @overload(int)
  @overload(int, QIODeviceBase.OpenMode)
  def __init__(
      self,
      fileHandle: int,
      openMode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.ReadWrite,
  ) -> None:
    """
    Notes what was given, for Qt's 'QTextStream::QTextStream(FILE
    *fileHandle, OpenMode openMode)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#QTextStream

    Parameters
    ----------

    fileHandle : int
      The address of a 'FILE', which no cute class stands for, as a number:
      an int, passed on as it is.

    openMode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.ReadWrite.
    """
    #  QTextStream::QTextStream(FILE *fileHandle, OpenMode openMode)
    fileHandle = self._anAddress(fileHandle, True)
    self._noteCreation(QTextStream, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QTextStreamC1EP8_IO_FILE6QFlagsIN13QIODeviceBase12OpenM'
        'odeFlagEE',
        fileHandle, openMode.value,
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

  def resetStatus(self) -> None:
    """
    Calls Qt's 'void QTextStream::resetStatus()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#resetStatus
    """
    #  void QTextStream::resetStatus()
    self.uglySide.call('ritual_ZN11QTextStream11resetStatusEv')

  def reset(self) -> None:
    """
    Calls Qt's 'void QTextStream::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#reset
    """
    #  void QTextStream::reset()
    self.uglySide.call('ritual_ZN11QTextStream5resetEv')

  def flush(self) -> None:
    """
    Calls Qt's 'void QTextStream::flush()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#flush
    """
    #  void QTextStream::flush()
    self.uglySide.call('ritual_ZN11QTextStream5flushEv')

  @overload(int)
  def seek(self, pos: int) -> bool:
    """
    Calls Qt's 'bool QTextStream::seek(qint64 pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#seek

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  bool QTextStream::seek(qint64 pos)
    return self.uglySide.call('ritual_ZN11QTextStream4seekEx', pos)

  def skipWhiteSpace(self) -> None:
    """
    Calls Qt's 'void QTextStream::skipWhiteSpace()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#skipWhiteSpace
    """
    #  void QTextStream::skipWhiteSpace()
    self.uglySide.call('ritual_ZN11QTextStream14skipWhiteSpaceEv')

  @overload()
  @overload(int)
  def readLine(self, maxlen: int = 0) -> str:
    """
    Calls Qt's 'QString QTextStream::readLine(qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#readLine

    Parameters
    ----------

    maxlen : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextStream::readLine(qint64 maxlen)
    return self.uglySide.call('ritual_ZN11QTextStream8readLineEx', maxlen)

  @overload(QString)
  @overload(NoneType)
  @overload(QString, int)
  @overload(NoneType, int)
  def readLineInto(self, line: Optional[QString], maxlen: int = 0) -> bool:
    """
    Calls Qt's 'bool QTextStream::readLineInto(QString *line, qint64
    maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#readLineInto

    Parameters
    ----------

    line : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    maxlen : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  bool QTextStream::readLineInto(QString *line, qint64 maxlen)
    return self.uglySide.call(
        'ritual_ZN11QTextStream12readLineIntoEP7QStringx',
        self._addressOf(line), maxlen,
    )

  def readAll(self) -> str:
    """
    Calls Qt's 'QString QTextStream::readAll()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#readAll

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextStream::readAll()
    return self.uglySide.call('ritual_ZN11QTextStream7readAllEv')

  @overload(int)
  def read(self, maxlen: int) -> str:
    """
    Calls Qt's 'QString QTextStream::read(qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstream.html#read

    Parameters
    ----------

    maxlen : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextStream::read(qint64 maxlen)
    return self.uglySide.call('ritual_ZN11QTextStream4readEx', maxlen)
