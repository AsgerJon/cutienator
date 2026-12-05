"""
Qt3DInput::QAbstractPhysicalDeviceProxyData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qabstractphysicaldeviceproxy_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DInput::QAbstractPhysicalDeviceProxyData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAbstractPhysicalDeviceProxyData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QAbstractPhysicalDeviceProxyData: a plain
  Python object standing in front of one C++
  Qt3DInput::QAbstractPhysicalDeviceProxyData.

  C++ hands a Qt3DInput::QAbstractPhysicalDeviceProxyData around as a copy,
  so every C++ Qt3DInput::QAbstractPhysicalDeviceProxyData behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QAbstractPhysicalDeviceProxyData yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QAbstractPhysicalDeviceProxyData that Python can read are
  attributes, 1 in all: 'deviceName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QAbstractPhysicalDeviceProxyData::
    ~QAbstractPhysicalDeviceProxyData()': the destructor: Python removes its
    C++ Qt3DInput::QAbstractPhysicalDeviceProxyData by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::QAbstractPhysicalDeviceProxyData is created at the
    first use, not by 'Qt3DInput::QAbstractPhysicalDeviceProxyData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QAbstractPhysicalDeviceProxyData back
    gives a copy the ritual made for Python, in a new cute
    Qt3DInput::QAbstractPhysicalDeviceProxyData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAbstractPhysicalDeviceProxyData'

  #  Qt's '~Qt3DInput::QAbstractPhysicalDeviceProxyData()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DInput::QAbstractPhysicalDeviceProxyData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN9Qt3DInput32QAbstractPhysicalDeviceProxyDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QAbstractPhysicalDeviceProxyData,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  deviceName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deviceName.GET
  def _getDeviceName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DInput::QAbstractPhysicalDeviceProxyData::deviceName'.
    """
    #  reads the data member QString
    #      Qt3DInput::QAbstractPhysicalDeviceProxyData::deviceName
    return self.uglySide.call(
        'ritual_get_9Qt3DInput32QAbstractPhysicalDeviceProxyData10deviceNam'
        'e',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deviceName.SET
  def _setDeviceName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DInput::QAbstractPhysicalDeviceProxyData::deviceName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('deviceName', value, str)
    #  writes the data member QString
    #      Qt3DInput::QAbstractPhysicalDeviceProxyData::deviceName
    self.uglySide.call(
        'ritual_set_9Qt3DInput32QAbstractPhysicalDeviceProxyData10deviceNam'
        'e',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAbstractPhysicalDeviceProxyData:
    """
    Gives a new Qt3DInput::QAbstractPhysicalDeviceProxyData made by Qt's copy
    constructor: a C++ Qt3DInput::QAbstractPhysicalDeviceProxyData of its
    own, which Python owns, holding what this one holds.
    """
    return QAbstractPhysicalDeviceProxyData(self)

  def __deepcopy__(self, memo: dict) -> QAbstractPhysicalDeviceProxyData:
    """As '__copy__': C++ copies a Qt3DInput::QAbstractPhysicalDeviceProxyData whole."""
    return QAbstractPhysicalDeviceProxyData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAbstractPhysicalDeviceProxyData::
    QAbstractPhysicalDeviceProxyData()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldeviceproxydata.html
    """
    #  Qt3DInput::QAbstractPhysicalDeviceProxyData::
    #      QAbstractPhysicalDeviceProxyData()
    self._noteCreation(
        QAbstractPhysicalDeviceProxyData, lambda: Rituals.callFrom(
            'Qt3DInput',
            'ritual_ZN9Qt3DInput32QAbstractPhysicalDeviceProxyDataC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QAbstractPhysicalDeviceProxyData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAbstractPhysicalDeviceProxyData::
    QAbstractPhysicalDeviceProxyData(const
    Qt3DInput::QAbstractPhysicalDeviceProxyData &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractphysicaldeviceproxydata.html

    Parameters
    ----------

    other : QAbstractPhysicalDeviceProxyData
      Passed on as a value: Qt reads the C++
      Qt3DInput::QAbstractPhysicalDeviceProxyData, which stays Python's own.
    """
    #  Qt3DInput::QAbstractPhysicalDeviceProxyData::
    #      QAbstractPhysicalDeviceProxyData(const
    #      Qt3DInput::QAbstractPhysicalDeviceProxyData &other)
    self._noteCreation(
        QAbstractPhysicalDeviceProxyData, lambda: Rituals.callFrom(
            'Qt3DInput',
            'ritual_ZN9Qt3DInput32QAbstractPhysicalDeviceProxyDataC1ERKS0_',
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
