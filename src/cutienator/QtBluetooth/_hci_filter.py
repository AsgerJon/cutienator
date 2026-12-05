"""
hci_filter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means hci_filter to be private: it declares the class in a header it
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


class hci_filter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's hci_filter: a plain Python object standing in front
  of one C++ hci_filter.

  C++ hands a hci_filter around as a copy, so every C++ hci_filter behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's hci_filter yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's hci_filter that Python can read
  are attributes, 2 in all: 'type_mask', 'opcode'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'hci_filter::~hci_filter()': the destructor: Python removes its C++
    hci_filter by it, and has no other use for it.

  What to expect
  --------------

  - The C++ hci_filter is created at the first use, not by 'hci_filter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a hci_filter back gives a copy the ritual made for
    Python, in a new cute hci_filter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'hci_filter'

  #  Qt's '~hci_filter()'. Naming it makes this a value class: Python owns
  #  every C++ hci_filter behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10hci_filterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's hci_filter, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  type_mask = Field()
  opcode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type_mask.GET
  def _getType_mask(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_filter::type_mask'.
    """
    #  reads the data member quint32 hci_filter::type_mask
    return self.uglySide.call('ritual_get_10hci_filter9type_mask')

  @opcode.GET
  def _getOpcode(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_filter::opcode'.
    """
    #  reads the data member quint16 hci_filter::opcode
    return self.uglySide.call('ritual_get_10hci_filter6opcode')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type_mask.SET
  def _setType_mask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_filter::type_mask'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type_mask', value, int)
    #  writes the data member quint32 hci_filter::type_mask
    self.uglySide.call('ritual_set_10hci_filter9type_mask', value)

  @opcode.SET
  def _setOpcode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_filter::opcode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('opcode', value, int)
    #  writes the data member quint16 hci_filter::opcode
    self.uglySide.call('ritual_set_10hci_filter6opcode', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> hci_filter:
    """
    Gives a new hci_filter made by Qt's copy constructor: a C++ hci_filter of
    its own, which Python owns, holding what this one holds.
    """
    return hci_filter(self)

  def __deepcopy__(self, memo: dict) -> hci_filter:
    """As '__copy__': C++ copies a hci_filter whole."""
    return hci_filter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'hci_filter::hci_filter()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hci_filter.html#hci_filter
    """
    #  hci_filter::hci_filter()
    self._noteCreation(hci_filter, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN10hci_filterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: hci_filter) -> None:
    """
    Notes what was given, for Qt's 'hci_filter::hci_filter(const hci_filter
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hci_filter.html#hci_filter

    Parameters
    ----------

    other : hci_filter
      Passed on as a value: Qt reads the C++ hci_filter, which stays Python's
      own.
    """
    #  hci_filter::hci_filter(const hci_filter &other)
    self._noteCreation(hci_filter, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN10hci_filterC1ERKS_', self._valueOf(other),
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
