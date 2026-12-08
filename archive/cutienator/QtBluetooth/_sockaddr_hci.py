"""
sockaddr_hci binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means sockaddr_hci to be private: it declares the class in a header it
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


class sockaddr_hci(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's sockaddr_hci: a plain Python object standing in front
  of one C++ sockaddr_hci.

  C++ hands a sockaddr_hci around as a copy, so every C++ sockaddr_hci behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's sockaddr_hci yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's sockaddr_hci that Python can
  read are attributes, 3 in all: 'hci_family', 'hci_dev', 'hci_channel'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'sockaddr_hci::~sockaddr_hci()': the destructor: Python removes its
    C++ sockaddr_hci by it, and has no other use for it.

  What to expect
  --------------

  - The C++ sockaddr_hci is created at the first use, not by
    'sockaddr_hci(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a sockaddr_hci back gives a copy the ritual made for
    Python, in a new cute sockaddr_hci.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'sockaddr_hci'

  #  Qt's '~sockaddr_hci()'. Naming it makes this a value class: Python owns
  #  every C++ sockaddr_hci behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12sockaddr_hciD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's sockaddr_hci, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  hci_family = Field()
  hci_dev = Field()
  hci_channel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hci_family.GET
  def _getHci_family(self) -> int:
    """
    Reads Qt's data member 'sa_family_t sockaddr_hci::hci_family'.
    """
    #  reads the data member sa_family_t sockaddr_hci::hci_family
    return self.uglySide.call('ritual_get_12sockaddr_hci10hci_family')

  @hci_dev.GET
  def _getHci_dev(self) -> int:
    """
    Reads Qt's data member 'unsigned short sockaddr_hci::hci_dev'.
    """
    #  reads the data member unsigned short sockaddr_hci::hci_dev
    return self.uglySide.call('ritual_get_12sockaddr_hci7hci_dev')

  @hci_channel.GET
  def _getHci_channel(self) -> int:
    """
    Reads Qt's data member 'unsigned short sockaddr_hci::hci_channel'.
    """
    #  reads the data member unsigned short sockaddr_hci::hci_channel
    return self.uglySide.call('ritual_get_12sockaddr_hci11hci_channel')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hci_family.SET
  def _setHci_family(self, value: int) -> None:
    """
    Writes Qt's data member 'sa_family_t sockaddr_hci::hci_family'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hci_family', value, int)
    #  writes the data member sa_family_t sockaddr_hci::hci_family
    self.uglySide.call('ritual_set_12sockaddr_hci10hci_family', value)

  @hci_dev.SET
  def _setHci_dev(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short sockaddr_hci::hci_dev'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hci_dev', value, int)
    #  writes the data member unsigned short sockaddr_hci::hci_dev
    self.uglySide.call('ritual_set_12sockaddr_hci7hci_dev', value)

  @hci_channel.SET
  def _setHci_channel(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short sockaddr_hci::hci_channel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hci_channel', value, int)
    #  writes the data member unsigned short sockaddr_hci::hci_channel
    self.uglySide.call('ritual_set_12sockaddr_hci11hci_channel', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> sockaddr_hci:
    """
    Gives a new sockaddr_hci made by Qt's copy constructor: a C++
    sockaddr_hci of its own, which Python owns, holding what this one holds.
    """
    return sockaddr_hci(self)

  def __deepcopy__(self, memo: dict) -> sockaddr_hci:
    """As '__copy__': C++ copies a sockaddr_hci whole."""
    return sockaddr_hci(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'sockaddr_hci::sockaddr_hci()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/sockaddr_hci.html#sockaddr_hci
    """
    #  sockaddr_hci::sockaddr_hci()
    self._noteCreation(sockaddr_hci, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN12sockaddr_hciC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: sockaddr_hci) -> None:
    """
    Notes what was given, for Qt's 'sockaddr_hci::sockaddr_hci(const
    sockaddr_hci &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/sockaddr_hci.html#sockaddr_hci

    Parameters
    ----------

    other : sockaddr_hci
      Passed on as a value: Qt reads the C++ sockaddr_hci, which stays
      Python's own.
    """
    #  sockaddr_hci::sockaddr_hci(const sockaddr_hci &other)
    self._noteCreation(sockaddr_hci, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN12sockaddr_hciC1ERKS_',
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
