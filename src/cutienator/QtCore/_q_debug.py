"""
QDebug binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qdebug.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from . import QtOrderingPrivate, QIODeviceBase, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray, QByteArrayView, QChar, QIODevice, QLatin1String
  from . import QString, QTextStreamManipulator, qfloat16
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QChar = WAIT['QChar']
  QIODevice = WAIT['QIODevice']
  QLatin1String = WAIT['QLatin1String']
  QString = WAIT['QString']
  QTextStreamManipulator = WAIT['QTextStreamManipulator']
  qfloat16 = WAIT['qfloat16']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDebug(QIODeviceBase):
  """
  The cute side of Qt's QDebug: a plain Python object standing in front of
  one C++ QDebug.

  It is built on the cute 'QIODeviceBase', as Qt's QDebug is built on Qt's
  QIODeviceBase, and has everything that class has.

  C++ hands a QDebug around as a copy, so every C++ QDebug behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDebug that has a ritual and that Python can call so
  far, 18 names in all: 'putUcs4', 'putString', 'putTimeUnit',
  'putQtOrdering', 'swap', 'resetFormat', 'space', 'nospace', 'maybeSpace',
  'verbosity', 'setVerbosity', 'autoInsertSpaces', 'setAutoInsertSpaces',
  'quoteStrings', 'setQuoteStrings', 'quote', 'noquote', '__lshift__'. It can
  be made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QDebug::putByteArray(const char *begin, size_t length,
    Latin1Content content)': names the enum 'QDebug::Latin1Content', whose
    class cannot be named here.
  - Qt's 'void QDebug::putInt128(const void *i)': names 'void', which has no
    cute class yet.
  - Qt's 'void QDebug::putUInt128(const void *i)': names 'void', which has no
    cute class yet.
  - Qt's 'QDebug::QDebug(QtMsgType t)': names the enum 'QtMsgType', whose
    class cannot be named here.
  - Qt's 'QDebug::QDebug(QDebug &&other)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QDebug &QDebug::operator=(const QDebug &other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QDebug &QDebug::operator=(QDebug &&other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QDebug::~QDebug()': the destructor: Python removes its C++ QDebug
    by it, and has no other use for it.
  - Qt's 'QDebug &QDebug::maybeQuote(char c)': takes a single letter as C has
    it.
  - Qt's 'QDebug &QDebug::operator<<(char t)': takes a single letter as C has
    it.
  - Qt's 'QDebug &QDebug::operator<<(unsigned short t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(char16_t t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(char32_t t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(int t)': takes in Python what 'QDebug
    &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(unsigned int t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(long t)': takes in Python what 'QDebug
    &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(unsigned long t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(qint64 t)': takes in Python what 'QDebug
    &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(quint64 t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(double t)': takes in Python what 'QDebug
    &QDebug::operator<<(float t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(const QString &t)': takes in Python what
    'QDebug &QDebug::operator<<(const char *t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(QStringView s)': takes in Python what
    'QDebug &QDebug::operator<<(const char *t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(QUtf8StringView s)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QDebug &QDebug::operator<<(const void *t)': names 'void', which has
    no cute class yet.
  - Qt's 'QDebug &QDebug::operator<<(std::nullptr_t a0)': an operator Python
    has no name for.
  - Qt's 'QDebug &QDebug::operator<<(std::nullopt_t a0)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QDebug &QDebug::operator<<(QTextStreamFunction f)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QString QDebug::toStringImpl(StreamTypeErased s, const void *obj)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QByteArray QDebug::toBytesImpl(StreamTypeErased s, const void
    *obj)': takes a type Python has no way to hand over yet.
  - Qt's 'QDebug &QDebug::putTupleLikeImplImpl(const char *ns, const char
    *what, size_t n, StreamTypeErased *ops, const void **data)': names
    'QDebug::StreamTypeErased', which has no cute class yet.
  - Qt's 'reads the data member struct Stream * QDebug::stream': gives
    'struct QDebug::Stream', which has no cute class yet.

  What has no ritual
  ------------------

  16 of the 79 functions Qt declares: 16 a template.

  What to expect
  --------------

  - The C++ QDebug is created at the first use, not by 'QDebug(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDebug back gives a copy the ritual made for Python,
    in a new cute QDebug.
  - Each name of Qt's QDebug that has no cute function yet, 'maybeQuote',
    'putByteArray', 'putInt128', 'putTupleLike', 'putTupleLikeImpl',
    'putTupleLikeImplImpl', 'putUInt128', 'streamTypeErased', 'toBytes',
    'toBytesImpl', 'toString', 'toStringImpl', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QDebug, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class VerbosityLevel(CuteNum):
    """
    The enum 'QDebug::VerbosityLevel' of Qt, with the 3 names Qt gives in it.
    """

    MinimumVerbosity = Kee[int](0)
    DefaultVerbosity = Kee[int](2)
    MaximumVerbosity = Kee[int](7)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDebug'

  #  Qt's '~QDebug()'. Naming it makes this a value class: Python owns every
  #  C++ QDebug behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QDebugD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def autoInsertSpaces(self) -> bool:
    """
    Calls Qt's 'bool QDebug::autoInsertSpaces() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#autoInsertSpaces
    """
    #  bool QDebug::autoInsertSpaces() const
    return self.uglySide.call('ritual_ZNK6QDebug16autoInsertSpacesEv')

  def quoteStrings(self) -> bool:
    """
    Calls Qt's 'bool QDebug::quoteStrings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#quoteStrings
    """
    #  bool QDebug::quoteStrings() const
    return self.uglySide.call('ritual_ZNK6QDebug12quoteStringsEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setVerbosity(self, verbosityLevel: int) -> None:
    """
    Calls Qt's 'void QDebug::setVerbosity(int verbosityLevel)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#setVerbosity

    Parameters
    ----------

    verbosityLevel : int
      Passed on as it is.
    """
    #  void QDebug::setVerbosity(int verbosityLevel)
    self.uglySide.call('ritual_ZN6QDebug12setVerbosityEi', verbosityLevel)

  @overload(bool)
  def setAutoInsertSpaces(self, b: bool) -> None:
    """
    Calls Qt's 'void QDebug::setAutoInsertSpaces(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#setAutoInsertSpaces

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QDebug::setAutoInsertSpaces(bool b)
    self.uglySide.call('ritual_ZN6QDebug19setAutoInsertSpacesEb', b)

  @overload(bool)
  def setQuoteStrings(self, b: bool) -> None:
    """
    Calls Qt's 'void QDebug::setQuoteStrings(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#setQuoteStrings

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QDebug::setQuoteStrings(bool b)
    self.uglySide.call('ritual_ZN6QDebug15setQuoteStringsEb', b)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDebug:
    """
    Gives a new QDebug made by Qt's copy constructor: a C++ QDebug of its
    own, which Python owns, holding what this one holds.
    """
    return QDebug(self)

  def __deepcopy__(self, memo: dict) -> QDebug:
    """As '__copy__': C++ copies a QDebug whole."""
    return QDebug(self)

  @overload(QChar)
  def __lshift__(self, t: QChar) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(QChar t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(QChar t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsE5QChar', self._valueOf(t),
    )
    return QDebug._cuteAt(address)

  @overload(bool)
  def __lshift__(self, t: bool) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(bool t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : bool
      Passed on as it is.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(bool t)
    address = self.uglySide.call('ritual_ZN6QDebuglsEb', t)
    return QDebug._cuteAt(address)

  @overload(int)
  def __lshift__(self, t: int) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(short t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : int
      Passed on as it is.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(short t)
    address = self.uglySide.call('ritual_ZN6QDebuglsEs', t)
    return QDebug._cuteAt(address)

  @overload(qfloat16)
  def __lshift__(self, t: qfloat16) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(qfloat16 t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : qfloat16
      Passed on as a value: Qt reads the C++ qfloat16, which stays Python's
      own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(qfloat16 t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsE8qfloat16', self._valueOf(t),
    )
    return QDebug._cuteAt(address)

  @overload(float)
  def __lshift__(self, t: float) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(float t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : float
      Passed on as it is.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(float t)
    address = self.uglySide.call('ritual_ZN6QDebuglsEf', t)
    return QDebug._cuteAt(address)

  @overload(str)
  @overload(NoneType)
  def __lshift__(self, t: Optional[str]) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(const char *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(const char *t)
    address = self.uglySide.call('ritual_ZN6QDebuglsEPKc', self._bytesOf(t))
    return QDebug._cuteAt(address)

  @overload(list)
  def __lshift__(self, t: list) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(const char16_t *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : list
      A list of numbers, passed on as Qt takes it: where the numbers begin.
      Qt reads as many as it needs, as in C++.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(const char16_t *t)
    t = (ctypes.c_ushort * len(t))(*t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsEPKDs', ctypes.addressof(t),
    )
    return QDebug._cuteAt(address)

  @overload(QLatin1String)
  def __lshift__(self, t: QLatin1String) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(QLatin1StringView t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(QLatin1StringView t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsE13QLatin1String', self._valueOf(t),
    )
    return QDebug._cuteAt(address)

  @overload(QByteArray)
  def __lshift__(self, t: QByteArray) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(const QByteArray &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(const QByteArray &t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsERK10QByteArray', self._valueOf(t),
    )
    return QDebug._cuteAt(address)

  @overload(QByteArrayView)
  def __lshift__(self, t: QByteArrayView) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(QByteArrayView t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(QByteArrayView t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsE14QByteArrayView', self._valueOf(t),
    )
    return QDebug._cuteAt(address)

  @overload(QTextStreamManipulator)
  def __lshift__(self, m: QTextStreamManipulator) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(QTextStreamManipulator m)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    m : QTextStreamManipulator
      Passed on as a value: Qt reads the C++ QTextStreamManipulator, which
      stays Python's own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(QTextStreamManipulator m)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsE22QTextStreamManipulator', self._valueOf(m),
    )
    return QDebug._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QIODevice)
  @overload(NoneType)
  def __init__(self, device: Optional[QIODevice]) -> None:
    """
    Notes what was given, for Qt's 'QDebug::QDebug(QIODevice *device)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDebug::QDebug(QIODevice *device)
    self._noteCreation(QDebug, lambda: Rituals.call(
        'ritual_ZN6QDebugC1EP9QIODevice', self._addressOf(device),
    ))

  @overload(QString)
  def __init__(self, string: Optional[QString]) -> None:
    """
    Notes what was given, for Qt's 'QDebug::QDebug(QString *string)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    string : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDebug::QDebug(QString *string)
    self._noteCreation(QDebug, lambda: Rituals.call(
        'ritual_ZN6QDebugC1EP7QString', self._addressOf(string),
    ))

  @overload(QByteArray)
  def __init__(self, bytes: Optional[QByteArray]) -> None:
    """
    Notes what was given, for Qt's 'QDebug::QDebug(QByteArray *bytes)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    bytes : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDebug::QDebug(QByteArray *bytes)
    self._noteCreation(QDebug, lambda: Rituals.call(
        'ritual_ZN6QDebugC1EP10QByteArray', self._addressOf(bytes),
    ))

  @overload(THIS)
  def __init__(self, o: QDebug) -> None:
    """
    Notes what was given, for Qt's 'QDebug::QDebug(const QDebug &o)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    o : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.
    """
    #  QDebug::QDebug(const QDebug &o)
    self._noteCreation(QDebug, lambda: Rituals.call(
        'ritual_ZN6QDebugC1ERKS_', self._valueOf(o),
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

  @overload(int)
  def putUcs4(self, ucs4: int) -> None:
    """
    Calls Qt's 'void QDebug::putUcs4(uint ucs4)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putUcs4

    Parameters
    ----------

    ucs4 : int
      Passed on as it is.
    """
    #  void QDebug::putUcs4(uint ucs4)
    self.uglySide.call('ritual_ZN6QDebug7putUcs4Ej', ucs4)

  @overload(QChar, int)
  @overload(NoneType, int)
  def putString(self, begin: Optional[QChar], length: int) -> None:
    """
    Calls Qt's 'void QDebug::putString(const QChar *begin, size_t length)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putString

    Parameters
    ----------

    begin : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    length : int
      Passed on as it is.
    """
    #  void QDebug::putString(const QChar *begin, size_t length)
    self.uglySide.call(
        'ritual_ZN6QDebug9putStringEPK5QCharm',
        self._addressOf(begin), length,
    )

  @overload(int, int)
  def putTimeUnit(self, num: int, den: int) -> None:
    """
    Calls Qt's 'void QDebug::putTimeUnit(qint64 num, qint64 den)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putTimeUnit

    Parameters
    ----------

    num : int
      Passed on as it is.

    den : int
      Passed on as it is.
    """
    #  void QDebug::putTimeUnit(qint64 num, qint64 den)
    self.uglySide.call('ritual_ZN6QDebug11putTimeUnitExx', num, den)

  @overload(
      QtOrderingPrivate.QtOrderingTypeFlag, WAIT['Qt.partial_ordering'],
  )
  def putQtOrdering(
      self,
      flags: QtOrderingPrivate.QtOrderingTypeFlag,
      order: Qt.partial_ordering,
  ) -> None:
    """
    Calls Qt's 'void
    QDebug::putQtOrdering(QtOrderingPrivate::QtOrderingTypeFlag flags,
    Qt::partial_ordering order)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putQtOrdering

    Parameters
    ----------

    flags : QtOrderingPrivate.QtOrderingTypeFlag
      Passed on as its number.

    order : Qt.partial_ordering
      Passed on as a value: Qt reads the C++ Qt::partial_ordering, which
      stays Python's own.
    """
    #  void QDebug::putQtOrdering(QtOrderingPrivate::QtOrderingTypeFlag
    #      flags, Qt::partial_ordering order)
    self.uglySide.call(
        'ritual_ZN6QDebug13putQtOrderingE6QFlagsIN17QtOrderingPrivate14QtOr'
        'deringTypeEEN2Qt16partial_orderingE',
        flags.value, self._valueOf(order),
    )

  @overload(THIS)
  def swap(self, other: QDebug) -> None:
    """
    Calls Qt's 'void QDebug::swap(QDebug &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#swap

    Parameters
    ----------

    other : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDebug::swap(QDebug &other)
    self.uglySide.call('ritual_ZN6QDebug4swapERS_', self._addressOf(other))

  def resetFormat(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::resetFormat()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#resetFormat

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::resetFormat()
    address = self.uglySide.call('ritual_ZN6QDebug11resetFormatEv')
    return QDebug._cuteAt(address)

  def space(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::space()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#space

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::space()
    address = self.uglySide.call('ritual_ZN6QDebug5spaceEv')
    return QDebug._cuteAt(address)

  def nospace(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::nospace()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#nospace

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::nospace()
    address = self.uglySide.call('ritual_ZN6QDebug7nospaceEv')
    return QDebug._cuteAt(address)

  def maybeSpace(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::maybeSpace()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#maybeSpace

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::maybeSpace()
    address = self.uglySide.call('ritual_ZN6QDebug10maybeSpaceEv')
    return QDebug._cuteAt(address)

  @overload(int)
  def verbosity(self, verbosityLevel: int) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::verbosity(int verbosityLevel)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#verbosity

    Parameters
    ----------

    verbosityLevel : int
      Passed on as it is.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::verbosity(int verbosityLevel)
    address = self.uglySide.call(
        'ritual_ZN6QDebug9verbosityEi', verbosityLevel,
    )
    return QDebug._cuteAt(address)

  @overload()
  def verbosity(self) -> int:
    """
    Calls Qt's 'int QDebug::verbosity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#verbosity
    """
    #  int QDebug::verbosity() const
    return self.uglySide.call('ritual_ZNK6QDebug9verbosityEv')

  def quote(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::quote()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#quote

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::quote()
    address = self.uglySide.call('ritual_ZN6QDebug5quoteEv')
    return QDebug._cuteAt(address)

  def noquote(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::noquote()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#noquote

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::noquote()
    address = self.uglySide.call('ritual_ZN6QDebug7noquoteEv')
    return QDebug._cuteAt(address)

  @staticmethod
  def maybeQuote(*__, **_) -> Never:
    """
    Qt's 'QDebug &QDebug::maybeQuote(char c)': takes a single letter as C has
    it.
    """
    raise NotImplementedError(
        "'QDebug.maybeQuote' has no cute function yet. Qt's 'QDebug "
        "&QDebug::maybeQuote(char c)': takes a single letter as C has it.")

  @staticmethod
  def putByteArray(*__, **_) -> Never:
    """
    Qt's 'void QDebug::putByteArray(const char *begin, size_t length,
    Latin1Content content)': names the enum 'QDebug::Latin1Content', whose
    class cannot be named here.
    """
    raise NotImplementedError(
        "'QDebug.putByteArray' has no cute function yet. Qt's 'void "
        "QDebug::putByteArray(const char *begin, size_t length, "
        "Latin1Content content)': names the enum 'QDebug::Latin1Content', "
        "whose class cannot be named here.")

  @staticmethod
  def putInt128(*__, **_) -> Never:
    """
    Qt's 'void QDebug::putInt128(const void *i)': names 'void', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QDebug.putInt128' has no cute function yet. Qt's 'void "
        "QDebug::putInt128(const void *i)': names 'void', which has no cute "
        "class yet.")

  @staticmethod
  def putTupleLike(*__, **_) -> Never:
    """
    Qt's 'QDebug::putTupleLike': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QDebug.putTupleLike' has no cute function yet. Qt's "
        "'QDebug::putTupleLike': a template: a pattern and no single "
        "function.")

  @staticmethod
  def putTupleLikeImpl(*__, **_) -> Never:
    """
    Qt's 'QDebug::putTupleLikeImpl': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QDebug.putTupleLikeImpl' has no cute function yet. Qt's "
        "'QDebug::putTupleLikeImpl': a template: a pattern and no single "
        "function.")

  @staticmethod
  def putTupleLikeImplImpl(*__, **_) -> Never:
    """
    Qt's 'QDebug &QDebug::putTupleLikeImplImpl(const char *ns, const char
    *what, size_t n, StreamTypeErased *ops, const void **data)': names
    'QDebug::StreamTypeErased', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QDebug.putTupleLikeImplImpl' has no cute function yet. Qt's "
        "'QDebug &QDebug::putTupleLikeImplImpl(const char *ns, const char "
        "*what, size_t n, StreamTypeErased *ops, const void **data)': names "
        "'QDebug::StreamTypeErased', which has no cute class yet.")

  @staticmethod
  def putUInt128(*__, **_) -> Never:
    """
    Qt's 'void QDebug::putUInt128(const void *i)': names 'void', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QDebug.putUInt128' has no cute function yet. Qt's 'void "
        "QDebug::putUInt128(const void *i)': names 'void', which has no "
        "cute class yet.")

  @staticmethod
  def streamTypeErased(*__, **_) -> Never:
    """
    Qt's 'QDebug::streamTypeErased': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QDebug.streamTypeErased' has no cute function yet. Qt's "
        "'QDebug::streamTypeErased': a template: a pattern and no single "
        "function.")

  @staticmethod
  def toBytes(*__, **_) -> Never:
    """
    Qt's 'QDebug::toBytes': a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QDebug.toBytes' has no cute function yet. Qt's 'QDebug::toBytes': "
        "a template: a pattern and no single function.")

  @staticmethod
  def toBytesImpl(*__, **_) -> Never:
    """
    Qt's 'QByteArray QDebug::toBytesImpl(StreamTypeErased s, const void
    *obj)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QDebug.toBytesImpl' has no cute function yet. Qt's 'QByteArray "
        "QDebug::toBytesImpl(StreamTypeErased s, const void *obj)': takes a "
        "type Python has no way to hand over yet.")

  @staticmethod
  def toString(*__, **_) -> Never:
    """
    Qt's 'QDebug::toString': a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QDebug.toString' has no cute function yet. Qt's "
        "'QDebug::toString': a template: a pattern and no single function.")

  @staticmethod
  def toStringImpl(*__, **_) -> Never:
    """
    Qt's 'QString QDebug::toStringImpl(StreamTypeErased s, const void *obj)':
    takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QDebug.toStringImpl' has no cute function yet. Qt's 'QString "
        "QDebug::toStringImpl(StreamTypeErased s, const void *obj)': takes "
        "a type Python has no way to hand over yet.")
