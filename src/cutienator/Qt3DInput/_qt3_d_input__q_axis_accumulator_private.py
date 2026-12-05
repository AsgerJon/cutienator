"""
Qt3DInput::QAxisAccumulatorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qaxisaccumulator_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::QAxisAccumulatorPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAxisAccumulatorPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DInput::QAxisAccumulatorPrivate: a plain Python
  object standing in front of one C++ Qt3DInput::QAxisAccumulatorPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DInput::QAxisAccumulatorPrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::QAxisAccumulatorPrivate that has a ritual
  and that Python can call so far, 3 names in all: 'q_func', 'setValue',
  'setVelocity'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's Qt3DInput::QAxisAccumulatorPrivate that Python can
  read are attributes, 5 in all: 'm_sourceAxis', 'm_sourceAxisType',
  'm_scale', 'm_value', 'm_velocity'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAxisAccumulator
    *Qt3DInput::QAxisAccumulatorPrivate::q_func() const': takes in Python
    what 'QAxisAccumulator *Qt3DInput::QAxisAccumulatorPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DInput::QAxisAccumulatorPrivate is created at the first use,
    not by 'Qt3DInput::QAxisAccumulatorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QAxisAccumulatorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAxisAccumulatorPrivate'

  #  A C++ Qt3DInput::QAxisAccumulatorPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QAxisAccumulatorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QAxisAccumulatorPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sourceAxis = Field()
  m_sourceAxisType = Field()
  m_scale = Field()
  m_value = Field()
  m_velocity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceAxis.GET
  def _getM_sourceAxis(self) -> Optional[Qt3DInput.QAxis]:
    """
    Reads Qt's data member 'Qt3DInput::QAxis *
    Qt3DInput::QAxisAccumulatorPrivate::m_sourceAxis'.
    """
    #  reads the data member QAxis *
    #      Qt3DInput::QAxisAccumulatorPrivate::m_sourceAxis
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput23QAxisAccumulatorPrivate12m_sourceAxis',
    )
    return Qt3DInput.QAxis._cuteAt(address)

  @m_sourceAxisType.GET
  def _getM_sourceAxisType(
      self,
  ) -> Qt3DInput.QAxisAccumulator.SourceAxisType:
    """
    Reads Qt's data member 'Qt3DInput::QAxisAccumulator::SourceAxisType
    Qt3DInput::QAxisAccumulatorPrivate::m_sourceAxisType'.
    """
    #  reads the data member QAxisAccumulator::SourceAxisType
    #      Qt3DInput::QAxisAccumulatorPrivate::m_sourceAxisType
    return Qt3DInput.QAxisAccumulator.SourceAxisType(self.uglySide.call(
        'ritual_get_9Qt3DInput23QAxisAccumulatorPrivate16m_sourceAxisType',
    ))

  @m_scale.GET
  def _getM_scale(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::QAxisAccumulatorPrivate::m_scale'.
    """
    #  reads the data member float
    #      Qt3DInput::QAxisAccumulatorPrivate::m_scale
    return self.uglySide.call(
        'ritual_get_9Qt3DInput23QAxisAccumulatorPrivate7m_scale',
    )

  @m_value.GET
  def _getM_value(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::QAxisAccumulatorPrivate::m_value'.
    """
    #  reads the data member float
    #      Qt3DInput::QAxisAccumulatorPrivate::m_value
    return self.uglySide.call(
        'ritual_get_9Qt3DInput23QAxisAccumulatorPrivate7m_value',
    )

  @m_velocity.GET
  def _getM_velocity(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::QAxisAccumulatorPrivate::m_velocity'.
    """
    #  reads the data member float
    #      Qt3DInput::QAxisAccumulatorPrivate::m_velocity
    return self.uglySide.call(
        'ritual_get_9Qt3DInput23QAxisAccumulatorPrivate10m_velocity',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceAxis.SET
  def _setM_sourceAxis(self, value: Qt3DInput.QAxis) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAxis *
    Qt3DInput::QAxisAccumulatorPrivate::m_sourceAxis'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAxis, NoneType)):
      raise TypeException('m_sourceAxis', value, Qt3DInput.QAxis, NoneType)
    #  writes the data member QAxis *
    #      Qt3DInput::QAxisAccumulatorPrivate::m_sourceAxis
    self.uglySide.call(
        'ritual_set_9Qt3DInput23QAxisAccumulatorPrivate12m_sourceAxis',
        self._addressOf(value),
    )

  @m_sourceAxisType.SET
  def _setM_sourceAxisType(
      self,
      value: Qt3DInput.QAxisAccumulator.SourceAxisType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAxisAccumulator::SourceAxisType
    Qt3DInput::QAxisAccumulatorPrivate::m_sourceAxisType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DInput.QAxisAccumulator.SourceAxisType):
      raise TypeException(
          'm_sourceAxisType', value, Qt3DInput.QAxisAccumulator.SourceAxisType)
    #  writes the data member QAxisAccumulator::SourceAxisType
    #      Qt3DInput::QAxisAccumulatorPrivate::m_sourceAxisType
    self.uglySide.call(
        'ritual_set_9Qt3DInput23QAxisAccumulatorPrivate16m_sourceAxisType',
        value.value,
    )

  @m_scale.SET
  def _setM_scale(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::QAxisAccumulatorPrivate::m_scale'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scale', value, int, float)
    #  writes the data member float
    #      Qt3DInput::QAxisAccumulatorPrivate::m_scale
    self.uglySide.call(
        'ritual_set_9Qt3DInput23QAxisAccumulatorPrivate7m_scale', value,
    )

  @m_value.SET
  def _setM_value(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::QAxisAccumulatorPrivate::m_value'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_value', value, int, float)
    #  writes the data member float
    #      Qt3DInput::QAxisAccumulatorPrivate::m_value
    self.uglySide.call(
        'ritual_set_9Qt3DInput23QAxisAccumulatorPrivate7m_value', value,
    )

  @m_velocity.SET
  def _setM_velocity(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::QAxisAccumulatorPrivate::m_velocity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_velocity', value, int, float)
    #  writes the data member float
    #      Qt3DInput::QAxisAccumulatorPrivate::m_velocity
    self.uglySide.call(
        'ritual_set_9Qt3DInput23QAxisAccumulatorPrivate10m_velocity', value,
    )

  @overload(float)
  def setValue(self, value: float) -> None:
    """
    Calls Qt's 'void Qt3DInput::QAxisAccumulatorPrivate::setValue(float
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxisaccumulatorprivate.html#setValue

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void Qt3DInput::QAxisAccumulatorPrivate::setValue(float value)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput23QAxisAccumulatorPrivate8setValueEf', value,
    )

  @overload(float)
  def setVelocity(self, velocity: float) -> None:
    """
    Calls Qt's 'void Qt3DInput::QAxisAccumulatorPrivate::setVelocity(float
    velocity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxisaccumulatorprivate.html#setVelocity

    Parameters
    ----------

    velocity : float
      Passed on as it is.
    """
    #  void Qt3DInput::QAxisAccumulatorPrivate::setVelocity(float velocity)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput23QAxisAccumulatorPrivate11setVelocityEf',
        velocity,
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
    'Qt3DInput::QAxisAccumulatorPrivate::QAxisAccumulatorPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxisaccumulatorprivate.html
    """
    #  Qt3DInput::QAxisAccumulatorPrivate::QAxisAccumulatorPrivate()
    self._noteCreation(QAxisAccumulatorPrivate, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput23QAxisAccumulatorPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DInput.QAxisAccumulator]:
    """
    Calls Qt's 'QAxisAccumulator
    *Qt3DInput::QAxisAccumulatorPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxisaccumulatorprivate.html#q_func

    Returns
    -------

    Optional[Qt3DInput.QAxisAccumulator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAxisAccumulator *Qt3DInput::QAxisAccumulatorPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput23QAxisAccumulatorPrivate6q_funcEv',
    )
    return Qt3DInput.QAxisAccumulator._cuteAt(address)
