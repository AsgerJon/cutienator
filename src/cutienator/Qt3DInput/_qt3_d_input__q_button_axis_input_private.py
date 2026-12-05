"""
Qt3DInput::QButtonAxisInputPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qbuttonaxisinput_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::QButtonAxisInputPrivate to be private: it declares the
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
from . import Qt3DInput


class QButtonAxisInputPrivate(Qt3DInput.QAbstractAxisInputPrivate):
  """
  The cute side of Qt's Qt3DInput::QButtonAxisInputPrivate: a plain Python
  object standing in front of one C++ Qt3DInput::QButtonAxisInputPrivate.

  It is built on the cute 'Qt3DInput::QAbstractAxisInputPrivate', as Qt's
  Qt3DInput::QButtonAxisInputPrivate is built on Qt's
  Qt3DInput::QAbstractAxisInputPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DInput::QButtonAxisInputPrivate yet. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::QButtonAxisInputPrivate that Python can read are attributes, 4
  in all: 'm_buttons', 'm_scale', 'm_acceleration', 'm_deceleration'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DInput::QButtonAxisInputPrivate is created at the first use,
    not by 'Qt3DInput::QButtonAxisInputPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QButtonAxisInputPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QButtonAxisInputPrivate'

  #  A C++ Qt3DInput::QButtonAxisInputPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QButtonAxisInputPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QButtonAxisInputPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_buttons = Field()
  m_scale = Field()
  m_acceleration = Field()
  m_deceleration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buttons.GET
  def _getM_buttons(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    Qt3DInput::QButtonAxisInputPrivate::m_buttons' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::QButtonAxisInputPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<int>
    #      Qt3DInput::QButtonAxisInputPrivate::m_buttons
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput23QButtonAxisInputPrivate9m_buttons',
    )
    return QList[int]._cuteInside(address, self)

  @m_scale.GET
  def _getM_scale(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::QButtonAxisInputPrivate::m_scale'.
    """
    #  reads the data member float
    #      Qt3DInput::QButtonAxisInputPrivate::m_scale
    return self.uglySide.call(
        'ritual_get_9Qt3DInput23QButtonAxisInputPrivate7m_scale',
    )

  @m_acceleration.GET
  def _getM_acceleration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::QButtonAxisInputPrivate::m_acceleration'.
    """
    #  reads the data member float
    #      Qt3DInput::QButtonAxisInputPrivate::m_acceleration
    return self.uglySide.call(
        'ritual_get_9Qt3DInput23QButtonAxisInputPrivate14m_acceleration',
    )

  @m_deceleration.GET
  def _getM_deceleration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::QButtonAxisInputPrivate::m_deceleration'.
    """
    #  reads the data member float
    #      Qt3DInput::QButtonAxisInputPrivate::m_deceleration
    return self.uglySide.call(
        'ritual_get_9Qt3DInput23QButtonAxisInputPrivate14m_deceleration',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buttons.SET
  def _setM_buttons(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    Qt3DInput::QButtonAxisInputPrivate::m_buttons'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_buttons', value, QList[int])
    #  writes the data member QList<int>
    #      Qt3DInput::QButtonAxisInputPrivate::m_buttons
    self.uglySide.call(
        'ritual_set_9Qt3DInput23QButtonAxisInputPrivate9m_buttons',
        self._valueOf(value),
    )

  @m_scale.SET
  def _setM_scale(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::QButtonAxisInputPrivate::m_scale'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scale', value, int, float)
    #  writes the data member float
    #      Qt3DInput::QButtonAxisInputPrivate::m_scale
    self.uglySide.call(
        'ritual_set_9Qt3DInput23QButtonAxisInputPrivate7m_scale', value,
    )

  @m_acceleration.SET
  def _setM_acceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::QButtonAxisInputPrivate::m_acceleration'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_acceleration', value, int, float)
    #  writes the data member float
    #      Qt3DInput::QButtonAxisInputPrivate::m_acceleration
    self.uglySide.call(
        'ritual_set_9Qt3DInput23QButtonAxisInputPrivate14m_acceleration',
        value,
    )

  @m_deceleration.SET
  def _setM_deceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::QButtonAxisInputPrivate::m_deceleration'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_deceleration', value, int, float)
    #  writes the data member float
    #      Qt3DInput::QButtonAxisInputPrivate::m_deceleration
    self.uglySide.call(
        'ritual_set_9Qt3DInput23QButtonAxisInputPrivate14m_deceleration',
        value,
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
    'Qt3DInput::QButtonAxisInputPrivate::QButtonAxisInputPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qbuttonaxisinputprivate.html
    """
    #  Qt3DInput::QButtonAxisInputPrivate::QButtonAxisInputPrivate()
    self._noteCreation(QButtonAxisInputPrivate, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput23QButtonAxisInputPrivateC1Ev',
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
