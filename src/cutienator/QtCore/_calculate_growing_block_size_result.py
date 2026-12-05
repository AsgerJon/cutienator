"""
CalculateGrowingBlockSizeResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtools_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means CalculateGrowingBlockSizeResult to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class CalculateGrowingBlockSizeResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CalculateGrowingBlockSizeResult: a plain Python
  object standing in front of one C++ CalculateGrowingBlockSizeResult.

  C++ hands a CalculateGrowingBlockSizeResult around as a copy, so every C++
  CalculateGrowingBlockSizeResult behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's CalculateGrowingBlockSizeResult yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  CalculateGrowingBlockSizeResult that Python can read are attributes, 2 in
  all: 'size', 'elementCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'CalculateGrowingBlockSizeResult::~CalculateGrowingBlockSizeResult()':
    the destructor: Python removes its C++ CalculateGrowingBlockSizeResult by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ CalculateGrowingBlockSizeResult is created at the first use, not
    by 'CalculateGrowingBlockSizeResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a CalculateGrowingBlockSizeResult back gives a copy the
    ritual made for Python, in a new cute CalculateGrowingBlockSizeResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CalculateGrowingBlockSizeResult'

  #  Qt's '~CalculateGrowingBlockSizeResult()'. Naming it makes this a value
  #  class: Python owns every C++ CalculateGrowingBlockSizeResult behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31CalculateGrowingBlockSizeResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CalculateGrowingBlockSizeResult, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  size = Field()
  elementCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype CalculateGrowingBlockSizeResult::size'.
    """
    #  reads the data member qsizetype CalculateGrowingBlockSizeResult::size
    return self.uglySide.call(
        'ritual_get_31CalculateGrowingBlockSizeResult4size',
    )

  @elementCount.GET
  def _getElementCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    CalculateGrowingBlockSizeResult::elementCount'.
    """
    #  reads the data member qsizetype
    #      CalculateGrowingBlockSizeResult::elementCount
    return self.uglySide.call(
        'ritual_get_31CalculateGrowingBlockSizeResult12elementCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    CalculateGrowingBlockSizeResult::size'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member qsizetype CalculateGrowingBlockSizeResult::size
    self.uglySide.call(
        'ritual_set_31CalculateGrowingBlockSizeResult4size', value,
    )

  @elementCount.SET
  def _setElementCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    CalculateGrowingBlockSizeResult::elementCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('elementCount', value, int)
    #  writes the data member qsizetype
    #      CalculateGrowingBlockSizeResult::elementCount
    self.uglySide.call(
        'ritual_set_31CalculateGrowingBlockSizeResult12elementCount', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CalculateGrowingBlockSizeResult:
    """
    Gives a new CalculateGrowingBlockSizeResult made by Qt's copy
    constructor: a C++ CalculateGrowingBlockSizeResult of its own, which
    Python owns, holding what this one holds.
    """
    return CalculateGrowingBlockSizeResult(self)

  def __deepcopy__(self, memo: dict) -> CalculateGrowingBlockSizeResult:
    """As '__copy__': C++ copies a CalculateGrowingBlockSizeResult whole."""
    return CalculateGrowingBlockSizeResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'CalculateGrowingBlockSizeResult::CalculateGrowingBlockSizeResult()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/calculategrowingblocksizeresult.html
    """
    #  CalculateGrowingBlockSizeResult::CalculateGrowingBlockSizeResult()
    self._noteCreation(
        CalculateGrowingBlockSizeResult, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN31CalculateGrowingBlockSizeResultC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: CalculateGrowingBlockSizeResult) -> None:
    """
    Notes what was given, for Qt's
    'CalculateGrowingBlockSizeResult::CalculateGrowingBlockSizeResult(const
    CalculateGrowingBlockSizeResult &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/calculategrowingblocksizeresult.html

    Parameters
    ----------

    other : CalculateGrowingBlockSizeResult
      Passed on as a value: Qt reads the C++ CalculateGrowingBlockSizeResult,
      which stays Python's own.
    """
    #  CalculateGrowingBlockSizeResult::CalculateGrowingBlockSizeResult(const
    #      CalculateGrowingBlockSizeResult &other)
    self._noteCreation(
        CalculateGrowingBlockSizeResult, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN31CalculateGrowingBlockSizeResultC1ERKS_',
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
