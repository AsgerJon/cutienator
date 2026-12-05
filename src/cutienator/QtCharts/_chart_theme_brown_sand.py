"""
ChartThemeBrownSand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/chartthemebrownsand_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means ChartThemeBrownSand to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import ChartTheme


class ChartThemeBrownSand(ChartTheme):
  """
  The cute side of Qt's ChartThemeBrownSand: a plain Python object standing
  in front of one C++ ChartThemeBrownSand.

  It is built on the cute 'ChartTheme', as Qt's ChartThemeBrownSand is built
  on Qt's ChartTheme, and has everything that class has.

  C++ hands a ChartThemeBrownSand around as a copy, so every C++
  ChartThemeBrownSand behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's ChartThemeBrownSand yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ChartThemeBrownSand::~ChartThemeBrownSand()': the destructor:
    Python removes its C++ ChartThemeBrownSand by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ ChartThemeBrownSand is created at the first use, not by
    'ChartThemeBrownSand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ChartThemeBrownSand back gives a copy the ritual made
    for Python, in a new cute ChartThemeBrownSand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ChartThemeBrownSand'

  #  Qt's '~ChartThemeBrownSand()'. Naming it makes this a value class:
  #  Python owns every C++ ChartThemeBrownSand behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19ChartThemeBrownSandD1Ev'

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

  def __copy__(self) -> ChartThemeBrownSand:
    """
    Gives a new ChartThemeBrownSand made by Qt's copy constructor: a C++
    ChartThemeBrownSand of its own, which Python owns, holding what this one
    holds.
    """
    return ChartThemeBrownSand(self)

  def __deepcopy__(self, memo: dict) -> ChartThemeBrownSand:
    """As '__copy__': C++ copies a ChartThemeBrownSand whole."""
    return ChartThemeBrownSand(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ChartThemeBrownSand::ChartThemeBrownSand()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/chartthemebrownsand.html#ChartThemeBrownSand
    """
    #  ChartThemeBrownSand::ChartThemeBrownSand()
    self._noteCreation(ChartThemeBrownSand, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN19ChartThemeBrownSandC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ChartThemeBrownSand) -> None:
    """
    Notes what was given, for Qt's
    'ChartThemeBrownSand::ChartThemeBrownSand(const ChartThemeBrownSand
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/chartthemebrownsand.html#ChartThemeBrownSand

    Parameters
    ----------

    other : ChartThemeBrownSand
      Passed on as a value: Qt reads the C++ ChartThemeBrownSand, which stays
      Python's own.
    """
    #  ChartThemeBrownSand::ChartThemeBrownSand(const ChartThemeBrownSand
    #      &other)
    self._noteCreation(ChartThemeBrownSand, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN19ChartThemeBrownSandC1ERKS_',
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
