"""
hci_conn_list_req binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/bluez_data_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means hci_conn_list_req to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class hci_conn_list_req(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's hci_conn_list_req: a plain Python object standing in
  front of one C++ hci_conn_list_req.

  C++ hands a hci_conn_list_req around as a copy, so every C++
  hci_conn_list_req behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's hci_conn_list_req yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's hci_conn_list_req that
  Python can read are attributes, 2 in all: 'dev_id', 'conn_num'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'hci_conn_list_req::~hci_conn_list_req()': the destructor: Python
    removes its C++ hci_conn_list_req by it, and has no other use for it.

  What to expect
  --------------

  - The C++ hci_conn_list_req is created at the first use, not by
    'hci_conn_list_req(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a hci_conn_list_req back gives a copy the ritual made
    for Python, in a new cute hci_conn_list_req.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'hci_conn_list_req'

  #  Qt's '~hci_conn_list_req()'. Naming it makes this a value class: Python
  #  owns every C++ hci_conn_list_req behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17hci_conn_list_reqD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's hci_conn_list_req, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  dev_id = Field()
  conn_num = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev_id.GET
  def _getDev_id(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_conn_list_req::dev_id'.
    """
    #  reads the data member quint16 hci_conn_list_req::dev_id
    return self.uglySide.call('ritual_get_17hci_conn_list_req6dev_id')

  @conn_num.GET
  def _getConn_num(self) -> int:
    """
    Reads Qt's data member 'quint16 hci_conn_list_req::conn_num'.
    """
    #  reads the data member quint16 hci_conn_list_req::conn_num
    return self.uglySide.call('ritual_get_17hci_conn_list_req8conn_num')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev_id.SET
  def _setDev_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_conn_list_req::dev_id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dev_id', value, int)
    #  writes the data member quint16 hci_conn_list_req::dev_id
    self.uglySide.call('ritual_set_17hci_conn_list_req6dev_id', value)

  @conn_num.SET
  def _setConn_num(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 hci_conn_list_req::conn_num'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('conn_num', value, int)
    #  writes the data member quint16 hci_conn_list_req::conn_num
    self.uglySide.call('ritual_set_17hci_conn_list_req8conn_num', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> hci_conn_list_req:
    """
    Gives a new hci_conn_list_req made by Qt's copy constructor: a C++
    hci_conn_list_req of its own, which Python owns, holding what this one
    holds.
    """
    return hci_conn_list_req(self)

  def __deepcopy__(self, memo: dict) -> hci_conn_list_req:
    """As '__copy__': C++ copies a hci_conn_list_req whole."""
    return hci_conn_list_req(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'hci_conn_list_req::hci_conn_list_req()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/hci_conn_list_req.html#hci_conn_list_req
    """
    #  hci_conn_list_req::hci_conn_list_req()
    self._noteCreation(hci_conn_list_req, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN17hci_conn_list_reqC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: hci_conn_list_req) -> None:
    """
    Notes what was given, for Qt's
    'hci_conn_list_req::hci_conn_list_req(const hci_conn_list_req &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/hci_conn_list_req.html#hci_conn_list_req

    Parameters
    ----------

    other : hci_conn_list_req
      Passed on as a value: Qt reads the C++ hci_conn_list_req, which stays
      Python's own.
    """
    #  hci_conn_list_req::hci_conn_list_req(const hci_conn_list_req &other)
    self._noteCreation(hci_conn_list_req, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN17hci_conn_list_reqC1ERKS_',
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
