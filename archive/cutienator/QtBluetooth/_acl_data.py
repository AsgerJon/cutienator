"""
AclData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means AclData to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class AclData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's AclData: a plain Python object standing in front of
  one C++ AclData.

  C++ hands a AclData around as a copy, so every C++ AclData behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's AclData yet. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's AclData that Python can read are
  attributes, 4 in all: 'handle', 'pbFlag', 'bcFlag', 'dataLen'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'AclData::~AclData()': the destructor: Python removes its C++
    AclData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ AclData is created at the first use, not by 'AclData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a AclData back gives a copy the ritual made for Python,
    in a new cute AclData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'AclData'

  #  Qt's '~AclData()'. Naming it makes this a value class: Python owns every
  #  C++ AclData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7AclDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's AclData, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  handle = Field()
  pbFlag = Field()
  bcFlag = Field()
  dataLen = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @handle.GET
  def _getHandle(self) -> int:
    """
    Reads Qt's data member 'quint16 AclData::handle'.
    """
    #  reads the data member quint16 AclData::handle
    return self.uglySide.call('ritual_get_7AclData6handle')

  @pbFlag.GET
  def _getPbFlag(self) -> int:
    """
    Reads Qt's data member 'quint16 AclData::pbFlag'.
    """
    #  reads the data member quint16 AclData::pbFlag
    return self.uglySide.call('ritual_get_7AclData6pbFlag')

  @bcFlag.GET
  def _getBcFlag(self) -> int:
    """
    Reads Qt's data member 'quint16 AclData::bcFlag'.
    """
    #  reads the data member quint16 AclData::bcFlag
    return self.uglySide.call('ritual_get_7AclData6bcFlag')

  @dataLen.GET
  def _getDataLen(self) -> int:
    """
    Reads Qt's data member 'quint16 AclData::dataLen'.
    """
    #  reads the data member quint16 AclData::dataLen
    return self.uglySide.call('ritual_get_7AclData7dataLen')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @handle.SET
  def _setHandle(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 AclData::handle'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('handle', value, int)
    #  writes the data member quint16 AclData::handle
    self.uglySide.call('ritual_set_7AclData6handle', value)

  @pbFlag.SET
  def _setPbFlag(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 AclData::pbFlag'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pbFlag', value, int)
    #  writes the data member quint16 AclData::pbFlag
    self.uglySide.call('ritual_set_7AclData6pbFlag', value)

  @bcFlag.SET
  def _setBcFlag(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 AclData::bcFlag'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bcFlag', value, int)
    #  writes the data member quint16 AclData::bcFlag
    self.uglySide.call('ritual_set_7AclData6bcFlag', value)

  @dataLen.SET
  def _setDataLen(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 AclData::dataLen'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dataLen', value, int)
    #  writes the data member quint16 AclData::dataLen
    self.uglySide.call('ritual_set_7AclData7dataLen', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AclData:
    """
    Gives a new AclData made by Qt's copy constructor: a C++ AclData of its
    own, which Python owns, holding what this one holds.
    """
    return AclData(self)

  def __deepcopy__(self, memo: dict) -> AclData:
    """As '__copy__': C++ copies a AclData whole."""
    return AclData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'AclData::AclData()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/acldata.html#AclData
    """
    #  AclData::AclData()
    self._noteCreation(AclData, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN7AclDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AclData) -> None:
    """
    Notes what was given, for Qt's 'AclData::AclData(const AclData &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/acldata.html#AclData

    Parameters
    ----------

    other : AclData
      Passed on as a value: Qt reads the C++ AclData, which stays Python's
      own.
    """
    #  AclData::AclData(const AclData &other)
    self._noteCreation(AclData, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN7AclDataC1ERKS_', self._valueOf(other),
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
