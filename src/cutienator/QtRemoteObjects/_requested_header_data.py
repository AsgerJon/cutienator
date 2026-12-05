"""
RequestedHeaderData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means RequestedHeaderData to be private: it declares the class in a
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
from ..QtCore import Qt, QList


class RequestedHeaderData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's RequestedHeaderData: a plain Python object standing
  in front of one C++ RequestedHeaderData.

  C++ hands a RequestedHeaderData around as a copy, so every C++
  RequestedHeaderData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's RequestedHeaderData yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's RequestedHeaderData that
  Python can read are attributes, 3 in all: 'role', 'section', 'orientation';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'RequestedHeaderData::~RequestedHeaderData()': the destructor:
    Python removes its C++ RequestedHeaderData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ RequestedHeaderData is created at the first use, not by
    'RequestedHeaderData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a RequestedHeaderData back gives a copy the ritual made
    for Python, in a new cute RequestedHeaderData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'RequestedHeaderData'

  #  Qt's '~RequestedHeaderData()'. Naming it makes this a value class:
  #  Python owns every C++ RequestedHeaderData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19RequestedHeaderDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's RequestedHeaderData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  role = Field()
  section = Field()
  orientation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @role.GET
  def _getRole(self) -> int:
    """
    Reads Qt's data member 'int RequestedHeaderData::role'.
    """
    #  reads the data member int RequestedHeaderData::role
    return self.uglySide.call('ritual_get_19RequestedHeaderData4role')

  @section.GET
  def _getSection(self) -> int:
    """
    Reads Qt's data member 'int RequestedHeaderData::section'.
    """
    #  reads the data member int RequestedHeaderData::section
    return self.uglySide.call('ritual_get_19RequestedHeaderData7section')

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    RequestedHeaderData::orientation'.
    """
    #  reads the data member Qt::Orientation RequestedHeaderData::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_19RequestedHeaderData11orientation',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @role.SET
  def _setRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int RequestedHeaderData::role'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('role', value, int)
    #  writes the data member int RequestedHeaderData::role
    self.uglySide.call('ritual_set_19RequestedHeaderData4role', value)

  @section.SET
  def _setSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int RequestedHeaderData::section'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('section', value, int)
    #  writes the data member int RequestedHeaderData::section
    self.uglySide.call('ritual_set_19RequestedHeaderData7section', value)

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    RequestedHeaderData::orientation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      RequestedHeaderData::orientation
    self.uglySide.call(
        'ritual_set_19RequestedHeaderData11orientation', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RequestedHeaderData:
    """
    Gives a new RequestedHeaderData made by Qt's copy constructor: a C++
    RequestedHeaderData of its own, which Python owns, holding what this one
    holds.
    """
    return RequestedHeaderData(self)

  def __deepcopy__(self, memo: dict) -> RequestedHeaderData:
    """As '__copy__': C++ copies a RequestedHeaderData whole."""
    return RequestedHeaderData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'RequestedHeaderData::RequestedHeaderData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/requestedheaderdata.html#RequestedHeaderData
    """
    #  RequestedHeaderData::RequestedHeaderData()
    self._noteCreation(RequestedHeaderData, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN19RequestedHeaderDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RequestedHeaderData) -> None:
    """
    Notes what was given, for Qt's
    'RequestedHeaderData::RequestedHeaderData(const RequestedHeaderData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/requestedheaderdata.html#RequestedHeaderData

    Parameters
    ----------

    other : RequestedHeaderData
      Passed on as a value: Qt reads the C++ RequestedHeaderData, which stays
      Python's own.
    """
    #  RequestedHeaderData::RequestedHeaderData(const RequestedHeaderData
    #      &other)
    self._noteCreation(RequestedHeaderData, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN19RequestedHeaderDataC1ERKS_',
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


#  Qt's 'QList<RequestedHeaderData>': the list of RequestedHeaderData, which
#  'QList[RequestedHeaderData]' gives. It is made here, so that there is one
#  as soon as there can be a RequestedHeaderData.
QList.createSpecialization(
    RequestedHeaderData, 'value',
    make='ritual_list_make_RequestedHeaderData',
    add='ritual_list_add_RequestedHeaderData',
    size='ritual_list_size_RequestedHeaderData',
    at='ritual_list_at_RequestedHeaderData',
    drop='ritual_list_drop_RequestedHeaderData',
)
