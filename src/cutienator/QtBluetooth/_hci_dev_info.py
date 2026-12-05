"""
hci_dev_info binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means hci_dev_info to be private: it declares the class in a header it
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


class hci_dev_info(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's hci_dev_info: a plain Python object standing in front
  of one C++ hci_dev_info.

  C++ hands a hci_dev_info around as a copy, so every C++ hci_dev_info behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's hci_dev_info yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's hci_dev_info that Python can
  read are attributes, 10 in all: 'dev_id', 'flags', 'type', 'pkt_type',
  'link_policy', 'link_mode', 'acl_mtu', 'acl_pkts', 'sco_mtu', 'sco_pkts';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'hci_dev_info::~hci_dev_info()': the destructor: Python removes its
    C++ hci_dev_info by it, and has no other use for it.

  What to expect
  --------------

  - The C++ hci_dev_info is created at the first use, not by
    'hci_dev_info(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a hci_dev_info back gives a copy the ritual made for
    Python, in a new cute hci_dev_info.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'hci_dev_info'

  #  Qt's '~hci_dev_info()'. Naming it makes this a value class: Python owns
  #  every C++ hci_dev_info behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12hci_dev_infoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's hci_dev_info, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  dev_id = Field()
  flags = Field()
  type = Field()
  pkt_type = Field()
  link_policy = Field()
  link_mode = Field()
  acl_mtu = Field()
  acl_pkts = Field()
  sco_mtu = Field()
  sco_pkts = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev_id.GET
  def _getDev_id(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_dev_info::dev_id'.
    """
    #  reads the data member quint16 hci_dev_info::dev_id
    return self.uglySide.call('ritual_get_12hci_dev_info6dev_id')

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_info::flags'.
    """
    #  reads the data member quint32 hci_dev_info::flags
    return self.uglySide.call('ritual_get_12hci_dev_info5flags')

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'quint8 hci_dev_info::type'.
    """
    #  reads the data member quint8 hci_dev_info::type
    return self.uglySide.call('ritual_get_12hci_dev_info4type')

  @pkt_type.GET
  def _getPkt_type(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_info::pkt_type'.
    """
    #  reads the data member quint32 hci_dev_info::pkt_type
    return self.uglySide.call('ritual_get_12hci_dev_info8pkt_type')

  @link_policy.GET
  def _getLink_policy(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_info::link_policy'.
    """
    #  reads the data member quint32 hci_dev_info::link_policy
    return self.uglySide.call('ritual_get_12hci_dev_info11link_policy')

  @link_mode.GET
  def _getLink_mode(self) -> int:
    """
    Reads Qt's data member 'quint32 hci_dev_info::link_mode'.
    """
    #  reads the data member quint32 hci_dev_info::link_mode
    return self.uglySide.call('ritual_get_12hci_dev_info9link_mode')

  @acl_mtu.GET
  def _getAcl_mtu(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_dev_info::acl_mtu'.
    """
    #  reads the data member quint16 hci_dev_info::acl_mtu
    return self.uglySide.call('ritual_get_12hci_dev_info7acl_mtu')

  @acl_pkts.GET
  def _getAcl_pkts(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_dev_info::acl_pkts'.
    """
    #  reads the data member quint16 hci_dev_info::acl_pkts
    return self.uglySide.call('ritual_get_12hci_dev_info8acl_pkts')

  @sco_mtu.GET
  def _getSco_mtu(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_dev_info::sco_mtu'.
    """
    #  reads the data member quint16 hci_dev_info::sco_mtu
    return self.uglySide.call('ritual_get_12hci_dev_info7sco_mtu')

  @sco_pkts.GET
  def _getSco_pkts(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_dev_info::sco_pkts'.
    """
    #  reads the data member quint16 hci_dev_info::sco_pkts
    return self.uglySide.call('ritual_get_12hci_dev_info8sco_pkts')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev_id.SET
  def _setDev_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_dev_info::dev_id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dev_id', value, int)
    #  writes the data member quint16 hci_dev_info::dev_id
    self.uglySide.call('ritual_set_12hci_dev_info6dev_id', value)

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_info::flags'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member quint32 hci_dev_info::flags
    self.uglySide.call('ritual_set_12hci_dev_info5flags', value)

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 hci_dev_info::type'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member quint8 hci_dev_info::type
    self.uglySide.call('ritual_set_12hci_dev_info4type', value)

  @pkt_type.SET
  def _setPkt_type(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_info::pkt_type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pkt_type', value, int)
    #  writes the data member quint32 hci_dev_info::pkt_type
    self.uglySide.call('ritual_set_12hci_dev_info8pkt_type', value)

  @link_policy.SET
  def _setLink_policy(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_info::link_policy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('link_policy', value, int)
    #  writes the data member quint32 hci_dev_info::link_policy
    self.uglySide.call('ritual_set_12hci_dev_info11link_policy', value)

  @link_mode.SET
  def _setLink_mode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 hci_dev_info::link_mode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('link_mode', value, int)
    #  writes the data member quint32 hci_dev_info::link_mode
    self.uglySide.call('ritual_set_12hci_dev_info9link_mode', value)

  @acl_mtu.SET
  def _setAcl_mtu(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_dev_info::acl_mtu'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('acl_mtu', value, int)
    #  writes the data member quint16 hci_dev_info::acl_mtu
    self.uglySide.call('ritual_set_12hci_dev_info7acl_mtu', value)

  @acl_pkts.SET
  def _setAcl_pkts(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_dev_info::acl_pkts'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('acl_pkts', value, int)
    #  writes the data member quint16 hci_dev_info::acl_pkts
    self.uglySide.call('ritual_set_12hci_dev_info8acl_pkts', value)

  @sco_mtu.SET
  def _setSco_mtu(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_dev_info::sco_mtu'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sco_mtu', value, int)
    #  writes the data member quint16 hci_dev_info::sco_mtu
    self.uglySide.call('ritual_set_12hci_dev_info7sco_mtu', value)

  @sco_pkts.SET
  def _setSco_pkts(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_dev_info::sco_pkts'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sco_pkts', value, int)
    #  writes the data member quint16 hci_dev_info::sco_pkts
    self.uglySide.call('ritual_set_12hci_dev_info8sco_pkts', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> hci_dev_info:
    """
    Gives a new hci_dev_info made by Qt's copy constructor: a C++
    hci_dev_info of its own, which Python owns, holding what this one holds.
    """
    return hci_dev_info(self)

  def __deepcopy__(self, memo: dict) -> hci_dev_info:
    """As '__copy__': C++ copies a hci_dev_info whole."""
    return hci_dev_info(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'hci_dev_info::hci_dev_info()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hci_dev_info.html#hci_dev_info
    """
    #  hci_dev_info::hci_dev_info()
    self._noteCreation(hci_dev_info, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN12hci_dev_infoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: hci_dev_info) -> None:
    """
    Notes what was given, for Qt's 'hci_dev_info::hci_dev_info(const
    hci_dev_info &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hci_dev_info.html#hci_dev_info

    Parameters
    ----------

    other : hci_dev_info
      Passed on as a value: Qt reads the C++ hci_dev_info, which stays
      Python's own.
    """
    #  hci_dev_info::hci_dev_info(const hci_dev_info &other)
    self._noteCreation(hci_dev_info, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN12hci_dev_infoC1ERKS_',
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
