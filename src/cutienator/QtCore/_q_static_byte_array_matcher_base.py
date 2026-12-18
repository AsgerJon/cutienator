"""
QStaticByteArrayMatcherBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbytearraymatcher.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', 'indexOfIn', written by hand on 2026-12-18 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStaticByteArrayMatcherBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStaticByteArrayMatcherBase: a plain Python object
  standing in front of one C++ QStaticByteArrayMatcherBase.

  C++ hands a QStaticByteArrayMatcherBase around as a copy, so every C++
  QStaticByteArrayMatcherBase behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QStaticByteArrayMatcherBase that has a ritual and
  that Python can call so far, 1 name in all: 'indexOfIn'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStaticByteArrayMatcherBase::~QStaticByteArrayMatcherBase()': the
    destructor: Python removes its C++ QStaticByteArrayMatcherBase by it, and
    has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QStaticByteArrayMatcherBase is created by
    'QStaticByteArrayMatcherBase(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStaticByteArrayMatcherBase back gives a copy the
    ritual made for Python, in a new cute QStaticByteArrayMatcherBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStaticByteArrayMatcherBase'

  #  Qt's '~QStaticByteArrayMatcherBase()'. Naming it makes this a value
  #  class: Python owns every C++ QStaticByteArrayMatcherBase behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QStaticByteArrayMatcherBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, int, str, int, int)
  @overload(str, int, NoneType, int, int)
  @overload(NoneType, int, str, int, int)
  @overload(NoneType, int, NoneType, int, int)
  def indexOfIn(
      self,
      needle: Optional[str],
      nlen: int,
      haystack: Optional[str],
      hlen: int,
      from_: int,
  ) -> int:
    """
    Calls Qt's 'qsizetype QStaticByteArrayMatcherBase::indexOfIn(const char
    *needle, size_t nlen, const char *haystack, qsizetype hlen, qsizetype
    from) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstaticbytearraymatcherbase.html#indexOfIn

    Parameters
    ----------

    needle : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    nlen : int
      Passed on as it is.

    haystack : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    hlen : int
      Passed on as it is.

    from_ : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'nlen' or 'hlen' is more than the bytes of its text, or a text is None
      with its length above 0: Qt reads so many bytes there.
    """
    #  qsizetype QStaticByteArrayMatcherBase::indexOfIn(const char *needle,
    #      size_t nlen, const char *haystack, qsizetype hlen, qsizetype from)
    #      const
    self._memoryHolds(
        (None, self._bytesOf(needle)), nlen, 1,
        'QStaticByteArrayMatcherBase::indexOfIn')
    self._memoryHolds(
        (None, self._bytesOf(haystack)), hlen, 1,
        'QStaticByteArrayMatcherBase::indexOfIn')
    return self.uglySide.call(
        'ritual_ZNK27QStaticByteArrayMatcherBase9indexOfInEPKcmS1_xx',
        self._bytesOf(needle), nlen, self._bytesOf(haystack), hlen, from_,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStaticByteArrayMatcherBase:
    """
    Gives a new QStaticByteArrayMatcherBase made by Qt's copy constructor: a
    C++ QStaticByteArrayMatcherBase of its own, which Python owns, holding
    what this one holds.
    """
    return QStaticByteArrayMatcherBase(self)

  def __deepcopy__(self, memo: dict) -> QStaticByteArrayMatcherBase:
    """As '__copy__': C++ copies a QStaticByteArrayMatcherBase whole."""
    return QStaticByteArrayMatcherBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, int)
  @overload(NoneType, int)
  def __init__(self, pattern: Optional[str], n: int) -> None:
    """
    Notes what was given, for Qt's
    'QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase(const char
    *pattern, size_t n)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstaticbytearraymatcherbase.html

    Parameters
    ----------

    pattern : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    n : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'n' is more than the bytes of 'pattern', or 'pattern' is None with 'n'
      above 0: Qt reads so many bytes there.
    """
    #  QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase(const char
    #      *pattern, size_t n)
    self._memoryHolds(
        (None, self._bytesOf(pattern)), n, 1,
        'QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase')
    self._noteCreation(QStaticByteArrayMatcherBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QStaticByteArrayMatcherBaseC1EPKcm',
        self._bytesOf(pattern), n,
    ))

  @overload(THIS)
  def __init__(self, other: QStaticByteArrayMatcherBase) -> None:
    """
    Calls Qt's
    'QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase(const
    QStaticByteArrayMatcherBase &other)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstaticbytearraymatcherbase.html

    Parameters
    ----------

    other : QStaticByteArrayMatcherBase
      Passed on as a value: Qt reads the C++ QStaticByteArrayMatcherBase,
      which stays Python's own.
    """
    #  QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase(const
    #      QStaticByteArrayMatcherBase &other)
    self._noteCreation(QStaticByteArrayMatcherBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QStaticByteArrayMatcherBaseC1ERKS_',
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
