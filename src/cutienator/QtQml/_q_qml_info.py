"""
QQmlInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlinfo.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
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
  so far, 1 name in all: '__lshift__'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QQmlInfo that Python can read are
  attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlInfo::~QQmlInfo()': the destructor: Python removes its C++
    QQmlInfo by it, and has no other use for it.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(unsigned short t)': takes in Python
    what 'QQmlInfo &QQmlInfo::operator<<(short t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(int t)': takes in Python what
    'QQmlInfo &QQmlInfo::operator<<(short t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(unsigned int t)': takes in Python
    what 'QQmlInfo &QQmlInfo::operator<<(short t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(long t)': takes in Python what
    'QQmlInfo &QQmlInfo::operator<<(short t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(unsigned long t)': takes in Python
    what 'QQmlInfo &QQmlInfo::operator<<(short t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(qint64 t)': takes in Python what
    'QQmlInfo &QQmlInfo::operator<<(short t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(quint64 t)': takes in Python what
    'QQmlInfo &QQmlInfo::operator<<(short t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(double t)': takes in Python what
    'QQmlInfo &QQmlInfo::operator<<(float t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(const QString &t)': takes in Python
    what 'QQmlInfo &QQmlInfo::operator<<(char t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(QStringView t)': takes in Python
    what 'QQmlInfo &QQmlInfo::operator<<(char t)' takes.
  - Qt's 'QQmlInfo &QQmlInfo::operator<<(QTextStreamFunction f)': takes in
    Python what 'QQmlInfo &QQmlInfo::operator<<(const char *t)' takes.
  - Qt's 'writes the data member QQmlInfoPrivate * QQmlInfo::d': a data
    member of a type Python has no way to hand over yet.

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
  #  The data members of Qt's QQmlInfo, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlInfoPrivate * QQmlInfo::d'.
    """
    #  reads the data member QQmlInfoPrivate * QQmlInfo::d
    return self.uglySide.call('ritual_get_8QQmlInfo1d')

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
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(char t)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QQmlInfo &QQmlInfo::operator<<(char t)
    address = self.uglySide.call(
        'ritual_ZN8QQmlInfolsEc', t.encode('latin-1'),
    )
    return QQmlInfo._cuteAt(address)

  @overload(int)
  def __lshift__(self, t: int) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(short t)'.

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
    """
    #  QQmlInfo &QQmlInfo::operator<<(short t)
    address = self.uglySide.call('ritual_ZN8QQmlInfolsEs', t)
    return QQmlInfo._cuteAt(address)

  @overload(float)
  def __lshift__(self, t: float) -> Optional[QQmlInfo]:
    """
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(float t)'.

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
    #  QQmlInfo &QQmlInfo::operator<<(float t)
    address = self.uglySide.call('ritual_ZN8QQmlInfolsEf', t)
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
    Calls Qt's 'QQmlInfo &QQmlInfo::operator<<(const void *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#operator<<

    Parameters
    ----------

    t : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    Returns
    -------

    Optional[QQmlInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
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
    Notes what was given, for Qt's 'QQmlInfo::QQmlInfo(const QQmlInfo &a0)',
    which is called at the first use.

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

  @overload(int)
  @overload(NoneType)
  def __init__(self, a0: Optional[int]) -> None:
    """
    Notes what was given, for Qt's 'QQmlInfo::QQmlInfo(QQmlInfoPrivate *a0)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinfo.html#QQmlInfo

    Parameters
    ----------

    a0 : Optional[int]
      The address of a 'QQmlInfoPrivate', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  QQmlInfo::QQmlInfo(QQmlInfoPrivate *a0)
    self._noteCreation(QQmlInfo, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlInfoC1EP15QQmlInfoPrivate', a0,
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
