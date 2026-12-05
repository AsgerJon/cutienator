"""
evt_cmd_complete binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means evt_cmd_complete to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class evt_cmd_complete(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's evt_cmd_complete: a plain Python object standing in
  front of one C++ evt_cmd_complete.

  C++ hands a evt_cmd_complete around as a copy, so every C++
  evt_cmd_complete behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's evt_cmd_complete yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's evt_cmd_complete that Python
  can read are attributes, 2 in all: 'ncmd', 'opcode'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'evt_cmd_complete::~evt_cmd_complete()': the destructor: Python
    removes its C++ evt_cmd_complete by it, and has no other use for it.

  What to expect
  --------------

  - The C++ evt_cmd_complete is created at the first use, not by
    'evt_cmd_complete(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a evt_cmd_complete back gives a copy the ritual made
    for Python, in a new cute evt_cmd_complete.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'evt_cmd_complete'

  #  Qt's '~evt_cmd_complete()'. Naming it makes this a value class: Python
  #  owns every C++ evt_cmd_complete behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16evt_cmd_completeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's evt_cmd_complete, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ncmd = Field()
  opcode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ncmd.GET
  def _getNcmd(self) -> int:
    """
    Reads Qt's data member 'quint8 evt_cmd_complete::ncmd'.
    """
    #  reads the data member quint8 evt_cmd_complete::ncmd
    return self.uglySide.call('ritual_get_16evt_cmd_complete4ncmd')

  @opcode.GET
  def _getOpcode(self) -> int:
    """
    Reads Qt's data member 'quint16 evt_cmd_complete::opcode'.
    """
    #  reads the data member quint16 evt_cmd_complete::opcode
    return self.uglySide.call('ritual_get_16evt_cmd_complete6opcode')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ncmd.SET
  def _setNcmd(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 evt_cmd_complete::ncmd'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ncmd', value, int)
    #  writes the data member quint8 evt_cmd_complete::ncmd
    self.uglySide.call('ritual_set_16evt_cmd_complete4ncmd', value)

  @opcode.SET
  def _setOpcode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 evt_cmd_complete::opcode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('opcode', value, int)
    #  writes the data member quint16 evt_cmd_complete::opcode
    self.uglySide.call('ritual_set_16evt_cmd_complete6opcode', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> evt_cmd_complete:
    """
    Gives a new evt_cmd_complete made by Qt's copy constructor: a C++
    evt_cmd_complete of its own, which Python owns, holding what this one
    holds.
    """
    return evt_cmd_complete(self)

  def __deepcopy__(self, memo: dict) -> evt_cmd_complete:
    """As '__copy__': C++ copies a evt_cmd_complete whole."""
    return evt_cmd_complete(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'evt_cmd_complete::evt_cmd_complete()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/evt_cmd_complete.html#evt_cmd_complete
    """
    #  evt_cmd_complete::evt_cmd_complete()
    self._noteCreation(evt_cmd_complete, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN16evt_cmd_completeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: evt_cmd_complete) -> None:
    """
    Notes what was given, for Qt's 'evt_cmd_complete::evt_cmd_complete(const
    evt_cmd_complete &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/evt_cmd_complete.html#evt_cmd_complete

    Parameters
    ----------

    other : evt_cmd_complete
      Passed on as a value: Qt reads the C++ evt_cmd_complete, which stays
      Python's own.
    """
    #  evt_cmd_complete::evt_cmd_complete(const evt_cmd_complete &other)
    self._noteCreation(evt_cmd_complete, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN16evt_cmd_completeC1ERKS_',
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
