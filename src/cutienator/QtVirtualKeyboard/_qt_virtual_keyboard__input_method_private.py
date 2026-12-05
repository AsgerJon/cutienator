"""
QtVirtualKeyboard::InputMethodPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/inputmethod_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtVirtualKeyboard::InputMethodPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QVirtualKeyboardAbstractInputMethodPrivate


class InputMethodPrivate(QVirtualKeyboardAbstractInputMethodPrivate):
  """
  The cute side of Qt's QtVirtualKeyboard::InputMethodPrivate: a plain Python
  object standing in front of one C++ QtVirtualKeyboard::InputMethodPrivate.

  It is built on the cute 'QVirtualKeyboardAbstractInputMethodPrivate', as
  Qt's QtVirtualKeyboard::InputMethodPrivate is built on Qt's
  QVirtualKeyboardAbstractInputMethodPrivate, and has everything that class
  has.

  What exists
  -----------

  No function of Qt's QtVirtualKeyboard::InputMethodPrivate yet. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QtVirtualKeyboard::InputMethodPrivate that Python can read are attributes,
  3 in all: 'resetLock', 'updateLock', 'clearInputModeLock'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QtVirtualKeyboard::InputMethodPrivate is created at the first
    use, not by 'QtVirtualKeyboard::InputMethodPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtVirtualKeyboard::InputMethodPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtVirtualKeyboard::InputMethodPrivate'

  #  A C++ QtVirtualKeyboard::InputMethodPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtVirtualKeyboard_InputMethodPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtVirtualKeyboard::InputMethodPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  resetLock = Field()
  updateLock = Field()
  clearInputModeLock = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @resetLock.GET
  def _getResetLock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtVirtualKeyboard::InputMethodPrivate::resetLock'.
    """
    #  reads the data member bool
    #      QtVirtualKeyboard::InputMethodPrivate::resetLock
    return self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard18InputMethodPrivate9resetLock',
    )

  @updateLock.GET
  def _getUpdateLock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtVirtualKeyboard::InputMethodPrivate::updateLock'.
    """
    #  reads the data member bool
    #      QtVirtualKeyboard::InputMethodPrivate::updateLock
    return self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard18InputMethodPrivate10updateLock',
    )

  @clearInputModeLock.GET
  def _getClearInputModeLock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtVirtualKeyboard::InputMethodPrivate::clearInputModeLock'.
    """
    #  reads the data member bool
    #      QtVirtualKeyboard::InputMethodPrivate::clearInputModeLock
    return self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard18InputMethodPrivate18clearInputMode'
        'Lock',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @resetLock.SET
  def _setResetLock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtVirtualKeyboard::InputMethodPrivate::resetLock'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('resetLock', value, bool)
    #  writes the data member bool
    #      QtVirtualKeyboard::InputMethodPrivate::resetLock
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard18InputMethodPrivate9resetLock',
        value,
    )

  @updateLock.SET
  def _setUpdateLock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtVirtualKeyboard::InputMethodPrivate::updateLock'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updateLock', value, bool)
    #  writes the data member bool
    #      QtVirtualKeyboard::InputMethodPrivate::updateLock
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard18InputMethodPrivate10updateLock',
        value,
    )

  @clearInputModeLock.SET
  def _setClearInputModeLock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtVirtualKeyboard::InputMethodPrivate::clearInputModeLock'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('clearInputModeLock', value, bool)
    #  writes the data member bool
    #      QtVirtualKeyboard::InputMethodPrivate::clearInputModeLock
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard18InputMethodPrivate18clearInputMode'
        'Lock',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtVirtualKeyboard::InputMethodPrivate::InputMethodPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-inputmethodprivate.html
    """
    #  QtVirtualKeyboard::InputMethodPrivate::InputMethodPrivate()
    self._noteCreation(InputMethodPrivate, lambda: Rituals.callFrom(
        'QtVirtualKeyboard',
        'ritual_ZN17QtVirtualKeyboard18InputMethodPrivateC1Ev',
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
