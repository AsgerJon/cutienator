"""
Qt3DInput::QMouseHandlerData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qmousehandler_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QMouseHandlerData to be private: it declares the class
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


class QMouseHandlerData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QMouseHandlerData: a plain Python object
  standing in front of one C++ Qt3DInput::QMouseHandlerData.

  C++ hands a Qt3DInput::QMouseHandlerData around as a copy, so every C++
  Qt3DInput::QMouseHandlerData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QMouseHandlerData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QMouseHandlerData that Python can read are attributes, 1 in all:
  'mouseDeviceId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QMouseHandlerData::~QMouseHandlerData()': the
    destructor: Python removes its C++ Qt3DInput::QMouseHandlerData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QMouseHandlerData is created at the first use, not by
    'Qt3DInput::QMouseHandlerData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QMouseHandlerData back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::QMouseHandlerData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QMouseHandlerData'

  #  Qt's '~Qt3DInput::QMouseHandlerData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QMouseHandlerData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput17QMouseHandlerDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QMouseHandlerData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  mouseDeviceId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mouseDeviceId.GET
  def _getMouseDeviceId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::QMouseHandlerData::mouseDeviceId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::QMouseHandlerData. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DInput::QMouseHandlerData::mouseDeviceId
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput17QMouseHandlerData13mouseDeviceId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mouseDeviceId.SET
  def _setMouseDeviceId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::QMouseHandlerData::mouseDeviceId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('mouseDeviceId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DInput::QMouseHandlerData::mouseDeviceId
    self.uglySide.call(
        'ritual_set_9Qt3DInput17QMouseHandlerData13mouseDeviceId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMouseHandlerData:
    """
    Gives a new Qt3DInput::QMouseHandlerData made by Qt's copy constructor: a
    C++ Qt3DInput::QMouseHandlerData of its own, which Python owns, holding
    what this one holds.
    """
    return QMouseHandlerData(self)

  def __deepcopy__(self, memo: dict) -> QMouseHandlerData:
    """As '__copy__': C++ copies a Qt3DInput::QMouseHandlerData whole."""
    return QMouseHandlerData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QMouseHandlerData::QMouseHandlerData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qmousehandlerdata.html#QMouseHandlerData
    """
    #  Qt3DInput::QMouseHandlerData::QMouseHandlerData()
    self._noteCreation(QMouseHandlerData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput17QMouseHandlerDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMouseHandlerData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QMouseHandlerData::QMouseHandlerData(const
    Qt3DInput::QMouseHandlerData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qmousehandlerdata.html#QMouseHandlerData

    Parameters
    ----------

    other : QMouseHandlerData
      Passed on as a value: Qt reads the C++ Qt3DInput::QMouseHandlerData,
      which stays Python's own.
    """
    #  Qt3DInput::QMouseHandlerData::QMouseHandlerData(const
    #      Qt3DInput::QMouseHandlerData &other)
    self._noteCreation(QMouseHandlerData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput17QMouseHandlerDataC1ERKS0_',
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
