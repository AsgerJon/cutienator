"""
QQuickMouseAreaPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickmousearea_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickMouseAreaPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QQuickItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from ..QtGui import QMouseEvent
  from . import QQuickItem, QQuickMouseArea, QQuickMouseEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMouseEvent = WAIT['QMouseEvent']
  QPointF = WAIT['QPointF']
  QQuickItem = WAIT['QQuickItem']
  QQuickMouseEvent = WAIT['QQuickMouseEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickMouseAreaPrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickMouseAreaPrivate: a plain Python object
  standing in front of one C++ QQuickMouseAreaPrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's QQuickMouseAreaPrivate
  is built on Qt's QQuickItemPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickMouseAreaPrivate that has a ritual and that
  Python can call so far, 8 names in all: 'q_func', 'saveEvent', 'propagate',
  'propagateHelper', 'isPressAndHoldConnected', 'isDoubleClickConnected',
  'isClickConnected', 'isWheelConnected'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickMouseAreaPrivate that
  Python can read are attributes, 22 in all: 'enabled', 'hoverEnabled',
  'scrollGestureEnabled', 'hovered', 'longPress', 'moved', 'stealMouse',
  'doubleClick', 'preventStealing', 'propagateComposedEvents',
  'overThreshold', 'pressed', 'pressAndHoldInterval', 'drag', 'startScene',
  'targetStartPos', 'lastPos', 'lastButton', 'lastButtons', 'lastModifiers',
  'cursor', 'lastFlags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickMouseArea *QQuickMouseAreaPrivate::q_func() const':
    takes in Python what 'QQuickMouseArea *QQuickMouseAreaPrivate::q_func()'
    takes.
  - Qt's 'QQuickMouseAreaPrivate::~QQuickMouseAreaPrivate()': the destructor:
    Python never removes a C++ QQuickMouseAreaPrivate.

  What has no ritual
  ------------------

  1 of the 12 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickMouseAreaPrivate is created at the first use, not by
    'QQuickMouseAreaPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickMouseAreaPrivate.
  """

  #  The enums Qt writes inside QQuickMouseAreaPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class PropagateType(CuteNum):
    """
    The enum 'QQuickMouseAreaPrivate::PropagateType' of Qt, with the 3 names
    Qt gives in it.
    """

    Click = Kee[int](0)
    DoubleClick = Kee[int](1)
    PressAndHold = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickMouseAreaPrivate'

  #  A C++ QQuickMouseAreaPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickMouseAreaPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickMouseAreaPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  enabled = Field()
  hoverEnabled = Field()
  scrollGestureEnabled = Field()
  hovered = Field()
  longPress = Field()
  moved = Field()
  stealMouse = Field()
  doubleClick = Field()
  preventStealing = Field()
  propagateComposedEvents = Field()
  overThreshold = Field()
  pressed = Field()
  pressAndHoldInterval = Field()
  drag = Field()
  startScene = Field()
  targetStartPos = Field()
  lastPos = Field()
  lastButton = Field()
  lastButtons = Field()
  lastModifiers = Field()
  cursor = Field()
  lastFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @enabled.GET
  def _getEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMouseAreaPrivate::enabled'.
    """
    #  reads the data member bool QQuickMouseAreaPrivate::enabled
    return self.uglySide.call('ritual_get_22QQuickMouseAreaPrivate7enabled')

  @hoverEnabled.GET
  def _getHoverEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMouseAreaPrivate::hoverEnabled'.
    """
    #  reads the data member bool QQuickMouseAreaPrivate::hoverEnabled
    return self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate12hoverEnabled',
    )

  @scrollGestureEnabled.GET
  def _getScrollGestureEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickMouseAreaPrivate::scrollGestureEnabled'.
    """
    #  reads the data member bool
    #      QQuickMouseAreaPrivate::scrollGestureEnabled
    return self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate20scrollGestureEnabled',
    )

  @hovered.GET
  def _getHovered(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMouseAreaPrivate::hovered'.
    """
    #  reads the data member bool QQuickMouseAreaPrivate::hovered
    return self.uglySide.call('ritual_get_22QQuickMouseAreaPrivate7hovered')

  @longPress.GET
  def _getLongPress(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMouseAreaPrivate::longPress'.
    """
    #  reads the data member bool QQuickMouseAreaPrivate::longPress
    return self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate9longPress',
    )

  @moved.GET
  def _getMoved(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMouseAreaPrivate::moved'.
    """
    #  reads the data member bool QQuickMouseAreaPrivate::moved
    return self.uglySide.call('ritual_get_22QQuickMouseAreaPrivate5moved')

  @stealMouse.GET
  def _getStealMouse(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMouseAreaPrivate::stealMouse'.
    """
    #  reads the data member bool QQuickMouseAreaPrivate::stealMouse
    return self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate10stealMouse',
    )

  @doubleClick.GET
  def _getDoubleClick(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMouseAreaPrivate::doubleClick'.
    """
    #  reads the data member bool QQuickMouseAreaPrivate::doubleClick
    return self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate11doubleClick',
    )

  @preventStealing.GET
  def _getPreventStealing(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMouseAreaPrivate::preventStealing'.
    """
    #  reads the data member bool QQuickMouseAreaPrivate::preventStealing
    return self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate15preventStealing',
    )

  @propagateComposedEvents.GET
  def _getPropagateComposedEvents(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickMouseAreaPrivate::propagateComposedEvents'.
    """
    #  reads the data member bool
    #      QQuickMouseAreaPrivate::propagateComposedEvents
    return self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate23propagateComposedEvents',
    )

  @overThreshold.GET
  def _getOverThreshold(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMouseAreaPrivate::overThreshold'.
    """
    #  reads the data member bool QQuickMouseAreaPrivate::overThreshold
    return self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate13overThreshold',
    )

  @pressed.GET
  def _getPressed(self) -> Qt.MouseButtons:
    """
    Reads Qt's data member 'Qt::MouseButtons
    QQuickMouseAreaPrivate::pressed'.
    """
    #  reads the data member Qt::MouseButtons QQuickMouseAreaPrivate::pressed
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate7pressed',
    ))

  @pressAndHoldInterval.GET
  def _getPressAndHoldInterval(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickMouseAreaPrivate::pressAndHoldInterval'.
    """
    #  reads the data member int QQuickMouseAreaPrivate::pressAndHoldInterval
    return self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate20pressAndHoldInterval',
    )

  @drag.GET
  def _getDrag(self) -> Optional[QQuickDrag]:
    """
    Reads Qt's data member 'QQuickDrag * QQuickMouseAreaPrivate::drag'.
    """
    #  reads the data member QQuickDrag * QQuickMouseAreaPrivate::drag
    address = self.uglySide.call('ritual_get_22QQuickMouseAreaPrivate4drag')
    from . import QQuickDrag
    return QQuickDrag._cuteAt(address)

  @startScene.GET
  def _getStartScene(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickMouseAreaPrivate::startScene' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickMouseAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickMouseAreaPrivate::startScene
    address = self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate10startScene',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @targetStartPos.GET
  def _getTargetStartPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickMouseAreaPrivate::targetStartPos'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickMouseAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickMouseAreaPrivate::targetStartPos
    address = self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate14targetStartPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastPos.GET
  def _getLastPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickMouseAreaPrivate::lastPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickMouseAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickMouseAreaPrivate::lastPos
    address = self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate7lastPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastButton.GET
  def _getLastButton(self) -> Qt.MouseButton:
    """
    Reads Qt's data member 'Qt::MouseButton
    QQuickMouseAreaPrivate::lastButton'.
    """
    #  reads the data member Qt::MouseButton
    #      QQuickMouseAreaPrivate::lastButton
    return Qt.MouseButton(self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate10lastButton',
    ))

  @lastButtons.GET
  def _getLastButtons(self) -> Qt.MouseButtons:
    """
    Reads Qt's data member 'Qt::MouseButtons
    QQuickMouseAreaPrivate::lastButtons'.
    """
    #  reads the data member Qt::MouseButtons
    #      QQuickMouseAreaPrivate::lastButtons
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate11lastButtons',
    ))

  @lastModifiers.GET
  def _getLastModifiers(self) -> Qt.KeyboardModifiers:
    """
    Reads Qt's data member 'Qt::KeyboardModifiers
    QQuickMouseAreaPrivate::lastModifiers'.
    """
    #  reads the data member Qt::KeyboardModifiers
    #      QQuickMouseAreaPrivate::lastModifiers
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate13lastModifiers',
    ))

  @cursor.GET
  def _getCursor(self) -> Optional[QCursor]:
    """
    Reads Qt's data member 'QCursor * QQuickMouseAreaPrivate::cursor'.
    """
    #  reads the data member QCursor * QQuickMouseAreaPrivate::cursor
    address = self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate6cursor',
    )
    from ..QtGui import QCursor
    return QCursor._cuteAt(address)

  @lastFlags.GET
  def _getLastFlags(self) -> Qt.MouseEventFlags:
    """
    Reads Qt's data member 'Qt::MouseEventFlags
    QQuickMouseAreaPrivate::lastFlags'.
    """
    #  reads the data member Qt::MouseEventFlags
    #      QQuickMouseAreaPrivate::lastFlags
    return Qt.MouseEventFlags(self.uglySide.call(
        'ritual_get_22QQuickMouseAreaPrivate9lastFlags',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @enabled.SET
  def _setEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMouseAreaPrivate::enabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled', value, bool)
    #  writes the data member bool QQuickMouseAreaPrivate::enabled
    self.uglySide.call('ritual_set_22QQuickMouseAreaPrivate7enabled', value)

  @hoverEnabled.SET
  def _setHoverEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMouseAreaPrivate::hoverEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hoverEnabled', value, bool)
    #  writes the data member bool QQuickMouseAreaPrivate::hoverEnabled
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate12hoverEnabled', value,
    )

  @scrollGestureEnabled.SET
  def _setScrollGestureEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickMouseAreaPrivate::scrollGestureEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('scrollGestureEnabled', value, bool)
    #  writes the data member bool
    #      QQuickMouseAreaPrivate::scrollGestureEnabled
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate20scrollGestureEnabled', value,
    )

  @hovered.SET
  def _setHovered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMouseAreaPrivate::hovered'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hovered', value, bool)
    #  writes the data member bool QQuickMouseAreaPrivate::hovered
    self.uglySide.call('ritual_set_22QQuickMouseAreaPrivate7hovered', value)

  @longPress.SET
  def _setLongPress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMouseAreaPrivate::longPress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('longPress', value, bool)
    #  writes the data member bool QQuickMouseAreaPrivate::longPress
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate9longPress', value,
    )

  @moved.SET
  def _setMoved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMouseAreaPrivate::moved'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('moved', value, bool)
    #  writes the data member bool QQuickMouseAreaPrivate::moved
    self.uglySide.call('ritual_set_22QQuickMouseAreaPrivate5moved', value)

  @stealMouse.SET
  def _setStealMouse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMouseAreaPrivate::stealMouse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stealMouse', value, bool)
    #  writes the data member bool QQuickMouseAreaPrivate::stealMouse
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate10stealMouse', value,
    )

  @doubleClick.SET
  def _setDoubleClick(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMouseAreaPrivate::doubleClick'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('doubleClick', value, bool)
    #  writes the data member bool QQuickMouseAreaPrivate::doubleClick
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate11doubleClick', value,
    )

  @preventStealing.SET
  def _setPreventStealing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMouseAreaPrivate::preventStealing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('preventStealing', value, bool)
    #  writes the data member bool QQuickMouseAreaPrivate::preventStealing
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate15preventStealing', value,
    )

  @propagateComposedEvents.SET
  def _setPropagateComposedEvents(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickMouseAreaPrivate::propagateComposedEvents'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('propagateComposedEvents', value, bool)
    #  writes the data member bool
    #      QQuickMouseAreaPrivate::propagateComposedEvents
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate23propagateComposedEvents',
        value,
    )

  @overThreshold.SET
  def _setOverThreshold(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMouseAreaPrivate::overThreshold'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('overThreshold', value, bool)
    #  writes the data member bool QQuickMouseAreaPrivate::overThreshold
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate13overThreshold', value,
    )

  @pressed.SET
  def _setPressed(self, value: Qt.MouseButtons) -> None:
    """
    Writes Qt's data member 'Qt::MouseButtons
    QQuickMouseAreaPrivate::pressed'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButtons):
      raise TypeException('pressed', value, Qt.MouseButtons)
    #  writes the data member Qt::MouseButtons
    #      QQuickMouseAreaPrivate::pressed
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate7pressed', value.value,
    )

  @pressAndHoldInterval.SET
  def _setPressAndHoldInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickMouseAreaPrivate::pressAndHoldInterval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressAndHoldInterval', value, int)
    #  writes the data member int
    #      QQuickMouseAreaPrivate::pressAndHoldInterval
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate20pressAndHoldInterval', value,
    )

  @drag.SET
  def _setDrag(self, value: QQuickDrag) -> None:
    """
    Writes Qt's data member 'QQuickDrag * QQuickMouseAreaPrivate::drag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickDrag
    if not isinstance(value, (QQuickDrag, NoneType)):
      raise TypeException('drag', value, QQuickDrag, NoneType)
    #  writes the data member QQuickDrag * QQuickMouseAreaPrivate::drag
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate4drag', self._addressOf(value),
    )

  @startScene.SET
  def _setStartScene(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickMouseAreaPrivate::startScene'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('startScene', value, QPointF)
    #  writes the data member QPointF QQuickMouseAreaPrivate::startScene
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate10startScene',
        self._valueOf(value, 'QPointF'),
    )

  @targetStartPos.SET
  def _setTargetStartPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickMouseAreaPrivate::targetStartPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('targetStartPos', value, QPointF)
    #  writes the data member QPointF QQuickMouseAreaPrivate::targetStartPos
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate14targetStartPos',
        self._valueOf(value, 'QPointF'),
    )

  @lastPos.SET
  def _setLastPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickMouseAreaPrivate::lastPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastPos', value, QPointF)
    #  writes the data member QPointF QQuickMouseAreaPrivate::lastPos
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate7lastPos',
        self._valueOf(value, 'QPointF'),
    )

  @lastButton.SET
  def _setLastButton(self, value: Qt.MouseButton) -> None:
    """
    Writes Qt's data member 'Qt::MouseButton
    QQuickMouseAreaPrivate::lastButton'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButton):
      raise TypeException('lastButton', value, Qt.MouseButton)
    #  writes the data member Qt::MouseButton
    #      QQuickMouseAreaPrivate::lastButton
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate10lastButton', value.value,
    )

  @lastButtons.SET
  def _setLastButtons(self, value: Qt.MouseButtons) -> None:
    """
    Writes Qt's data member 'Qt::MouseButtons
    QQuickMouseAreaPrivate::lastButtons'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButtons):
      raise TypeException('lastButtons', value, Qt.MouseButtons)
    #  writes the data member Qt::MouseButtons
    #      QQuickMouseAreaPrivate::lastButtons
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate11lastButtons', value.value,
    )

  @lastModifiers.SET
  def _setLastModifiers(self, value: Qt.KeyboardModifiers) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifiers
    QQuickMouseAreaPrivate::lastModifiers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifiers):
      raise TypeException('lastModifiers', value, Qt.KeyboardModifiers)
    #  writes the data member Qt::KeyboardModifiers
    #      QQuickMouseAreaPrivate::lastModifiers
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate13lastModifiers', value.value,
    )

  @cursor.SET
  def _setCursor(self, value: QCursor) -> None:
    """
    Writes Qt's data member 'QCursor * QQuickMouseAreaPrivate::cursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QCursor
    if not isinstance(value, (QCursor, NoneType)):
      raise TypeException('cursor', value, QCursor, NoneType)
    #  writes the data member QCursor * QQuickMouseAreaPrivate::cursor
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate6cursor', self._addressOf(value),
    )

  @lastFlags.SET
  def _setLastFlags(self, value: Qt.MouseEventFlags) -> None:
    """
    Writes Qt's data member 'Qt::MouseEventFlags
    QQuickMouseAreaPrivate::lastFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseEventFlags):
      raise TypeException('lastFlags', value, Qt.MouseEventFlags)
    #  writes the data member Qt::MouseEventFlags
    #      QQuickMouseAreaPrivate::lastFlags
    self.uglySide.call(
        'ritual_set_22QQuickMouseAreaPrivate9lastFlags', value.value,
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
    'QQuickMouseAreaPrivate::QQuickMouseAreaPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmouseareaprivate.html#QQuickMouseAreaPrivate
    """
    #  QQuickMouseAreaPrivate::QQuickMouseAreaPrivate()
    self._noteCreation(QQuickMouseAreaPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickMouseAreaPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickMouseArea]:
    """
    Calls Qt's 'QQuickMouseArea *QQuickMouseAreaPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmouseareaprivate.html#q_func

    Returns
    -------

    Optional[QQuickMouseArea]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMouseArea *QQuickMouseAreaPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickMouseAreaPrivate6q_funcEv',
    )
    from . import QQuickMouseArea
    return QQuickMouseArea._cuteAt(address)

  @overload(QMouseEvent)
  @overload(NoneType)
  def saveEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QQuickMouseAreaPrivate::saveEvent(QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmouseareaprivate.html#saveEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMouseAreaPrivate::saveEvent(QMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN22QQuickMouseAreaPrivate9saveEventEP11QMouseEvent',
        self._addressOf(event),
    )

  @overload(QQuickMouseEvent, PropagateType)
  @overload(NoneType, PropagateType)
  def propagate(
      self,
      event: Optional[QQuickMouseEvent],
      t: PropagateType,
  ) -> None:
    """
    Calls Qt's 'void QQuickMouseAreaPrivate::propagate(QQuickMouseEvent
    *event, PropagateType a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmouseareaprivate.html#propagate

    Parameters
    ----------

    event : Optional[QQuickMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    t : PropagateType
      Passed on as its number.
    """
    #  void QQuickMouseAreaPrivate::propagate(QQuickMouseEvent *event,
    #      PropagateType a1)
    self.uglySide.call(
        'ritual_ZN22QQuickMouseAreaPrivate9propagateEP16QQuickMouseEventNS_'
        '13PropagateTypeE',
        self._addressOf(event), t.value,
    )

  @overload(QQuickMouseEvent, QQuickItem, QPointF, PropagateType)
  @overload(QQuickMouseEvent, NoneType, QPointF, PropagateType)
  @overload(NoneType, QQuickItem, QPointF, PropagateType)
  @overload(NoneType, NoneType, QPointF, PropagateType)
  def propagateHelper(
      self,
      ev: Optional[QQuickMouseEvent],
      item: Optional[QQuickItem],
      sp: QPointF,
      sig: PropagateType,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickMouseAreaPrivate::propagateHelper(QQuickMouseEvent
    *a0, QQuickItem *a1, const QPointF &a2, PropagateType a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmouseareaprivate.html#propagateHelper

    Parameters
    ----------

    ev : Optional[QQuickMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sp : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    sig : PropagateType
      Passed on as its number.
    """
    #  bool QQuickMouseAreaPrivate::propagateHelper(QQuickMouseEvent *a0,
    #      QQuickItem *a1, const QPointF &a2, PropagateType a3)
    return self.uglySide.call(
        'ritual_ZN22QQuickMouseAreaPrivate15propagateHelperEP16QQuickMouseE'
        'ventP10QQuickItemRK7QPointFNS_13PropagateTypeE',
        self._addressOf(ev), self._addressOf(item), self._valueOf(sp,
        'QPointF'), sig.value,
    )

  def isPressAndHoldConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickMouseAreaPrivate::isPressAndHoldConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmouseareaprivate.html
    """
    #  bool QQuickMouseAreaPrivate::isPressAndHoldConnected()
    return self.uglySide.call(
        'ritual_ZN22QQuickMouseAreaPrivate23isPressAndHoldConnectedEv',
    )

  def isDoubleClickConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickMouseAreaPrivate::isDoubleClickConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmouseareaprivate.html#isDoubleClickConnected
    """
    #  bool QQuickMouseAreaPrivate::isDoubleClickConnected()
    return self.uglySide.call(
        'ritual_ZN22QQuickMouseAreaPrivate22isDoubleClickConnectedEv',
    )

  def isClickConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickMouseAreaPrivate::isClickConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmouseareaprivate.html#isClickConnected
    """
    #  bool QQuickMouseAreaPrivate::isClickConnected()
    return self.uglySide.call(
        'ritual_ZN22QQuickMouseAreaPrivate16isClickConnectedEv',
    )

  def isWheelConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickMouseAreaPrivate::isWheelConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmouseareaprivate.html#isWheelConnected
    """
    #  bool QQuickMouseAreaPrivate::isWheelConnected()
    return self.uglySide.call(
        'ritual_ZN22QQuickMouseAreaPrivate16isWheelConnectedEv',
    )
