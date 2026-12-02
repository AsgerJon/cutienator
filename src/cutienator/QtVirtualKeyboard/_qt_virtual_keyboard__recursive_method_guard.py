"""
QtVirtualKeyboard::RecursiveMethodGuard binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/recursivemethodguard_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtVirtualKeyboard::RecursiveMethodGuard to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class RecursiveMethodGuard(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtVirtualKeyboard::RecursiveMethodGuard: a plain
  Python object standing in front of one C++
  QtVirtualKeyboard::RecursiveMethodGuard.

  What exists
  -----------

  Every function of Qt's QtVirtualKeyboard::RecursiveMethodGuard that has a
  ritual and that Python can call so far, 1 name in all: 'locked'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's
  QtVirtualKeyboard::RecursiveMethodGuard that Python can read are
  attributes, 1 in all: 'm_acquired'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtVirtualKeyboard::RecursiveMethodGuard::RecursiveMethodGuard(bool
    &flag)': takes a number, text or list to change, which a constructor
    cannot give back.
  - Qt's 'QtVirtualKeyboard::RecursiveMethodGuard::~RecursiveMethodGuard()':
    the destructor: Python never removes a C++
    QtVirtualKeyboard::RecursiveMethodGuard.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QtVirtualKeyboard::RecursiveMethodGuard is created at the first
    use, not by 'QtVirtualKeyboard::RecursiveMethodGuard(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtVirtualKeyboard::RecursiveMethodGuard.
  - Each name of Qt's QtVirtualKeyboard::RecursiveMethodGuard that has no
    cute function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtVirtualKeyboard::RecursiveMethodGuard'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtVirtualKeyboard::RecursiveMethodGuard, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_acquired = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_acquired.GET
  def _getM_acquired(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtVirtualKeyboard::RecursiveMethodGuard::m_acquired'.
    """
    #  reads the data member const bool
    #      QtVirtualKeyboard::RecursiveMethodGuard::m_acquired
    return self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard20RecursiveMethodGuard10m_acquired',
    )

  def locked(self) -> bool:
    """
    Calls Qt's 'bool QtVirtualKeyboard::RecursiveMethodGuard::locked()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-recursivemethodguard.html#locked
    """
    #  bool QtVirtualKeyboard::RecursiveMethodGuard::locked() const
    return self.uglySide.call(
        'ritual_ZNK17QtVirtualKeyboard20RecursiveMethodGuard6lockedEv',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QtVirtualKeyboard::RecursiveMethodGuard::RecursiveMethodGuard(bool
    &flag)': takes a number, text or list to change, which a constructor
    cannot give back.
    """
    raise NotImplementedError(
        "'QtVirtualKeyboard.RecursiveMethodGuard.__init__' has no cute "
        "function yet. Qt's "
        "'QtVirtualKeyboard::RecursiveMethodGuard::RecursiveMethodGuard(bool"
        " &flag)': takes a number, text or list to change, which a "
        "constructor cannot give back.")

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
