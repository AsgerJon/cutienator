"""
Qt3DExtras::QAbstractCameraControllerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qabstractcameracontroller_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::QAbstractCameraControllerPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractCameraControllerPrivate(Qt3DCore.QEntityPrivate):
  """
  The cute side of Qt's Qt3DExtras::QAbstractCameraControllerPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QAbstractCameraControllerPrivate.

  It is built on the cute 'Qt3DCore::QEntityPrivate', as Qt's
  Qt3DExtras::QAbstractCameraControllerPrivate is built on Qt's
  Qt3DCore::QEntityPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QAbstractCameraControllerPrivate that
  has a ritual and that Python can call so far, 3 names in all: 'init',
  'applyInputAccelerations', 'q_func'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's
  Qt3DExtras::QAbstractCameraControllerPrivate that Python can read are
  attributes, 37 in all: 'm_camera', 'm_leftMouseButtonAction',
  'm_middleMouseButtonAction', 'm_rightMouseButtonAction',
  'm_altButtonAction', 'm_shiftButtonAction', 'm_escapeButtonAction',
  'm_rxAxis', 'm_ryAxis', 'm_txAxis', 'm_tyAxis', 'm_tzAxis',
  'm_leftMouseButtonInput', 'm_middleMouseButtonInput',
  'm_rightMouseButtonInput', 'm_altButtonInput', 'm_shiftButtonInput',
  'm_escapeButtonInput', 'm_mouseRxInput', 'm_mouseRyInput',
  'm_mouseTzXInput', 'm_mouseTzYInput', 'm_keyboardTxPosInput',
  'm_keyboardTyPosInput', 'm_keyboardTzPosInput', 'm_keyboardTxNegInput',
  'm_keyboardTyNegInput', 'm_keyboardTzNegInput', 'm_keyboardDevice',
  'm_mouseDevice', 'm_logicalDevice', 'm_frameAction', 'm_linearSpeed',
  'm_lookSpeed', 'm_acceleration', 'm_deceleration', 'm_sceneUp'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractCameraController
    *Qt3DExtras::QAbstractCameraControllerPrivate::q_func() const': takes in
    Python what 'QAbstractCameraController
    *Qt3DExtras::QAbstractCameraControllerPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QAbstractCameraControllerPrivate is created at the
    first use, not by 'Qt3DExtras::QAbstractCameraControllerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DExtras::QAbstractCameraControllerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QAbstractCameraControllerPrivate'

  #  A C++ Qt3DExtras::QAbstractCameraControllerPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QAbstractCameraControllerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QAbstractCameraControllerPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_camera = Field()
  m_leftMouseButtonAction = Field()
  m_middleMouseButtonAction = Field()
  m_rightMouseButtonAction = Field()
  m_altButtonAction = Field()
  m_shiftButtonAction = Field()
  m_escapeButtonAction = Field()
  m_rxAxis = Field()
  m_ryAxis = Field()
  m_txAxis = Field()
  m_tyAxis = Field()
  m_tzAxis = Field()
  m_leftMouseButtonInput = Field()
  m_middleMouseButtonInput = Field()
  m_rightMouseButtonInput = Field()
  m_altButtonInput = Field()
  m_shiftButtonInput = Field()
  m_escapeButtonInput = Field()
  m_mouseRxInput = Field()
  m_mouseRyInput = Field()
  m_mouseTzXInput = Field()
  m_mouseTzYInput = Field()
  m_keyboardTxPosInput = Field()
  m_keyboardTyPosInput = Field()
  m_keyboardTzPosInput = Field()
  m_keyboardTxNegInput = Field()
  m_keyboardTyNegInput = Field()
  m_keyboardTzNegInput = Field()
  m_keyboardDevice = Field()
  m_mouseDevice = Field()
  m_logicalDevice = Field()
  m_frameAction = Field()
  m_linearSpeed = Field()
  m_lookSpeed = Field()
  m_acceleration = Field()
  m_deceleration = Field()
  m_sceneUp = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_camera.GET
  def _getM_camera(self) -> Optional[Qt3DRender.QCamera]:
    """
    Reads Qt's data member 'Qt3DRender::QCamera *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_camera'.
    """
    #  reads the data member Qt3DRender::QCamera *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_camera
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate8m_camera',
    )
    return Qt3DRender.QCamera._cuteAt(address)

  @m_leftMouseButtonAction.GET
  def _getM_leftMouseButtonAction(self) -> Optional[Qt3DInput.QAction]:
    """
    Reads Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_leftMouseButtonAction'.
    """
    #  reads the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_leftMouseButtonAction
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate23m_leftM'
        'ouseButtonAction',
    )
    return Qt3DInput.QAction._cuteAt(address)

  @m_middleMouseButtonAction.GET
  def _getM_middleMouseButtonAction(self) -> Optional[Qt3DInput.QAction]:
    """
    Reads Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_middleMouseButtonAction'.
    """
    #  reads the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_middleMouseButtonAction
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate25m_middl'
        'eMouseButtonAction',
    )
    return Qt3DInput.QAction._cuteAt(address)

  @m_rightMouseButtonAction.GET
  def _getM_rightMouseButtonAction(self) -> Optional[Qt3DInput.QAction]:
    """
    Reads Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_rightMouseButtonAction'.
    """
    #  reads the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_rightMouseButtonAction
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate24m_right'
        'MouseButtonAction',
    )
    return Qt3DInput.QAction._cuteAt(address)

  @m_altButtonAction.GET
  def _getM_altButtonAction(self) -> Optional[Qt3DInput.QAction]:
    """
    Reads Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_altButtonAction'.
    """
    #  reads the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_altButtonAction
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate17m_altBu'
        'ttonAction',
    )
    return Qt3DInput.QAction._cuteAt(address)

  @m_shiftButtonAction.GET
  def _getM_shiftButtonAction(self) -> Optional[Qt3DInput.QAction]:
    """
    Reads Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_shiftButtonAction'.
    """
    #  reads the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_shiftButtonAction
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate19m_shift'
        'ButtonAction',
    )
    return Qt3DInput.QAction._cuteAt(address)

  @m_escapeButtonAction.GET
  def _getM_escapeButtonAction(self) -> Optional[Qt3DInput.QAction]:
    """
    Reads Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_escapeButtonAction'.
    """
    #  reads the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_escapeButtonAction
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate20m_escap'
        'eButtonAction',
    )
    return Qt3DInput.QAction._cuteAt(address)

  @m_rxAxis.GET
  def _getM_rxAxis(self) -> Optional[Qt3DInput.QAxis]:
    """
    Reads Qt's data member 'Qt3DInput::QAxis *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_rxAxis'.
    """
    #  reads the data member Qt3DInput::QAxis *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_rxAxis
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate8m_rxAxis',
    )
    return Qt3DInput.QAxis._cuteAt(address)

  @m_ryAxis.GET
  def _getM_ryAxis(self) -> Optional[Qt3DInput.QAxis]:
    """
    Reads Qt's data member 'Qt3DInput::QAxis *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_ryAxis'.
    """
    #  reads the data member Qt3DInput::QAxis *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_ryAxis
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate8m_ryAxis',
    )
    return Qt3DInput.QAxis._cuteAt(address)

  @m_txAxis.GET
  def _getM_txAxis(self) -> Optional[Qt3DInput.QAxis]:
    """
    Reads Qt's data member 'Qt3DInput::QAxis *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_txAxis'.
    """
    #  reads the data member Qt3DInput::QAxis *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_txAxis
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate8m_txAxis',
    )
    return Qt3DInput.QAxis._cuteAt(address)

  @m_tyAxis.GET
  def _getM_tyAxis(self) -> Optional[Qt3DInput.QAxis]:
    """
    Reads Qt's data member 'Qt3DInput::QAxis *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_tyAxis'.
    """
    #  reads the data member Qt3DInput::QAxis *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_tyAxis
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate8m_tyAxis',
    )
    return Qt3DInput.QAxis._cuteAt(address)

  @m_tzAxis.GET
  def _getM_tzAxis(self) -> Optional[Qt3DInput.QAxis]:
    """
    Reads Qt's data member 'Qt3DInput::QAxis *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_tzAxis'.
    """
    #  reads the data member Qt3DInput::QAxis *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_tzAxis
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate8m_tzAxis',
    )
    return Qt3DInput.QAxis._cuteAt(address)

  @m_leftMouseButtonInput.GET
  def _getM_leftMouseButtonInput(self) -> Optional[Qt3DInput.QActionInput]:
    """
    Reads Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_leftMouseButtonInput'.
    """
    #  reads the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_leftMouseButtonInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate22m_leftM'
        'ouseButtonInput',
    )
    return Qt3DInput.QActionInput._cuteAt(address)

  @m_middleMouseButtonInput.GET
  def _getM_middleMouseButtonInput(self) -> Optional[Qt3DInput.QActionInput]:
    """
    Reads Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_middleMouseButtonInput'.
    """
    #  reads the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_middleMouseButtonInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate24m_middl'
        'eMouseButtonInput',
    )
    return Qt3DInput.QActionInput._cuteAt(address)

  @m_rightMouseButtonInput.GET
  def _getM_rightMouseButtonInput(self) -> Optional[Qt3DInput.QActionInput]:
    """
    Reads Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_rightMouseButtonInput'.
    """
    #  reads the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_rightMouseButtonInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate23m_right'
        'MouseButtonInput',
    )
    return Qt3DInput.QActionInput._cuteAt(address)

  @m_altButtonInput.GET
  def _getM_altButtonInput(self) -> Optional[Qt3DInput.QActionInput]:
    """
    Reads Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_altButtonInput'.
    """
    #  reads the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_altButtonInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate16m_altBu'
        'ttonInput',
    )
    return Qt3DInput.QActionInput._cuteAt(address)

  @m_shiftButtonInput.GET
  def _getM_shiftButtonInput(self) -> Optional[Qt3DInput.QActionInput]:
    """
    Reads Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_shiftButtonInput'.
    """
    #  reads the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_shiftButtonInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate18m_shift'
        'ButtonInput',
    )
    return Qt3DInput.QActionInput._cuteAt(address)

  @m_escapeButtonInput.GET
  def _getM_escapeButtonInput(self) -> Optional[Qt3DInput.QActionInput]:
    """
    Reads Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_escapeButtonInput'.
    """
    #  reads the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_escapeButtonInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate19m_escap'
        'eButtonInput',
    )
    return Qt3DInput.QActionInput._cuteAt(address)

  @m_mouseRxInput.GET
  def _getM_mouseRxInput(self) -> Optional[Qt3DInput.QAnalogAxisInput]:
    """
    Reads Qt's data member 'Qt3DInput::QAnalogAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseRxInput'.
    """
    #  reads the data member Qt3DInput::QAnalogAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseRxInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate14m_mouse'
        'RxInput',
    )
    return Qt3DInput.QAnalogAxisInput._cuteAt(address)

  @m_mouseRyInput.GET
  def _getM_mouseRyInput(self) -> Optional[Qt3DInput.QAnalogAxisInput]:
    """
    Reads Qt's data member 'Qt3DInput::QAnalogAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseRyInput'.
    """
    #  reads the data member Qt3DInput::QAnalogAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseRyInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate14m_mouse'
        'RyInput',
    )
    return Qt3DInput.QAnalogAxisInput._cuteAt(address)

  @m_mouseTzXInput.GET
  def _getM_mouseTzXInput(self) -> Optional[Qt3DInput.QAnalogAxisInput]:
    """
    Reads Qt's data member 'Qt3DInput::QAnalogAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseTzXInput'.
    """
    #  reads the data member Qt3DInput::QAnalogAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseTzXInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate15m_mouse'
        'TzXInput',
    )
    return Qt3DInput.QAnalogAxisInput._cuteAt(address)

  @m_mouseTzYInput.GET
  def _getM_mouseTzYInput(self) -> Optional[Qt3DInput.QAnalogAxisInput]:
    """
    Reads Qt's data member 'Qt3DInput::QAnalogAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseTzYInput'.
    """
    #  reads the data member Qt3DInput::QAnalogAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseTzYInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate15m_mouse'
        'TzYInput',
    )
    return Qt3DInput.QAnalogAxisInput._cuteAt(address)

  @m_keyboardTxPosInput.GET
  def _getM_keyboardTxPosInput(self) -> Optional[Qt3DInput.QButtonAxisInput]:
    """
    Reads Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTxPosInput'.
    """
    #  reads the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTxPosInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTxPosInput',
    )
    return Qt3DInput.QButtonAxisInput._cuteAt(address)

  @m_keyboardTyPosInput.GET
  def _getM_keyboardTyPosInput(self) -> Optional[Qt3DInput.QButtonAxisInput]:
    """
    Reads Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTyPosInput'.
    """
    #  reads the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTyPosInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTyPosInput',
    )
    return Qt3DInput.QButtonAxisInput._cuteAt(address)

  @m_keyboardTzPosInput.GET
  def _getM_keyboardTzPosInput(self) -> Optional[Qt3DInput.QButtonAxisInput]:
    """
    Reads Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTzPosInput'.
    """
    #  reads the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTzPosInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTzPosInput',
    )
    return Qt3DInput.QButtonAxisInput._cuteAt(address)

  @m_keyboardTxNegInput.GET
  def _getM_keyboardTxNegInput(self) -> Optional[Qt3DInput.QButtonAxisInput]:
    """
    Reads Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTxNegInput'.
    """
    #  reads the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTxNegInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTxNegInput',
    )
    return Qt3DInput.QButtonAxisInput._cuteAt(address)

  @m_keyboardTyNegInput.GET
  def _getM_keyboardTyNegInput(self) -> Optional[Qt3DInput.QButtonAxisInput]:
    """
    Reads Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTyNegInput'.
    """
    #  reads the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTyNegInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTyNegInput',
    )
    return Qt3DInput.QButtonAxisInput._cuteAt(address)

  @m_keyboardTzNegInput.GET
  def _getM_keyboardTzNegInput(self) -> Optional[Qt3DInput.QButtonAxisInput]:
    """
    Reads Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTzNegInput'.
    """
    #  reads the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTzNegInput
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTzNegInput',
    )
    return Qt3DInput.QButtonAxisInput._cuteAt(address)

  @m_keyboardDevice.GET
  def _getM_keyboardDevice(self) -> Optional[Qt3DInput.QKeyboardDevice]:
    """
    Reads Qt's data member 'Qt3DInput::QKeyboardDevice *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardDevice'.
    """
    #  reads the data member Qt3DInput::QKeyboardDevice *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardDevice
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate16m_keybo'
        'ardDevice',
    )
    return Qt3DInput.QKeyboardDevice._cuteAt(address)

  @m_mouseDevice.GET
  def _getM_mouseDevice(self) -> Optional[Qt3DInput.QMouseDevice]:
    """
    Reads Qt's data member 'Qt3DInput::QMouseDevice *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseDevice'.
    """
    #  reads the data member Qt3DInput::QMouseDevice *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseDevice
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate13m_mouse'
        'Device',
    )
    return Qt3DInput.QMouseDevice._cuteAt(address)

  @m_logicalDevice.GET
  def _getM_logicalDevice(self) -> Optional[Qt3DInput.QLogicalDevice]:
    """
    Reads Qt's data member 'Qt3DInput::QLogicalDevice *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_logicalDevice'.
    """
    #  reads the data member Qt3DInput::QLogicalDevice *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_logicalDevice
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate15m_logic'
        'alDevice',
    )
    return Qt3DInput.QLogicalDevice._cuteAt(address)

  @m_frameAction.GET
  def _getM_frameAction(self) -> Optional[Qt3DLogic.QFrameAction]:
    """
    Reads Qt's data member 'Qt3DLogic::QFrameAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_frameAction'.
    """
    #  reads the data member Qt3DLogic::QFrameAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_frameAction
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate13m_frame'
        'Action',
    )
    return Qt3DLogic.QFrameAction._cuteAt(address)

  @m_linearSpeed.GET
  def _getM_linearSpeed(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QAbstractCameraControllerPrivate::m_linearSpeed'.
    """
    #  reads the data member float
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_linearSpeed
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate13m_linea'
        'rSpeed',
    )

  @m_lookSpeed.GET
  def _getM_lookSpeed(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QAbstractCameraControllerPrivate::m_lookSpeed'.
    """
    #  reads the data member float
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_lookSpeed
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate11m_lookS'
        'peed',
    )

  @m_acceleration.GET
  def _getM_acceleration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QAbstractCameraControllerPrivate::m_acceleration'.
    """
    #  reads the data member float
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_acceleration
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate14m_accel'
        'eration',
    )

  @m_deceleration.GET
  def _getM_deceleration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QAbstractCameraControllerPrivate::m_deceleration'.
    """
    #  reads the data member float
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_deceleration
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate14m_decel'
        'eration',
    )

  @m_sceneUp.GET
  def _getM_sceneUp(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DExtras::QAbstractCameraControllerPrivate::m_sceneUp' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DExtras::QAbstractCameraControllerPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_sceneUp
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras32QAbstractCameraControllerPrivate9m_sceneU'
        'p',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_camera.SET
  def _setM_camera(self, value: Qt3DRender.QCamera) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QCamera *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_camera'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QCamera, NoneType)):
      raise TypeException('m_camera', value, Qt3DRender.QCamera, NoneType)
    #  writes the data member Qt3DRender::QCamera *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_camera
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate8m_camera',
        self._addressOf(value),
    )

  @m_leftMouseButtonAction.SET
  def _setM_leftMouseButtonAction(self, value: Qt3DInput.QAction) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_leftMouseButtonAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAction, NoneType)):
      raise TypeException(
          'm_leftMouseButtonAction', value, Qt3DInput.QAction, NoneType)
    #  writes the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_leftMouseButtonAction
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate23m_leftM'
        'ouseButtonAction',
        self._addressOf(value),
    )

  @m_middleMouseButtonAction.SET
  def _setM_middleMouseButtonAction(self, value: Qt3DInput.QAction) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_middleMouseButtonAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAction, NoneType)):
      raise TypeException(
          'm_middleMouseButtonAction', value, Qt3DInput.QAction, NoneType)
    #  writes the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_middleMouseButtonAction
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate25m_middl'
        'eMouseButtonAction',
        self._addressOf(value),
    )

  @m_rightMouseButtonAction.SET
  def _setM_rightMouseButtonAction(self, value: Qt3DInput.QAction) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_rightMouseButtonAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAction, NoneType)):
      raise TypeException(
          'm_rightMouseButtonAction', value, Qt3DInput.QAction, NoneType)
    #  writes the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_rightMouseButtonAction
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate24m_right'
        'MouseButtonAction',
        self._addressOf(value),
    )

  @m_altButtonAction.SET
  def _setM_altButtonAction(self, value: Qt3DInput.QAction) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_altButtonAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAction, NoneType)):
      raise TypeException(
          'm_altButtonAction', value, Qt3DInput.QAction, NoneType)
    #  writes the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_altButtonAction
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate17m_altBu'
        'ttonAction',
        self._addressOf(value),
    )

  @m_shiftButtonAction.SET
  def _setM_shiftButtonAction(self, value: Qt3DInput.QAction) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_shiftButtonAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAction, NoneType)):
      raise TypeException(
          'm_shiftButtonAction', value, Qt3DInput.QAction, NoneType)
    #  writes the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_shiftButtonAction
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate19m_shift'
        'ButtonAction',
        self._addressOf(value),
    )

  @m_escapeButtonAction.SET
  def _setM_escapeButtonAction(self, value: Qt3DInput.QAction) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_escapeButtonAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAction, NoneType)):
      raise TypeException(
          'm_escapeButtonAction', value, Qt3DInput.QAction, NoneType)
    #  writes the data member Qt3DInput::QAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_escapeButtonAction
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate20m_escap'
        'eButtonAction',
        self._addressOf(value),
    )

  @m_rxAxis.SET
  def _setM_rxAxis(self, value: Qt3DInput.QAxis) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAxis *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_rxAxis'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAxis, NoneType)):
      raise TypeException('m_rxAxis', value, Qt3DInput.QAxis, NoneType)
    #  writes the data member Qt3DInput::QAxis *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_rxAxis
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate8m_rxAxis',
        self._addressOf(value),
    )

  @m_ryAxis.SET
  def _setM_ryAxis(self, value: Qt3DInput.QAxis) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAxis *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_ryAxis'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAxis, NoneType)):
      raise TypeException('m_ryAxis', value, Qt3DInput.QAxis, NoneType)
    #  writes the data member Qt3DInput::QAxis *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_ryAxis
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate8m_ryAxis',
        self._addressOf(value),
    )

  @m_txAxis.SET
  def _setM_txAxis(self, value: Qt3DInput.QAxis) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAxis *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_txAxis'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAxis, NoneType)):
      raise TypeException('m_txAxis', value, Qt3DInput.QAxis, NoneType)
    #  writes the data member Qt3DInput::QAxis *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_txAxis
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate8m_txAxis',
        self._addressOf(value),
    )

  @m_tyAxis.SET
  def _setM_tyAxis(self, value: Qt3DInput.QAxis) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAxis *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_tyAxis'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAxis, NoneType)):
      raise TypeException('m_tyAxis', value, Qt3DInput.QAxis, NoneType)
    #  writes the data member Qt3DInput::QAxis *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_tyAxis
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate8m_tyAxis',
        self._addressOf(value),
    )

  @m_tzAxis.SET
  def _setM_tzAxis(self, value: Qt3DInput.QAxis) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAxis *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_tzAxis'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAxis, NoneType)):
      raise TypeException('m_tzAxis', value, Qt3DInput.QAxis, NoneType)
    #  writes the data member Qt3DInput::QAxis *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_tzAxis
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate8m_tzAxis',
        self._addressOf(value),
    )

  @m_leftMouseButtonInput.SET
  def _setM_leftMouseButtonInput(
      self,
      value: Qt3DInput.QActionInput,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_leftMouseButtonInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QActionInput, NoneType)):
      raise TypeException(
          'm_leftMouseButtonInput', value, Qt3DInput.QActionInput, NoneType)
    #  writes the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_leftMouseButtonInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate22m_leftM'
        'ouseButtonInput',
        self._addressOf(value),
    )

  @m_middleMouseButtonInput.SET
  def _setM_middleMouseButtonInput(
      self,
      value: Qt3DInput.QActionInput,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_middleMouseButtonInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QActionInput, NoneType)):
      raise TypeException(
          'm_middleMouseButtonInput', value, Qt3DInput.QActionInput, NoneType)
    #  writes the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_middleMouseButtonInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate24m_middl'
        'eMouseButtonInput',
        self._addressOf(value),
    )

  @m_rightMouseButtonInput.SET
  def _setM_rightMouseButtonInput(
      self,
      value: Qt3DInput.QActionInput,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_rightMouseButtonInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QActionInput, NoneType)):
      raise TypeException(
          'm_rightMouseButtonInput', value, Qt3DInput.QActionInput, NoneType)
    #  writes the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::
    #      m_rightMouseButtonInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate23m_right'
        'MouseButtonInput',
        self._addressOf(value),
    )

  @m_altButtonInput.SET
  def _setM_altButtonInput(self, value: Qt3DInput.QActionInput) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_altButtonInput'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QActionInput, NoneType)):
      raise TypeException(
          'm_altButtonInput', value, Qt3DInput.QActionInput, NoneType)
    #  writes the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_altButtonInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate16m_altBu'
        'ttonInput',
        self._addressOf(value),
    )

  @m_shiftButtonInput.SET
  def _setM_shiftButtonInput(self, value: Qt3DInput.QActionInput) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_shiftButtonInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QActionInput, NoneType)):
      raise TypeException(
          'm_shiftButtonInput', value, Qt3DInput.QActionInput, NoneType)
    #  writes the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_shiftButtonInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate18m_shift'
        'ButtonInput',
        self._addressOf(value),
    )

  @m_escapeButtonInput.SET
  def _setM_escapeButtonInput(self, value: Qt3DInput.QActionInput) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QActionInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_escapeButtonInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QActionInput, NoneType)):
      raise TypeException(
          'm_escapeButtonInput', value, Qt3DInput.QActionInput, NoneType)
    #  writes the data member Qt3DInput::QActionInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_escapeButtonInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate19m_escap'
        'eButtonInput',
        self._addressOf(value),
    )

  @m_mouseRxInput.SET
  def _setM_mouseRxInput(self, value: Qt3DInput.QAnalogAxisInput) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAnalogAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseRxInput'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAnalogAxisInput, NoneType)):
      raise TypeException(
          'm_mouseRxInput', value, Qt3DInput.QAnalogAxisInput, NoneType)
    #  writes the data member Qt3DInput::QAnalogAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseRxInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate14m_mouse'
        'RxInput',
        self._addressOf(value),
    )

  @m_mouseRyInput.SET
  def _setM_mouseRyInput(self, value: Qt3DInput.QAnalogAxisInput) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAnalogAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseRyInput'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAnalogAxisInput, NoneType)):
      raise TypeException(
          'm_mouseRyInput', value, Qt3DInput.QAnalogAxisInput, NoneType)
    #  writes the data member Qt3DInput::QAnalogAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseRyInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate14m_mouse'
        'RyInput',
        self._addressOf(value),
    )

  @m_mouseTzXInput.SET
  def _setM_mouseTzXInput(self, value: Qt3DInput.QAnalogAxisInput) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAnalogAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseTzXInput'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAnalogAxisInput, NoneType)):
      raise TypeException(
          'm_mouseTzXInput', value, Qt3DInput.QAnalogAxisInput, NoneType)
    #  writes the data member Qt3DInput::QAnalogAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseTzXInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate15m_mouse'
        'TzXInput',
        self._addressOf(value),
    )

  @m_mouseTzYInput.SET
  def _setM_mouseTzYInput(self, value: Qt3DInput.QAnalogAxisInput) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAnalogAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseTzYInput'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAnalogAxisInput, NoneType)):
      raise TypeException(
          'm_mouseTzYInput', value, Qt3DInput.QAnalogAxisInput, NoneType)
    #  writes the data member Qt3DInput::QAnalogAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseTzYInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate15m_mouse'
        'TzYInput',
        self._addressOf(value),
    )

  @m_keyboardTxPosInput.SET
  def _setM_keyboardTxPosInput(
      self,
      value: Qt3DInput.QButtonAxisInput,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTxPosInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QButtonAxisInput, NoneType)):
      raise TypeException(
          'm_keyboardTxPosInput', value, Qt3DInput.QButtonAxisInput, NoneType)
    #  writes the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTxPosInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTxPosInput',
        self._addressOf(value),
    )

  @m_keyboardTyPosInput.SET
  def _setM_keyboardTyPosInput(
      self,
      value: Qt3DInput.QButtonAxisInput,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTyPosInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QButtonAxisInput, NoneType)):
      raise TypeException(
          'm_keyboardTyPosInput', value, Qt3DInput.QButtonAxisInput, NoneType)
    #  writes the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTyPosInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTyPosInput',
        self._addressOf(value),
    )

  @m_keyboardTzPosInput.SET
  def _setM_keyboardTzPosInput(
      self,
      value: Qt3DInput.QButtonAxisInput,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTzPosInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QButtonAxisInput, NoneType)):
      raise TypeException(
          'm_keyboardTzPosInput', value, Qt3DInput.QButtonAxisInput, NoneType)
    #  writes the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTzPosInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTzPosInput',
        self._addressOf(value),
    )

  @m_keyboardTxNegInput.SET
  def _setM_keyboardTxNegInput(
      self,
      value: Qt3DInput.QButtonAxisInput,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTxNegInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QButtonAxisInput, NoneType)):
      raise TypeException(
          'm_keyboardTxNegInput', value, Qt3DInput.QButtonAxisInput, NoneType)
    #  writes the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTxNegInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTxNegInput',
        self._addressOf(value),
    )

  @m_keyboardTyNegInput.SET
  def _setM_keyboardTyNegInput(
      self,
      value: Qt3DInput.QButtonAxisInput,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTyNegInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QButtonAxisInput, NoneType)):
      raise TypeException(
          'm_keyboardTyNegInput', value, Qt3DInput.QButtonAxisInput, NoneType)
    #  writes the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTyNegInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTyNegInput',
        self._addressOf(value),
    )

  @m_keyboardTzNegInput.SET
  def _setM_keyboardTzNegInput(
      self,
      value: Qt3DInput.QButtonAxisInput,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QButtonAxisInput *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTzNegInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QButtonAxisInput, NoneType)):
      raise TypeException(
          'm_keyboardTzNegInput', value, Qt3DInput.QButtonAxisInput, NoneType)
    #  writes the data member Qt3DInput::QButtonAxisInput *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardTzNegInput
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate20m_keybo'
        'ardTzNegInput',
        self._addressOf(value),
    )

  @m_keyboardDevice.SET
  def _setM_keyboardDevice(self, value: Qt3DInput.QKeyboardDevice) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QKeyboardDevice *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardDevice'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QKeyboardDevice, NoneType)):
      raise TypeException(
          'm_keyboardDevice', value, Qt3DInput.QKeyboardDevice, NoneType)
    #  writes the data member Qt3DInput::QKeyboardDevice *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_keyboardDevice
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate16m_keybo'
        'ardDevice',
        self._addressOf(value),
    )

  @m_mouseDevice.SET
  def _setM_mouseDevice(self, value: Qt3DInput.QMouseDevice) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QMouseDevice *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseDevice'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QMouseDevice, NoneType)):
      raise TypeException(
          'm_mouseDevice', value, Qt3DInput.QMouseDevice, NoneType)
    #  writes the data member Qt3DInput::QMouseDevice *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_mouseDevice
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate13m_mouse'
        'Device',
        self._addressOf(value),
    )

  @m_logicalDevice.SET
  def _setM_logicalDevice(self, value: Qt3DInput.QLogicalDevice) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QLogicalDevice *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_logicalDevice'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QLogicalDevice, NoneType)):
      raise TypeException(
          'm_logicalDevice', value, Qt3DInput.QLogicalDevice, NoneType)
    #  writes the data member Qt3DInput::QLogicalDevice *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_logicalDevice
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate15m_logic'
        'alDevice',
        self._addressOf(value),
    )

  @m_frameAction.SET
  def _setM_frameAction(self, value: Qt3DLogic.QFrameAction) -> None:
    """
    Writes Qt's data member 'Qt3DLogic::QFrameAction *
    Qt3DExtras::QAbstractCameraControllerPrivate::m_frameAction'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DLogic.QFrameAction, NoneType)):
      raise TypeException(
          'm_frameAction', value, Qt3DLogic.QFrameAction, NoneType)
    #  writes the data member Qt3DLogic::QFrameAction *
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_frameAction
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate13m_frame'
        'Action',
        self._addressOf(value),
    )

  @m_linearSpeed.SET
  def _setM_linearSpeed(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QAbstractCameraControllerPrivate::m_linearSpeed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_linearSpeed', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_linearSpeed
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate13m_linea'
        'rSpeed',
        value,
    )

  @m_lookSpeed.SET
  def _setM_lookSpeed(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QAbstractCameraControllerPrivate::m_lookSpeed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lookSpeed', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_lookSpeed
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate11m_lookS'
        'peed',
        value,
    )

  @m_acceleration.SET
  def _setM_acceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QAbstractCameraControllerPrivate::m_acceleration'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_acceleration', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_acceleration
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate14m_accel'
        'eration',
        value,
    )

  @m_deceleration.SET
  def _setM_deceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QAbstractCameraControllerPrivate::m_deceleration'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_deceleration', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_deceleration
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate14m_decel'
        'eration',
        value,
    )

  @m_sceneUp.SET
  def _setM_sceneUp(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DExtras::QAbstractCameraControllerPrivate::m_sceneUp'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sceneUp', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DExtras::QAbstractCameraControllerPrivate::m_sceneUp
    self.uglySide.call(
        'ritual_set_10Qt3DExtras32QAbstractCameraControllerPrivate9m_sceneU'
        'p',
        self._valueOf(value),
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
    'Qt3DExtras::QAbstractCameraControllerPrivate::
    QAbstractCameraControllerPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontrollerprivate.html
    """
    #  Qt3DExtras::QAbstractCameraControllerPrivate::
    #      QAbstractCameraControllerPrivate()
    self._noteCreation(
        QAbstractCameraControllerPrivate, lambda: Rituals.callFrom(
            'Qt3DExtras',
            'ritual_ZN10Qt3DExtras32QAbstractCameraControllerPrivateC1Ev',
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

  def init(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QAbstractCameraControllerPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontrollerprivate.html
    """
    #  void Qt3DExtras::QAbstractCameraControllerPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras32QAbstractCameraControllerPrivate4initEv',
    )

  def applyInputAccelerations(self) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractCameraControllerPrivate::applyInputAccelerations()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontrollerprivate.html
    """
    #  void Qt3DExtras::QAbstractCameraControllerPrivate::
    #      applyInputAccelerations()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras32QAbstractCameraControllerPrivate23applyInpu'
        'tAccelerationsEv',
    )

  def q_func(self) -> Optional[Qt3DExtras.QAbstractCameraController]:
    """
    Calls Qt's 'QAbstractCameraController
    *Qt3DExtras::QAbstractCameraControllerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontrollerprivate.html

    Returns
    -------

    Optional[Qt3DExtras.QAbstractCameraController]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractCameraController
    #      *Qt3DExtras::QAbstractCameraControllerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras32QAbstractCameraControllerPrivate6q_funcEv',
    )
    return Qt3DExtras.QAbstractCameraController._cuteAt(address)
