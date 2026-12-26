"""
QNoDebug binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qdebug.h,
#  Qt 6.12.0. Changes made here are lost, save 'maybeQuote', written by hand
#  on 2026-12-12, and 'maybeQuote', written by hand on 2026-12-22, and
#  '__lshift__', written by hand on 2026-12-26 (the ledger's P364), and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT, char
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Union

  from . import QTextStreamManipulator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextStreamManipulator = WAIT['QTextStreamManipulator']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNoDebug(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNoDebug: a plain Python object standing in front of
  one C++ QNoDebug.

  C++ hands a QNoDebug around as a copy, so every C++ QNoDebug behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QNoDebug that has a ritual and that Python can call
  so far, 8 names in all: '__lshift__', 'space', 'nospace', 'maybeSpace',
  'quote', 'noquote', 'maybeQuote', 'verbosity'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNoDebug::~QNoDebug()': the destructor: Python removes its C++
    QNoDebug by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 13 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QNoDebug is created at the first use, not by 'QNoDebug(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNoDebug back gives a copy the ritual made for
    Python, in a new cute QNoDebug.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNoDebug'

  #  Qt's '~QNoDebug()'. Naming it makes this a value class: Python owns
  #  every C++ QNoDebug behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QNoDebugD1Ev'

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

  def __copy__(self) -> QNoDebug:
    """
    Gives a new QNoDebug made by Qt's copy constructor: a C++ QNoDebug of its
    own, which Python owns, holding what this one holds.
    """
    return QNoDebug(self)

  def __deepcopy__(self, memo: dict) -> QNoDebug:
    """As '__copy__': C++ copies a QNoDebug whole."""
    return QNoDebug(self)

  @overload(QTextStreamManipulator)
  def __lshift__(self, a0: QTextStreamManipulator) -> Optional[QNoDebug]:
    """
    Calls Qt's 'QNoDebug &QNoDebug::operator<<(QTextStreamManipulator a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#operator<<

    Parameters
    ----------

    a0 : QTextStreamManipulator
      Passed on as a value: Qt reads the C++ QTextStreamManipulator, which
      stays Python's own.

    Returns
    -------

    Optional[QNoDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QNoDebug &QNoDebug::operator<<(QTextStreamManipulator a0)
    address = self.uglySide.call(
        'ritual_ZN8QNoDebuglsE22QTextStreamManipulator', self._valueOf(a0),
    )
    return QNoDebug._cuteAt(address)

  @overload(int)
  @overload(NoneType)
  def __lshift__(self, a0: Optional[int]) -> Optional[QNoDebug]:
    """
    Calls Qt's 'QNoDebug &QNoDebug::operator<<(QTextStreamFunction a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#operator<<

    Parameters
    ----------

    a0 : Optional[int]
      The address of a 'QTextStream &(*)(QTextStream &)', or a number, as C++
      takes one by its template: neither is looked at, so Qt is handed no
      address (by hand on 2026-12-26, the ledger's P364).

    Returns
    -------

    Optional[QNoDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QNoDebug &QNoDebug::operator<<(QTextStreamFunction a0)
    address = self.uglySide.call(
        'ritual_ZN8QNoDebuglsEPFR11QTextStreamS1_E', None,
    )
    return QNoDebug._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Takes anything and says nothing, by Qt's template 'QNoDebug
    &QNoDebug::operator<<(const T &)': what is written into a QDebug may be
    written into this one. Written by hand on 2026-12-26 (the ledger's P364).

    Returns
    -------

    object
      This one.
    """
    return self

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QNoDebug::QNoDebug()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#QNoDebug
    """
    #  QNoDebug::QNoDebug()
    self._noteCreation(QNoDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QNoDebugC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QNoDebug) -> None:
    """
    Calls Qt's 'QNoDebug::QNoDebug(const QNoDebug &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#QNoDebug

    Parameters
    ----------

    other : QNoDebug
      Passed on as a value: Qt reads the C++ QNoDebug, which stays Python's
      own.
    """
    #  QNoDebug::QNoDebug(const QNoDebug &other)
    self._noteCreation(QNoDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QNoDebugC1ERKS_', self._valueOf(other),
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

  def space(self) -> Optional[QNoDebug]:
    """
    Calls Qt's 'QNoDebug &QNoDebug::space()'.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#space

    Returns
    -------

    Optional[QNoDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QNoDebug &QNoDebug::space()
    address = self.uglySide.call('ritual_ZN8QNoDebug5spaceEv')
    return QNoDebug._cuteAt(address)

  def nospace(self) -> Optional[QNoDebug]:
    """
    Calls Qt's 'QNoDebug &QNoDebug::nospace()'.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#nospace

    Returns
    -------

    Optional[QNoDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QNoDebug &QNoDebug::nospace()
    address = self.uglySide.call('ritual_ZN8QNoDebug7nospaceEv')
    return QNoDebug._cuteAt(address)

  def maybeSpace(self) -> Optional[QNoDebug]:
    """
    Calls Qt's 'QNoDebug &QNoDebug::maybeSpace()'.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#maybeSpace

    Returns
    -------

    Optional[QNoDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QNoDebug &QNoDebug::maybeSpace()
    address = self.uglySide.call('ritual_ZN8QNoDebug10maybeSpaceEv')
    return QNoDebug._cuteAt(address)

  def quote(self) -> Optional[QNoDebug]:
    """
    Calls Qt's 'QNoDebug &QNoDebug::quote()'.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#quote

    Returns
    -------

    Optional[QNoDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QNoDebug &QNoDebug::quote()
    address = self.uglySide.call('ritual_ZN8QNoDebug5quoteEv')
    return QNoDebug._cuteAt(address)

  def noquote(self) -> Optional[QNoDebug]:
    """
    Calls Qt's 'QNoDebug &QNoDebug::noquote()'.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#noquote

    Returns
    -------

    Optional[QNoDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QNoDebug &QNoDebug::noquote()
    address = self.uglySide.call('ritual_ZN8QNoDebug7noquoteEv')
    return QNoDebug._cuteAt(address)

  @overload()
  @overload(char)
  def maybeQuote(
      self, a0: Union[str, int, bytes] = '"') -> Optional[QNoDebug]:
    """
    Calls Qt's 'QNoDebug &QNoDebug::maybeQuote(const char a0)'. Written by
    hand on 2026-12-12: Qt's default of 'a0', the letter '"' (qdebug.h:356),
    which ClassGenerator left out.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#maybeQuote

    Parameters
    ----------

    a0 : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError. May be left out, as in Qt: it is then '"'.

    Returns
    -------

    Optional[QNoDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QNoDebug &QNoDebug::maybeQuote(const char a0)
    address = self.uglySide.call(
        'ritual_ZN8QNoDebug10maybeQuoteEc', char.byteOf('a0', a0),
    )
    return QNoDebug._cuteAt(address)

  @overload(int)
  def verbosity(self, a0: int) -> Optional[QNoDebug]:
    """
    Calls Qt's 'QNoDebug &QNoDebug::verbosity(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qnodebug.html#verbosity

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    Returns
    -------

    Optional[QNoDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QNoDebug &QNoDebug::verbosity(int a0)
    address = self.uglySide.call('ritual_ZN8QNoDebug9verbosityEi', a0)
    return QNoDebug._cuteAt(address)
