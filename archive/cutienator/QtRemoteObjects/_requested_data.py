"""
RequestedData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means RequestedData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class RequestedData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's RequestedData: a plain Python object standing in
  front of one C++ RequestedData.

  C++ hands a RequestedData around as a copy, so every C++ RequestedData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's RequestedData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's RequestedData that Python
  can read are attributes, 3 in all: 'start', 'end', 'roles'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'RequestedData::~RequestedData()': the destructor: Python removes
    its C++ RequestedData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ RequestedData is created at the first use, not by
    'RequestedData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a RequestedData back gives a copy the ritual made for
    Python, in a new cute RequestedData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'RequestedData'

  #  Qt's '~RequestedData()'. Naming it makes this a value class: Python owns
  #  every C++ RequestedData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13RequestedDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's RequestedData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  start = Field()
  end = Field()
  roles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @start.GET
  def _getStart(self) -> QList[QtPrivate.ModelIndex]:
    """
    Reads Qt's data member 'QtPrivate::IndexList RequestedData::start' in
    place: what it gives stands for the member itself, and a change made
    through it changes this RequestedData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QtPrivate::IndexList RequestedData::start
    address = self.uglySide.call('ritual_get_13RequestedData5start')
    return QList[QtPrivate.ModelIndex]._cuteInside(address, self)

  @end.GET
  def _getEnd(self) -> QList[QtPrivate.ModelIndex]:
    """
    Reads Qt's data member 'QtPrivate::IndexList RequestedData::end' in
    place: what it gives stands for the member itself, and a change made
    through it changes this RequestedData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QtPrivate::IndexList RequestedData::end
    address = self.uglySide.call('ritual_get_13RequestedData3end')
    return QList[QtPrivate.ModelIndex]._cuteInside(address, self)

  @roles.GET
  def _getRoles(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> RequestedData::roles' in place: what
    it gives stands for the member itself, and a change made through it
    changes this RequestedData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> RequestedData::roles
    address = self.uglySide.call('ritual_get_13RequestedData5roles')
    return QList[int]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @start.SET
  def _setStart(self, value: QList[QtPrivate.ModelIndex]) -> None:
    """
    Writes Qt's data member 'QtPrivate::IndexList RequestedData::start'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtPrivate.ModelIndex](value)
    if not isinstance(value, QList[QtPrivate.ModelIndex]):
      raise TypeException('start', value, QList[QtPrivate.ModelIndex])
    #  writes the data member QtPrivate::IndexList RequestedData::start
    self.uglySide.call(
        'ritual_set_13RequestedData5start', self._valueOf(value),
    )

  @end.SET
  def _setEnd(self, value: QList[QtPrivate.ModelIndex]) -> None:
    """
    Writes Qt's data member 'QtPrivate::IndexList RequestedData::end'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtPrivate.ModelIndex](value)
    if not isinstance(value, QList[QtPrivate.ModelIndex]):
      raise TypeException('end', value, QList[QtPrivate.ModelIndex])
    #  writes the data member QtPrivate::IndexList RequestedData::end
    self.uglySide.call(
        'ritual_set_13RequestedData3end', self._valueOf(value),
    )

  @roles.SET
  def _setRoles(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> RequestedData::roles'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('roles', value, QList[int])
    #  writes the data member QList<int> RequestedData::roles
    self.uglySide.call(
        'ritual_set_13RequestedData5roles', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RequestedData:
    """
    Gives a new RequestedData made by Qt's copy constructor: a C++
    RequestedData of its own, which Python owns, holding what this one holds.
    """
    return RequestedData(self)

  def __deepcopy__(self, memo: dict) -> RequestedData:
    """As '__copy__': C++ copies a RequestedData whole."""
    return RequestedData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'RequestedData::RequestedData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/requesteddata.html#RequestedData
    """
    #  RequestedData::RequestedData()
    self._noteCreation(RequestedData, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN13RequestedDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RequestedData) -> None:
    """
    Notes what was given, for Qt's 'RequestedData::RequestedData(const
    RequestedData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/requesteddata.html#RequestedData

    Parameters
    ----------

    other : RequestedData
      Passed on as a value: Qt reads the C++ RequestedData, which stays
      Python's own.
    """
    #  RequestedData::RequestedData(const RequestedData &other)
    self._noteCreation(RequestedData, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN13RequestedDataC1ERKS_',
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


#  Qt's 'QList<RequestedData>': the list of RequestedData, which
#  'QList[RequestedData]' gives. It is made here, so that there is one as
#  soon as there can be a RequestedData.
QList.createSpecialization(
    RequestedData, 'value',
    make='ritual_list_make_RequestedData',
    add='ritual_list_add_RequestedData',
    size='ritual_list_size_RequestedData',
    at='ritual_list_at_RequestedData',
    drop='ritual_list_drop_RequestedData',
)
