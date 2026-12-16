"""
QQmlInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlinfo.h, Qt 6.12.0. Changes made here are lost, save
#  '__lshift__', '__doc__', written by hand on 2026-12-12 (the first again on
#  2026-12-15 and 2026-12-16) and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteFlags, CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QDebug

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QChar, QLatin1String
  from ..QtCore import QTextStreamManipulator, QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QChar = WAIT['QChar']
  QLatin1String = WAIT['QLatin1String']
  QTextStreamManipulator = WAIT['QTextStreamManipulator']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlInfo(QDebug):
  """
  The cute side of Qt's QQmlInfo: a plain Python object standing in front of
  one C++ QQmlInfo.

  It is built on the cute 'QDebug', as Qt's QQmlInfo is built on Qt's QDebug,
  and has everything that class has.

  C++ hands a QQmlInfo around as a copy, so every C++ QQmlInfo behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlInfo that has a ritual and that Python can call
  so far, 1 name in all: '__lshift__'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlInfo::~QQmlInfo()': the destructor: Python removes its C++
    QQmlInfo by it, and has no other use for it.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(short t)': takes in Python what
    'QQmlInfo &QQmlInfo::operator<<(qint64 t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(unsigned short t)': takes in Python
    what 'QQmlInfo &QQmlInfo::operator<<(qint64 t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(int t)': takes in Python what
    'QQmlInfo &QQmlInfo::operator<<(qint64 t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(unsigned int t)': takes in Python
    what 'QQmlInfo &QQmlInfo::operator<<(qint64 t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(long t)': takes in Python what
    'QQmlInfo &QQmlInfo::operator<<(qint64 t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(unsigned long t)': takes in Python
    what 'QQmlInfo &QQmlInfo::operator<<(qint64 t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(float t)': takes in Python what
    'QQmlInfo &QQmlInfo::operator<<(double t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(char t)': takes in Python what
    'QQmlInfo &QQmlInfo::operator<<(const QString &t)' takes (written by
    hand on 2026-12-12: a str is text, as Qt writes a QString).
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(QStringView t)': takes in Python
    what 'QQmlInfo &QQmlInfo::operator<<(const QString &t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(QTextStreamFunction f)': takes in
    Python what 'QQmlInfo &QQmlInfo::operator<<(const char *t)' takes.

  What has no ritual
  ------------------

  1 of the 25 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QQmlInfo is created at the first use, not by 'QQmlInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlInfo back gives a copy the ritual made for
    Python, in a new cute QQmlInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlInfo'

  #  Qt's '~QQmlInfo()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlInfo behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QQmlInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlInfo:
    """
    Gives a new QQmlInfo made by Qt's copy constructor: a C++ QQmlInfo of its
    own, which Python owns, holding what this one holds.
    """
    return QQmlInfo(self)

  def __deepcopy__(self, memo: dict) -> QQmlInfo:
    """As '__copy__': C++ copies a QQmlInfo whole."""
    return QQmlInfo(self)

  @overload(QChar)
  def __lshift__(self, t: QChar) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(QChar t)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlInfo &QQmlInfo::operator<<(QChar t)
    address = self.uglySide.call(
        'ritual_ZN8QQmlInfolsE5QChar', self._valueOf(t),
    )
    return QQmlInfo._cuteAt(address)

  @overload(bool)
  def __lshift__(self, t: bool) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(bool t)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : bool
      Passed on as it is.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlInfo &QQmlInfo::operator<<(bool t)
    address = self.uglySide.call('ritual_ZN8QQmlInfolsEb', t)
    return QQmlInfo._cuteAt(address)

  @overload(str)
  def __lshift__(self, t: str) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(const QString &t)'. Written
    by hand on 2026-12-12: a str is text, of any length, as Qt writes a
    QString; it called Qt's 'operator<<(char t)', which takes one byte, and
    text of more than one letter was refused.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlInfo &QQmlInfo::operator<<(const QString &t)
    address = self.uglySide.call('ritual_ZN8QQmlInfolsERK7QString', t)
    return QQmlInfo._cuteAt(address)

  @overload(int)
  def __lshift__(self, t: int) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(qint64 t)'. Python's int has
    no size: the number goes to the form for a 'qint64', and one above 2 **
    63 - 1 to the form for a 'quint64'. Qt writes the same figures by its
    narrower forms. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : int
      Passed on as it is.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    OverflowError
      The number is below -2 ** 63 or above 2 ** 64 - 1, which no form of Qt
      holds.
    """
    #  QQmlInfo &QQmlInfo::operator<<(qint64 t)
    #  QQmlInfo &QQmlInfo::operator<<(quint64 t)
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(t, {
        'qlonglong': 'ritual_ZN8QQmlInfolsEx',
        'qulonglong': 'ritual_ZN8QQmlInfolsEy',
    })
    address = self.uglySide.call(ritual, t)
    return QQmlInfo._cuteAt(address)

  @overload(float)
  def __lshift__(self, t: float) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(double t)'. A float of Python
    is a 'double', of which Qt's form for a 'float' keeps seven digits.
    Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : float
      Passed on as it is.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlInfo &QQmlInfo::operator<<(double t)
    address = self.uglySide.call('ritual_ZN8QQmlInfolsEd', t)
    return QQmlInfo._cuteAt(address)

  @overload(NoneType)
  def __lshift__(self, t: Optional[str]) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(const char *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlInfo &QQmlInfo::operator<<(const char *t)
    address = self.uglySide.call(
        'ritual_ZN8QQmlInfolsEPKc', self._bytesOf(t),
    )
    return QQmlInfo._cuteAt(address)

  @overload(QLatin1String)
  def __lshift__(self, t: QLatin1String) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(const QLatin1String &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlInfo &QQmlInfo::operator<<(const QLatin1String &t)
    address = self.uglySide.call(
        'ritual_ZN8QQmlInfolsERK13QLatin1String', self._valueOf(t),
    )
    return QQmlInfo._cuteAt(address)

  @overload(QByteArray)
  def __lshift__(self, t: QByteArray) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(const QByteArray &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlInfo &QQmlInfo::operator<<(const QByteArray &t)
    address = self.uglySide.call(
        'ritual_ZN8QQmlInfolsERK10QByteArray', self._valueOf(t),
    )
    return QQmlInfo._cuteAt(address)

  @overload(QTextStreamManipulator)
  def __lshift__(self, m: QTextStreamManipulator) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(QTextStreamManipulator m)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    m : QTextStreamManipulator
      Passed on as a value: Qt reads the C++ QTextStreamManipulator, which
      stays Python's own.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlInfo &QQmlInfo::operator<<(QTextStreamManipulator m)
    address = self.uglySide.call(
        'ritual_ZN8QQmlInfolsE22QTextStreamManipulator', self._valueOf(m),
    )
    return QQmlInfo._cuteAt(address)

  @overload(QUrl)
  def __lshift__(self, t: QUrl) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(const QUrl &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlInfo &QQmlInfo::operator<<(const QUrl &t)
    address = self.uglySide.call(
        'ritual_ZN8QQmlInfolsERK4QUrl', self._valueOf(t),
    )
    return QQmlInfo._cuteAt(address)

  @overload(object)
  def __lshift__(self, t: object) -> Optional[QQmlInfo]:
    """
    Puts into the QQmlInfo what its other forms do not name, as
    Qt's operator for the type of it writes it:

    - A value of a class of Qt, as 'info << QPoint(1, 2)', a QObject, a
      list and a dict: see 'QDebug.toString'.
    - Qt's functions of a QTextStream, as 'info << Qt.hex << 255': Qt's
      'QQmlInfo &QQmlInfo::operator<<(QTextStreamFunction f)'.
    - bytes and a bytearray are a QByteArray.
    - Of any other object with the buffer protocol, as an array.array, the
      address is written: Qt's 'QQmlInfo &QQmlInfo::operator<<(const void
      *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : object
      One of these.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    if isinstance(t, (bytes, bytearray)):
      #  Python's bytes are a QByteArray, and not where memory begins.
      from ..QtCore import QByteArray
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
      #  QQmlInfo &QQmlInfo::operator<<(QTextStreamFunction f)
      from ..QtCore.Qt._text_stream_functions import _Function
      name = _Function._nameOf(t)
      if name is None:
        infoSpec = """A QQmlInfo takes Qt's functions of a QTextStream, as
        'Qt.hex', and no function of a program: the stream it would be
        handed is inside of it."""
        raise TypeError(' '.join(infoSpec.split()))
      self.uglySide.call(
          'ritual_cute_debug_text_stream_function', name.encode('ascii'),
      )
      return self
    #  QQmlInfo &QQmlInfo::operator<<(const void *t)
    t = self._memoryOf(t, None, False)
    address = self.uglySide.call('ritual_ZN8QQmlInfolsEPKv', t[0])
    return QQmlInfo._cuteAt(address)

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

  @overload(THIS)
  def __init__(self, a0: QQmlInfo) -> None:
    """
    Calls Qt's 'QQmlInfo::QQmlInfo(const QQmlInfo &a0)' at once, as C++ does:
    Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#QQmlInfo

    Parameters
    ----------

    a0 : QQmlInfo
      Passed on as a value: Qt reads the C++ QQmlInfo, which stays Python's
      own.
    """
    #  QQmlInfo::QQmlInfo(const QQmlInfo &a0)
    self._noteCreation(QQmlInfo, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlInfoC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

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
