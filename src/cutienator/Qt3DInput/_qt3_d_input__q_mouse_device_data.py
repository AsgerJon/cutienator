"""
Qt3DInput::QMouseDeviceData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qmousedevice_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QMouseDeviceData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QMouseDeviceData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QMouseDeviceData: a plain Python object
  standing in front of one C++ Qt3DInput::QMouseDeviceData.

  C++ hands a Qt3DInput::QMouseDeviceData around as a copy, so every C++
  Qt3DInput::QMouseDeviceData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QMouseDeviceData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QMouseDeviceData that Python can read are attributes, 1 in all:
  'sensitivity'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QMouseDeviceData::~QMouseDeviceData()': the destructor:
    Python removes its C++ Qt3DInput::QMouseDeviceData by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QMouseDeviceData is created at the first use, not by
    'Qt3DInput::QMouseDeviceData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QMouseDeviceData back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::QMouseDeviceData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QMouseDeviceData'

  #  Qt's '~Qt3DInput::QMouseDeviceData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QMouseDeviceData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput16QMouseDeviceDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QMouseDeviceData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sensitivity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sensitivity.GET
  def _getSensitivity(self) -> float:
    """
    Reads Qt's data member 'float Qt3DInput::QMouseDeviceData::sensitivity'.
    """
    #  reads the data member float Qt3DInput::QMouseDeviceData::sensitivity
    return self.uglySide.call(
        'ritual_get_9Qt3DInput16QMouseDeviceData11sensitivity',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sensitivity.SET
  def _setSensitivity(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DInput::QMouseDeviceData::sensitivity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('sensitivity', value, int, float)
    #  writes the data member float Qt3DInput::QMouseDeviceData::sensitivity
    self.uglySide.call(
        'ritual_set_9Qt3DInput16QMouseDeviceData11sensitivity', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMouseDeviceData:
    """
    Gives a new Qt3DInput::QMouseDeviceData made by Qt's copy constructor: a
    C++ Qt3DInput::QMouseDeviceData of its own, which Python owns, holding
    what this one holds.
    """
    return QMouseDeviceData(self)

  def __deepcopy__(self, memo: dict) -> QMouseDeviceData:
    """As '__copy__': C++ copies a Qt3DInput::QMouseDeviceData whole."""
    return QMouseDeviceData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QMouseDeviceData::QMouseDeviceData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qmousedevicedata.html#QMouseDeviceData
    """
    #  Qt3DInput::QMouseDeviceData::QMouseDeviceData()
    self._noteCreation(QMouseDeviceData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput16QMouseDeviceDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMouseDeviceData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QMouseDeviceData::QMouseDeviceData(const
    Qt3DInput::QMouseDeviceData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qmousedevicedata.html#QMouseDeviceData

    Parameters
    ----------

    other : QMouseDeviceData
      Passed on as a value: Qt reads the C++ Qt3DInput::QMouseDeviceData,
      which stays Python's own.
    """
    #  Qt3DInput::QMouseDeviceData::QMouseDeviceData(const
    #      Qt3DInput::QMouseDeviceData &other)
    self._noteCreation(QMouseDeviceData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput16QMouseDeviceDataC1ERKS0_',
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
