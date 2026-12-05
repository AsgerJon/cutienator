"""
Qt3DInput::Input::ButtonAxisInput binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/buttonaxisinput_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::Input::ButtonAxisInput to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ButtonAxisInput(Qt3DInput.Input.AbstractAxisInput):
  """
  The cute side of Qt's Qt3DInput::Input::ButtonAxisInput: a plain Python
  object standing in front of one C++ Qt3DInput::Input::ButtonAxisInput.

  It is built on the cute 'Qt3DInput::Input::AbstractAxisInput', as Qt's
  Qt3DInput::Input::ButtonAxisInput is built on Qt's
  Qt3DInput::Input::AbstractAxisInput, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::ButtonAxisInput that has a ritual
  and that Python can call so far, 10 names in all: 'cleanup', 'scale',
  'buttons', 'acceleration', 'deceleration', 'speedRatio', 'lastUpdateTime',
  'syncFromFrontEnd', 'process', 'updateSpeedRatio'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::Input::ButtonAxisInput that Python can read are attributes, 6 in
  all: 'm_buttons', 'm_scale', 'm_acceleration', 'm_deceleration',
  'm_speedRatio', 'm_lastUpdateTime'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::ButtonAxisInput is created at the first use,
    not by 'Qt3DInput::Input::ButtonAxisInput(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::Input::ButtonAxisInput.
  """

  #  The enums Qt writes inside Qt3DInput::Input::ButtonAxisInput, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class UpdateType(CuteNum):
    """
    The enum 'Qt3DInput::Input::ButtonAxisInput::UpdateType' of Qt, with the
    2 names Qt gives in it.
    """

    Accelerate = Kee[int](0)
    Decelerate = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::ButtonAxisInput'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::ButtonAxisInput, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_buttons = Field()
  m_scale = Field()
  m_acceleration = Field()
  m_deceleration = Field()
  m_speedRatio = Field()
  m_lastUpdateTime = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buttons.GET
  def _getM_buttons(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    Qt3DInput::Input::ButtonAxisInput::m_buttons' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::Input::ButtonAxisInput. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int>
    #      Qt3DInput::Input::ButtonAxisInput::m_buttons
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input15ButtonAxisInput9m_buttons',
    )
    return QList[int]._cuteInside(address, self)

  @m_scale.GET
  def _getM_scale(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::Input::ButtonAxisInput::m_scale'.
    """
    #  reads the data member float Qt3DInput::Input::ButtonAxisInput::m_scale
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input15ButtonAxisInput7m_scale',
    )

  @m_acceleration.GET
  def _getM_acceleration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::Input::ButtonAxisInput::m_acceleration'.
    """
    #  reads the data member float
    #      Qt3DInput::Input::ButtonAxisInput::m_acceleration
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input15ButtonAxisInput14m_acceleration',
    )

  @m_deceleration.GET
  def _getM_deceleration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::Input::ButtonAxisInput::m_deceleration'.
    """
    #  reads the data member float
    #      Qt3DInput::Input::ButtonAxisInput::m_deceleration
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input15ButtonAxisInput14m_deceleration',
    )

  @m_speedRatio.GET
  def _getM_speedRatio(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::Input::ButtonAxisInput::m_speedRatio'.
    """
    #  reads the data member float
    #      Qt3DInput::Input::ButtonAxisInput::m_speedRatio
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input15ButtonAxisInput12m_speedRatio',
    )

  @m_lastUpdateTime.GET
  def _getM_lastUpdateTime(self) -> int:
    """
    Reads Qt's data member 'qint64
    Qt3DInput::Input::ButtonAxisInput::m_lastUpdateTime'.
    """
    #  reads the data member qint64
    #      Qt3DInput::Input::ButtonAxisInput::m_lastUpdateTime
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input15ButtonAxisInput16m_lastUpdateTime',
    )

  def scale(self) -> float:
    """
    Calls Qt's 'float Qt3DInput::Input::ButtonAxisInput::scale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html#scale
    """
    #  float Qt3DInput::Input::ButtonAxisInput::scale() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input15ButtonAxisInput5scaleEv',
    )

  def buttons(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> Qt3DInput::Input::ButtonAxisInput::buttons()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html#buttons

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> Qt3DInput::Input::ButtonAxisInput::buttons() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input15ButtonAxisInput7buttonsEv',
    )
    return QList[int]._cuteOwning(address)

  def acceleration(self) -> float:
    """
    Calls Qt's 'float Qt3DInput::Input::ButtonAxisInput::acceleration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html#acceleration
    """
    #  float Qt3DInput::Input::ButtonAxisInput::acceleration() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input15ButtonAxisInput12accelerationEv',
    )

  def deceleration(self) -> float:
    """
    Calls Qt's 'float Qt3DInput::Input::ButtonAxisInput::deceleration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html#deceleration
    """
    #  float Qt3DInput::Input::ButtonAxisInput::deceleration() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input15ButtonAxisInput12decelerationEv',
    )

  def speedRatio(self) -> float:
    """
    Calls Qt's 'float Qt3DInput::Input::ButtonAxisInput::speedRatio() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html#speedRatio
    """
    #  float Qt3DInput::Input::ButtonAxisInput::speedRatio() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input15ButtonAxisInput10speedRatioEv',
    )

  def lastUpdateTime(self) -> int:
    """
    Calls Qt's 'qint64 Qt3DInput::Input::ButtonAxisInput::lastUpdateTime()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html
    """
    #  qint64 Qt3DInput::Input::ButtonAxisInput::lastUpdateTime() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input15ButtonAxisInput14lastUpdateTimeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buttons.SET
  def _setM_buttons(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    Qt3DInput::Input::ButtonAxisInput::m_buttons'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_buttons', value, QList[int])
    #  writes the data member QList<int>
    #      Qt3DInput::Input::ButtonAxisInput::m_buttons
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input15ButtonAxisInput9m_buttons',
        self._valueOf(value),
    )

  @m_scale.SET
  def _setM_scale(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::Input::ButtonAxisInput::m_scale'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scale', value, int, float)
    #  writes the data member float
    #      Qt3DInput::Input::ButtonAxisInput::m_scale
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input15ButtonAxisInput7m_scale', value,
    )

  @m_acceleration.SET
  def _setM_acceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::Input::ButtonAxisInput::m_acceleration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_acceleration', value, int, float)
    #  writes the data member float
    #      Qt3DInput::Input::ButtonAxisInput::m_acceleration
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input15ButtonAxisInput14m_acceleration',
        value,
    )

  @m_deceleration.SET
  def _setM_deceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::Input::ButtonAxisInput::m_deceleration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_deceleration', value, int, float)
    #  writes the data member float
    #      Qt3DInput::Input::ButtonAxisInput::m_deceleration
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input15ButtonAxisInput14m_deceleration',
        value,
    )

  @m_speedRatio.SET
  def _setM_speedRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::Input::ButtonAxisInput::m_speedRatio'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_speedRatio', value, int, float)
    #  writes the data member float
    #      Qt3DInput::Input::ButtonAxisInput::m_speedRatio
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input15ButtonAxisInput12m_speedRatio', value,
    )

  @m_lastUpdateTime.SET
  def _setM_lastUpdateTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    Qt3DInput::Input::ButtonAxisInput::m_lastUpdateTime'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastUpdateTime', value, int)
    #  writes the data member qint64
    #      Qt3DInput::Input::ButtonAxisInput::m_lastUpdateTime
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input15ButtonAxisInput16m_lastUpdateTime',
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
    'Qt3DInput::Input::ButtonAxisInput::ButtonAxisInput()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html
    """
    #  Qt3DInput::Input::ButtonAxisInput::ButtonAxisInput()
    self._noteCreation(ButtonAxisInput, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input15ButtonAxisInputC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::ButtonAxisInput::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html#cleanup
    """
    #  void Qt3DInput::Input::ButtonAxisInput::cleanup()
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input15ButtonAxisInput7cleanupEv',
    )

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::ButtonAxisInput::syncFromFrontEnd(const Qt3DCore::QNode
    *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DInput::Input::ButtonAxisInput::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input15ButtonAxisInput16syncFromFrontEndEPKN8Q'
        't3DCore5QNodeEb',
        self._addressOf(frontEnd), firstTime,
    )

  @overload(WAIT['Qt3DInput.Input.InputHandler'], int)
  @overload(NoneType, int)
  def process(
      self,
      inputHandler: Optional[Qt3DInput.Input.InputHandler],
      currentTime: int,
  ) -> float:
    """
    Calls Qt's 'float Qt3DInput::Input::ButtonAxisInput::process(InputHandler
    *inputHandler, qint64 currentTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html#process

    Parameters
    ----------

    inputHandler : Optional[Qt3DInput.Input.InputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    currentTime : int
      Passed on as it is.
    """
    #  float Qt3DInput::Input::ButtonAxisInput::process(InputHandler
    #      *inputHandler, qint64 currentTime)
    ritual = (
        'ritual_ZN9Qt3DInput5Input15ButtonAxisInput7processEPNS0_12InputHan'
        'dlerEx')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9Qt3DInput5Input15ButtonAxisInput7processEPNS0_12In'
          'putHandlerEx')
    return self.uglySide.call(
        ritual, self._addressOf(inputHandler), currentTime,
    )

  @overload(int, UpdateType)
  def updateSpeedRatio(self, currentTime: int, type: UpdateType) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::ButtonAxisInput::updateSpeedRatio(qint64 currentTime,
    UpdateType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-buttonaxisinput.html

    Parameters
    ----------

    currentTime : int
      Passed on as it is.

    type : UpdateType
      Passed on as its number.
    """
    #  void Qt3DInput::Input::ButtonAxisInput::updateSpeedRatio(qint64
    #      currentTime, UpdateType type)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input15ButtonAxisInput16updateSpeedRatioExNS1_'
        '10UpdateTypeE',
        currentTime, type.value,
    )
