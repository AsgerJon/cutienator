"""
Qt3DInput::QLogicalDeviceData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qlogicaldevice_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QLogicalDeviceData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class QLogicalDeviceData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QLogicalDeviceData: a plain Python object
  standing in front of one C++ Qt3DInput::QLogicalDeviceData.

  C++ hands a Qt3DInput::QLogicalDeviceData around as a copy, so every C++
  Qt3DInput::QLogicalDeviceData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QLogicalDeviceData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QLogicalDeviceData that Python can read are attributes, 2 in
  all: 'actionIds', 'axisIds'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QLogicalDeviceData::~QLogicalDeviceData()': the
    destructor: Python removes its C++ Qt3DInput::QLogicalDeviceData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QLogicalDeviceData is created at the first use, not by
    'Qt3DInput::QLogicalDeviceData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QLogicalDeviceData back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::QLogicalDeviceData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QLogicalDeviceData'

  #  Qt's '~Qt3DInput::QLogicalDeviceData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QLogicalDeviceData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput18QLogicalDeviceDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QLogicalDeviceData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  actionIds = Field()
  axisIds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @actionIds.GET
  def _getActionIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::QLogicalDeviceData::actionIds' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DInput::QLogicalDeviceData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::QLogicalDeviceData::actionIds
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput18QLogicalDeviceData9actionIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @axisIds.GET
  def _getAxisIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::QLogicalDeviceData::axisIds' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DInput::QLogicalDeviceData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::QLogicalDeviceData::axisIds
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput18QLogicalDeviceData7axisIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @actionIds.SET
  def _setActionIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::QLogicalDeviceData::actionIds'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('actionIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::QLogicalDeviceData::actionIds
    self.uglySide.call(
        'ritual_set_9Qt3DInput18QLogicalDeviceData9actionIds',
        self._valueOf(value),
    )

  @axisIds.SET
  def _setAxisIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::QLogicalDeviceData::axisIds'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('axisIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::QLogicalDeviceData::axisIds
    self.uglySide.call(
        'ritual_set_9Qt3DInput18QLogicalDeviceData7axisIds',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLogicalDeviceData:
    """
    Gives a new Qt3DInput::QLogicalDeviceData made by Qt's copy constructor:
    a C++ Qt3DInput::QLogicalDeviceData of its own, which Python owns,
    holding what this one holds.
    """
    return QLogicalDeviceData(self)

  def __deepcopy__(self, memo: dict) -> QLogicalDeviceData:
    """As '__copy__': C++ copies a Qt3DInput::QLogicalDeviceData whole."""
    return QLogicalDeviceData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QLogicalDeviceData::QLogicalDeviceData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qlogicaldevicedata.html
    """
    #  Qt3DInput::QLogicalDeviceData::QLogicalDeviceData()
    self._noteCreation(QLogicalDeviceData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput18QLogicalDeviceDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLogicalDeviceData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QLogicalDeviceData::QLogicalDeviceData(const
    Qt3DInput::QLogicalDeviceData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qlogicaldevicedata.html

    Parameters
    ----------

    other : QLogicalDeviceData
      Passed on as a value: Qt reads the C++ Qt3DInput::QLogicalDeviceData,
      which stays Python's own.
    """
    #  Qt3DInput::QLogicalDeviceData::QLogicalDeviceData(const
    #      Qt3DInput::QLogicalDeviceData &other)
    self._noteCreation(QLogicalDeviceData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput18QLogicalDeviceDataC1ERKS0_',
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
