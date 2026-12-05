"""
sockaddr_rc binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means sockaddr_rc to be private: it declares the class in a header it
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


class sockaddr_rc(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's sockaddr_rc: a plain Python object standing in front
  of one C++ sockaddr_rc.

  C++ hands a sockaddr_rc around as a copy, so every C++ sockaddr_rc behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's sockaddr_rc yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's sockaddr_rc that Python can read
  are attributes, 2 in all: 'rc_family', 'rc_channel'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'sockaddr_rc::~sockaddr_rc()': the destructor: Python removes its
    C++ sockaddr_rc by it, and has no other use for it.

  What to expect
  --------------

  - The C++ sockaddr_rc is created at the first use, not by
    'sockaddr_rc(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a sockaddr_rc back gives a copy the ritual made for
    Python, in a new cute sockaddr_rc.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'sockaddr_rc'

  #  Qt's '~sockaddr_rc()'. Naming it makes this a value class: Python owns
  #  every C++ sockaddr_rc behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11sockaddr_rcD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's sockaddr_rc, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  rc_family = Field()
  rc_channel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rc_family.GET
  def _getRc_family(self) -> int:
    """
    Reads Qt's data member 'sa_family_t sockaddr_rc::rc_family'.
    """
    #  reads the data member sa_family_t sockaddr_rc::rc_family
    return self.uglySide.call('ritual_get_11sockaddr_rc9rc_family')

  @rc_channel.GET
  def _getRc_channel(self) -> int:
    """
    Reads Qt's data member 'quint8 sockaddr_rc::rc_channel'.
    """
    #  reads the data member quint8 sockaddr_rc::rc_channel
    return self.uglySide.call('ritual_get_11sockaddr_rc10rc_channel')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rc_family.SET
  def _setRc_family(self, value: int) -> None:
    """
    Writes Qt's data member 'sa_family_t sockaddr_rc::rc_family'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rc_family', value, int)
    #  writes the data member sa_family_t sockaddr_rc::rc_family
    self.uglySide.call('ritual_set_11sockaddr_rc9rc_family', value)

  @rc_channel.SET
  def _setRc_channel(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 sockaddr_rc::rc_channel'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rc_channel', value, int)
    #  writes the data member quint8 sockaddr_rc::rc_channel
    self.uglySide.call('ritual_set_11sockaddr_rc10rc_channel', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> sockaddr_rc:
    """
    Gives a new sockaddr_rc made by Qt's copy constructor: a C++ sockaddr_rc
    of its own, which Python owns, holding what this one holds.
    """
    return sockaddr_rc(self)

  def __deepcopy__(self, memo: dict) -> sockaddr_rc:
    """As '__copy__': C++ copies a sockaddr_rc whole."""
    return sockaddr_rc(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'sockaddr_rc::sockaddr_rc()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/sockaddr_rc.html#sockaddr_rc
    """
    #  sockaddr_rc::sockaddr_rc()
    self._noteCreation(sockaddr_rc, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN11sockaddr_rcC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: sockaddr_rc) -> None:
    """
    Notes what was given, for Qt's 'sockaddr_rc::sockaddr_rc(const
    sockaddr_rc &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/sockaddr_rc.html#sockaddr_rc

    Parameters
    ----------

    other : sockaddr_rc
      Passed on as a value: Qt reads the C++ sockaddr_rc, which stays
      Python's own.
    """
    #  sockaddr_rc::sockaddr_rc(const sockaddr_rc &other)
    self._noteCreation(sockaddr_rc, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN11sockaddr_rcC1ERKS_', self._valueOf(other),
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
