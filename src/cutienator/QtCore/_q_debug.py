"""
QDebug binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qdebug.h,
#  Qt 6.12.0. Changes made here are lost, save '_refuseWide', '_streamBy',
#  'toBytes', 'toString', '_findErased', written by hand on 2026-12-06, and
#  '__lshift__', its form taking a tuple written by hand on 2026-12-08 and
#  its form taking a str on 2026-12-12, and its form taking any object on
#  2026-12-15 and again on 2026-12-16, with its forms taking a number, and
#  'maybeQuote', '__doc__', written by hand on 2026-12-12, and 'swap' and
#  '__init__', its forms taking a QDebug and a QIODevice, on 2026-12-15, and
#  '__lshift__', 'toString', written by hand on 2026-12-17, and 'maybeQuote',
#  written by hand on 2026-12-22, and '_needModels', '_streamBy', written by
#  hand on 2026-12-23, and '__stream_writers__', '_getStream', '_noteWriter',
#  '_cuteOwning', '__init__', 'swap', written by hand on 2026-12-23, and
#  '_findErased', '_needModels', written by hand on 2026-12-25, and
#  '_byAddress', '_findErased', '_streamBy' on 2026-12-26 (the ledger's
#  P343), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
import weakref
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, CuteNum, MetaCute, WAIT, char
from ..occult import Rituals
from . import QtMsgType, QIODeviceBase, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple, Union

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
  far, 17 names in all: 'swap', 'resetFormat', 'space', 'nospace',
  'maybeSpace', 'verbosity', 'setVerbosity', 'autoInsertSpaces',
  'setAutoInsertSpaces', 'quoteStrings', 'setQuoteStrings', 'quote',
  'noquote', 'maybeQuote', '__lshift__', 'toBytes', 'toString'. It can be
  made from Python, in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDebug::QDebug(QDebug &&other)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QDebug &QDebug::operator=(const QDebug &other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QDebug &QDebug::operator=(QDebug &&other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QDebug::~QDebug()': the destructor: Python removes its C++ QDebug
    by it, and has no other use for it.
  - Qt's 'QDebug &QDebug::operator<<(short t)': takes in Python what 'QDebug
    &QDebug::operator<<(qint64 t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(unsigned short t)': takes in Python what
    'QDebug &QDebug::operator<<(qint64 t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(char16_t t)': takes in Python what
    'QDebug &QDebug::operator<<(qint64 t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(char32_t t)': takes in Python what
    'QDebug &QDebug::operator<<(qint64 t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(int t)': takes in Python what 'QDebug
    &QDebug::operator<<(qint64 t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(unsigned int t)': takes in Python what
    'QDebug &QDebug::operator<<(qint64 t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(long t)': takes in Python what 'QDebug
    &QDebug::operator<<(qint64 t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(unsigned long t)': takes in Python what
    'QDebug &QDebug::operator<<(qint64 t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(float t)': takes in Python what 'QDebug
    &QDebug::operator<<(double t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(char t)': takes in Python what 'QDebug
    &QDebug::operator<<(const QString &t)' takes (written by hand on
    2026-12-12: a str is text, as Qt writes a QString, quoted).
  - Qt's 'QDebug &QDebug::operator<<(QStringView s)': takes in Python what
    'QDebug &QDebug::operator<<(const QString &t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(QUtf8StringView s)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QDebug &QDebug::operator<<(const void *t)': takes in Python what
    'QDebug &QDebug::operator<<(const char16_t *t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(std::nullptr_t a0)': an operator Python
    has no name for.
  - Qt's 'QDebug &QDebug::operator<<(std::nullopt_t a0)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QDebug &QDebug::operator<<(QTextStreamFunction f)': takes in Python
    what 'QDebug &QDebug::operator<<(const char *t)' takes.

  What has no ritual
  ------------------

  14 of the 81 functions Qt declares: 14 a template. Its template
  'operator<<' of a std::tuple is written by hand; see '__lshift__'.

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
  - Qt's templates taking the type from the argument, 'toBytes',
    'toString', are written by hand: the type is that of the value given,
    as C++ takes it, so 'QDebug.toString(5)' is 'QDebug::toString<int>(5)'.
    They stand on the rituals of Qt's own 'toString<T>' and 'toBytes<T>'
    for an int, a float, a bool, text and bytes, and on two rituals
    written by hand for any other type. A type with no operator writing
    it to a QDebug is refused with 'TypeError', as C++ does not compile
    it.
  - Qt's template writing a std::tuple, 'operator<<', is written by hand:
    the std::tuple is a tuple of Python, each element of its own type, as
    'debug << (1, "a")' writes 'std::tuple(1, "a")'. A ritual written by
    hand writes it as Qt's own template does.
  """

  class Latin1Content(CuteNum):
    """
    The enum 'QDebug::Latin1Content' of Qt, with the 2 names Qt gives in it.
    """

    ContainsBinary = Kee[int](0)
    ContainsLatin1 = Kee[int](1)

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

  #  Each QDebug that a program made on a text, bytes or a device of its own,
  #  which it holds, by the address of the stream of C++ that it shares with
  #  its copies; see '_cuteOwning'. Written by hand on 2026-12-23 (the
  #  ledger's P247).
  __stream_writers__ = weakref.WeakValueDictionary()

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

  @overload(str)
  def __lshift__(self, t: str) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(const QString &t)'. Written by
    hand on 2026-12-12: a str is text, of any length, as Qt writes a
    QString, quoted while 'quoteStrings' holds; it called Qt's
    'operator<<(char t)', which takes one byte, and text of more than one
    letter was refused.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(const QString &t)
    address = self.uglySide.call('ritual_ZN6QDebuglsERK7QString', t)
    return QDebug._cuteAt(address)

  @overload(int)
  def __lshift__(self, t: int) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(qint64 t)'. Python's int has no
    size: the number goes to the form for a 'qint64', and one above 2 ** 63 -
    1 to the form for a 'quint64'. Qt writes the same figures by its narrower
    forms. Written by hand on 2026-12-16.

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

    Raises
    ------

    OverflowError
      The number is below -2 ** 63 or above 2 ** 64 - 1, which no form of Qt
      holds.
    """
    #  QDebug &QDebug::operator<<(qint64 t)
    #  QDebug &QDebug::operator<<(quint64 t)
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(t, {
        'qlonglong': 'ritual_ZN6QDebuglsEx',
        'qulonglong': 'ritual_ZN6QDebuglsEy',
    })
    address = self.uglySide.call(ritual, t)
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
    Calls Qt's 'QDebug &QDebug::operator<<(double t)'. A float of Python is a
    'double', of which Qt's form for a 'float' keeps seven digits. Written by
    hand on 2026-12-16.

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
    #  QDebug &QDebug::operator<<(double t)
    address = self.uglySide.call('ritual_ZN6QDebuglsEd', t)
    return QDebug._cuteAt(address)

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

  @overload(object)
  def __lshift__(self, t: object) -> Optional[QDebug]:
    """
    Puts into the QDebug what its other forms do not name, as
    Qt's operator for the type of it writes it:

    - What C++ writes by its address: an event, a widget, a window, an item
      of a scene or of Qt Quick, and a few more; see '_byAddress'.
    - A value of a class of Qt, as 'debug << QPoint(1, 2)', a member of an
      enumerating class, as 'debug << Qt.Key.Key_A', a QObject, a list and a
      dict: see 'QDebug.toString'.
    - Qt's functions of a QTextStream, as 'debug << Qt.hex << 255': Qt's
      'QDebug &QDebug::operator<<(QTextStreamFunction f)'.
    - bytes and a bytearray are a QByteArray.
    - Any other object with the buffer protocol, as an array.array, is the
      letters of a text with a zero at its end: Qt's 'QDebug
      &QDebug::operator<<(const char16_t *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : object
      One of these.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    if isinstance(t, (bytes, bytearray)):
      #  Python's bytes are a QByteArray, and not where memory begins.
      from . import QByteArray
      return self << QByteArray(bytes(t))
    if isinstance(t, (CuteMixin, CuteNum, CuteFlags, list, dict)):
      #  As Qt's operator for the type of the value writes it: 'held' holds
      #  what the ritual reads.
      held, target, place = QDebug._findErased(t)
      self.uglySide.call(
          'ritual_cute_debug_put_value', self._valueOf(target), place,
      )
      return self
    if callable(t):
      #  QDebug &QDebug::operator<<(QTextStreamFunction f)
      from .Qt._text_stream_functions import _Function
      name = _Function._nameOf(t)
      if name is None:
        infoSpec = """A QDebug takes Qt's functions of a QTextStream, as
        'Qt.hex', and no function of a program: the stream it would be
        handed is inside of it."""
        raise TypeError(' '.join(infoSpec.split()))
      self.uglySide.call(
          'ritual_cute_debug_text_stream_function', name.encode('ascii'),
      )
      return self
    #  QDebug &QDebug::operator<<(const char16_t *t)
    t = self._memoryOf(t, ctypes.c_ushort, False)
    address = self.uglySide.call('ritual_ZN6QDebuglsEPKDs', t[0])
    return QDebug._cuteAt(address)

  @overload(tuple)
  def __lshift__(self, t: tuple) -> QDebug:
    """
    Writes a tuple as C++ writes a 'std::tuple', as Qt's template 'QDebug
    &QDebug::operator<<(const std::tuple<Ts...> &t)': 'debug << (1, "a")'
    writes 'std::tuple(1, "a")'. Written by hand: each element is of its
    own type, as C++ takes it, and a ritual written by hand writes each
    by the operator its QMetaType has, as Qt's template does by its type.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    What an element is taken as
    ---------------------------

    The type of each element is that of the element, as C++ takes it,
    found as for 'toString': a bool, an int ('int', or 'qlonglong' where
    it does not fit in one), a float, a str, bytes, one of cutienator's
    sized numbers, a value of a class of Qt, a member of an enumerating
    class, a QObject ('QObject *'), a QVariant, a list or a dict. A tuple
    among the elements is taken as a list is, a 'QVariantList', and not as a
    std::tuple again.

    Parameters
    ----------

    t : tuple
      The tuple.

    Returns
    -------

    QDebug
      This QDebug, as Qt gives it back.

    Raises
    ------

    TypeError
      An element is of a type Qt has no QMetaType of, as None, or of one
      with no operator writing it to a QDebug, where C++ does not compile.
      Nothing is written then.

    OverflowError
      An element is an int that no 'qlonglong' holds, or holds one in a
      list or a dict. Nothing is written then.
    """
    #  What is held until the ritual has read it, the QMetaType and the
    #  address of each element.
    erased = [QDebug._findErased(each) for each in t]
    count = len(erased)
    types = (ctypes.c_void_p * count)(
        *[QDebug._valueOf(each[1], 'QMetaType') for each in erased])
    objects = (ctypes.c_void_p * count)(*[each[2] for each in erased])
    #  QDebug &QDebug::operator<<<Ts...>(const std::tuple<Ts...> &t)
    self.uglySide.call(
        'ritual_cute_debug_put_tuple', count,
        ctypes.addressof(types), ctypes.addressof(objects),
    )
    return self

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
    Calls Qt's 'QDebug::QDebug(QIODevice *device)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt goes on using: it
      stays Python's own, and the QDebug holds it for as long as it lives.
      None is passed on as no object.
    """
    #  QDebug::QDebug(QIODevice *device)
    self._noteCreation(QDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebugC1EP9QIODevice',
        self._lentAddressOf(device),
    ))
    self._getUglySide()
    self._holdDevice(device)
    self._noteWriter()

  @overload(QString)
  def __init__(self, string: Optional[QString]) -> None:
    """
    Calls Qt's 'QDebug::QDebug(QString *string)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    string : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDebug::QDebug(QString *string)
    self._noteCreation(QDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebugC1EP7QString', self._addressOf(string),
    ))
    self._getUglySide()
    self._noteWriter()

  @overload(QByteArray)
  def __init__(self, bytes: Optional[QByteArray]) -> None:
    """
    Calls Qt's 'QDebug::QDebug(QByteArray *bytes)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    bytes : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDebug::QDebug(QByteArray *bytes)
    self._noteCreation(QDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebugC1EP10QByteArray', self._addressOf(bytes),
    ))
    self._getUglySide()
    self._noteWriter()

  @overload(QtMsgType)
  def __init__(self, t: QtMsgType) -> None:
    """
    Notes what was given, for Qt's 'QDebug::QDebug(QtMsgType t)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    t : QtMsgType
      Passed on as its number.
    """
    #  QDebug::QDebug(QtMsgType t)
    self._noteCreation(QDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebugC1E9QtMsgType', t.value,
    ))

  @overload(THIS)
  def __init__(self, o: QDebug) -> None:
    """
    Calls Qt's 'QDebug::QDebug(const QDebug &o)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    o : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own. Both write to one place from then on, so this one holds the
      QString or the QByteArray the other was made with.
    """
    #  QDebug::QDebug(const QDebug &o)
    self._noteCreation(QDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebugC1ERKS_', self._valueOf(o),
    ))
    self._standOn(*o._readObjects())
    self._getUglySide()
    if o._getStream() in QDebug.__stream_writers__:
      self._noteWriter()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getStream(self) -> int:
    """Gives the address of the stream of C++ this one writes by, the one
    thing in a QDebug, which its copies share. Written by hand on 2026-12-23
    (the ledger's P247)."""
    place = self.uglySide.getAddress()
    return ctypes.c_void_p.from_address(place).value

  def _noteWriter(self) -> None:
    """Notes that this one holds what is written into; see '_cuteOwning'."""
    QDebug.__stream_writers__[self._getStream()] = self

  @classmethod
  def _cuteOwning(cls, address: int) -> QDebug:
    """
    Gives the QDebug that an operator of Qt gave back, as 'QDebug
    operator<<(QDebug, const QJsonDocument &)'. It is a copy of the one that
    was handed over, and writes into the same text, which that one alone
    holds: so the copy goes, and the one handed over is given, as 'debug <<
    value' gives it. Written by hand on 2026-12-23 (the ledger's P247).
    """
    stream = ctypes.c_void_p.from_address(address).value
    writer = QDebug.__stream_writers__.get(stream, None)
    if writer is None or writer._getStream() != stream:
      return super()._cuteOwning(address)
    Rituals.callFrom('QtCore', cls.__delete_ritual__, address)
    return writer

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

  @overload(THIS)
  def swap(self, other: QDebug) -> None:
    """
    Calls Qt's 'void QDebug::swap(QDebug &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#swap

    Parameters
    ----------

    other : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object, which stays Python's own.
      Each of the two holds what both write into from then on.
    """
    #  void QDebug::swap(QDebug &other)
    self.uglySide.call('ritual_ZN6QDebug4swapERS_', self._valueOf(other))
    self._readAlike(other)
    self._noteWriter()
    other._noteWriter()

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

  @overload()
  @overload(char)
  def maybeQuote(
      self, c: Union[str, int, bytes] = '"') -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::maybeQuote(char c)'. Written by hand on
    2026-12-12: Qt's default of 'c', the letter '"', which ClassGenerator
    left out.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#maybeQuote

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError. May be left out, as in Qt: it is then '"'.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::maybeQuote(char c)
    address = self.uglySide.call(
        'ritual_ZN6QDebug10maybeQuoteEc', char.byteOf('c', c),
    )
    return QDebug._cuteAt(address)

  @staticmethod
  def _byAddress(value: Any) -> Optional[Tuple[Any, Any, int]]:
    """
    Gives what '_findErased' gives, for a value of a class C++ writes by its
    address, as 'qDebug() << event' does in an 'event(QEvent *event)': the
    QMetaType of 'QEvent *', and where that address stands. None for any
    other value. The nearest class that says '__said_by_address__' counts, as
    C++ takes the nearest operator. Written by hand on 2026-12-26 (the
    ledger's P343).

    Raises
    ------

    ValueError
      The value is an event of another class than Qt reads one of its type
      as; see 'QEvent._lookBeforeHanding'.
    """
    said = getattr(type(value), '__said_by_address__', None)
    if said is None:
      return None
    from . import QMetaType
    partName, qtClass = said
    place = ctypes.c_void_p(int(CuteMixin._lentAddressOf(value, qtClass)))
    target = QMetaType._cuteOwning(Rituals.callFrom(
        partName, 'ritual_address_type_%s' % qtClass))
    return (value, place), target, ctypes.addressof(place)

  @staticmethod
  def _findErased(value: Any) -> Tuple[Any, Any, int]:
    """Gives what a ritual writing a value to a QDebug by its type takes:
    what is held until the ritual has read it, the QMetaType of the value
    and the address of the value. The type is found as C++ takes 'T'
    from an argument, as 'toString' says it. A value of a class of Qt, a
    QVariant too, is read where it is; a QObject, and a value Python has
    as its own, in the QVariant 'QVariant.fromValue' makes of it.
    Written by hand, for '__lshift__' of a tuple.

    Raises
    ------

    TypeError
      Qt has no QVariant of such a value, or its type has no operator
      writing it to a QDebug.

    OverflowError
      An int in the value is one that no 'qlonglong' holds.

    RuntimeError, ValueError
      See '_needModels'."""
    from . import QMetaType, QObject, QVariant
    QDebug._refuseWide(value)
    QDebug._needModels(value)
    pointed = QDebug._byAddress(value)
    if pointed is not None:
      return pointed
    qtClass = getattr(type(value), '__qt_class__', None)
    if isinstance(qtClass, str) and not isinstance(value, QObject):
      held = value
      target = QMetaType.fromType(type(value))
      place = value._addressAs(qtClass)
    else:
      held = QVariant._ofQt(value)
      target, place = held.metaType(), held.constData()
    if not (isinstance(value, QObject)
            or target.hasRegisteredDebugStreamOperator()):
      infoSpec = """Qt has no operator writing a '%s' to a QDebug, so
      'QDebug' has no text of it; C++ does not compile it either."""
      raise TypeError(' '.join((infoSpec % target.name()).split()))
    return held, target, place

  @staticmethod
  def toBytes(object: Any) -> QByteArray:
    """
    Gives a value as the bytes QDebug writes for it, the text in UTF-8, as
    Qt's template 'static QByteArray QDebug::toBytes<T>(const T &object)'.
    Written by hand, as 'toString', which says what is taken and how.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#toBytes

    Parameters
    ----------

    object : Any
      The value.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      As 'toString'.

    OverflowError
      As 'toString'.
    """
    from . import QByteArray
    return QByteArray._cuteOwning(QDebug._streamBy(1, object))

  @staticmethod
  def toString(object: Any) -> str:
    """
    Gives a value as the text QDebug writes for it, as Qt's template
    'static QString QDebug::toString<T>(const T &object)'. Written by
    hand. C++ takes 'T' from the argument, and so does Python: it is the
    type of the value given, so 'QDebug.toString(5)' is
    'QDebug::toString<int>(5)'. An 'int', a 'double', a 'bool', a
    'QString' and a 'QByteArray' go by the rituals of Qt's own
    'toString<T>' for them. Any other type goes as Qt's 'toStringImpl'
    writes it: streamed to a QDebug with no spaces ('nospace') by the
    operator its QMetaType has ('QMetaType::debugStream'), by a ritual
    written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#toString

    What the value is taken as
    --------------------------

    - bool, float, str, bytes: 'bool', 'double', 'QString', 'QByteArray'.
    - int: 'int', or 'qlonglong' where it does not fit in one, as C++
      types a literal. One of cutienator's sized numbers, as 'quint8' or
      'qint64': the type of C++ it stands for.
    - A value of a class of Qt, as a QUrl or a 'QList[int]': its class.
      Qt reads it where it is, as C++ reads 'const T &'.
    - A QObject: 'QObject *', written by Qt's operator for 'const QObject
      *', as 'QTimer(0x55d0, name = "tick")', or by that of the nearest class
      that has its own, as QWidget has.
    - What else C++ writes by its address, as a QEvent, a QGraphicsItem or a
      QSGNode: 'QMouseEvent(MouseButtonPress LeftButton pos=5,5 ...)'.
    - A list or a tuple (of text alone as a 'QStringList') and a dict
      with text keys: 'QVariantList' and 'QVariantMap'.
    - A QVariant: 'QVariant', as 'QVariant(int, 5)'.
    - A member of an enumerating class of Qt: as C++ names it, 'Qt::Key_A',
      and 'QFlags<Qt::AlignmentFlag>(AlignLeft|AlignTop)' for one of flags;
      its number where Qt's meta-types do not know the class, as that of
      'QDir.Filter'. In a list or a dict it is its number.

    Parameters
    ----------

    object : Any
      The value.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    TypeError
      Qt has no QMetaType of the type of the value, as of None, or the type
      has no operator writing it to a QDebug, where C++ does not compile.

    OverflowError
      The value is an int that no 'qlonglong' holds, or holds one in a
      list or a dict; a 'quint64' is taken as 'qulonglong'.
    """
    return QDebug._streamBy(0, object)

  #  The rituals of Qt's own 'toString<T>' and 'toBytes<T>', in that
  #  order, by the name QMetaType has for T; and the two rituals for any
  #  other type (by hand, 2026-12-06).
  __stream_rituals__ = {
      'int': ('ritual_ZN6QDebug8toStringIiEE7QStringRKT_',
              'ritual_ZN6QDebug7toBytesIiEE10QByteArrayRKT_'),
      'double': ('ritual_ZN6QDebug8toStringIdEE7QStringRKT_',
                 'ritual_ZN6QDebug7toBytesIdEE10QByteArrayRKT_'),
      'bool': ('ritual_ZN6QDebug8toStringIbEE7QStringRKT_',
               'ritual_ZN6QDebug7toBytesIbEE10QByteArrayRKT_'),
      'QString': ('ritual_ZN6QDebug8toStringI7QStringEES1_RKT_',
                  'ritual_ZN6QDebug7toBytesI7QStringEE10QByteArrayRKT_'),
      'QByteArray': ('ritual_ZN6QDebug8toStringI10QByteArrayEE7QStringRKT_',
                     'ritual_ZN6QDebug7toBytesI10QByteArrayEES1_RKT_'),
  }

  __stream_by_type__ = (
      'ritual_cute_debug_to_string', 'ritual_cute_debug_to_bytes')

  @staticmethod
  def _refuseWide(value: Any) -> None:
    """Refuses an int that no 'qlonglong' holds, the value itself or one
    in a list, a tuple or a dict in it: 'QVariant.fromValue' takes such
    an int as another number. Written by hand, for 'toString' and
    'toBytes'.

    Raises
    ------

    OverflowError
      There is such an int."""
    from ..cute import CuteNumber, qint64
    if isinstance(value, dict):
      value = [*value.values()]
    if isinstance(value, (list, tuple)):
      for each in value:
        QDebug._refuseWide(each)
    elif isinstance(value, int) and not isinstance(
        value, (bool, CuteNumber)):
      qint64(value)

  @staticmethod
  def _needModels(value: Any) -> None:
    """Looks at each QModelIndex in a value, itself or in a list, a dict or a
    QVariant: Qt writes the class of its model, and would read through
    nothing where that is gone. Written by hand on 2026-12-23 (the ledger's
    P225). A value whose class has a '_refuseEmpty' is asked by it whether
    there is anything to write (2026-12-25, P318).

    Raises
    ------

    RuntimeError
      There is one whose model is gone.

    ValueError
      There is one that holds nothing."""
    from . import QList, QModelIndex, QVariant
    if isinstance(value, QModelIndex):
      value._halfOn(QModelIndex).uglySide.needModel()
    elif isinstance(value, CuteMixin) and hasattr(value, '_refuseEmpty'):
      value._refuseEmpty()
    elif isinstance(value, QVariant):
      name = value.typeName() or ''
      if 'QModelIndex' in name or name in (
          'QVariantList', 'QVariantMap', 'QVariantHash',
          'QHttpServerRequest'):
        QDebug._needModels(value.value())
    elif isinstance(value, dict):
      QDebug._needModels([*value.values()])
    elif isinstance(value, (list, tuple)) or isinstance(value, QList) and (
        value._getMadeSpecialization().__element_class__ in (
            QModelIndex, QVariant)):
      for each in value:
        QDebug._needModels(each)

  @staticmethod
  def _streamBy(which: int, object: Any) -> Any:
    """Gives what the ritual of 'toString' (0) or 'toBytes' (1) gives for
    a value: that of Qt's own instance of the template where the ritual
    file has one for its type, else the one written by hand, with the
    QMetaType and the address of the value. The type is found as C++
    takes 'T' from the argument. A value of a class of Qt, a QVariant
    too, is read where it is, as C++ reads 'const T &'; a QObject, and a
    value Python has as its own, in the QVariant 'QVariant.fromValue'
    makes of it. Written by hand.

    Raises
    ------

    TypeError
      Qt has no QVariant of such a value, or its type has no operator
      writing it to a QDebug.

    OverflowError
      An int in the value is one that no 'qlonglong' holds."""
    from . import QMetaType, QObject, QVariant
    QDebug._refuseWide(object)
    QDebug._needModels(object)
    pointed = QDebug._byAddress(object)
    if pointed is not None:
      _held, target, place = pointed
      return Rituals.callFrom(
          'QtCore', QDebug.__stream_by_type__[which],
          QDebug._valueOf(target), place)
    qtClass = getattr(type(object), '__qt_class__', None)
    if isinstance(qtClass, str) and not isinstance(object, QObject):
      held = object
      target = QMetaType.fromType(type(object))
      place = object._addressAs(qtClass)
    else:
      #  The QVariant is held until the ritual has read what is in it.
      held = QVariant._ofQt(object)
      target, place = held.metaType(), held.constData()
    own = QDebug.__stream_rituals__.get(target.name(), None)
    if own is not None:
      return Rituals.callFrom('QtCore', own[which], place)
    if not (isinstance(object, QObject)
            or target.hasRegisteredDebugStreamOperator()):
      infoSpec = """Qt has no operator writing a '%s' to a QDebug, so
      'QDebug' has no text of it; C++ does not compile it either."""
      raise TypeError(' '.join((infoSpec % target.name()).split()))
    return Rituals.callFrom(
        'QtCore', QDebug.__stream_by_type__[which],
        QDebug._valueOf(target), place)
