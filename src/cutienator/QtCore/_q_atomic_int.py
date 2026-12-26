"""
QAtomicInt binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qatomic.h, Qt 6.12.0. Changes made here are lost, save '_ask',
#  '__eq__', 'loadRelaxed', '__doc__', written by hand on 2026-12-26 (the
#  ledger's P325), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class QAtomicInt(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAtomicInt: a plain Python object standing in front
  of one C++ QAtomicInt.

  C++ hands a QAtomicInt around as a copy, so every C++ QAtomicInt behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QAtomicInt, by hand: 'loadRelaxed', 'storeRelaxed',
  'ref', 'deref', 'testAndSetOrdered', 'fetchAndAddOrdered' and their like.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAtomicInt::~QAtomicInt()': the destructor: Python removes its C++
    QAtomicInt by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QAtomicInt is created by 'QAtomicInt(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAtomicInt back gives a copy the ritual made for
    Python, in a new cute QAtomicInt.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAtomicInt'

  #  What C++ makes a QAtomicInt of, unasked, where a QAtomicInt is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QAtomicInt is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QAtomicInt()'. Naming it makes this a value class: Python owns
  #  every C++ QAtomicInt behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QAtomicIntD1Ev'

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

  def __copy__(self) -> QAtomicInt:
    """
    Gives a new QAtomicInt made by Qt's copy constructor: a C++ QAtomicInt of
    its own, which Python owns, holding what this one holds.
    """
    return QAtomicInt(self)

  def __deepcopy__(self, memo: dict) -> QAtomicInt:
    """As '__copy__': C++ copies a QAtomicInt whole."""
    return QAtomicInt(self)

  #  What C++ has for a QAtomicInt stands in its class template,
  #  'QAtomicInteger<int>', which no class file is of. By hand on 2026-12-26
  #  (the ledger's P325), all of it. Qt has each in four orders of memory,
  #  'Relaxed', 'Acquire', 'Release' and 'Ordered': Python asks for the
  #  strictest, which does for all.

  def _ask(self, what: int, one: int = 0, other: int = 0) -> int:
    """Calls the ritual, which knows each function by a number."""
    return self.uglySide.call('ritual_cute_atomic_int', what, one, other)

  def loadRelaxed(self) -> int:
    """The number it holds."""
    return self._ask(0)

  def loadAcquire(self) -> int:
    """The number it holds."""
    return self._ask(0)

  def storeRelaxed(self, newValue: int) -> None:
    """Holds another number."""
    self._ask(1, newValue)

  def storeRelease(self, newValue: int) -> None:
    """Holds another number."""
    self._ask(1, newValue)

  def ref(self) -> bool:
    """One more; says whether it is another than 0 now."""
    return self._ask(2) != 0

  def deref(self) -> bool:
    """One less; says whether it is another than 0 now."""
    return self._ask(3) != 0

  def testAndSetRelaxed(self, expectedValue: int, newValue: int) -> bool:
    """Holds the new number if it held the one expected; says whether."""
    return self._ask(4, expectedValue, newValue) != 0

  def testAndSetAcquire(self, expectedValue: int, newValue: int) -> bool:
    """Holds the new number if it held the one expected; says whether."""
    return self._ask(4, expectedValue, newValue) != 0

  def testAndSetRelease(self, expectedValue: int, newValue: int) -> bool:
    """Holds the new number if it held the one expected; says whether."""
    return self._ask(4, expectedValue, newValue) != 0

  def testAndSetOrdered(self, expectedValue: int, newValue: int) -> bool:
    """Holds the new number if it held the one expected; says whether."""
    return self._ask(4, expectedValue, newValue) != 0

  def fetchAndStoreRelaxed(self, value: int) -> int:
    """Holds another number; gives the one before."""
    return self._ask(5, value)

  def fetchAndStoreAcquire(self, value: int) -> int:
    """Holds another number; gives the one before."""
    return self._ask(5, value)

  def fetchAndStoreRelease(self, value: int) -> int:
    """Holds another number; gives the one before."""
    return self._ask(5, value)

  def fetchAndStoreOrdered(self, value: int) -> int:
    """Holds another number; gives the one before."""
    return self._ask(5, value)

  def fetchAndAddRelaxed(self, value: int) -> int:
    """Adds to it; gives the number before."""
    return self._ask(6, value)

  def fetchAndAddAcquire(self, value: int) -> int:
    """Adds to it; gives the number before."""
    return self._ask(6, value)

  def fetchAndAddRelease(self, value: int) -> int:
    """Adds to it; gives the number before."""
    return self._ask(6, value)

  def fetchAndAddOrdered(self, value: int) -> int:
    """Adds to it; gives the number before."""
    return self._ask(6, value)

  def fetchAndSubRelaxed(self, value: int) -> int:
    """Takes away from it; gives the number before."""
    return self._ask(7, value)

  def fetchAndSubAcquire(self, value: int) -> int:
    """Takes away from it; gives the number before."""
    return self._ask(7, value)

  def fetchAndSubRelease(self, value: int) -> int:
    """Takes away from it; gives the number before."""
    return self._ask(7, value)

  def fetchAndSubOrdered(self, value: int) -> int:
    """Takes away from it; gives the number before."""
    return self._ask(7, value)

  def fetchAndAndRelaxed(self, value: int) -> int:
    """Joins it with '&'; gives the number before."""
    return self._ask(8, value)

  def fetchAndAndAcquire(self, value: int) -> int:
    """Joins it with '&'; gives the number before."""
    return self._ask(8, value)

  def fetchAndAndRelease(self, value: int) -> int:
    """Joins it with '&'; gives the number before."""
    return self._ask(8, value)

  def fetchAndAndOrdered(self, value: int) -> int:
    """Joins it with '&'; gives the number before."""
    return self._ask(8, value)

  def fetchAndOrRelaxed(self, value: int) -> int:
    """Joins it with '|'; gives the number before."""
    return self._ask(9, value)

  def fetchAndOrAcquire(self, value: int) -> int:
    """Joins it with '|'; gives the number before."""
    return self._ask(9, value)

  def fetchAndOrRelease(self, value: int) -> int:
    """Joins it with '|'; gives the number before."""
    return self._ask(9, value)

  def fetchAndOrOrdered(self, value: int) -> int:
    """Joins it with '|'; gives the number before."""
    return self._ask(9, value)

  def fetchAndXorRelaxed(self, value: int) -> int:
    """Joins it with '^'; gives the number before."""
    return self._ask(10, value)

  def fetchAndXorAcquire(self, value: int) -> int:
    """Joins it with '^'; gives the number before."""
    return self._ask(10, value)

  def fetchAndXorRelease(self, value: int) -> int:
    """Joins it with '^'; gives the number before."""
    return self._ask(10, value)

  def fetchAndXorOrdered(self, value: int) -> int:
    """Joins it with '^'; gives the number before."""
    return self._ask(10, value)

  @staticmethod
  def isReferenceCountingNative() -> bool:
    """Whether the machine does this in one step."""
    return QAtomicInt()._ask(11) != 0

  @staticmethod
  def isReferenceCountingWaitFree() -> bool:
    """Whether no thread waits for another in this."""
    return QAtomicInt()._ask(12) != 0

  @staticmethod
  def isTestAndSetNative() -> bool:
    """Whether the machine does this in one step."""
    return QAtomicInt()._ask(13) != 0

  @staticmethod
  def isTestAndSetWaitFree() -> bool:
    """Whether no thread waits for another in this."""
    return QAtomicInt()._ask(14) != 0

  @staticmethod
  def isFetchAndStoreNative() -> bool:
    """Whether the machine does this in one step."""
    return QAtomicInt()._ask(15) != 0

  @staticmethod
  def isFetchAndStoreWaitFree() -> bool:
    """Whether no thread waits for another in this."""
    return QAtomicInt()._ask(16) != 0

  @staticmethod
  def isFetchAndAddNative() -> bool:
    """Whether the machine does this in one step."""
    return QAtomicInt()._ask(17) != 0

  @staticmethod
  def isFetchAndAddWaitFree() -> bool:
    """Whether no thread waits for another in this."""
    return QAtomicInt()._ask(18) != 0

  def __int__(self) -> int:
    """The number it holds: C++ takes one wherever an int is taken."""
    return self._ask(0)

  def __index__(self) -> int:
    """As '__int__', wherever Python takes a whole number."""
    return self._ask(0)

  def __bool__(self) -> bool:
    """Whether it holds another number than 0, as in C++."""
    return self._ask(0) != 0

  def __eq__(self, other: object) -> Any:
    """Compares the numbers, as C++ does with one of these on either side. By
    hand on 2026-12-26 (the ledger's P325)."""
    if isinstance(other, (int, QAtomicInt)) and not isinstance(other, bool):
      return int(self) == int(other)
    return NotImplemented

  def __ne__(self, other: object) -> Any:
    """As '__eq__', the other way round."""
    if isinstance(other, (int, QAtomicInt)) and not isinstance(other, bool):
      return int(self) != int(other)
    return NotImplemented

  def __iadd__(self, value: int) -> QAtomicInt:
    """'+=' of C++, in one step."""
    self._ask(6, value)
    return self

  def __isub__(self, value: int) -> QAtomicInt:
    """'-=' of C++, in one step."""
    self._ask(7, value)
    return self

  def __iand__(self, value: int) -> QAtomicInt:
    """'&=' of C++, in one step."""
    self._ask(8, value)
    return self

  def __ior__(self, value: int) -> QAtomicInt:
    """'|=' of C++, in one step."""
    self._ask(9, value)
    return self

  def __ixor__(self, value: int) -> QAtomicInt:
    """'^=' of C++, in one step."""
    self._ask(10, value)
    return self

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, value: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QAtomicInt::QAtomicInt(int value)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qatomicint.html#QAtomicInt

    Parameters
    ----------

    value : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QAtomicInt::QAtomicInt(int value)
    self._noteCreation(QAtomicInt, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QAtomicIntC1Ei', value,
    ))

  @overload(THIS)
  def __init__(self, other: QAtomicInt) -> None:
    """
    Calls Qt's 'QAtomicInt::QAtomicInt(const QAtomicInt &other)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qatomicint.html#QAtomicInt

    Parameters
    ----------

    other : QAtomicInt
      Passed on as a value: Qt reads the C++ QAtomicInt, which stays Python's
      own.
    """
    #  QAtomicInt::QAtomicInt(const QAtomicInt &other)
    self._noteCreation(QAtomicInt, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QAtomicIntC1ERKS_', self._valueOf(other),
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
