"""
hci_conn_info binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means hci_conn_info to be private: it declares the class in a header it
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


class hci_conn_info(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's hci_conn_info: a plain Python object standing in
  front of one C++ hci_conn_info.

  C++ hands a hci_conn_info around as a copy, so every C++ hci_conn_info
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's hci_conn_info yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's hci_conn_info that Python
  can read are attributes, 5 in all: 'handle', 'type', 'out', 'state',
  'link_mode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'hci_conn_info::~hci_conn_info()': the destructor: Python removes
    its C++ hci_conn_info by it, and has no other use for it.

  What to expect
  --------------

  - The C++ hci_conn_info is created at the first use, not by
    'hci_conn_info(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a hci_conn_info back gives a copy the ritual made for
    Python, in a new cute hci_conn_info.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'hci_conn_info'

  #  Qt's '~hci_conn_info()'. Naming it makes this a value class: Python owns
  #  every C++ hci_conn_info behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13hci_conn_infoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's hci_conn_info, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  handle = Field()
  type = Field()
  out = Field()
  state = Field()
  link_mode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @handle.GET
  def _getHandle(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_conn_info::handle'.
    """
    #  reads the data member quint16 hci_conn_info::handle
    return self.uglySide.call('ritual_get_13hci_conn_info6handle')

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'quint8 hci_conn_info::type'.
    """
    #  reads the data member quint8 hci_conn_info::type
    return self.uglySide.call('ritual_get_13hci_conn_info4type')

  @out.GET
  def _getOut(self) -> int:
    """
    Reads Qt's data member 'quint8 hci_conn_info::out'.
    """
    #  reads the data member quint8 hci_conn_info::out
    return self.uglySide.call('ritual_get_13hci_conn_info3out')

  @state.GET
  def _getState(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_conn_info::state'.
    """
    #  reads the data member quint16 hci_conn_info::state
    return self.uglySide.call('ritual_get_13hci_conn_info5state')

  @link_mode.GET
  def _getLink_mode(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_conn_info::link_mode'.
    """
    #  reads the data member quint32 hci_conn_info::link_mode
    return self.uglySide.call('ritual_get_13hci_conn_info9link_mode')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @handle.SET
  def _setHandle(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_conn_info::handle'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('handle', value, int)
    #  writes the data member quint16 hci_conn_info::handle
    self.uglySide.call('ritual_set_13hci_conn_info6handle', value)

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 hci_conn_info::type'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member quint8 hci_conn_info::type
    self.uglySide.call('ritual_set_13hci_conn_info4type', value)

  @out.SET
  def _setOut(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 hci_conn_info::out'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('out', value, int)
    #  writes the data member quint8 hci_conn_info::out
    self.uglySide.call('ritual_set_13hci_conn_info3out', value)

  @state.SET
  def _setState(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_conn_info::state'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('state', value, int)
    #  writes the data member quint16 hci_conn_info::state
    self.uglySide.call('ritual_set_13hci_conn_info5state', value)

  @link_mode.SET
  def _setLink_mode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_conn_info::link_mode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('link_mode', value, int)
    #  writes the data member quint32 hci_conn_info::link_mode
    self.uglySide.call('ritual_set_13hci_conn_info9link_mode', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> hci_conn_info:
    """
    Gives a new hci_conn_info made by Qt's copy constructor: a C++
    hci_conn_info of its own, which Python owns, holding what this one holds.
    """
    return hci_conn_info(self)

  def __deepcopy__(self, memo: dict) -> hci_conn_info:
    """As '__copy__': C++ copies a hci_conn_info whole."""
    return hci_conn_info(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'hci_conn_info::hci_conn_info()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hci_conn_info.html#hci_conn_info
    """
    #  hci_conn_info::hci_conn_info()
    self._noteCreation(hci_conn_info, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN13hci_conn_infoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: hci_conn_info) -> None:
    """
    Notes what was given, for Qt's 'hci_conn_info::hci_conn_info(const
    hci_conn_info &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hci_conn_info.html#hci_conn_info

    Parameters
    ----------

    other : hci_conn_info
      Passed on as a value: Qt reads the C++ hci_conn_info, which stays
      Python's own.
    """
    #  hci_conn_info::hci_conn_info(const hci_conn_info &other)
    self._noteCreation(hci_conn_info, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN13hci_conn_infoC1ERKS_',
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
