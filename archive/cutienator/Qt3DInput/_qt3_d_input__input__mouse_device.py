"""
Qt3DInput::Input::MouseDevice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/mousedevice_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::Input::MouseDevice to be private: it declares the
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
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MouseDevice(Qt3DInput.QAbstractPhysicalDeviceBackendNode):
  """
  The cute side of Qt's Qt3DInput::Input::MouseDevice: a plain Python object
  standing in front of one C++ Qt3DInput::Input::MouseDevice.

  It is built on the cute 'Qt3DInput::QAbstractPhysicalDeviceBackendNode', as
  Qt's Qt3DInput::Input::MouseDevice is built on Qt's
  Qt3DInput::QAbstractPhysicalDeviceBackendNode, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::MouseDevice that has a ritual and
  that Python can call so far, 11 names in all: 'setInputHandler',
  'inputHandler', 'axisValue', 'isButtonPressed', 'resetMouseAxisState',
  'mouseState', 'previousPos', 'wasPressed', 'sensitivity',
  'updateAxesContinuously', 'syncFromFrontEnd'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::Input::MouseDevice that Python can read are attributes, 6 in
  all: 'm_inputHandler', 'm_mouseState', 'm_previousPos', 'm_wasPressed',
  'm_sensitivity', 'm_updateAxesContinuously'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::Input::MouseDevice::~MouseDevice()': the destructor:
    Python never removes a C++ Qt3DInput::Input::MouseDevice.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::MouseDevice is created at the first use, not by
    'Qt3DInput::Input::MouseDevice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::Input::MouseDevice.
  - Each name of Qt's Qt3DInput::Input::MouseDevice that has no cute function
    yet, 'updateMouseEvent', 'updateWheelEvent', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside Qt3DInput::Input::MouseDevice, each a class
  #  in here as in C++.

  class MouseState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DInput::Input::MouseDevice::MouseState: a plain
    Python object standing in front of one C++
    Qt3DInput::Input::MouseDevice::MouseState.

    C++ hands a Qt3DInput::Input::MouseDevice::MouseState around as a copy,
    so every C++ Qt3DInput::Input::MouseDevice::MouseState behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DInput::Input::MouseDevice::MouseState yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    Qt3DInput::Input::MouseDevice::MouseState that Python can read are
    attributes, 7 in all: 'xAxis', 'yAxis', 'wXAxis', 'wYAxis',
    'leftPressed', 'rightPressed', 'centerPressed'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DInput::Input::MouseDevice::MouseState::~MouseState()': the
      destructor: Python removes its C++
      Qt3DInput::Input::MouseDevice::MouseState by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ Qt3DInput::Input::MouseDevice::MouseState is created at the
      first use, not by 'Qt3DInput::Input::MouseDevice::MouseState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DInput::Input::MouseDevice::MouseState back
      gives a copy the ritual made for Python, in a new cute
      Qt3DInput::Input::MouseDevice::MouseState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DInput::Input::MouseDevice::MouseState'

    #  Qt's '~Qt3DInput::Input::MouseDevice::MouseState()'. Naming it makes
    #  this a value class: Python owns every C++
    #  Qt3DInput::Input::MouseDevice::MouseState behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN9Qt3DInput5Input11MouseDevice10MouseStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DInput::Input::MouseDevice::MouseState,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    xAxis = Field()
    yAxis = Field()
    wXAxis = Field()
    wYAxis = Field()
    leftPressed = Field()
    rightPressed = Field()
    centerPressed = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @xAxis.GET
    def _getXAxis(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DInput::Input::MouseDevice::MouseState::xAxis'.
      """
      #  reads the data member float
      #      Qt3DInput::Input::MouseDevice::MouseState::xAxis
      return self.uglySide.call(
          'ritual_get_9Qt3DInput5Input11MouseDevice10MouseState5xAxis',
      )

    @yAxis.GET
    def _getYAxis(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DInput::Input::MouseDevice::MouseState::yAxis'.
      """
      #  reads the data member float
      #      Qt3DInput::Input::MouseDevice::MouseState::yAxis
      return self.uglySide.call(
          'ritual_get_9Qt3DInput5Input11MouseDevice10MouseState5yAxis',
      )

    @wXAxis.GET
    def _getWXAxis(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DInput::Input::MouseDevice::MouseState::wXAxis'.
      """
      #  reads the data member float
      #      Qt3DInput::Input::MouseDevice::MouseState::wXAxis
      return self.uglySide.call(
          'ritual_get_9Qt3DInput5Input11MouseDevice10MouseState6wXAxis',
      )

    @wYAxis.GET
    def _getWYAxis(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DInput::Input::MouseDevice::MouseState::wYAxis'.
      """
      #  reads the data member float
      #      Qt3DInput::Input::MouseDevice::MouseState::wYAxis
      return self.uglySide.call(
          'ritual_get_9Qt3DInput5Input11MouseDevice10MouseState6wYAxis',
      )

    @leftPressed.GET
    def _getLeftPressed(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DInput::Input::MouseDevice::MouseState::leftPressed'.
      """
      #  reads the data member bool
      #      Qt3DInput::Input::MouseDevice::MouseState::leftPressed
      return self.uglySide.call(
          'ritual_get_9Qt3DInput5Input11MouseDevice10MouseState11leftPresse'
          'd',
      )

    @rightPressed.GET
    def _getRightPressed(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DInput::Input::MouseDevice::MouseState::rightPressed'.
      """
      #  reads the data member bool
      #      Qt3DInput::Input::MouseDevice::MouseState::rightPressed
      return self.uglySide.call(
          'ritual_get_9Qt3DInput5Input11MouseDevice10MouseState12rightPress'
          'ed',
      )

    @centerPressed.GET
    def _getCenterPressed(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DInput::Input::MouseDevice::MouseState::centerPressed'.
      """
      #  reads the data member bool
      #      Qt3DInput::Input::MouseDevice::MouseState::centerPressed
      return self.uglySide.call(
          'ritual_get_9Qt3DInput5Input11MouseDevice10MouseState13centerPres'
          'sed',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @xAxis.SET
    def _setXAxis(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      Qt3DInput::Input::MouseDevice::MouseState::xAxis'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('xAxis', value, int, float)
      #  writes the data member float
      #      Qt3DInput::Input::MouseDevice::MouseState::xAxis
      self.uglySide.call(
          'ritual_set_9Qt3DInput5Input11MouseDevice10MouseState5xAxis',
          value,
      )

    @yAxis.SET
    def _setYAxis(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      Qt3DInput::Input::MouseDevice::MouseState::yAxis'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('yAxis', value, int, float)
      #  writes the data member float
      #      Qt3DInput::Input::MouseDevice::MouseState::yAxis
      self.uglySide.call(
          'ritual_set_9Qt3DInput5Input11MouseDevice10MouseState5yAxis',
          value,
      )

    @wXAxis.SET
    def _setWXAxis(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      Qt3DInput::Input::MouseDevice::MouseState::wXAxis'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('wXAxis', value, int, float)
      #  writes the data member float
      #      Qt3DInput::Input::MouseDevice::MouseState::wXAxis
      self.uglySide.call(
          'ritual_set_9Qt3DInput5Input11MouseDevice10MouseState6wXAxis',
          value,
      )

    @wYAxis.SET
    def _setWYAxis(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      Qt3DInput::Input::MouseDevice::MouseState::wYAxis'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('wYAxis', value, int, float)
      #  writes the data member float
      #      Qt3DInput::Input::MouseDevice::MouseState::wYAxis
      self.uglySide.call(
          'ritual_set_9Qt3DInput5Input11MouseDevice10MouseState6wYAxis',
          value,
      )

    @leftPressed.SET
    def _setLeftPressed(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DInput::Input::MouseDevice::MouseState::leftPressed'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('leftPressed', value, bool)
      #  writes the data member bool
      #      Qt3DInput::Input::MouseDevice::MouseState::leftPressed
      self.uglySide.call(
          'ritual_set_9Qt3DInput5Input11MouseDevice10MouseState11leftPresse'
          'd',
          value,
      )

    @rightPressed.SET
    def _setRightPressed(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DInput::Input::MouseDevice::MouseState::rightPressed'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('rightPressed', value, bool)
      #  writes the data member bool
      #      Qt3DInput::Input::MouseDevice::MouseState::rightPressed
      self.uglySide.call(
          'ritual_set_9Qt3DInput5Input11MouseDevice10MouseState12rightPress'
          'ed',
          value,
      )

    @centerPressed.SET
    def _setCenterPressed(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DInput::Input::MouseDevice::MouseState::centerPressed'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('centerPressed', value, bool)
      #  writes the data member bool
      #      Qt3DInput::Input::MouseDevice::MouseState::centerPressed
      self.uglySide.call(
          'ritual_set_9Qt3DInput5Input11MouseDevice10MouseState13centerPres'
          'sed',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MouseState:
      """
      Gives a new Qt3DInput::Input::MouseDevice::MouseState made by Qt's copy
      constructor: a C++ Qt3DInput::Input::MouseDevice::MouseState of its
      own, which Python owns, holding what this one holds.
      """
      return MouseDevice.MouseState(self)

    def __deepcopy__(self, memo: dict) -> MouseState:
      """As '__copy__': C++ copies a Qt3DInput::Input::MouseDevice::MouseState whole."""
      return MouseDevice.MouseState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DInput::Input::MouseDevice::MouseState::MouseState()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dinput-input-mousedevice-mousestate.html
      """
      #  Qt3DInput::Input::MouseDevice::MouseState::MouseState()
      self._noteCreation(MouseDevice.MouseState, lambda: Rituals.callFrom(
          'Qt3DInput',
          'ritual_ZN9Qt3DInput5Input11MouseDevice10MouseStateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: MouseDevice.MouseState) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DInput::Input::MouseDevice::MouseState::MouseState(const
      Qt3DInput::Input::MouseDevice::MouseState &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dinput-input-mousedevice-mousestate.html

      Parameters
      ----------

      other : MouseDevice.MouseState
        Passed on as a value: Qt reads the C++
        Qt3DInput::Input::MouseDevice::MouseState, which stays Python's own.
      """
      #  Qt3DInput::Input::MouseDevice::MouseState::MouseState(const
      #      Qt3DInput::Input::MouseDevice::MouseState &other)
      self._noteCreation(MouseDevice.MouseState, lambda: Rituals.callFrom(
          'Qt3DInput',
          'ritual_ZN9Qt3DInput5Input11MouseDevice10MouseStateC1ERKS2_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::MouseDevice'

  #  A C++ Qt3DInput::Input::MouseDevice Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_Input_MouseDevice'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::MouseDevice, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_inputHandler = Field()
  m_mouseState = Field()
  m_previousPos = Field()
  m_wasPressed = Field()
  m_sensitivity = Field()
  m_updateAxesContinuously = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputHandler.GET
  def _getM_inputHandler(self) -> Optional[Qt3DInput.Input.InputHandler]:
    """
    Reads Qt's data member 'Qt3DInput::Input::InputHandler *
    Qt3DInput::Input::MouseDevice::m_inputHandler'.
    """
    #  reads the data member InputHandler *
    #      Qt3DInput::Input::MouseDevice::m_inputHandler
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input11MouseDevice14m_inputHandler',
    )
    return Qt3DInput.Input.InputHandler._cuteAt(address)

  @m_mouseState.GET
  def _getM_mouseState(self) -> MouseState:
    """
    Reads Qt's data member 'Qt3DInput::Input::MouseDevice::MouseState
    Qt3DInput::Input::MouseDevice::m_mouseState' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::Input::MouseDevice. It keeps this object alive while it is
    held.
    """
    #  reads the data member MouseState
    #      Qt3DInput::Input::MouseDevice::m_mouseState
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input11MouseDevice12m_mouseState',
    )
    return Qt3DInput.Input.MouseDevice.MouseState._cuteInside(address, self)

  @m_previousPos.GET
  def _getM_previousPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    Qt3DInput::Input::MouseDevice::m_previousPos' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::Input::MouseDevice. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF
    #      Qt3DInput::Input::MouseDevice::m_previousPos
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input11MouseDevice13m_previousPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_wasPressed.GET
  def _getM_wasPressed(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DInput::Input::MouseDevice::m_wasPressed'.
    """
    #  reads the data member bool Qt3DInput::Input::MouseDevice::m_wasPressed
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input11MouseDevice12m_wasPressed',
    )

  @m_sensitivity.GET
  def _getM_sensitivity(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DInput::Input::MouseDevice::m_sensitivity'.
    """
    #  reads the data member float
    #      Qt3DInput::Input::MouseDevice::m_sensitivity
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input11MouseDevice13m_sensitivity',
    )

  @m_updateAxesContinuously.GET
  def _getM_updateAxesContinuously(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DInput::Input::MouseDevice::m_updateAxesContinuously'.
    """
    #  reads the data member bool
    #      Qt3DInput::Input::MouseDevice::m_updateAxesContinuously
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input11MouseDevice24m_updateAxesContinuously',
    )

  def inputHandler(self) -> Optional[Qt3DInput.Input.InputHandler]:
    """
    Calls Qt's 'InputHandler *Qt3DInput::Input::MouseDevice::inputHandler()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html#inputHandler

    Returns
    -------

    Optional[Qt3DInput.Input.InputHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  InputHandler *Qt3DInput::Input::MouseDevice::inputHandler() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input11MouseDevice12inputHandlerEv',
    )
    return Qt3DInput.Input.InputHandler._cuteAt(address)

  @overload(int)
  def axisValue(self, axisIdentifier: int) -> float:
    """
    Calls Qt's 'float Qt3DInput::Input::MouseDevice::axisValue(int
    axisIdentifier) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html#axisValue

    Parameters
    ----------

    axisIdentifier : int
      Passed on as it is.
    """
    #  float Qt3DInput::Input::MouseDevice::axisValue(int axisIdentifier)
    #      const
    ritual = 'ritual_ZNK9Qt3DInput5Input11MouseDevice9axisValueEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9Qt3DInput5Input11MouseDevice9axisValueEi'
    return self.uglySide.call(ritual, axisIdentifier)

  @overload(int)
  def isButtonPressed(self, buttonIdentifier: int) -> bool:
    """
    Calls Qt's 'bool Qt3DInput::Input::MouseDevice::isButtonPressed(int
    buttonIdentifier) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html#isButtonPressed

    Parameters
    ----------

    buttonIdentifier : int
      Passed on as it is.
    """
    #  bool Qt3DInput::Input::MouseDevice::isButtonPressed(int
    #      buttonIdentifier) const
    ritual = 'ritual_ZNK9Qt3DInput5Input11MouseDevice15isButtonPressedEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9Qt3DInput5Input11MouseDevice15isButtonPressedEi')
    return self.uglySide.call(ritual, buttonIdentifier)

  def mouseState(self) -> MouseState:
    """
    Calls Qt's 'MouseState Qt3DInput::Input::MouseDevice::mouseState()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html#mouseState

    Returns
    -------

    MouseState
      A new cute Qt3DInput::Input::MouseDevice::MouseState around the copy Qt
      gave back. Python owns it.
    """
    #  MouseState Qt3DInput::Input::MouseDevice::mouseState() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input11MouseDevice10mouseStateEv',
    )
    return Qt3DInput.Input.MouseDevice.MouseState._cuteOwning(address)

  def previousPos(self) -> QPointF:
    """
    Calls Qt's 'QPointF Qt3DInput::Input::MouseDevice::previousPos() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html#previousPos

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF Qt3DInput::Input::MouseDevice::previousPos() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input11MouseDevice11previousPosEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def wasPressed(self) -> bool:
    """
    Calls Qt's 'bool Qt3DInput::Input::MouseDevice::wasPressed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html#wasPressed
    """
    #  bool Qt3DInput::Input::MouseDevice::wasPressed() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input11MouseDevice10wasPressedEv',
    )

  def sensitivity(self) -> float:
    """
    Calls Qt's 'float Qt3DInput::Input::MouseDevice::sensitivity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html#sensitivity
    """
    #  float Qt3DInput::Input::MouseDevice::sensitivity() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input11MouseDevice11sensitivityEv',
    )

  def updateAxesContinuously(self) -> bool:
    """
    Calls Qt's 'bool Qt3DInput::Input::MouseDevice::updateAxesContinuously()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html
    """
    #  bool Qt3DInput::Input::MouseDevice::updateAxesContinuously() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input11MouseDevice22updateAxesContinuouslyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputHandler.SET
  def _setM_inputHandler(self, value: Qt3DInput.Input.InputHandler) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::InputHandler *
    Qt3DInput::Input::MouseDevice::m_inputHandler'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.InputHandler, NoneType)):
      raise TypeException(
          'm_inputHandler', value, Qt3DInput.Input.InputHandler, NoneType)
    #  writes the data member InputHandler *
    #      Qt3DInput::Input::MouseDevice::m_inputHandler
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input11MouseDevice14m_inputHandler',
        self._addressOf(value),
    )

  @m_mouseState.SET
  def _setM_mouseState(self, value: MouseState) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::MouseDevice::MouseState
    Qt3DInput::Input::MouseDevice::m_mouseState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DInput.Input.MouseDevice.MouseState):
      raise TypeException(
          'm_mouseState', value, Qt3DInput.Input.MouseDevice.MouseState)
    #  writes the data member MouseState
    #      Qt3DInput::Input::MouseDevice::m_mouseState
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input11MouseDevice12m_mouseState',
        self._valueOf(value),
    )

  @m_previousPos.SET
  def _setM_previousPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    Qt3DInput::Input::MouseDevice::m_previousPos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_previousPos', value, QPointF)
    #  writes the data member QPointF
    #      Qt3DInput::Input::MouseDevice::m_previousPos
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input11MouseDevice13m_previousPos',
        self._valueOf(value, 'QPointF'),
    )

  @m_wasPressed.SET
  def _setM_wasPressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DInput::Input::MouseDevice::m_wasPressed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_wasPressed', value, bool)
    #  writes the data member bool
    #      Qt3DInput::Input::MouseDevice::m_wasPressed
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input11MouseDevice12m_wasPressed', value,
    )

  @m_sensitivity.SET
  def _setM_sensitivity(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DInput::Input::MouseDevice::m_sensitivity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sensitivity', value, int, float)
    #  writes the data member float
    #      Qt3DInput::Input::MouseDevice::m_sensitivity
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input11MouseDevice13m_sensitivity', value,
    )

  @m_updateAxesContinuously.SET
  def _setM_updateAxesContinuously(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DInput::Input::MouseDevice::m_updateAxesContinuously'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_updateAxesContinuously', value, bool)
    #  writes the data member bool
    #      Qt3DInput::Input::MouseDevice::m_updateAxesContinuously
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input11MouseDevice24m_updateAxesContinuously',
        value,
    )

  @overload(WAIT['Qt3DInput.Input.InputHandler'])
  @overload(NoneType)
  def setInputHandler(
      self,
      handler: Optional[Qt3DInput.Input.InputHandler],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::MouseDevice::setInputHandler(InputHandler *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html#setInputHandler

    Parameters
    ----------

    handler : Optional[Qt3DInput.Input.InputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::Input::MouseDevice::setInputHandler(InputHandler
    #      *handler)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input11MouseDevice15setInputHandlerEPNS0_12Inp'
        'utHandlerE',
        self._addressOf(handler),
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
    'Qt3DInput::Input::MouseDevice::MouseDevice()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html#MouseDevice
    """
    #  Qt3DInput::Input::MouseDevice::MouseDevice()
    self._noteCreation(MouseDevice, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input11MouseDeviceC1Ev',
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

  def resetMouseAxisState(self) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::MouseDevice::resetMouseAxisState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html
    """
    #  void Qt3DInput::Input::MouseDevice::resetMouseAxisState()
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input11MouseDevice19resetMouseAxisStateEv',
    )

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::MouseDevice::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevice.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DInput::Input::MouseDevice::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN9Qt3DInput5Input11MouseDevice16syncFromFrontEndEPKN8Qt3DC'
        'ore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9Qt3DInput5Input11MouseDevice16syncFromFrontEndEPKN'
          '8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  @staticmethod
  def updateMouseEvent(*__, **_) -> Never:
    """
    Qt's 'void Qt3DInput::Input::MouseDevice::updateMouseEvent(::QMouseEvent
    *events)': the compiler refuses its ritual as it would be written here:
    cannot initialize a parameter of type '::QMouseEvent *' with an lvalue of
    type '::Qt3DInput::QMouseEvent *'.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.MouseDevice.updateMouseEvent' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::MouseDevice::updateMouseEvent(::QMouseEvent "
        "*events)': the compiler refuses its ritual as it would be written "
        "here: cannot initialize a parameter of type '::QMouseEvent *' with "
        "an lvalue of type '::Qt3DInput::QMouseEvent *'.")

  @staticmethod
  def updateWheelEvent(*__, **_) -> Never:
    """
    Qt's 'void Qt3DInput::Input::MouseDevice::updateWheelEvent(::QWheelEvent
    *events)': the compiler refuses its ritual as it would be written here:
    cannot initialize a parameter of type '::QWheelEvent *' with an lvalue of
    type '::Qt3DInput::QWheelEvent *'.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.MouseDevice.updateWheelEvent' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::MouseDevice::updateWheelEvent(::QWheelEvent "
        "*events)': the compiler refuses its ritual as it would be written "
        "here: cannot initialize a parameter of type '::QWheelEvent *' with "
        "an lvalue of type '::Qt3DInput::QWheelEvent *'.")
