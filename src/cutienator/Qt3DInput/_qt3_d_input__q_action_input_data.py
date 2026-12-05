"""
Qt3DInput::QActionInputData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qactioninput_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QActionInputData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class QActionInputData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QActionInputData: a plain Python object
  standing in front of one C++ Qt3DInput::QActionInputData.

  C++ hands a Qt3DInput::QActionInputData around as a copy, so every C++
  Qt3DInput::QActionInputData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QActionInputData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QActionInputData that Python can read are attributes, 2 in all:
  'sourceDeviceId', 'buttons'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QActionInputData::~QActionInputData()': the destructor:
    Python removes its C++ Qt3DInput::QActionInputData by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QActionInputData is created at the first use, not by
    'Qt3DInput::QActionInputData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QActionInputData back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::QActionInputData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QActionInputData'

  #  Qt's '~Qt3DInput::QActionInputData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QActionInputData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput16QActionInputDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QActionInputData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sourceDeviceId = Field()
  buttons = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceDeviceId.GET
  def _getSourceDeviceId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::QActionInputData::sourceDeviceId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::QActionInputData. It keeps this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DInput::QActionInputData::sourceDeviceId
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput16QActionInputData14sourceDeviceId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @buttons.GET
  def _getButtons(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> Qt3DInput::QActionInputData::buttons'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DInput::QActionInputData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<int> Qt3DInput::QActionInputData::buttons
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput16QActionInputData7buttons',
    )
    return QList[int]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceDeviceId.SET
  def _setSourceDeviceId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::QActionInputData::sourceDeviceId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('sourceDeviceId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DInput::QActionInputData::sourceDeviceId
    self.uglySide.call(
        'ritual_set_9Qt3DInput16QActionInputData14sourceDeviceId',
        self._valueOf(value),
    )

  @buttons.SET
  def _setButtons(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    Qt3DInput::QActionInputData::buttons'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('buttons', value, QList[int])
    #  writes the data member QList<int> Qt3DInput::QActionInputData::buttons
    self.uglySide.call(
        'ritual_set_9Qt3DInput16QActionInputData7buttons',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QActionInputData:
    """
    Gives a new Qt3DInput::QActionInputData made by Qt's copy constructor: a
    C++ Qt3DInput::QActionInputData of its own, which Python owns, holding
    what this one holds.
    """
    return QActionInputData(self)

  def __deepcopy__(self, memo: dict) -> QActionInputData:
    """As '__copy__': C++ copies a Qt3DInput::QActionInputData whole."""
    return QActionInputData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QActionInputData::QActionInputData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qactioninputdata.html#QActionInputData
    """
    #  Qt3DInput::QActionInputData::QActionInputData()
    self._noteCreation(QActionInputData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput16QActionInputDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QActionInputData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QActionInputData::QActionInputData(const
    Qt3DInput::QActionInputData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qactioninputdata.html#QActionInputData

    Parameters
    ----------

    other : QActionInputData
      Passed on as a value: Qt reads the C++ Qt3DInput::QActionInputData,
      which stays Python's own.
    """
    #  Qt3DInput::QActionInputData::QActionInputData(const
    #      Qt3DInput::QActionInputData &other)
    self._noteCreation(QActionInputData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput16QActionInputDataC1ERKS0_',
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
