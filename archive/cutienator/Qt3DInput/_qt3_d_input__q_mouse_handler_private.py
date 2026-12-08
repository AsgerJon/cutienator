"""
Qt3DInput::QMouseHandlerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qmousehandler_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QMouseHandlerPrivate to be private: it declares the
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
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMouseHandlerPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DInput::QMouseHandlerPrivate: a plain Python
  object standing in front of one C++ Qt3DInput::QMouseHandlerPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DInput::QMouseHandlerPrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::QMouseHandlerPrivate that has a ritual
  and that Python can call so far, 2 names in all: 'init', 'q_func'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::QMouseHandlerPrivate that Python can read are attributes, 4 in
  all: 'm_mouseDevice', 'm_containsMouse', 'm_pressAndHoldTimer',
  'm_lastPressedEvent'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QMouseHandlerPrivate::~QMouseHandlerPrivate()': the
    destructor: Python never removes a C++ Qt3DInput::QMouseHandlerPrivate.
  - Qt's 'void Qt3DInput::QMouseHandlerPrivate::mouseEvent(const
    QMouseEventPtr &event)': names 'Qt3DInput::QMouseEventPtr', which has no
    cute class yet.
  - Qt's 'const QMouseHandler *Qt3DInput::QMouseHandlerPrivate::q_func()
    const': takes in Python what 'QMouseHandler
    *Qt3DInput::QMouseHandlerPrivate::q_func()' takes.
  - Qt's 'writes the data member QMouseEventPtr
    Qt3DInput::QMouseHandlerPrivate::m_lastPressedEvent': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DInput::QMouseHandlerPrivate is created at the first use, not
    by 'Qt3DInput::QMouseHandlerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QMouseHandlerPrivate.
  - Each name of Qt's Qt3DInput::QMouseHandlerPrivate that has no cute
    function yet, 'mouseEvent', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QMouseHandlerPrivate'

  #  A C++ Qt3DInput::QMouseHandlerPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QMouseHandlerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QMouseHandlerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_mouseDevice = Field()
  m_containsMouse = Field()
  m_pressAndHoldTimer = Field()
  m_lastPressedEvent = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mouseDevice.GET
  def _getM_mouseDevice(self) -> Optional[Qt3DInput.QMouseDevice]:
    """
    Reads Qt's data member 'Qt3DInput::QMouseDevice *
    Qt3DInput::QMouseHandlerPrivate::m_mouseDevice'.
    """
    #  reads the data member QMouseDevice *
    #      Qt3DInput::QMouseHandlerPrivate::m_mouseDevice
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput20QMouseHandlerPrivate13m_mouseDevice',
    )
    return Qt3DInput.QMouseDevice._cuteAt(address)

  @m_containsMouse.GET
  def _getM_containsMouse(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DInput::QMouseHandlerPrivate::m_containsMouse'.
    """
    #  reads the data member bool
    #      Qt3DInput::QMouseHandlerPrivate::m_containsMouse
    return self.uglySide.call(
        'ritual_get_9Qt3DInput20QMouseHandlerPrivate15m_containsMouse',
    )

  @m_pressAndHoldTimer.GET
  def _getM_pressAndHoldTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    Qt3DInput::QMouseHandlerPrivate::m_pressAndHoldTimer'.
    """
    #  reads the data member QTimer *
    #      Qt3DInput::QMouseHandlerPrivate::m_pressAndHoldTimer
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput20QMouseHandlerPrivate19m_pressAndHoldTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @m_lastPressedEvent.GET
  def _getM_lastPressedEvent(self) -> Optional[Qt3DInput.QMouseEvent]:
    """
    Reads Qt's data member 'Qt3DInput::QMouseEventPtr
    Qt3DInput::QMouseHandlerPrivate::m_lastPressedEvent'.
    """
    #  reads the data member QMouseEventPtr
    #      Qt3DInput::QMouseHandlerPrivate::m_lastPressedEvent
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput20QMouseHandlerPrivate18m_lastPressedEvent',
    )
    return Qt3DInput.QMouseEvent._cuteShared(
        address,
        'Qt3DInput',
        'Qt3DInput_QMouseHandlerPrivate__qsp_Qt3DInput_QMouseEvent')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mouseDevice.SET
  def _setM_mouseDevice(self, value: Qt3DInput.QMouseDevice) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QMouseDevice *
    Qt3DInput::QMouseHandlerPrivate::m_mouseDevice'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QMouseDevice, NoneType)):
      raise TypeException(
          'm_mouseDevice', value, Qt3DInput.QMouseDevice, NoneType)
    #  writes the data member QMouseDevice *
    #      Qt3DInput::QMouseHandlerPrivate::m_mouseDevice
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QMouseHandlerPrivate13m_mouseDevice',
        self._addressOf(value),
    )

  @m_containsMouse.SET
  def _setM_containsMouse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DInput::QMouseHandlerPrivate::m_containsMouse'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_containsMouse', value, bool)
    #  writes the data member bool
    #      Qt3DInput::QMouseHandlerPrivate::m_containsMouse
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QMouseHandlerPrivate15m_containsMouse',
        value,
    )

  @m_pressAndHoldTimer.SET
  def _setM_pressAndHoldTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    Qt3DInput::QMouseHandlerPrivate::m_pressAndHoldTimer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('m_pressAndHoldTimer', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      Qt3DInput::QMouseHandlerPrivate::m_pressAndHoldTimer
    self.uglySide.call(
        'ritual_set_9Qt3DInput20QMouseHandlerPrivate19m_pressAndHoldTimer',
        self._addressOf(value),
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
    'Qt3DInput::QMouseHandlerPrivate::QMouseHandlerPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qmousehandlerprivate.html
    """
    #  Qt3DInput::QMouseHandlerPrivate::QMouseHandlerPrivate()
    self._noteCreation(QMouseHandlerPrivate, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput20QMouseHandlerPrivateC1Ev',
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
    Calls Qt's 'void Qt3DInput::QMouseHandlerPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qmousehandlerprivate.html#init
    """
    #  void Qt3DInput::QMouseHandlerPrivate::init()
    self.uglySide.call('ritual_ZN9Qt3DInput20QMouseHandlerPrivate4initEv')

  def q_func(self) -> Optional[Qt3DInput.QMouseHandler]:
    """
    Calls Qt's 'QMouseHandler *Qt3DInput::QMouseHandlerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qmousehandlerprivate.html#q_func

    Returns
    -------

    Optional[Qt3DInput.QMouseHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMouseHandler *Qt3DInput::QMouseHandlerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput20QMouseHandlerPrivate6q_funcEv',
    )
    return Qt3DInput.QMouseHandler._cuteAt(address)

  @staticmethod
  def mouseEvent(*__, **_) -> Never:
    """
    Qt's 'void Qt3DInput::QMouseHandlerPrivate::mouseEvent(const
    QMouseEventPtr &event)': names 'Qt3DInput::QMouseEventPtr', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DInput.QMouseHandlerPrivate.mouseEvent' has no cute function "
        "yet. Qt's 'void Qt3DInput::QMouseHandlerPrivate::mouseEvent(const "
        "QMouseEventPtr &event)': names 'Qt3DInput::QMouseEventPtr', which "
        "has no cute class yet.")
