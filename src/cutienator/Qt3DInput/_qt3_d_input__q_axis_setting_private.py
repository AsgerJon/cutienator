"""
Qt3DInput::QAxisSettingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qaxissetting_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QAxisSettingPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore


class QAxisSettingPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DInput::QAxisSettingPrivate: a plain Python object
  standing in front of one C++ Qt3DInput::QAxisSettingPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DInput::QAxisSettingPrivate is built on Qt's Qt3DCore::QNodePrivate, and
  has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DInput::QAxisSettingPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::QAxisSettingPrivate that Python can read are attributes, 3 in
  all: 'm_deadZoneRadius', 'm_axes', 'm_smooth'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DInput::QAxisSettingPrivate is created at the first use, not
    by 'Qt3DInput::QAxisSettingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QAxisSettingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAxisSettingPrivate'

  #  A C++ Qt3DInput::QAxisSettingPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QAxisSettingPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QAxisSettingPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_deadZoneRadius = Field()
  m_axes = Field()
  m_smooth = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_deadZoneRadius.GET
  def _getM_deadZoneRadius(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::QAxisSettingPrivate::m_deadZoneRadius'.
    """
    #  reads the data member float
    #      Qt3DInput::QAxisSettingPrivate::m_deadZoneRadius
    return self.uglySide.call(
        'ritual_get_9Qt3DInput19QAxisSettingPrivate16m_deadZoneRadius',
    )

  @m_axes.GET
  def _getM_axes(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    Qt3DInput::QAxisSettingPrivate::m_axes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DInput::QAxisSettingPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int>
    #      Qt3DInput::QAxisSettingPrivate::m_axes
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput19QAxisSettingPrivate6m_axes',
    )
    return QList[int]._cuteInside(address, self)

  @m_smooth.GET
  def _getM_smooth(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DInput::QAxisSettingPrivate::m_smooth'.
    """
    #  reads the data member bool Qt3DInput::QAxisSettingPrivate::m_smooth
    return self.uglySide.call(
        'ritual_get_9Qt3DInput19QAxisSettingPrivate8m_smooth',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_deadZoneRadius.SET
  def _setM_deadZoneRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::QAxisSettingPrivate::m_deadZoneRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_deadZoneRadius', value, int, float)
    #  writes the data member float
    #      Qt3DInput::QAxisSettingPrivate::m_deadZoneRadius
    self.uglySide.call(
        'ritual_set_9Qt3DInput19QAxisSettingPrivate16m_deadZoneRadius',
        value,
    )

  @m_axes.SET
  def _setM_axes(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    Qt3DInput::QAxisSettingPrivate::m_axes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_axes', value, QList[int])
    #  writes the data member QList<int>
    #      Qt3DInput::QAxisSettingPrivate::m_axes
    self.uglySide.call(
        'ritual_set_9Qt3DInput19QAxisSettingPrivate6m_axes',
        self._valueOf(value),
    )

  @m_smooth.SET
  def _setM_smooth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DInput::QAxisSettingPrivate::m_smooth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_smooth', value, bool)
    #  writes the data member bool Qt3DInput::QAxisSettingPrivate::m_smooth
    self.uglySide.call(
        'ritual_set_9Qt3DInput19QAxisSettingPrivate8m_smooth', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QAxisSettingPrivate::QAxisSettingPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxissettingprivate.html
    """
    #  Qt3DInput::QAxisSettingPrivate::QAxisSettingPrivate()
    self._noteCreation(QAxisSettingPrivate, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput19QAxisSettingPrivateC1Ev',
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
