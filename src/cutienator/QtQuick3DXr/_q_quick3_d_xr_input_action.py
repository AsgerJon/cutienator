"""
QQuick3DXrInputAction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxractionmapper_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DXrInputAction to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..QtCore import QList, QMultiHash, QObject
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class QQuick3DXrInputAction(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QQuick3DXrInputAction: a plain Python object standing
  in front of one C++ QQuick3DXrInputAction.

  It is built on the cute 'QObject', as Qt's QQuick3DXrInputAction is built
  on Qt's QObject, and has everything that class has. It is built on the cute
  'QQmlParserStatus' as well, as Qt's QQuick3DXrInputAction is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DXrInputAction that has a ritual and that
  Python can call so far, 18 names in all: 'metaObject', 'value', 'pressed',
  'actionName', 'actionId', 'classBegin', 'componentComplete', 'hand',
  'enabled', 'controller', 'valueChanged', 'pressedChanged', 'triggered',
  'actionNameChanged', 'actionIdChanged', 'handChanged', 'enabledChanged',
  'controllerChanged'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQuick3DXrInputAction that Python can read are attributes, 7 in all:
  'm_actionName', 'm_value', 'm_pressed', 'm_componentComplete', 'm_enabled',
  'm_controller', 'm_actionIds'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DXrInputAction::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DXrInputAction::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DXrInputAction::~QQuick3DXrInputAction()': the destructor:
    Python never removes a C++ QQuick3DXrInputAction.

  What has no ritual
  ------------------

  11 of the 32 functions Qt declares: 9 leans on 'QQuick3DXrInputAction; 2
  not a gap.

  What to expect
  --------------

  - The C++ QQuick3DXrInputAction is created at the first use, not by
    'QQuick3DXrInputAction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DXrInputAction.
  - Qt tells when it has removed the C++ QQuick3DXrInputAction. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DXrInputAction that has no cute function yet,
    '__init__', 'setActionId', 'setActionName', 'setController',
    'setEnabled', 'setHand', 'setPressed', 'setValue', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuick3DXrInputAction, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Action(CuteNum):
    """
    The enum 'QQuick3DXrInputAction::Action' of Qt, with the 32 names Qt
    gives in it.
    """

    CustomAction = Kee[int](-1)
    Button1Pressed = Kee[int](0)
    Button1Touched = Kee[int](1)
    Button2Pressed = Kee[int](2)
    Button2Touched = Kee[int](3)
    ButtonMenuPressed = Kee[int](4)
    ButtonMenuTouched = Kee[int](5)
    ButtonSystemPressed = Kee[int](6)
    ButtonSystemTouched = Kee[int](7)
    SqueezeValue = Kee[int](8)
    SqueezeForce = Kee[int](9)
    SqueezePressed = Kee[int](10)
    TriggerValue = Kee[int](11)
    TriggerPressed = Kee[int](12)
    TriggerTouched = Kee[int](13)
    ThumbstickX = Kee[int](14)
    ThumbstickY = Kee[int](15)
    ThumbstickPressed = Kee[int](16)
    ThumbstickTouched = Kee[int](17)
    ThumbrestTouched = Kee[int](18)
    TrackpadX = Kee[int](19)
    TrackpadY = Kee[int](20)
    TrackpadForce = Kee[int](21)
    TrackpadTouched = Kee[int](22)
    TrackpadPressed = Kee[int](23)
    IndexFingerPinch = Kee[int](24)
    MiddleFingerPinch = Kee[int](25)
    RingFingerPinch = Kee[int](26)
    LittleFingerPinch = Kee[int](27)
    HandTrackingMenuPress = Kee[int](28)
    NumHandActions = Kee[int](29)
    NumActions = Kee[int](30)

  class Controller(CuteNum, scoped=True):
    """
    The enum 'QQuick3DXrInputAction::Controller' of Qt, with the 8 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    LeftController = Kee[int](0)
    RightController = Kee[int](1)
    UnknownController = Kee[int](2)
    LeftHand = Kee[int](0)
    RightHand = Kee[int](1)
    ControllerLeft = Kee[int](0)
    ControllerRight = Kee[int](1)
    ControllerNone = Kee[int](2)

  #  Qt's 'QList<QQuick3DXrInputAction::Action>': the list of
  #  QQuick3DXrInputAction::Action, which 'QList[Action]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QQuick3DXrInputAction::Action.
  QList.createSpecialization(
      Action, 'enum',
      make='ritual_list_make_QQuick3DXrInputAction__Action',
      add='ritual_list_add_QQuick3DXrInputAction__Action',
      size='ritual_list_size_QQuick3DXrInputAction__Action',
      at='ritual_list_at_QQuick3DXrInputAction__Action',
      drop='ritual_list_drop_QQuick3DXrInputAction__Action',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DXrInputAction'
  #  The signals Qt declares in QQuick3DXrInputAction, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'valueChanged', 'pressedChanged', 'triggered', 'actionNameChanged',
      'actionIdChanged', 'handChanged', 'enabledChanged',
      'controllerChanged',
  )

  #  Qt's QQuick3DXrInputAction is built on more than one class. The part of
  #  a C++ QQuick3DXrInputAction that belongs to a class after the first
  #  begins somewhere inside the object, and the ritual named for that class
  #  gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus':
          'ritual_cast_QQuick3DXrInputAction_QQmlParserStatus',
  }

  #  A C++ QQuick3DXrInputAction Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DXrInputAction'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DXrInputAction, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_actionName = Field()
  m_value = Field()
  m_pressed = Field()
  m_componentComplete = Field()
  m_enabled = Field()
  m_controller = Field()
  m_actionIds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_actionName.GET
  def _getM_actionName(self) -> str:
    """
    Reads Qt's data member 'QString QQuick3DXrInputAction::m_actionName'.
    """
    #  reads the data member QString QQuick3DXrInputAction::m_actionName
    return self.uglySide.call(
        'ritual_get_21QQuick3DXrInputAction12m_actionName',
    )

  @m_value.GET
  def _getM_value(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DXrInputAction::m_value'.
    """
    #  reads the data member float QQuick3DXrInputAction::m_value
    return self.uglySide.call('ritual_get_21QQuick3DXrInputAction7m_value')

  @m_pressed.GET
  def _getM_pressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DXrInputAction::m_pressed'.
    """
    #  reads the data member bool QQuick3DXrInputAction::m_pressed
    return self.uglySide.call('ritual_get_21QQuick3DXrInputAction9m_pressed')

  @m_componentComplete.GET
  def _getM_componentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DXrInputAction::m_componentComplete'.
    """
    #  reads the data member bool QQuick3DXrInputAction::m_componentComplete
    return self.uglySide.call(
        'ritual_get_21QQuick3DXrInputAction19m_componentComplete',
    )

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DXrInputAction::m_enabled'.
    """
    #  reads the data member bool QQuick3DXrInputAction::m_enabled
    return self.uglySide.call('ritual_get_21QQuick3DXrInputAction9m_enabled')

  @m_controller.GET
  def _getM_controller(self) -> Controller:
    """
    Reads Qt's data member 'QQuick3DXrInputAction::Controller
    QQuick3DXrInputAction::m_controller'.
    """
    #  reads the data member Controller QQuick3DXrInputAction::m_controller
    return QQuick3DXrInputAction.Controller(self.uglySide.call(
        'ritual_get_21QQuick3DXrInputAction12m_controller',
    ))

  @m_actionIds.GET
  def _getM_actionIds(self) -> QList[Action]:
    """
    Reads Qt's data member 'QList<QQuick3DXrInputAction::Action>
    QQuick3DXrInputAction::m_actionIds' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DXrInputAction. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Action> QQuick3DXrInputAction::m_actionIds
    address = self.uglySide.call(
        'ritual_get_21QQuick3DXrInputAction11m_actionIds',
    )
    return QList[QQuick3DXrInputAction.Action]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DXrInputAction::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DXrInputAction::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DXrInputAction10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def value(self) -> float:
    """
    Calls Qt's 'float QQuick3DXrInputAction::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrinputaction.html#value
    """
    #  float QQuick3DXrInputAction::value() const
    return self.uglySide.call('ritual_ZNK21QQuick3DXrInputAction5valueEv')

  def pressed(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DXrInputAction::pressed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrinputaction.html#pressed
    """
    #  bool QQuick3DXrInputAction::pressed() const
    return self.uglySide.call('ritual_ZNK21QQuick3DXrInputAction7pressedEv')

  def actionName(self) -> str:
    """
    Calls Qt's 'QString QQuick3DXrInputAction::actionName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#actionName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DXrInputAction::actionName() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DXrInputAction10actionNameEv',
    )

  def actionId(self) -> QList[Action]:
    """
    Calls Qt's 'QList<Action> QQuick3DXrInputAction::actionId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#actionId

    Returns
    -------

    QList[Action]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Action> QQuick3DXrInputAction::actionId() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DXrInputAction8actionIdEv',
    )
    return QList[QQuick3DXrInputAction.Action]._cuteOwning(address)

  def hand(self) -> Controller:
    """
    Calls Qt's 'Controller QQuick3DXrInputAction::hand() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrinputaction.html#hand

    Returns
    -------

    Controller
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Controller(number)'
      gives.
    """
    #  Controller QQuick3DXrInputAction::hand() const
    return QQuick3DXrInputAction.Controller(self.uglySide.call(
        'ritual_ZNK21QQuick3DXrInputAction4handEv',
    ))

  def enabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DXrInputAction::enabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrinputaction.html#enabled
    """
    #  bool QQuick3DXrInputAction::enabled() const
    return self.uglySide.call('ritual_ZNK21QQuick3DXrInputAction7enabledEv')

  def controller(self) -> Controller:
    """
    Calls Qt's 'Controller QQuick3DXrInputAction::controller() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#controller

    Returns
    -------

    Controller
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Controller(number)'
      gives.
    """
    #  Controller QQuick3DXrInputAction::controller() const
    return QQuick3DXrInputAction.Controller(self.uglySide.call(
        'ritual_ZNK21QQuick3DXrInputAction10controllerEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_actionName.SET
  def _setM_actionName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuick3DXrInputAction::m_actionName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_actionName', value, str)
    #  writes the data member QString QQuick3DXrInputAction::m_actionName
    self.uglySide.call(
        'ritual_set_21QQuick3DXrInputAction12m_actionName', value,
    )

  @m_value.SET
  def _setM_value(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DXrInputAction::m_value'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_value', value, int, float)
    #  writes the data member float QQuick3DXrInputAction::m_value
    self.uglySide.call('ritual_set_21QQuick3DXrInputAction7m_value', value)

  @m_pressed.SET
  def _setM_pressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DXrInputAction::m_pressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pressed', value, bool)
    #  writes the data member bool QQuick3DXrInputAction::m_pressed
    self.uglySide.call('ritual_set_21QQuick3DXrInputAction9m_pressed', value)

  @m_componentComplete.SET
  def _setM_componentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DXrInputAction::m_componentComplete'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_componentComplete', value, bool)
    #  writes the data member bool QQuick3DXrInputAction::m_componentComplete
    self.uglySide.call(
        'ritual_set_21QQuick3DXrInputAction19m_componentComplete', value,
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DXrInputAction::m_enabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQuick3DXrInputAction::m_enabled
    self.uglySide.call('ritual_set_21QQuick3DXrInputAction9m_enabled', value)

  @m_controller.SET
  def _setM_controller(self, value: Controller) -> None:
    """
    Writes Qt's data member 'QQuick3DXrInputAction::Controller
    QQuick3DXrInputAction::m_controller'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DXrInputAction.Controller):
      raise TypeException(
          'm_controller', value, QQuick3DXrInputAction.Controller)
    #  writes the data member Controller QQuick3DXrInputAction::m_controller
    self.uglySide.call(
        'ritual_set_21QQuick3DXrInputAction12m_controller', value.value,
    )

  @m_actionIds.SET
  def _setM_actionIds(self, value: QList[Action]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DXrInputAction::Action>
    QQuick3DXrInputAction::m_actionIds'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DXrInputAction.Action](value)
    if not isinstance(value, QList[QQuick3DXrInputAction.Action]):
      raise TypeException(
          'm_actionIds', value, QList[QQuick3DXrInputAction.Action])
    #  writes the data member QList<Action>
    #      QQuick3DXrInputAction::m_actionIds
    self.uglySide.call(
        'ritual_set_21QQuick3DXrInputAction11m_actionIds',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuick3DXrInputAction::QQuick3DXrInputAction(QObject *parent)':
    leans on 'QQuick3DXrInputAction::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputAction.__init__' has no cute function yet. Qt's "
        "'QQuick3DXrInputAction::QQuick3DXrInputAction(QObject *parent)': "
        "leans on 'QQuick3DXrInputAction::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputAction::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#classBegin
    """
    #  void QQuick3DXrInputAction::classBegin()
    ritual = 'ritual_ZN21QQuick3DXrInputAction10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuick3DXrInputAction10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputAction::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#componentComplete
    """
    #  void QQuick3DXrInputAction::componentComplete()
    self.uglySide.call(
        'ritual_ZN21QQuick3DXrInputAction17componentCompleteEv',
    )

  def valueChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputAction::valueChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#valueChanged
    """
    #  void QQuick3DXrInputAction::valueChanged()
    self.uglySide.call('ritual_ZN21QQuick3DXrInputAction12valueChangedEv')

  def pressedChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputAction::pressedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#pressedChanged
    """
    #  void QQuick3DXrInputAction::pressedChanged()
    self.uglySide.call('ritual_ZN21QQuick3DXrInputAction14pressedChangedEv')

  def triggered(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputAction::triggered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#triggered
    """
    #  void QQuick3DXrInputAction::triggered()
    self.uglySide.call('ritual_ZN21QQuick3DXrInputAction9triggeredEv')

  def actionNameChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputAction::actionNameChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#actionNameChanged
    """
    #  void QQuick3DXrInputAction::actionNameChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DXrInputAction17actionNameChangedEv',
    )

  def actionIdChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputAction::actionIdChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#actionIdChanged
    """
    #  void QQuick3DXrInputAction::actionIdChanged()
    self.uglySide.call('ritual_ZN21QQuick3DXrInputAction15actionIdChangedEv')

  def handChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputAction::handChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#handChanged
    """
    #  void QQuick3DXrInputAction::handChanged()
    self.uglySide.call('ritual_ZN21QQuick3DXrInputAction11handChangedEv')

  def enabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputAction::enabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#enabledChanged
    """
    #  void QQuick3DXrInputAction::enabledChanged()
    self.uglySide.call('ritual_ZN21QQuick3DXrInputAction14enabledChangedEv')

  def controllerChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrInputAction::controllerChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrinputaction.html#controllerChanged
    """
    #  void QQuick3DXrInputAction::controllerChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DXrInputAction17controllerChangedEv',
    )

  @staticmethod
  def setActionId(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrInputAction::setActionId(const QList<Action>
    &newActionId)': leans on 'QQuick3DXrInputAction::actionIdChanged()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputAction.setActionId' has no cute function yet. Qt's "
        "'void QQuick3DXrInputAction::setActionId(const QList<Action> "
        "&newActionId)': leans on "
        "'QQuick3DXrInputAction::actionIdChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setActionName(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrInputAction::setActionName(const QString
    &newActionName)': leans on 'QQuick3DXrInputAction::actionNameChanged()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputAction.setActionName' has no cute function yet. "
        "Qt's 'void QQuick3DXrInputAction::setActionName(const QString "
        "&newActionName)': leans on "
        "'QQuick3DXrInputAction::actionNameChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setController(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrInputAction::setController(Controller
    newController)': leans on 'QQuick3DXrInputAction::handChanged()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputAction.setController' has no cute function yet. "
        "Qt's 'void QQuick3DXrInputAction::setController(Controller "
        "newController)': leans on 'QQuick3DXrInputAction::handChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setEnabled(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrInputAction::setEnabled(bool newEnabled)': leans on
    'QQuick3DXrInputAction::enabledChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputAction.setEnabled' has no cute function yet. Qt's "
        "'void QQuick3DXrInputAction::setEnabled(bool newEnabled)': leans "
        "on 'QQuick3DXrInputAction::enabledChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setHand(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrInputAction::setHand(Controller newHand)': leans on
    'QQuick3DXrInputAction::handChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputAction.setHand' has no cute function yet. Qt's "
        "'void QQuick3DXrInputAction::setHand(Controller newHand)': leans "
        "on 'QQuick3DXrInputAction::handChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setPressed(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrInputAction::setPressed(bool newPressed)': leans on
    'QQuick3DXrInputAction::pressedChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputAction.setPressed' has no cute function yet. Qt's "
        "'void QQuick3DXrInputAction::setPressed(bool newPressed)': leans "
        "on 'QQuick3DXrInputAction::pressedChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setValue(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrInputAction::setValue(float newValue)': leans on
    'QQuick3DXrInputAction::valueChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrInputAction.setValue' has no cute function yet. Qt's "
        "'void QQuick3DXrInputAction::setValue(float newValue)': leans on "
        "'QQuick3DXrInputAction::valueChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")


#  Qt's 'QMultiHash<quint32, QQuick3DXrInputAction *>', which
#  'QMultiHash['quint32', QQuick3DXrInputAction]' gives. It is completed
#  here, in the file of the class whose rituals it has.
QMultiHash.createSpecialization(
    'quint32', QQuick3DXrInputAction, 'address',
    make='ritual_map_make_QMultiHash_quint32_QQuick3DXrInputAction_ptr',
    put='ritual_map_put_QMultiHash_quint32_QQuick3DXrInputAction_ptr',
    size='ritual_map_size_QMultiHash_quint32_QQuick3DXrInputAction_ptr',
    key='ritual_map_key_QMultiHash_quint32_QQuick3DXrInputAction_ptr',
    value='ritual_map_value_QMultiHash_quint32_QQuick3DXrInputAction_ptr',
    has='ritual_map_has_QMultiHash_quint32_QQuick3DXrInputAction_ptr',
    get='ritual_map_get_QMultiHash_quint32_QQuick3DXrInputAction_ptr',
    drop='ritual_map_drop_QMultiHash_quint32_QQuick3DXrInputAction_ptr',
)


#  Qt's 'QMultiHash<QString, QQuick3DXrInputAction *>', which
#  'QMultiHash[str, QQuick3DXrInputAction]' gives. It is completed here, in
#  the file of the class whose rituals it has.
QMultiHash.createSpecialization(
    str, QQuick3DXrInputAction, 'address',
    make='ritual_map_make_QMultiHash_QString_QQuick3DXrInputAction_ptr',
    put='ritual_map_put_QMultiHash_QString_QQuick3DXrInputAction_ptr',
    size='ritual_map_size_QMultiHash_QString_QQuick3DXrInputAction_ptr',
    key='ritual_map_key_QMultiHash_QString_QQuick3DXrInputAction_ptr',
    value='ritual_map_value_QMultiHash_QString_QQuick3DXrInputAction_ptr',
    has='ritual_map_has_QMultiHash_QString_QQuick3DXrInputAction_ptr',
    get='ritual_map_get_QMultiHash_QString_QQuick3DXrInputAction_ptr',
    drop='ritual_map_drop_QMultiHash_QString_QQuick3DXrInputAction_ptr',
)
