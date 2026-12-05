"""
L2CapHeader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means L2CapHeader to be private: it declares the class in a header it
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


class L2CapHeader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's L2CapHeader: a plain Python object standing in front
  of one C++ L2CapHeader.

  C++ hands a L2CapHeader around as a copy, so every C++ L2CapHeader behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's L2CapHeader yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's L2CapHeader that Python can read
  are attributes, 2 in all: 'length', 'channelId'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'L2CapHeader::~L2CapHeader()': the destructor: Python removes its
    C++ L2CapHeader by it, and has no other use for it.

  What to expect
  --------------

  - The C++ L2CapHeader is created at the first use, not by
    'L2CapHeader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a L2CapHeader back gives a copy the ritual made for
    Python, in a new cute L2CapHeader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'L2CapHeader'

  #  Qt's '~L2CapHeader()'. Naming it makes this a value class: Python owns
  #  every C++ L2CapHeader behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11L2CapHeaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's L2CapHeader, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  length = Field()
  channelId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @length.GET
  def _getLength(self) -> int:
    """
    Reads Qt's data member 'quint16 L2CapHeader::length'.
    """
    #  reads the data member quint16 L2CapHeader::length
    return self.uglySide.call('ritual_get_11L2CapHeader6length')

  @channelId.GET
  def _getChannelId(self) -> int:
    """
    Reads Qt's data member 'quint16 L2CapHeader::channelId'.
    """
    #  reads the data member quint16 L2CapHeader::channelId
    return self.uglySide.call('ritual_get_11L2CapHeader9channelId')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @length.SET
  def _setLength(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 L2CapHeader::length'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('length', value, int)
    #  writes the data member quint16 L2CapHeader::length
    self.uglySide.call('ritual_set_11L2CapHeader6length', value)

  @channelId.SET
  def _setChannelId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 L2CapHeader::channelId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('channelId', value, int)
    #  writes the data member quint16 L2CapHeader::channelId
    self.uglySide.call('ritual_set_11L2CapHeader9channelId', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> L2CapHeader:
    """
    Gives a new L2CapHeader made by Qt's copy constructor: a C++ L2CapHeader
    of its own, which Python owns, holding what this one holds.
    """
    return L2CapHeader(self)

  def __deepcopy__(self, memo: dict) -> L2CapHeader:
    """As '__copy__': C++ copies a L2CapHeader whole."""
    return L2CapHeader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'L2CapHeader::L2CapHeader()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/l2capheader.html#L2CapHeader
    """
    #  L2CapHeader::L2CapHeader()
    self._noteCreation(L2CapHeader, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN11L2CapHeaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: L2CapHeader) -> None:
    """
    Notes what was given, for Qt's 'L2CapHeader::L2CapHeader(const
    L2CapHeader &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/l2capheader.html#L2CapHeader

    Parameters
    ----------

    other : L2CapHeader
      Passed on as a value: Qt reads the C++ L2CapHeader, which stays
      Python's own.
    """
    #  L2CapHeader::L2CapHeader(const L2CapHeader &other)
    self._noteCreation(L2CapHeader, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN11L2CapHeaderC1ERKS_', self._valueOf(other),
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
