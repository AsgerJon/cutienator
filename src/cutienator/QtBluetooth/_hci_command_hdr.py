"""
hci_command_hdr binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means hci_command_hdr to be private: it declares the class in a header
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


class hci_command_hdr(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's hci_command_hdr: a plain Python object standing in
  front of one C++ hci_command_hdr.

  C++ hands a hci_command_hdr around as a copy, so every C++ hci_command_hdr
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's hci_command_hdr yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's hci_command_hdr that Python
  can read are attributes, 2 in all: 'opcode', 'plen'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'hci_command_hdr::~hci_command_hdr()': the destructor: Python
    removes its C++ hci_command_hdr by it, and has no other use for it.

  What to expect
  --------------

  - The C++ hci_command_hdr is created at the first use, not by
    'hci_command_hdr(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a hci_command_hdr back gives a copy the ritual made for
    Python, in a new cute hci_command_hdr.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'hci_command_hdr'

  #  Qt's '~hci_command_hdr()'. Naming it makes this a value class: Python
  #  owns every C++ hci_command_hdr behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15hci_command_hdrD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's hci_command_hdr, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  opcode = Field()
  plen = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @opcode.GET
  def _getOpcode(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_command_hdr::opcode'.
    """
    #  reads the data member quint16 hci_command_hdr::opcode
    return self.uglySide.call('ritual_get_15hci_command_hdr6opcode')

  @plen.GET
  def _getPlen(self) -> int:
    """
    Reads Qt's data member 'quint8 hci_command_hdr::plen'.
    """
    #  reads the data member quint8 hci_command_hdr::plen
    return self.uglySide.call('ritual_get_15hci_command_hdr4plen')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @opcode.SET
  def _setOpcode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_command_hdr::opcode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('opcode', value, int)
    #  writes the data member quint16 hci_command_hdr::opcode
    self.uglySide.call('ritual_set_15hci_command_hdr6opcode', value)

  @plen.SET
  def _setPlen(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 hci_command_hdr::plen'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('plen', value, int)
    #  writes the data member quint8 hci_command_hdr::plen
    self.uglySide.call('ritual_set_15hci_command_hdr4plen', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> hci_command_hdr:
    """
    Gives a new hci_command_hdr made by Qt's copy constructor: a C++
    hci_command_hdr of its own, which Python owns, holding what this one
    holds.
    """
    return hci_command_hdr(self)

  def __deepcopy__(self, memo: dict) -> hci_command_hdr:
    """As '__copy__': C++ copies a hci_command_hdr whole."""
    return hci_command_hdr(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'hci_command_hdr::hci_command_hdr()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/hci_command_hdr.html#hci_command_hdr
    """
    #  hci_command_hdr::hci_command_hdr()
    self._noteCreation(hci_command_hdr, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN15hci_command_hdrC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: hci_command_hdr) -> None:
    """
    Notes what was given, for Qt's 'hci_command_hdr::hci_command_hdr(const
    hci_command_hdr &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/hci_command_hdr.html#hci_command_hdr

    Parameters
    ----------

    other : hci_command_hdr
      Passed on as a value: Qt reads the C++ hci_command_hdr, which stays
      Python's own.
    """
    #  hci_command_hdr::hci_command_hdr(const hci_command_hdr &other)
    self._noteCreation(hci_command_hdr, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN15hci_command_hdrC1ERKS_',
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
