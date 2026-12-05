"""
QtPrivate::PushBackWrapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtConcurrent/qtconcurrentfunctionwrappers.h, Qt 6.12.0. Changes made here
#  are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class PushBackWrapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::PushBackWrapper: a plain Python object
  standing in front of one C++ QtPrivate::PushBackWrapper.

  C++ hands a QtPrivate::PushBackWrapper around as a copy, so every C++
  QtPrivate::PushBackWrapper behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtPrivate::PushBackWrapper yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::PushBackWrapper::~PushBackWrapper()': the destructor:
    Python removes its C++ QtPrivate::PushBackWrapper by it, and has no other
    use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QtPrivate::PushBackWrapper is created at the first use, not by
    'QtPrivate::PushBackWrapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::PushBackWrapper back gives a copy the
    ritual made for Python, in a new cute QtPrivate::PushBackWrapper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::PushBackWrapper'

  #  Qt's '~QtPrivate::PushBackWrapper()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::PushBackWrapper behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate15PushBackWrapperD1Ev'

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

  def __copy__(self) -> PushBackWrapper:
    """
    Gives a new QtPrivate::PushBackWrapper made by Qt's copy constructor: a
    C++ QtPrivate::PushBackWrapper of its own, which Python owns, holding
    what this one holds.
    """
    return PushBackWrapper(self)

  def __deepcopy__(self, memo: dict) -> PushBackWrapper:
    """As '__copy__': C++ copies a QtPrivate::PushBackWrapper whole."""
    return PushBackWrapper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::PushBackWrapper::PushBackWrapper()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-pushbackwrapper.html#PushBackWrapper
    """
    #  QtPrivate::PushBackWrapper::PushBackWrapper()
    self._noteCreation(PushBackWrapper, lambda: Rituals.callFrom(
        'QtConcurrent', 'ritual_ZN9QtPrivate15PushBackWrapperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PushBackWrapper) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::PushBackWrapper::PushBackWrapper(const
    QtPrivate::PushBackWrapper &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-pushbackwrapper.html#PushBackWrapper

    Parameters
    ----------

    other : PushBackWrapper
      Passed on as a value: Qt reads the C++ QtPrivate::PushBackWrapper,
      which stays Python's own.
    """
    #  QtPrivate::PushBackWrapper::PushBackWrapper(const
    #      QtPrivate::PushBackWrapper &other)
    self._noteCreation(PushBackWrapper, lambda: Rituals.callFrom(
        'QtConcurrent', 'ritual_ZN9QtPrivate15PushBackWrapperC1ERKS0_',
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
