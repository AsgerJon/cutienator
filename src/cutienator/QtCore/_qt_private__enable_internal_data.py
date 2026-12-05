"""
QtPrivate::EnableInternalData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsharedpointer_impl.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class EnableInternalData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::EnableInternalData: a plain Python object
  standing in front of one C++ QtPrivate::EnableInternalData.

  C++ hands a QtPrivate::EnableInternalData around as a copy, so every C++
  QtPrivate::EnableInternalData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtPrivate::EnableInternalData yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::EnableInternalData::~EnableInternalData()': the
    destructor: Python removes its C++ QtPrivate::EnableInternalData by it,
    and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QtPrivate::EnableInternalData is created at the first use, not by
    'QtPrivate::EnableInternalData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::EnableInternalData back gives a copy the
    ritual made for Python, in a new cute QtPrivate::EnableInternalData.
  - Each name of Qt's QtPrivate::EnableInternalData that has no cute function
    yet, 'internalData', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::EnableInternalData'

  #  Qt's '~QtPrivate::EnableInternalData()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::EnableInternalData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate18EnableInternalDataD1Ev'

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

  def __copy__(self) -> EnableInternalData:
    """
    Gives a new QtPrivate::EnableInternalData made by Qt's copy constructor:
    a C++ QtPrivate::EnableInternalData of its own, which Python owns,
    holding what this one holds.
    """
    return EnableInternalData(self)

  def __deepcopy__(self, memo: dict) -> EnableInternalData:
    """As '__copy__': C++ copies a QtPrivate::EnableInternalData whole."""
    return EnableInternalData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::EnableInternalData::EnableInternalData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-enableinternaldata.html
    """
    #  QtPrivate::EnableInternalData::EnableInternalData()
    self._noteCreation(EnableInternalData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate18EnableInternalDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: EnableInternalData) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::EnableInternalData::EnableInternalData(const
    QtPrivate::EnableInternalData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-enableinternaldata.html

    Parameters
    ----------

    other : EnableInternalData
      Passed on as a value: Qt reads the C++ QtPrivate::EnableInternalData,
      which stays Python's own.
    """
    #  QtPrivate::EnableInternalData::EnableInternalData(const
    #      QtPrivate::EnableInternalData &other)
    self._noteCreation(EnableInternalData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate18EnableInternalDataC1ERKS0_',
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

  @staticmethod
  def internalData(*__, **_) -> Never:
    """
    Qt's 'QtPrivate::EnableInternalData::internalData': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QtPrivate.EnableInternalData.internalData' has no cute function "
        "yet. Qt's 'QtPrivate::EnableInternalData::internalData': a "
        "template: a pattern and no single function.")
