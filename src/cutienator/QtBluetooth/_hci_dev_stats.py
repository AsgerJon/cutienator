"""
hci_dev_stats binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means hci_dev_stats to be private: it declares the class in a header it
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


class hci_dev_stats(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's hci_dev_stats: a plain Python object standing in
  front of one C++ hci_dev_stats.

  C++ hands a hci_dev_stats around as a copy, so every C++ hci_dev_stats
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's hci_dev_stats yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's hci_dev_stats that Python
  can read are attributes, 10 in all: 'err_rx', 'err_tx', 'cmd_tx', 'evt_rx',
  'acl_tx', 'acl_rx', 'sco_tx', 'sco_rx', 'byte_rx', 'byte_tx'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'hci_dev_stats::~hci_dev_stats()': the destructor: Python removes
    its C++ hci_dev_stats by it, and has no other use for it.

  What to expect
  --------------

  - The C++ hci_dev_stats is created at the first use, not by
    'hci_dev_stats(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a hci_dev_stats back gives a copy the ritual made for
    Python, in a new cute hci_dev_stats.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'hci_dev_stats'

  #  Qt's '~hci_dev_stats()'. Naming it makes this a value class: Python owns
  #  every C++ hci_dev_stats behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13hci_dev_statsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's hci_dev_stats, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  err_rx = Field()
  err_tx = Field()
  cmd_tx = Field()
  evt_rx = Field()
  acl_tx = Field()
  acl_rx = Field()
  sco_tx = Field()
  sco_rx = Field()
  byte_rx = Field()
  byte_tx = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @err_rx.GET
  def _getErr_rx(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_stats::err_rx'.
    """
    #  reads the data member quint32 hci_dev_stats::err_rx
    return self.uglySide.call('ritual_get_13hci_dev_stats6err_rx')

  @err_tx.GET
  def _getErr_tx(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_stats::err_tx'.
    """
    #  reads the data member quint32 hci_dev_stats::err_tx
    return self.uglySide.call('ritual_get_13hci_dev_stats6err_tx')

  @cmd_tx.GET
  def _getCmd_tx(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_stats::cmd_tx'.
    """
    #  reads the data member quint32 hci_dev_stats::cmd_tx
    return self.uglySide.call('ritual_get_13hci_dev_stats6cmd_tx')

  @evt_rx.GET
  def _getEvt_rx(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_stats::evt_rx'.
    """
    #  reads the data member quint32 hci_dev_stats::evt_rx
    return self.uglySide.call('ritual_get_13hci_dev_stats6evt_rx')

  @acl_tx.GET
  def _getAcl_tx(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_stats::acl_tx'.
    """
    #  reads the data member quint32 hci_dev_stats::acl_tx
    return self.uglySide.call('ritual_get_13hci_dev_stats6acl_tx')

  @acl_rx.GET
  def _getAcl_rx(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_stats::acl_rx'.
    """
    #  reads the data member quint32 hci_dev_stats::acl_rx
    return self.uglySide.call('ritual_get_13hci_dev_stats6acl_rx')

  @sco_tx.GET
  def _getSco_tx(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_stats::sco_tx'.
    """
    #  reads the data member quint32 hci_dev_stats::sco_tx
    return self.uglySide.call('ritual_get_13hci_dev_stats6sco_tx')

  @sco_rx.GET
  def _getSco_rx(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_stats::sco_rx'.
    """
    #  reads the data member quint32 hci_dev_stats::sco_rx
    return self.uglySide.call('ritual_get_13hci_dev_stats6sco_rx')

  @byte_rx.GET
  def _getByte_rx(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_stats::byte_rx'.
    """
    #  reads the data member quint32 hci_dev_stats::byte_rx
    return self.uglySide.call('ritual_get_13hci_dev_stats7byte_rx')

  @byte_tx.GET
  def _getByte_tx(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_stats::byte_tx'.
    """
    #  reads the data member quint32 hci_dev_stats::byte_tx
    return self.uglySide.call('ritual_get_13hci_dev_stats7byte_tx')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @err_rx.SET
  def _setErr_rx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_stats::err_rx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('err_rx', value, int)
    #  writes the data member quint32 hci_dev_stats::err_rx
    self.uglySide.call('ritual_set_13hci_dev_stats6err_rx', value)

  @err_tx.SET
  def _setErr_tx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_stats::err_tx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('err_tx', value, int)
    #  writes the data member quint32 hci_dev_stats::err_tx
    self.uglySide.call('ritual_set_13hci_dev_stats6err_tx', value)

  @cmd_tx.SET
  def _setCmd_tx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_stats::cmd_tx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cmd_tx', value, int)
    #  writes the data member quint32 hci_dev_stats::cmd_tx
    self.uglySide.call('ritual_set_13hci_dev_stats6cmd_tx', value)

  @evt_rx.SET
  def _setEvt_rx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_stats::evt_rx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('evt_rx', value, int)
    #  writes the data member quint32 hci_dev_stats::evt_rx
    self.uglySide.call('ritual_set_13hci_dev_stats6evt_rx', value)

  @acl_tx.SET
  def _setAcl_tx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_stats::acl_tx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('acl_tx', value, int)
    #  writes the data member quint32 hci_dev_stats::acl_tx
    self.uglySide.call('ritual_set_13hci_dev_stats6acl_tx', value)

  @acl_rx.SET
  def _setAcl_rx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_stats::acl_rx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('acl_rx', value, int)
    #  writes the data member quint32 hci_dev_stats::acl_rx
    self.uglySide.call('ritual_set_13hci_dev_stats6acl_rx', value)

  @sco_tx.SET
  def _setSco_tx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_stats::sco_tx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sco_tx', value, int)
    #  writes the data member quint32 hci_dev_stats::sco_tx
    self.uglySide.call('ritual_set_13hci_dev_stats6sco_tx', value)

  @sco_rx.SET
  def _setSco_rx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_stats::sco_rx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sco_rx', value, int)
    #  writes the data member quint32 hci_dev_stats::sco_rx
    self.uglySide.call('ritual_set_13hci_dev_stats6sco_rx', value)

  @byte_rx.SET
  def _setByte_rx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_stats::byte_rx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byte_rx', value, int)
    #  writes the data member quint32 hci_dev_stats::byte_rx
    self.uglySide.call('ritual_set_13hci_dev_stats7byte_rx', value)

  @byte_tx.SET
  def _setByte_tx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_stats::byte_tx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byte_tx', value, int)
    #  writes the data member quint32 hci_dev_stats::byte_tx
    self.uglySide.call('ritual_set_13hci_dev_stats7byte_tx', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> hci_dev_stats:
    """
    Gives a new hci_dev_stats made by Qt's copy constructor: a C++
    hci_dev_stats of its own, which Python owns, holding what this one holds.
    """
    return hci_dev_stats(self)

  def __deepcopy__(self, memo: dict) -> hci_dev_stats:
    """As '__copy__': C++ copies a hci_dev_stats whole."""
    return hci_dev_stats(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'hci_dev_stats::hci_dev_stats()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hci_dev_stats.html#hci_dev_stats
    """
    #  hci_dev_stats::hci_dev_stats()
    self._noteCreation(hci_dev_stats, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN13hci_dev_statsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: hci_dev_stats) -> None:
    """
    Notes what was given, for Qt's 'hci_dev_stats::hci_dev_stats(const
    hci_dev_stats &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hci_dev_stats.html#hci_dev_stats

    Parameters
    ----------

    other : hci_dev_stats
      Passed on as a value: Qt reads the C++ hci_dev_stats, which stays
      Python's own.
    """
    #  hci_dev_stats::hci_dev_stats(const hci_dev_stats &other)
    self._noteCreation(hci_dev_stats, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN13hci_dev_statsC1ERKS_',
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
