"""
Qt3DExtras::QAbstractCameraController binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/qabstractcameracontroller.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from ..Qt3DInput import Qt3DInput
from ..Qt3DRender import Qt3DRender
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractCameraController(Qt3DCore.QEntity):
  """
  The cute side of Qt's Qt3DExtras::QAbstractCameraController: a plain Python
  object standing in front of one C++ Qt3DExtras::QAbstractCameraController.

  It is built on the cute 'Qt3DCore::QEntity', as Qt's
  Qt3DExtras::QAbstractCameraController is built on Qt's Qt3DCore::QEntity,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QAbstractCameraController that has a
  ritual and that Python can call so far, 21 names in all: 'metaObject',
  'tr', 'camera', 'linearSpeed', 'lookSpeed', 'acceleration', 'deceleration',
  'setCamera', 'setLinearSpeed', 'setLookSpeed', 'setAcceleration',
  'setDeceleration', 'cameraChanged', 'linearSpeedChanged',
  'lookSpeedChanged', 'accelerationChanged', 'decelerationChanged',
  'keyboardDevice', 'mouseDevice', 'moveCamera', 'd_func'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DExtras::QAbstractCameraController::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    Qt3DExtras::QAbstractCameraController::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'Qt3DExtras::QAbstractCameraController::~QAbstractCameraController()':
    the destructor: Python never removes a C++
    Qt3DExtras::QAbstractCameraController.
  - Qt's 'const QAbstractCameraControllerPrivate
    *Qt3DExtras::QAbstractCameraController::d_func() const': takes in Python
    what 'QAbstractCameraControllerPrivate
    *Qt3DExtras::QAbstractCameraController::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 29 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DExtras::QAbstractCameraController is created at the first
    use, not by 'Qt3DExtras::QAbstractCameraController(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QAbstractCameraController.
  - Qt tells when it has removed the C++
    Qt3DExtras::QAbstractCameraController. Every call on the cute object, and
    every use of it as an argument, then raises 'RuntimeError', and nothing
    reaches C++.
  """

  #  The classes Qt writes inside Qt3DExtras::QAbstractCameraController, each
  #  a class in here as in C++.

  class InputState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DExtras::QAbstractCameraController::InputState:
    a plain Python object standing in front of one C++
    Qt3DExtras::QAbstractCameraController::InputState.

    C++ hands a Qt3DExtras::QAbstractCameraController::InputState around as a
    copy, so every C++ Qt3DExtras::QAbstractCameraController::InputState
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DExtras::QAbstractCameraController::InputState
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's Qt3DExtras::QAbstractCameraController::InputState that
    Python can read are attributes, 10 in all: 'rxAxisValue', 'ryAxisValue',
    'txAxisValue', 'tyAxisValue', 'tzAxisValue', 'leftMouseButtonActive',
    'middleMouseButtonActive', 'rightMouseButtonActive', 'altKeyActive',
    'shiftKeyActive'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DExtras::QAbstractCameraController::InputState::~InputState()': the
      destructor: Python removes its C++
      Qt3DExtras::QAbstractCameraController::InputState by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ Qt3DExtras::QAbstractCameraController::InputState is created at
      the first use, not by
      'Qt3DExtras::QAbstractCameraController::InputState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DExtras::QAbstractCameraController::InputState
      back gives a copy the ritual made for Python, in a new cute
      Qt3DExtras::QAbstractCameraController::InputState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DExtras::QAbstractCameraController::InputState'

    #  Qt's '~Qt3DExtras::QAbstractCameraController::InputState()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DExtras::QAbstractCameraController::InputState behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DExtras25QAbstractCameraController10InputStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DExtras::QAbstractCameraController::InputState, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    rxAxisValue = Field()
    ryAxisValue = Field()
    txAxisValue = Field()
    tyAxisValue = Field()
    tzAxisValue = Field()
    leftMouseButtonActive = Field()
    middleMouseButtonActive = Field()
    rightMouseButtonActive = Field()
    altKeyActive = Field()
    shiftKeyActive = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rxAxisValue.GET
    def _getRxAxisValue(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DExtras::QAbstractCameraController::InputState::rxAxisValue'.
      """
      #  reads the data member float
      #      Qt3DExtras::QAbstractCameraController::InputState::rxAxisValue
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras25QAbstractCameraController10InputState11'
          'rxAxisValue',
      )

    @ryAxisValue.GET
    def _getRyAxisValue(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DExtras::QAbstractCameraController::InputState::ryAxisValue'.
      """
      #  reads the data member float
      #      Qt3DExtras::QAbstractCameraController::InputState::ryAxisValue
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras25QAbstractCameraController10InputState11'
          'ryAxisValue',
      )

    @txAxisValue.GET
    def _getTxAxisValue(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DExtras::QAbstractCameraController::InputState::txAxisValue'.
      """
      #  reads the data member float
      #      Qt3DExtras::QAbstractCameraController::InputState::txAxisValue
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras25QAbstractCameraController10InputState11'
          'txAxisValue',
      )

    @tyAxisValue.GET
    def _getTyAxisValue(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DExtras::QAbstractCameraController::InputState::tyAxisValue'.
      """
      #  reads the data member float
      #      Qt3DExtras::QAbstractCameraController::InputState::tyAxisValue
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras25QAbstractCameraController10InputState11'
          'tyAxisValue',
      )

    @tzAxisValue.GET
    def _getTzAxisValue(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DExtras::QAbstractCameraController::InputState::tzAxisValue'.
      """
      #  reads the data member float
      #      Qt3DExtras::QAbstractCameraController::InputState::tzAxisValue
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras25QAbstractCameraController10InputState11'
          'tzAxisValue',
      )

    @leftMouseButtonActive.GET
    def _getLeftMouseButtonActive(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DExtras::QAbstractCameraController::InputState::leftMouseButtonActive'.
      """
      #  reads the data member bool
      #      Qt3DExtras::QAbstractCameraController::InputState::
      #      leftMouseButtonActive
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras25QAbstractCameraController10InputState21'
          'leftMouseButtonActive',
      )

    @middleMouseButtonActive.GET
    def _getMiddleMouseButtonActive(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DExtras::QAbstractCameraController::InputState::middleMouseButtonActive'.
      """
      #  reads the data member bool
      #      Qt3DExtras::QAbstractCameraController::InputState::
      #      middleMouseButtonActive
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras25QAbstractCameraController10InputState23'
          'middleMouseButtonActive',
      )

    @rightMouseButtonActive.GET
    def _getRightMouseButtonActive(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DExtras::QAbstractCameraController::InputState::rightMouseButtonActive'.
      """
      #  reads the data member bool
      #      Qt3DExtras::QAbstractCameraController::InputState::
      #      rightMouseButtonActive
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras25QAbstractCameraController10InputState22'
          'rightMouseButtonActive',
      )

    @altKeyActive.GET
    def _getAltKeyActive(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DExtras::QAbstractCameraController::InputState::altKeyActive'.
      """
      #  reads the data member bool
      #      Qt3DExtras::QAbstractCameraController::InputState::altKeyActive
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras25QAbstractCameraController10InputState12'
          'altKeyActive',
      )

    @shiftKeyActive.GET
    def _getShiftKeyActive(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DExtras::QAbstractCameraController::InputState::shiftKeyActive'.
      """
      #  reads the data member bool
      #      Qt3DExtras::QAbstractCameraController::InputState::
      #      shiftKeyActive
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras25QAbstractCameraController10InputState14'
          'shiftKeyActive',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rxAxisValue.SET
    def _setRxAxisValue(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      Qt3DExtras::QAbstractCameraController::InputState::rxAxisValue'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rxAxisValue', value, int, float)
      #  writes the data member float
      #      Qt3DExtras::QAbstractCameraController::InputState::rxAxisValue
      self.uglySide.call(
          'ritual_set_10Qt3DExtras25QAbstractCameraController10InputState11'
          'rxAxisValue',
          value,
      )

    @ryAxisValue.SET
    def _setRyAxisValue(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      Qt3DExtras::QAbstractCameraController::InputState::ryAxisValue'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('ryAxisValue', value, int, float)
      #  writes the data member float
      #      Qt3DExtras::QAbstractCameraController::InputState::ryAxisValue
      self.uglySide.call(
          'ritual_set_10Qt3DExtras25QAbstractCameraController10InputState11'
          'ryAxisValue',
          value,
      )

    @txAxisValue.SET
    def _setTxAxisValue(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      Qt3DExtras::QAbstractCameraController::InputState::txAxisValue'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('txAxisValue', value, int, float)
      #  writes the data member float
      #      Qt3DExtras::QAbstractCameraController::InputState::txAxisValue
      self.uglySide.call(
          'ritual_set_10Qt3DExtras25QAbstractCameraController10InputState11'
          'txAxisValue',
          value,
      )

    @tyAxisValue.SET
    def _setTyAxisValue(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      Qt3DExtras::QAbstractCameraController::InputState::tyAxisValue'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('tyAxisValue', value, int, float)
      #  writes the data member float
      #      Qt3DExtras::QAbstractCameraController::InputState::tyAxisValue
      self.uglySide.call(
          'ritual_set_10Qt3DExtras25QAbstractCameraController10InputState11'
          'tyAxisValue',
          value,
      )

    @tzAxisValue.SET
    def _setTzAxisValue(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      Qt3DExtras::QAbstractCameraController::InputState::tzAxisValue'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('tzAxisValue', value, int, float)
      #  writes the data member float
      #      Qt3DExtras::QAbstractCameraController::InputState::tzAxisValue
      self.uglySide.call(
          'ritual_set_10Qt3DExtras25QAbstractCameraController10InputState11'
          'tzAxisValue',
          value,
      )

    @leftMouseButtonActive.SET
    def _setLeftMouseButtonActive(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DExtras::QAbstractCameraController::InputState::leftMouseButtonActive'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('leftMouseButtonActive', value, bool)
      #  writes the data member bool
      #      Qt3DExtras::QAbstractCameraController::InputState::
      #      leftMouseButtonActive
      self.uglySide.call(
          'ritual_set_10Qt3DExtras25QAbstractCameraController10InputState21'
          'leftMouseButtonActive',
          value,
      )

    @middleMouseButtonActive.SET
    def _setMiddleMouseButtonActive(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DExtras::QAbstractCameraController::InputState::middleMouseButtonActive'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('middleMouseButtonActive', value, bool)
      #  writes the data member bool
      #      Qt3DExtras::QAbstractCameraController::InputState::
      #      middleMouseButtonActive
      self.uglySide.call(
          'ritual_set_10Qt3DExtras25QAbstractCameraController10InputState23'
          'middleMouseButtonActive',
          value,
      )

    @rightMouseButtonActive.SET
    def _setRightMouseButtonActive(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DExtras::QAbstractCameraController::InputState::rightMouseButtonActive'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('rightMouseButtonActive', value, bool)
      #  writes the data member bool
      #      Qt3DExtras::QAbstractCameraController::InputState::
      #      rightMouseButtonActive
      self.uglySide.call(
          'ritual_set_10Qt3DExtras25QAbstractCameraController10InputState22'
          'rightMouseButtonActive',
          value,
      )

    @altKeyActive.SET
    def _setAltKeyActive(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DExtras::QAbstractCameraController::InputState::altKeyActive'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('altKeyActive', value, bool)
      #  writes the data member bool
      #      Qt3DExtras::QAbstractCameraController::InputState::altKeyActive
      self.uglySide.call(
          'ritual_set_10Qt3DExtras25QAbstractCameraController10InputState12'
          'altKeyActive',
          value,
      )

    @shiftKeyActive.SET
    def _setShiftKeyActive(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DExtras::QAbstractCameraController::InputState::shiftKeyActive'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('shiftKeyActive', value, bool)
      #  writes the data member bool
      #      Qt3DExtras::QAbstractCameraController::InputState::
      #      shiftKeyActive
      self.uglySide.call(
          'ritual_set_10Qt3DExtras25QAbstractCameraController10InputState14'
          'shiftKeyActive',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InputState:
      """
      Gives a new Qt3DExtras::QAbstractCameraController::InputState made by
      Qt's copy constructor: a C++
      Qt3DExtras::QAbstractCameraController::InputState of its own, which
      Python owns, holding what this one holds.
      """
      return QAbstractCameraController.InputState(self)

    def __deepcopy__(self, memo: dict) -> InputState:
      """As '__copy__': C++ copies a Qt3DExtras::QAbstractCameraController::InputState whole."""
      return QAbstractCameraController.InputState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DExtras::QAbstractCameraController::InputState::InputState()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller-inputstate.html
      """
      #  Qt3DExtras::QAbstractCameraController::InputState::InputState()
      self._noteCreation(
          QAbstractCameraController.InputState, lambda: Rituals.callFrom(
              'Qt3DExtras',
              'ritual_ZN10Qt3DExtras25QAbstractCameraController10InputState'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QAbstractCameraController.InputState) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DExtras::QAbstractCameraController::InputState::InputState(const
      Qt3DExtras::QAbstractCameraController::InputState &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller-inputstate.html

      Parameters
      ----------

      other : QAbstractCameraController.InputState
        Passed on as a value: Qt reads the C++
        Qt3DExtras::QAbstractCameraController::InputState, which stays
        Python's own.
      """
      #  Qt3DExtras::QAbstractCameraController::InputState::InputState(const
      #      Qt3DExtras::QAbstractCameraController::InputState &other)
      self._noteCreation(
          QAbstractCameraController.InputState, lambda: Rituals.callFrom(
              'Qt3DExtras',
              'ritual_ZN10Qt3DExtras25QAbstractCameraController10InputState'
              'C1ERKS1_',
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

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString Qt3DExtras::QAbstractCameraController::tr(const char
    *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DExtras::QAbstractCameraController::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras25QAbstractCameraController2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QAbstractCameraController'
  #  The signals Qt declares in Qt3DExtras::QAbstractCameraController, by
  #  name; 'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'cameraChanged', 'linearSpeedChanged', 'lookSpeedChanged',
      'accelerationChanged', 'decelerationChanged',
  )

  #  What C++ makes a Qt3DExtras::QAbstractCameraController of, unasked,
  #  where a Qt3DExtras::QAbstractCameraController is taken: the one argument
  #  of each constructor Qt does not declare 'explicit'. A call given one of
  #  these where a Qt3DExtras::QAbstractCameraController is taken makes one
  #  of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt3DExtras.QAbstractCameraControllerPrivate',)

  #  A C++ Qt3DExtras::QAbstractCameraController Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QAbstractCameraController'

  #  The functions Qt calls itself that Qt3DExtras::QAbstractCameraController
  #  is the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'moveCamera': (
          ('_ZN10Qt3DExtras25QAbstractCameraController10moveCameraERKNS0_10'
           'InputStateEf',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value',
                'Qt3DExtras:Qt3DExtras.QAbstractCameraController.InputState'),
               ('float', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *Qt3DExtras::QAbstractCameraController::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DExtras::QAbstractCameraController::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras25QAbstractCameraController10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def camera(self) -> Optional[Qt3DRender.QCamera]:
    """
    Calls Qt's 'Qt3DRender::QCamera
    *Qt3DExtras::QAbstractCameraController::camera() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html#camera

    Returns
    -------

    Optional[Qt3DRender.QCamera]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DRender::QCamera *Qt3DExtras::QAbstractCameraController::camera()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras25QAbstractCameraController6cameraEv',
    )
    return Qt3DRender.QCamera._cuteAt(address)

  def linearSpeed(self) -> float:
    """
    Calls Qt's 'float Qt3DExtras::QAbstractCameraController::linearSpeed()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html
    """
    #  float Qt3DExtras::QAbstractCameraController::linearSpeed() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras25QAbstractCameraController11linearSpeedEv',
    )

  def lookSpeed(self) -> float:
    """
    Calls Qt's 'float Qt3DExtras::QAbstractCameraController::lookSpeed()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html
    """
    #  float Qt3DExtras::QAbstractCameraController::lookSpeed() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras25QAbstractCameraController9lookSpeedEv',
    )

  def acceleration(self) -> float:
    """
    Calls Qt's 'float Qt3DExtras::QAbstractCameraController::acceleration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html
    """
    #  float Qt3DExtras::QAbstractCameraController::acceleration() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras25QAbstractCameraController12accelerationEv',
    )

  def deceleration(self) -> float:
    """
    Calls Qt's 'float Qt3DExtras::QAbstractCameraController::deceleration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html
    """
    #  float Qt3DExtras::QAbstractCameraController::deceleration() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras25QAbstractCameraController12decelerationEv',
    )

  def keyboardDevice(self) -> Optional[Qt3DInput.QKeyboardDevice]:
    """
    Calls Qt's 'Qt3DInput::QKeyboardDevice
    *Qt3DExtras::QAbstractCameraController::keyboardDevice() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Returns
    -------

    Optional[Qt3DInput.QKeyboardDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DInput::QKeyboardDevice
    #      *Qt3DExtras::QAbstractCameraController::keyboardDevice() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras25QAbstractCameraController14keyboardDeviceE'
        'v',
    )
    return Qt3DInput.QKeyboardDevice._cuteAt(address)

  def mouseDevice(self) -> Optional[Qt3DInput.QMouseDevice]:
    """
    Calls Qt's 'Qt3DInput::QMouseDevice
    *Qt3DExtras::QAbstractCameraController::mouseDevice() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Returns
    -------

    Optional[Qt3DInput.QMouseDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DInput::QMouseDevice
    #      *Qt3DExtras::QAbstractCameraController::mouseDevice() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras25QAbstractCameraController11mouseDeviceEv',
    )
    return Qt3DInput.QMouseDevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DRender.QCamera'])
  @overload(NoneType)
  def setCamera(self, camera: Optional[Qt3DRender.QCamera]) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractCameraController::setCamera(Qt3DRender::QCamera
    *camera)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    camera : Optional[Qt3DRender.QCamera]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::QAbstractCameraController::setCamera(Qt3DRender::
    #      QCamera *camera)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController9setCameraEPN10Qt3'
        'DRender7QCameraE',
        self._addressOf(camera),
    )

  @overload(float)
  def setLinearSpeed(self, linearSpeed: float) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractCameraController::setLinearSpeed(float
    linearSpeed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    linearSpeed : float
      Passed on as it is.
    """
    #  void Qt3DExtras::QAbstractCameraController::setLinearSpeed(float
    #      linearSpeed)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController14setLinearSpeedEf',
        linearSpeed,
    )

  @overload(float)
  def setLookSpeed(self, lookSpeed: float) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractCameraController::setLookSpeed(float lookSpeed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    lookSpeed : float
      Passed on as it is.
    """
    #  void Qt3DExtras::QAbstractCameraController::setLookSpeed(float
    #      lookSpeed)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController12setLookSpeedEf',
        lookSpeed,
    )

  @overload(float)
  def setAcceleration(self, acceleration: float) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractCameraController::setAcceleration(float
    acceleration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    acceleration : float
      Passed on as it is.
    """
    #  void Qt3DExtras::QAbstractCameraController::setAcceleration(float
    #      acceleration)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController15setAccelerationE'
        'f',
        acceleration,
    )

  @overload(float)
  def setDeceleration(self, deceleration: float) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractCameraController::setDeceleration(float
    deceleration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    deceleration : float
      Passed on as it is.
    """
    #  void Qt3DExtras::QAbstractCameraController::setDeceleration(float
    #      deceleration)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController15setDecelerationE'
        'f',
        deceleration,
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
  @overload(Qt3DCore.QNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[Qt3DCore.QNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::QAbstractCameraController::QAbstractCameraController(
    Qt3DCore::QNode *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DExtras::QAbstractCameraController::QAbstractCameraController(
    #      Qt3DCore::QNode *parent)
    self._noteCreation(QAbstractCameraController, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras25QAbstractCameraControllerC1EPN8Qt3DCore5QNo'
        'deE',
        self._addressOf(parent),
    ))

  @overload(WAIT['Qt3DExtras.QAbstractCameraControllerPrivate'])
  @overload(
      WAIT['Qt3DExtras.QAbstractCameraControllerPrivate'], Qt3DCore.QNode,
  )
  @overload(WAIT['Qt3DExtras.QAbstractCameraControllerPrivate'], NoneType)
  def __init__(
      self,
      dd: Qt3DExtras.QAbstractCameraControllerPrivate,
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::QAbstractCameraController::QAbstractCameraController(
    QAbstractCameraControllerPrivate &dd, Qt3DCore::QNode *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    dd : Qt3DExtras.QAbstractCameraControllerPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DExtras::QAbstractCameraController::QAbstractCameraController(
    #      QAbstractCameraControllerPrivate &dd, Qt3DCore::QNode *parent)
    self._noteCreation(QAbstractCameraController, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras25QAbstractCameraControllerC1ERNS_32QAbstract'
        'CameraControllerPrivateEPN8Qt3DCore5QNodeE',
        self._addressOf(dd), self._addressOf(parent),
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

  def cameraChanged(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QAbstractCameraController::cameraChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html
    """
    #  void Qt3DExtras::QAbstractCameraController::cameraChanged()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController13cameraChangedEv',
    )

  def linearSpeedChanged(self) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractCameraController::linearSpeedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html
    """
    #  void Qt3DExtras::QAbstractCameraController::linearSpeedChanged()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController18linearSpeedChang'
        'edEv',
    )

  def lookSpeedChanged(self) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractCameraController::lookSpeedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html
    """
    #  void Qt3DExtras::QAbstractCameraController::lookSpeedChanged()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController16lookSpeedChanged'
        'Ev',
    )

  @overload(float)
  def accelerationChanged(self, acceleration: float) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractCameraController::accelerationChanged(float
    acceleration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    acceleration : float
      Passed on as it is.
    """
    #  void Qt3DExtras::QAbstractCameraController::accelerationChanged(float
    #      acceleration)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController19accelerationChan'
        'gedEf',
        acceleration,
    )

  @overload(float)
  def decelerationChanged(self, deceleration: float) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractCameraController::decelerationChanged(float
    deceleration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    deceleration : float
      Passed on as it is.
    """
    #  void Qt3DExtras::QAbstractCameraController::decelerationChanged(float
    #      deceleration)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController19decelerationChan'
        'gedEf',
        deceleration,
    )

  @overload(InputState, float)
  @abstract
  def moveCamera(self, state: InputState, dt: float) -> None:
    """
    Qt's 'void Qt3DExtras::QAbstractCameraController::moveCamera(const
    InputState &state, float dt)', an abstract method: a class built on
    QAbstractCameraController writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    state : InputState
      Passed on as a value: Qt reads the C++
      Qt3DExtras::QAbstractCameraController::InputState, which stays Python's
      own.

    dt : float
      Passed on as it is.
    """

  def d_func(self) -> Optional[Qt3DExtras.QAbstractCameraControllerPrivate]:
    """
    Calls Qt's 'QAbstractCameraControllerPrivate
    *Qt3DExtras::QAbstractCameraController::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html#d_func

    Returns
    -------

    Optional[Qt3DExtras.QAbstractCameraControllerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractCameraControllerPrivate
    #      *Qt3DExtras::QAbstractCameraController::d_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras25QAbstractCameraController6d_funcEv',
    )
    return Qt3DExtras.QAbstractCameraControllerPrivate._cuteAt(address)
