"""
ComponentCompleteDisabler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickdesignersupport_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means ComponentCompleteDisabler to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ComponentCompleteDisabler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ComponentCompleteDisabler: a plain Python object
  standing in front of one C++ ComponentCompleteDisabler.

  C++ hands a ComponentCompleteDisabler around as a copy, so every C++
  ComponentCompleteDisabler behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's ComponentCompleteDisabler yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ComponentCompleteDisabler::~ComponentCompleteDisabler()': the
    destructor: Python removes its C++ ComponentCompleteDisabler by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ ComponentCompleteDisabler is created at the first use, not by
    'ComponentCompleteDisabler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ComponentCompleteDisabler back gives a copy the
    ritual made for Python, in a new cute ComponentCompleteDisabler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ComponentCompleteDisabler'

  #  Qt's '~ComponentCompleteDisabler()'. Naming it makes this a value class:
  #  Python owns every C++ ComponentCompleteDisabler behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25ComponentCompleteDisablerD1Ev'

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

  def __copy__(self) -> ComponentCompleteDisabler:
    """
    Gives a new ComponentCompleteDisabler made by Qt's copy constructor: a
    C++ ComponentCompleteDisabler of its own, which Python owns, holding what
    this one holds.
    """
    return ComponentCompleteDisabler(self)

  def __deepcopy__(self, memo: dict) -> ComponentCompleteDisabler:
    """As '__copy__': C++ copies a ComponentCompleteDisabler whole."""
    return ComponentCompleteDisabler(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ComponentCompleteDisabler::ComponentCompleteDisabler()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/componentcompletedisabler.html
    """
    #  ComponentCompleteDisabler::ComponentCompleteDisabler()
    self._noteCreation(ComponentCompleteDisabler, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25ComponentCompleteDisablerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ComponentCompleteDisabler) -> None:
    """
    Notes what was given, for Qt's
    'ComponentCompleteDisabler::ComponentCompleteDisabler(const
    ComponentCompleteDisabler &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/componentcompletedisabler.html

    Parameters
    ----------

    other : ComponentCompleteDisabler
      Passed on as a value: Qt reads the C++ ComponentCompleteDisabler, which
      stays Python's own.
    """
    #  ComponentCompleteDisabler::ComponentCompleteDisabler(const
    #      ComponentCompleteDisabler &other)
    self._noteCreation(ComponentCompleteDisabler, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25ComponentCompleteDisablerC1ERKS_',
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
