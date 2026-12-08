"""
Qt3DInput::QAbstractAxisInputData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qabstractaxisinput_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::QAbstractAxisInputData to be private: it declares the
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


class QAbstractAxisInputData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QAbstractAxisInputData: a plain Python
  object standing in front of one C++ Qt3DInput::QAbstractAxisInputData.

  C++ hands a Qt3DInput::QAbstractAxisInputData around as a copy, so every
  C++ Qt3DInput::QAbstractAxisInputData behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QAbstractAxisInputData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QAbstractAxisInputData that Python can read are attributes, 1 in
  all: 'sourceDeviceId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QAbstractAxisInputData::~QAbstractAxisInputData()': the
    destructor: Python removes its C++ Qt3DInput::QAbstractAxisInputData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QAbstractAxisInputData is created at the first use,
    not by 'Qt3DInput::QAbstractAxisInputData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QAbstractAxisInputData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DInput::QAbstractAxisInputData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAbstractAxisInputData'

  #  Qt's '~Qt3DInput::QAbstractAxisInputData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DInput::QAbstractAxisInputData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput22QAbstractAxisInputDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QAbstractAxisInputData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sourceDeviceId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceDeviceId.GET
  def _getSourceDeviceId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::QAbstractAxisInputData::sourceDeviceId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DInput::QAbstractAxisInputData. It keeps this object alive while
    it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DInput::QAbstractAxisInputData::sourceDeviceId
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput22QAbstractAxisInputData14sourceDeviceId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceDeviceId.SET
  def _setSourceDeviceId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::QAbstractAxisInputData::sourceDeviceId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('sourceDeviceId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DInput::QAbstractAxisInputData::sourceDeviceId
    self.uglySide.call(
        'ritual_set_9Qt3DInput22QAbstractAxisInputData14sourceDeviceId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAbstractAxisInputData:
    """
    Gives a new Qt3DInput::QAbstractAxisInputData made by Qt's copy
    constructor: a C++ Qt3DInput::QAbstractAxisInputData of its own, which
    Python owns, holding what this one holds.
    """
    return QAbstractAxisInputData(self)

  def __deepcopy__(self, memo: dict) -> QAbstractAxisInputData:
    """As '__copy__': C++ copies a Qt3DInput::QAbstractAxisInputData whole."""
    return QAbstractAxisInputData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAbstractAxisInputData::QAbstractAxisInputData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractaxisinputdata.html
    """
    #  Qt3DInput::QAbstractAxisInputData::QAbstractAxisInputData()
    self._noteCreation(QAbstractAxisInputData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput22QAbstractAxisInputDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAbstractAxisInputData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAbstractAxisInputData::QAbstractAxisInputData(const
    Qt3DInput::QAbstractAxisInputData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractaxisinputdata.html

    Parameters
    ----------

    other : QAbstractAxisInputData
      Passed on as a value: Qt reads the C++
      Qt3DInput::QAbstractAxisInputData, which stays Python's own.
    """
    #  Qt3DInput::QAbstractAxisInputData::QAbstractAxisInputData(const
    #      Qt3DInput::QAbstractAxisInputData &other)
    self._noteCreation(QAbstractAxisInputData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput22QAbstractAxisInputDataC1ERKS0_',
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
