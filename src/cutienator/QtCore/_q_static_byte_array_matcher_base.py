"""
QStaticByteArrayMatcherBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbytearraymatcher.h, Qt 6.12.0. Changes made here are lost.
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
  that Python can call so far, 2 names in all: 'indexOfIn', 'generate'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStaticByteArrayMatcherBase::~QStaticByteArrayMatcherBase()': the
    destructor: Python removes its C++ QStaticByteArrayMatcherBase by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QStaticByteArrayMatcherBase is created at the first use, not by
    'QStaticByteArrayMatcherBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStaticByteArrayMatcherBase back gives a copy the
    ritual made for Python, in a new cute QStaticByteArrayMatcherBase.
  """

  #  The classes Qt writes inside QStaticByteArrayMatcherBase, each a class
  #  in here as in C++.

  class Skiptable(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStaticByteArrayMatcherBase::Skiptable: a plain
    Python object standing in front of one C++
    QStaticByteArrayMatcherBase::Skiptable.

    C++ hands a QStaticByteArrayMatcherBase::Skiptable around as a copy, so
    every C++ QStaticByteArrayMatcherBase::Skiptable behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QStaticByteArrayMatcherBase::Skiptable yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QStaticByteArrayMatcherBase::Skiptable::~Skiptable()': the
      destructor: Python removes its C++
      QStaticByteArrayMatcherBase::Skiptable by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QStaticByteArrayMatcherBase::Skiptable is created at the first
      use, not by 'QStaticByteArrayMatcherBase::Skiptable(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QStaticByteArrayMatcherBase::Skiptable back gives a
      copy the ritual made for Python, in a new cute
      QStaticByteArrayMatcherBase::Skiptable.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStaticByteArrayMatcherBase::Skiptable'

    #  Qt's '~QStaticByteArrayMatcherBase::Skiptable()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QStaticByteArrayMatcherBase::Skiptable behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QStaticByteArrayMatcherBase9SkiptableD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Skiptable:
      """
      Gives a new QStaticByteArrayMatcherBase::Skiptable made by Qt's copy
      constructor: a C++ QStaticByteArrayMatcherBase::Skiptable of its own,
      which Python owns, holding what this one holds.
      """
      return QStaticByteArrayMatcherBase.Skiptable(self)

    def __deepcopy__(self, memo: dict) -> Skiptable:
      """As '__copy__': C++ copies a QStaticByteArrayMatcherBase::Skiptable whole."""
      return QStaticByteArrayMatcherBase.Skiptable(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QStaticByteArrayMatcherBase::Skiptable::Skiptable()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstaticbytearraymatcherbase-skiptable.html
      """
      #  QStaticByteArrayMatcherBase::Skiptable::Skiptable()
      self._noteCreation(
          QStaticByteArrayMatcherBase.Skiptable, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN27QStaticByteArrayMatcherBase9SkiptableC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QStaticByteArrayMatcherBase.Skiptable) -> None:
      """
      Notes what was given, for Qt's
      'QStaticByteArrayMatcherBase::Skiptable::Skiptable(const
      QStaticByteArrayMatcherBase::Skiptable &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstaticbytearraymatcherbase-skiptable.html

      Parameters
      ----------

      other : QStaticByteArrayMatcherBase.Skiptable
        Passed on as a value: Qt reads the C++
        QStaticByteArrayMatcherBase::Skiptable, which stays Python's own.
      """
      #  QStaticByteArrayMatcherBase::Skiptable::Skiptable(const
      #      QStaticByteArrayMatcherBase::Skiptable &other)
      self._noteCreation(
          QStaticByteArrayMatcherBase.Skiptable, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN27QStaticByteArrayMatcherBase9SkiptableC1ERKS0_',
              self._valueOf(other),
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str, int)
  @overload(NoneType, int)
  def generate(pattern: Optional[str], n: int) -> Skiptable:
    """
    Calls Qt's 'Skiptable QStaticByteArrayMatcherBase::generate(const char
    *pattern, size_t n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstaticbytearraymatcherbase.html#generate

    Parameters
    ----------

    pattern : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    n : int
      Passed on as it is.

    Returns
    -------

    Skiptable
      A new cute QStaticByteArrayMatcherBase::Skiptable around the copy Qt
      gave back. Python owns it.
    """
    #  Skiptable QStaticByteArrayMatcherBase::generate(const char *pattern,
    #      size_t n)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN27QStaticByteArrayMatcherBase8generateEPKcm',
        CuteMixin._bytesOf(pattern), n,
    )
    return QStaticByteArrayMatcherBase.Skiptable._cuteOwning(address)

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
    """
    #  qsizetype QStaticByteArrayMatcherBase::indexOfIn(const char *needle,
    #      size_t nlen, const char *haystack, qsizetype hlen, qsizetype from)
    #      const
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
    """
    #  QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase(const char
    #      *pattern, size_t n)
    self._noteCreation(QStaticByteArrayMatcherBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QStaticByteArrayMatcherBaseC1EPKcm',
        self._bytesOf(pattern), n,
    ))

  @overload(THIS)
  def __init__(self, other: QStaticByteArrayMatcherBase) -> None:
    """
    Notes what was given, for Qt's
    'QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase(const
    QStaticByteArrayMatcherBase &other)', which is called at the first use.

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
