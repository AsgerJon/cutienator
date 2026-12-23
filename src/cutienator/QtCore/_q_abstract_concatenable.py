"""
QAbstractConcatenable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringbuilder.h, Qt 6.12.0. Changes made here are lost, save
#  'convertFromAscii', 'convertFromUtf8', written by hand on 2026-12-06, and
#  'appendLatin1To', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QChar, QLatin1String
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']
  QLatin1String = WAIT['QLatin1String']


class QAbstractConcatenable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractConcatenable: a plain Python object standing
  in front of one C++ QAbstractConcatenable.

  C++ hands a QAbstractConcatenable around as a copy, so every C++
  QAbstractConcatenable behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QAbstractConcatenable that has a ritual and that
  Python can call so far, 3 names in all: 'convertFromUtf8',
  'convertFromAscii', 'appendLatin1To'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractConcatenable::~QAbstractConcatenable()': the destructor:
    Python removes its C++ QAbstractConcatenable by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QAbstractConcatenable is created at the first use, not by
    'QAbstractConcatenable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAbstractConcatenable back gives a copy the ritual
    made for Python, in a new cute QAbstractConcatenable.
  - Qt's functions taking a reference to a pointer, 'convertFromAscii' and
    'convertFromUtf8', are written by hand, on the rituals of 2026-11-25:
    the pointer Qt moves on is a QChar, and the place Qt leaves it at is
    given back, as 'out = QAbstractConcatenable.convertFromAscii("a",
    out)'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QLatin1String, QChar)
  def appendLatin1To(in_: QLatin1String, out: QChar) -> None:
    """
    Calls Qt's 'void QAbstractConcatenable::appendLatin1To(QLatin1StringView
    in, QChar *out)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractconcatenable.html#appendLatin1To

    Parameters
    ----------

    in_ : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    out : QChar
      Where the first letter goes, as one in the letters of a QString that
      'QString.data' gives. As in C++, there has to be room there for all of
      them.

    Raises
    ------

    ValueError
      'out' is a QChar the program made, which has room for one letter, and
      there are more.
    """
    #  void QAbstractConcatenable::appendLatin1To(QLatin1StringView in, QChar
    #      *out)
    #  By hand on 2026-12-23 (the ledger's P247): a look for the room.
    from . import QChar as Letter
    room = Letter._roomAt(out, in_.size())
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN21QAbstractConcatenable14appendLatin1ToE13QLatin1StringP5'
        'QChar',
        CuteMixin._valueOf(in_), room,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractConcatenable'

  #  Qt's '~QAbstractConcatenable()'. Naming it makes this a value class:
  #  Python owns every C++ QAbstractConcatenable behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QAbstractConcatenableD1Ev'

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

  def __copy__(self) -> QAbstractConcatenable:
    """
    Gives a new QAbstractConcatenable made by Qt's copy constructor: a C++
    QAbstractConcatenable of its own, which Python owns, holding what this
    one holds.
    """
    return QAbstractConcatenable(self)

  def __deepcopy__(self, memo: dict) -> QAbstractConcatenable:
    """As '__copy__': C++ copies a QAbstractConcatenable whole."""
    return QAbstractConcatenable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractConcatenable::QAbstractConcatenable()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractconcatenable.html#QAbstractConcatenable
    """
    #  QAbstractConcatenable::QAbstractConcatenable()
    self._noteCreation(QAbstractConcatenable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QAbstractConcatenableC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAbstractConcatenable) -> None:
    """
    Calls Qt's 'QAbstractConcatenable::QAbstractConcatenable(const
    QAbstractConcatenable &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractconcatenable.html#QAbstractConcatenable

    Parameters
    ----------

    other : QAbstractConcatenable
      Passed on as a value: Qt reads the C++ QAbstractConcatenable, which
      stays Python's own.
    """
    #  QAbstractConcatenable::QAbstractConcatenable(const
    #      QAbstractConcatenable &other)
    self._noteCreation(QAbstractConcatenable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QAbstractConcatenableC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  @overload(str, QChar)
  def convertFromAscii(a: str, out: QChar) -> Optional[QChar]:
    """
    Writes one letter at 'out' and gives the place after it, as Qt's
    'void QAbstractConcatenable::convertFromAscii(char a, QChar *&out)'
    writes it and moves 'out' on: 'out =
    QAbstractConcatenable.convertFromAscii("a", out)'. Written by hand,
    on the ritual of 2026-11-25.

    'out' is the QChar where the letter goes, as one in the letters of a
    QString that 'QString.data' gives; Qt writes over it, as in C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractconcatenable.html#convertFromAscii

    Parameters
    ----------

    a : str
      The letter, C++'s 'char': one letter up to U+00FF, written as Qt's
      QLatin1Char of it.

    out : QChar
      Where the letter goes. Qt reads and writes the pointer: C++'s
      nullptr is refused, as Qt writes there at once.

    Returns
    -------

    Optional[QChar]
      The QChar right after the one written, where Qt left 'out': a cute
      object standing for that place, which Python does not own. None where
      'out' is a QChar the program made: nothing lies after it.

    Raises
    ------

    ValueError
      'a' is not one letter, or a letter beyond U+00FF, which is no
      'char'. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    if len(a) != 1 or ord(a) > 0xff:
      infoSpec = """Qt's 'QAbstractConcatenable::convertFromAscii' takes
      one 'char', and a str stands for one only where it is one letter up
      to U+00FF: %r is none."""
      raise ValueError(' '.join((infoSpec % a).split()))
    #  Qt's reference to a pointer is the address of a pointer Python
    #  holds for the call, and reads afterwards. The QChar stays where
    #  it is, and whose it is.
    cell = ctypes.c_void_p(CuteMixin._valueOf(out, 'QChar'))
    #  static void QAbstractConcatenable::convertFromAscii(char a, QChar
    #      *&out)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN21QAbstractConcatenable16convertFromAsciiEcRP5QChar',
        a.encode('latin-1'), ctypes.addressof(cell),
    )
    from . import QChar as Letter
    if out.uglySide.isOwned():
      return None
    return Letter._cuteAt(cell.value)

  @staticmethod
  @overload(WAIT['QByteArrayView'], QChar)
  @overload(bytes, QChar)
  @overload(bytearray, QChar)
  def convertFromUtf8(in_: object, out: QChar) -> Optional[QChar]:
    """
    Writes the text of UTF-8 bytes at 'out', letter after letter, and
    gives the place after the last, as Qt's 'void
    QAbstractConcatenable::convertFromUtf8(QByteArrayView in, QChar
    *&out)' writes it and moves 'out' on: 'out =
    QAbstractConcatenable.convertFromUtf8(b"caf\\xc3\\xa9", out)'.
    Written by hand, on the ritual of 2026-11-25.

    'out' is the QChar where the first letter goes, as one in the letters
    of a QString that 'QString.data' gives. As in C++, there has to be
    room there for as many letters as 'in_' has bytes, which is the most
    Qt can write: Python cannot know how much room there is. A byte that
    is no UTF-8 is written as U+FFFD, as Qt does.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractconcatenable.html#convertFromUtf8

    Parameters
    ----------

    in_ : object
      The bytes: a QByteArrayView, or bytes or a bytearray, of which a
      QByteArrayView is made for the call (QByteArrayView.fromArray).

    out : QChar
      Where the first letter goes. Qt reads and writes the pointer:
      C++'s nullptr is refused, as Qt writes there.

    Returns
    -------

    Optional[QChar]
      The QChar right after the last one written, where Qt left 'out': a
      cute object standing for that place, which Python does not own. The
      one given, where 'in_' is empty. None where 'out' is a QChar the
      program made: nothing lies after it.

    Raises
    ------

    ValueError
      'out' is a QChar the program made, which has room for one letter, and
      there are more bytes.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from . import QByteArrayView, QChar as Letter
    if not isinstance(in_, QByteArrayView):
      #  The view reads the bytes where they are, and keeps them.
      in_ = QByteArrayView.fromArray(in_)
    #  Qt's reference to a pointer is the address of a pointer Python
    #  holds for the call, and reads afterwards.
    cell = ctypes.c_void_p(Letter._roomAt(out, in_.size()))
    #  static void QAbstractConcatenable::convertFromUtf8(QByteArrayView
    #      in, QChar *&out)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN21QAbstractConcatenable15convertFromUtf8E14QByteArrayVi'
        'ewRP5QChar',
        CuteMixin._valueOf(in_), ctypes.addressof(cell),
    )
    if out.uglySide.isOwned():
      return None if in_.size() else out
    return Letter._cuteAt(cell.value)

  @staticmethod
  @overload(str, QChar)
  def convertFromUtf8(in_: str, out: QChar) -> Never:
    """
    Refuses a str: Qt's 'QAbstractConcatenable::convertFromUtf8' takes
    bytes of UTF-8, and a str is text already. Written by hand, as a
    signature of its own: left to itself, worktoy hands a str on as its
    bytes in UTF-8.

    Raises
    ------

    TypeError
      Always. Nothing reaches C++.
    """
    infoSpec = """Qt's 'QAbstractConcatenable::convertFromUtf8' takes bytes
    of UTF-8, a QByteArrayView, bytes or a bytearray, not a str, which is
    text already."""
    raise TypeError(' '.join(infoSpec.split()))
