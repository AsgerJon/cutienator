"""
QtSharedPointer::NormalDeleter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsharedpointer_impl.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals


class NormalDeleter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtSharedPointer::NormalDeleter: a plain Python object
  standing in front of one C++ QtSharedPointer::NormalDeleter.

  C++ hands a QtSharedPointer::NormalDeleter around as a copy, so every C++
  QtSharedPointer::NormalDeleter behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtSharedPointer::NormalDeleter yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtSharedPointer::NormalDeleter::~NormalDeleter()': the destructor:
    Python removes its C++ QtSharedPointer::NormalDeleter by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QtSharedPointer::NormalDeleter is created by
    'QtSharedPointer::NormalDeleter(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtSharedPointer::NormalDeleter back gives a copy the
    ritual made for Python, in a new cute QtSharedPointer::NormalDeleter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtSharedPointer::NormalDeleter'

  #  Qt's '~QtSharedPointer::NormalDeleter()'. Naming it makes this a value
  #  class: Python owns every C++ QtSharedPointer::NormalDeleter behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN15QtSharedPointer13NormalDeleterD1Ev'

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

  def __copy__(self) -> NormalDeleter:
    """
    Gives a new QtSharedPointer::NormalDeleter made by Qt's copy constructor:
    a C++ QtSharedPointer::NormalDeleter of its own, which Python owns,
    holding what this one holds.
    """
    return NormalDeleter(self)

  def __deepcopy__(self, memo: dict) -> NormalDeleter:
    """As '__copy__': C++ copies a QtSharedPointer::NormalDeleter whole."""
    return NormalDeleter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtSharedPointer::NormalDeleter::NormalDeleter()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtsharedpointer-normaldeleter.html#NormalDeleter
    """
    #  QtSharedPointer::NormalDeleter::NormalDeleter()
    self._noteCreation(NormalDeleter, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QtSharedPointer13NormalDeleterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: NormalDeleter) -> None:
    """
    Calls Qt's 'QtSharedPointer::NormalDeleter::NormalDeleter(const
    QtSharedPointer::NormalDeleter &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtsharedpointer-normaldeleter.html#NormalDeleter

    Parameters
    ----------

    other : NormalDeleter
      Passed on as a value: Qt reads the C++ QtSharedPointer::NormalDeleter,
      which stays Python's own.
    """
    #  QtSharedPointer::NormalDeleter::NormalDeleter(const
    #      QtSharedPointer::NormalDeleter &other)
    self._noteCreation(NormalDeleter, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QtSharedPointer13NormalDeleterC1ERKS0_',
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
