"""
QtPrivate::FunctorCallBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs_impl.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class FunctorCallBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::FunctorCallBase: a plain Python object
  standing in front of one C++ QtPrivate::FunctorCallBase.

  C++ hands a QtPrivate::FunctorCallBase around as a copy, so every C++
  QtPrivate::FunctorCallBase behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtPrivate::FunctorCallBase yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::FunctorCallBase::~FunctorCallBase()': the destructor:
    Python removes its C++ QtPrivate::FunctorCallBase by it, and has no other
    use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QtPrivate::FunctorCallBase is created at the first use, not by
    'QtPrivate::FunctorCallBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::FunctorCallBase back gives a copy the
    ritual made for Python, in a new cute QtPrivate::FunctorCallBase.
  - Each name of Qt's QtPrivate::FunctorCallBase that has no cute function
    yet, 'call_internal', holds a function that raises 'NotImplementedError',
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
  __qt_class__ = 'QtPrivate::FunctorCallBase'

  #  Qt's '~QtPrivate::FunctorCallBase()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::FunctorCallBase behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate15FunctorCallBaseD1Ev'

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

  def __copy__(self) -> FunctorCallBase:
    """
    Gives a new QtPrivate::FunctorCallBase made by Qt's copy constructor: a
    C++ QtPrivate::FunctorCallBase of its own, which Python owns, holding
    what this one holds.
    """
    return FunctorCallBase(self)

  def __deepcopy__(self, memo: dict) -> FunctorCallBase:
    """As '__copy__': C++ copies a QtPrivate::FunctorCallBase whole."""
    return FunctorCallBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::FunctorCallBase::FunctorCallBase()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-functorcallbase.html#FunctorCallBase
    """
    #  QtPrivate::FunctorCallBase::FunctorCallBase()
    self._noteCreation(FunctorCallBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15FunctorCallBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: FunctorCallBase) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::FunctorCallBase::FunctorCallBase(const
    QtPrivate::FunctorCallBase &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-functorcallbase.html#FunctorCallBase

    Parameters
    ----------

    other : FunctorCallBase
      Passed on as a value: Qt reads the C++ QtPrivate::FunctorCallBase,
      which stays Python's own.
    """
    #  QtPrivate::FunctorCallBase::FunctorCallBase(const
    #      QtPrivate::FunctorCallBase &other)
    self._noteCreation(FunctorCallBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15FunctorCallBaseC1ERKS0_',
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
  def call_internal(*__, **_) -> Never:
    """
    Qt's 'QtPrivate::FunctorCallBase::call_internal': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QtPrivate.FunctorCallBase.call_internal' has no cute function "
        "yet. Qt's 'QtPrivate::FunctorCallBase::call_internal': a template: "
        "a pattern and no single function.")
