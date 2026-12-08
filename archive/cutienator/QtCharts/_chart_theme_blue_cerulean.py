"""
ChartThemeBlueCerulean binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/chartthemebluecerulean_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means ChartThemeBlueCerulean to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import ChartTheme


class ChartThemeBlueCerulean(ChartTheme):
  """
  The cute side of Qt's ChartThemeBlueCerulean: a plain Python object
  standing in front of one C++ ChartThemeBlueCerulean.

  It is built on the cute 'ChartTheme', as Qt's ChartThemeBlueCerulean is
  built on Qt's ChartTheme, and has everything that class has.

  C++ hands a ChartThemeBlueCerulean around as a copy, so every C++
  ChartThemeBlueCerulean behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's ChartThemeBlueCerulean yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ChartThemeBlueCerulean::~ChartThemeBlueCerulean()': the destructor:
    Python removes its C++ ChartThemeBlueCerulean by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ ChartThemeBlueCerulean is created at the first use, not by
    'ChartThemeBlueCerulean(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ChartThemeBlueCerulean back gives a copy the ritual
    made for Python, in a new cute ChartThemeBlueCerulean.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ChartThemeBlueCerulean'

  #  Qt's '~ChartThemeBlueCerulean()'. Naming it makes this a value class:
  #  Python owns every C++ ChartThemeBlueCerulean behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22ChartThemeBlueCeruleanD1Ev'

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

  def __copy__(self) -> ChartThemeBlueCerulean:
    """
    Gives a new ChartThemeBlueCerulean made by Qt's copy constructor: a C++
    ChartThemeBlueCerulean of its own, which Python owns, holding what this
    one holds.
    """
    return ChartThemeBlueCerulean(self)

  def __deepcopy__(self, memo: dict) -> ChartThemeBlueCerulean:
    """As '__copy__': C++ copies a ChartThemeBlueCerulean whole."""
    return ChartThemeBlueCerulean(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ChartThemeBlueCerulean::ChartThemeBlueCerulean()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/chartthemebluecerulean.html#ChartThemeBlueCerulean
    """
    #  ChartThemeBlueCerulean::ChartThemeBlueCerulean()
    self._noteCreation(ChartThemeBlueCerulean, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN22ChartThemeBlueCeruleanC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ChartThemeBlueCerulean) -> None:
    """
    Notes what was given, for Qt's
    'ChartThemeBlueCerulean::ChartThemeBlueCerulean(const
    ChartThemeBlueCerulean &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/chartthemebluecerulean.html#ChartThemeBlueCerulean

    Parameters
    ----------

    other : ChartThemeBlueCerulean
      Passed on as a value: Qt reads the C++ ChartThemeBlueCerulean, which
      stays Python's own.
    """
    #  ChartThemeBlueCerulean::ChartThemeBlueCerulean(const
    #      ChartThemeBlueCerulean &other)
    self._noteCreation(ChartThemeBlueCerulean, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN22ChartThemeBlueCeruleanC1ERKS_',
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
