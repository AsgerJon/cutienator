"""
bt_security binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means bt_security to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class bt_security(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's bt_security: a plain Python object standing in front
  of one C++ bt_security.

  C++ hands a bt_security around as a copy, so every C++ bt_security behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's bt_security yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's bt_security that Python can read
  are attributes, 2 in all: 'level', 'key_size'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bt_security::~bt_security()': the destructor: Python removes its
    C++ bt_security by it, and has no other use for it.

  What to expect
  --------------

  - The C++ bt_security is created at the first use, not by
    'bt_security(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a bt_security back gives a copy the ritual made for
    Python, in a new cute bt_security.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'bt_security'

  #  Qt's '~bt_security()'. Naming it makes this a value class: Python owns
  #  every C++ bt_security behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11bt_securityD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's bt_security, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  level = Field()
  key_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @level.GET
  def _getLevel(self) -> int:
    """
    Reads Qt's data member 'quint8 bt_security::level'.
    """
    #  reads the data member quint8 bt_security::level
    return self.uglySide.call('ritual_get_11bt_security5level')

  @key_size.GET
  def _getKey_size(self) -> int:
    """
    Reads Qt's data member 'quint8 bt_security::key_size'.
    """
    #  reads the data member quint8 bt_security::key_size
    return self.uglySide.call('ritual_get_11bt_security8key_size')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @level.SET
  def _setLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 bt_security::level'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('level', value, int)
    #  writes the data member quint8 bt_security::level
    self.uglySide.call('ritual_set_11bt_security5level', value)

  @key_size.SET
  def _setKey_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 bt_security::key_size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('key_size', value, int)
    #  writes the data member quint8 bt_security::key_size
    self.uglySide.call('ritual_set_11bt_security8key_size', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> bt_security:
    """
    Gives a new bt_security made by Qt's copy constructor: a C++ bt_security
    of its own, which Python owns, holding what this one holds.
    """
    return bt_security(self)

  def __deepcopy__(self, memo: dict) -> bt_security:
    """As '__copy__': C++ copies a bt_security whole."""
    return bt_security(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'bt_security::bt_security()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/bt_security.html#bt_security
    """
    #  bt_security::bt_security()
    self._noteCreation(bt_security, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN11bt_securityC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: bt_security) -> None:
    """
    Notes what was given, for Qt's 'bt_security::bt_security(const
    bt_security &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/bt_security.html#bt_security

    Parameters
    ----------

    other : bt_security
      Passed on as a value: Qt reads the C++ bt_security, which stays
      Python's own.
    """
    #  bt_security::bt_security(const bt_security &other)
    self._noteCreation(bt_security, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN11bt_securityC1ERKS_', self._valueOf(other),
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
