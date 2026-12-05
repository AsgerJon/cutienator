"""
sockaddr_l2 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means sockaddr_l2 to be private: it declares the class in a header it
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


class sockaddr_l2(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's sockaddr_l2: a plain Python object standing in front
  of one C++ sockaddr_l2.

  C++ hands a sockaddr_l2 around as a copy, so every C++ sockaddr_l2 behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's sockaddr_l2 yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's sockaddr_l2 that Python can read
  are attributes, 4 in all: 'l2_family', 'l2_psm', 'l2_cid',
  'l2_bdaddr_type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'sockaddr_l2::~sockaddr_l2()': the destructor: Python removes its
    C++ sockaddr_l2 by it, and has no other use for it.

  What to expect
  --------------

  - The C++ sockaddr_l2 is created at the first use, not by
    'sockaddr_l2(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a sockaddr_l2 back gives a copy the ritual made for
    Python, in a new cute sockaddr_l2.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'sockaddr_l2'

  #  Qt's '~sockaddr_l2()'. Naming it makes this a value class: Python owns
  #  every C++ sockaddr_l2 behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11sockaddr_l2D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's sockaddr_l2, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  l2_family = Field()
  l2_psm = Field()
  l2_cid = Field()
  l2_bdaddr_type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @l2_family.GET
  def _getL2_family(self) -> int:
    """
    Reads Qt's data member 'sa_family_t sockaddr_l2::l2_family'.
    """
    #  reads the data member sa_family_t sockaddr_l2::l2_family
    return self.uglySide.call('ritual_get_11sockaddr_l29l2_family')

  @l2_psm.GET
  def _getL2_psm(self) -> int:
    """
    Reads Qt's data member 'unsigned short sockaddr_l2::l2_psm'.
    """
    #  reads the data member unsigned short sockaddr_l2::l2_psm
    return self.uglySide.call('ritual_get_11sockaddr_l26l2_psm')

  @l2_cid.GET
  def _getL2_cid(self) -> int:
    """
    Reads Qt's data member 'unsigned short sockaddr_l2::l2_cid'.
    """
    #  reads the data member unsigned short sockaddr_l2::l2_cid
    return self.uglySide.call('ritual_get_11sockaddr_l26l2_cid')

  @l2_bdaddr_type.GET
  def _getL2_bdaddr_type(self) -> int:
    """
    Reads Qt's data member 'quint8 sockaddr_l2::l2_bdaddr_type'.
    """
    #  reads the data member quint8 sockaddr_l2::l2_bdaddr_type
    return self.uglySide.call('ritual_get_11sockaddr_l214l2_bdaddr_type')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @l2_family.SET
  def _setL2_family(self, value: int) -> None:
    """
    Writes Qt's data member 'sa_family_t sockaddr_l2::l2_family'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('l2_family', value, int)
    #  writes the data member sa_family_t sockaddr_l2::l2_family
    self.uglySide.call('ritual_set_11sockaddr_l29l2_family', value)

  @l2_psm.SET
  def _setL2_psm(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short sockaddr_l2::l2_psm'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('l2_psm', value, int)
    #  writes the data member unsigned short sockaddr_l2::l2_psm
    self.uglySide.call('ritual_set_11sockaddr_l26l2_psm', value)

  @l2_cid.SET
  def _setL2_cid(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned short sockaddr_l2::l2_cid'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('l2_cid', value, int)
    #  writes the data member unsigned short sockaddr_l2::l2_cid
    self.uglySide.call('ritual_set_11sockaddr_l26l2_cid', value)

  @l2_bdaddr_type.SET
  def _setL2_bdaddr_type(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 sockaddr_l2::l2_bdaddr_type'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('l2_bdaddr_type', value, int)
    #  writes the data member quint8 sockaddr_l2::l2_bdaddr_type
    self.uglySide.call('ritual_set_11sockaddr_l214l2_bdaddr_type', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> sockaddr_l2:
    """
    Gives a new sockaddr_l2 made by Qt's copy constructor: a C++ sockaddr_l2
    of its own, which Python owns, holding what this one holds.
    """
    return sockaddr_l2(self)

  def __deepcopy__(self, memo: dict) -> sockaddr_l2:
    """As '__copy__': C++ copies a sockaddr_l2 whole."""
    return sockaddr_l2(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'sockaddr_l2::sockaddr_l2()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/sockaddr_l2.html#sockaddr_l2
    """
    #  sockaddr_l2::sockaddr_l2()
    self._noteCreation(sockaddr_l2, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN11sockaddr_l2C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: sockaddr_l2) -> None:
    """
    Notes what was given, for Qt's 'sockaddr_l2::sockaddr_l2(const
    sockaddr_l2 &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/sockaddr_l2.html#sockaddr_l2

    Parameters
    ----------

    other : sockaddr_l2
      Passed on as a value: Qt reads the C++ sockaddr_l2, which stays
      Python's own.
    """
    #  sockaddr_l2::sockaddr_l2(const sockaddr_l2 &other)
    self._noteCreation(sockaddr_l2, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN11sockaddr_l2C1ERKS_', self._valueOf(other),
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
