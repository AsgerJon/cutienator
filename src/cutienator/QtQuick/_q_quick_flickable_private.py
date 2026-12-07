"""
QQuickFlickablePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickflickable_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickFlickablePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent
from . import QQuickFlickable, QQuickItemPrivate, QQuickTimeLineValue

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QPointF, QRectF
  from ..QtGui import QInputEvent, QPointerEvent, QSinglePointEvent
  from ..QtGui import QVector2D
  from . import QQuickGeometryChange, QQuickItem, QQuickPointerHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QInputEvent = WAIT['QInputEvent']
  QObject = WAIT['QObject']
  QPointF = WAIT['QPointF']
  QPointerEvent = WAIT['QPointerEvent']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QQuickPointerHandler = WAIT['QQuickPointerHandler']
  QRectF = WAIT['QRectF']
  QSinglePointEvent = WAIT['QSinglePointEvent']
  QVector2D = WAIT['QVector2D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickFlickablePrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickFlickablePrivate: a plain Python object
  standing in front of one C++ QQuickFlickablePrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's QQuickFlickablePrivate
  is built on Qt's QQuickItemPrivate, and has everything that class has. Qt's
  QQuickFlickablePrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickFlickablePrivate> as well, which is not
  reflected.

  What exists
  -----------

  Every function of Qt's QQuickFlickablePrivate that has a ritual and that
  Python can call so far, 44 names in all: 'q_func', 'get', 'init', 'flickX',
  'flickY', 'flick', 'flickingStarted', 'fixupX', 'fixupY', 'fixup',
  'adjustContentPos', 'resetTimeline', 'clearTimeline', 'updateBeginningEnd',
  'isInnermostPressDelay', 'captureDelayedPress', 'clearDelayedPress',
  'replayDelayedPress', 'setViewportX', 'setViewportY', 'overShootDistance',
  'itemGeometryChanged', 'draggingStarting', 'draggingEnding',
  'isViewMoving', 'cancelInteraction', 'addPointerHandler',
  'wantsPointerEvent', 'fixupY_callback', 'fixupX_callback',
  'updateVelocity', 'viewportAxisMoved', 'handlePressEvent',
  'handleMoveEvent', 'handleReleaseEvent', 'buttonsAccepted',
  'maybeBeginDrag', 'drag', 'firstPointLocalVelocity', 'computeCurrentTime',
  'data_append', 'data_count', 'data_at', 'data_clear'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickFlickablePrivate that Python can read are attributes, 34 in all:
  'contentItem', 'moveReason', 'hMoved', 'vMoved', 'stealGrab', 'pressed',
  'scrollingPhase', 'interactive', 'calcVelocity', 'pixelAligned',
  'syncDrag', 'acceptedButtons', 'timer', 'lastPosTime', 'lastPressTime',
  'lastPos', 'pressPos', 'accumulatedWheelPixelDelta', 'deceleration',
  'wheelDeceleration', 'maxVelocity', 'delayedPressEvent', 'pressDelay',
  'fixupDuration', 'flickBoost', 'initialWheelFlickDistance', 'fixupMode',
  'vTime', 'visibleArea', 'flickableDirection', 'boundsBehavior',
  'boundsMovement', 'rebound', 'm_scrollEventTimer'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickFlickable *QQuickFlickablePrivate::q_func() const':
    takes in Python what 'QQuickFlickable *QQuickFlickablePrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QQuickFlickablePrivate is created at the first use, not by
    'QQuickFlickablePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickFlickablePrivate.
  - A class of a program built on QQuickFlickablePrivate writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QQuickFlickablePrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class FixupMode(CuteNum):
    """
    The enum 'QQuickFlickablePrivate::FixupMode' of Qt, with the 3 names Qt
    gives in it.
    """

    Normal = Kee[int](0)
    Immediate = Kee[int](1)
    ExtentChanged = Kee[int](2)

  class MovementReason(CuteNum):
    """
    The enum 'QQuickFlickablePrivate::MovementReason' of Qt, with the 3 names
    Qt gives in it.
    """

    Other = Kee[int](0)
    SetIndex = Kee[int](1)
    Mouse = Kee[int](2)

  #  The classes Qt writes inside QQuickFlickablePrivate, each a class in
  #  here as in C++.

  class AxisData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickFlickablePrivate::AxisData: a plain Python
    object standing in front of one C++ QQuickFlickablePrivate::AxisData.

    What exists
    -----------

    Every function of Qt's QQuickFlickablePrivate::AxisData that has a ritual
    and that Python can call so far, 5 names in all: 'reset',
    'markExtentsDirty', 'resetTransitionTo', 'addVelocitySample',
    'updateVelocity'. None can be made from Python: one comes out of a
    function of another class that gives one back. The data members of Qt's
    QQuickFlickablePrivate::AxisData that Python can read are attributes, 33
    in all: 'transitionToBounds', 'viewSize', 'pressPos', 'lastPos',
    'dragStartOffset', 'dragMinBound', 'dragMaxBound', 'previousDragDelta',
    'velocity', 'flickTarget', 'startMargin', 'endMargin', 'origin',
    'overshoot', 'transitionTo', 'continuousFlickVelocity', 'velocityTime',
    'vTime', 'atEnd', 'atBeginning', 'transitionToSet', 'fixingUp',
    'inOvershoot', 'inRebound', 'moving', 'flicking',
    'flickingWhenDragBegan', 'dragging', 'extentsChanged', 'explicitValue',
    'contentPositionChangedExternallyDuringDrag', 'minExtentDirty',
    'maxExtentDirty'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickFlickablePrivate::AxisData::~AxisData()': the destructor:
      Python never removes a C++ QQuickFlickablePrivate::AxisData.
    - Qt's 'writes the data member QQuickFlickableReboundTransition *
      QQuickFlickablePrivate::AxisData::transitionToBounds': a data member of
      a type Python has no way to hand over yet.
    - Qt's 'reads the data member QQuickFlickablePrivate::Velocity
      QQuickFlickablePrivate::AxisData::smoothVelocity': names
      'QQuickFlickablePrivate::Velocity', which stands beside this class
      inside 'QQuickFlickablePrivate' and cannot be named from here.

    What has no ritual
    ------------------

    1 of the 7 functions Qt declares: 1 takes or gives a type that cannot be
    passed yet.

    What to expect
    --------------

    - The C++ QQuickFlickablePrivate::AxisData is created at the first use,
      not by 'QQuickFlickablePrivate::AxisData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQuickFlickablePrivate::AxisData.
    - Each name of Qt's QQuickFlickablePrivate::AxisData that has no cute
      function yet, '__init__', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickFlickablePrivate::AxisData'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickFlickablePrivate::AxisData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    transitionToBounds = Field()
    viewSize = Field()
    pressPos = Field()
    lastPos = Field()
    dragStartOffset = Field()
    dragMinBound = Field()
    dragMaxBound = Field()
    previousDragDelta = Field()
    velocity = Field()
    flickTarget = Field()
    startMargin = Field()
    endMargin = Field()
    origin = Field()
    overshoot = Field()
    transitionTo = Field()
    continuousFlickVelocity = Field()
    velocityTime = Field()
    vTime = Field()
    atEnd = Field()
    atBeginning = Field()
    transitionToSet = Field()
    fixingUp = Field()
    inOvershoot = Field()
    inRebound = Field()
    moving = Field()
    flicking = Field()
    flickingWhenDragBegan = Field()
    dragging = Field()
    extentsChanged = Field()
    explicitValue = Field()
    contentPositionChangedExternallyDuringDrag = Field()
    minExtentDirty = Field()
    maxExtentDirty = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @transitionToBounds.GET
    def _getTransitionToBounds(self) -> Optional[int]:
      """
      Reads Qt's data member 'QQuickFlickableReboundTransition *
      QQuickFlickablePrivate::AxisData::transitionToBounds'.
      """
      #  reads the data member QQuickFlickableReboundTransition *
      #      QQuickFlickablePrivate::AxisData::transitionToBounds
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData18transitionToBounds',
      )

    @viewSize.GET
    def _getViewSize(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::viewSize'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::viewSize
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData8viewSize',
      )

    @pressPos.GET
    def _getPressPos(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::pressPos'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::pressPos
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData8pressPos',
      )

    @lastPos.GET
    def _getLastPos(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::lastPos'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::lastPos
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData7lastPos',
      )

    @dragStartOffset.GET
    def _getDragStartOffset(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::dragStartOffset'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::dragStartOffset
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData15dragStartOffset',
      )

    @dragMinBound.GET
    def _getDragMinBound(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::dragMinBound'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::dragMinBound
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData12dragMinBound',
      )

    @dragMaxBound.GET
    def _getDragMaxBound(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::dragMaxBound'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::dragMaxBound
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData12dragMaxBound',
      )

    @previousDragDelta.GET
    def _getPreviousDragDelta(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::previousDragDelta'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::previousDragDelta
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData17previousDragDelta',
      )

    @velocity.GET
    def _getVelocity(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::velocity'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::velocity
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData8velocity',
      )

    @flickTarget.GET
    def _getFlickTarget(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::flickTarget'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::flickTarget
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData11flickTarget',
      )

    @startMargin.GET
    def _getStartMargin(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::startMargin'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::startMargin
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData11startMargin',
      )

    @endMargin.GET
    def _getEndMargin(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::endMargin'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::endMargin
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData9endMargin',
      )

    @origin.GET
    def _getOrigin(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::origin'.
      """
      #  reads the data member qreal QQuickFlickablePrivate::AxisData::origin
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData6origin',
      )

    @overshoot.GET
    def _getOvershoot(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::overshoot'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::overshoot
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData9overshoot',
      )

    @transitionTo.GET
    def _getTransitionTo(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::transitionTo'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::transitionTo
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData12transitionTo',
      )

    @continuousFlickVelocity.GET
    def _getContinuousFlickVelocity(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::continuousFlickVelocity'.
      """
      #  reads the data member qreal
      #      QQuickFlickablePrivate::AxisData::continuousFlickVelocity
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData23continuousFlickVel'
          'ocity',
      )

    @velocityTime.GET
    def _getVelocityTime(self) -> QElapsedTimer:
      """
      Reads Qt's data member 'QElapsedTimer
      QQuickFlickablePrivate::AxisData::velocityTime' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickFlickablePrivate::AxisData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QElapsedTimer
      #      QQuickFlickablePrivate::AxisData::velocityTime
      address = self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData12velocityTime',
      )
      from ..QtCore import QElapsedTimer
      return QElapsedTimer._cuteInside(address, self)

    @vTime.GET
    def _getVTime(self) -> int:
      """
      Reads Qt's data member 'int QQuickFlickablePrivate::AxisData::vTime'.
      """
      #  reads the data member int QQuickFlickablePrivate::AxisData::vTime
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData5vTime',
      )

    @atEnd.GET
    def _getAtEnd(self) -> int:
      """
      Reads Qt's data member 'uint QQuickFlickablePrivate::AxisData::atEnd'.
      """
      #  reads the data member uint QQuickFlickablePrivate::AxisData::atEnd
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData5atEnd',
      )

    @atBeginning.GET
    def _getAtBeginning(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::atBeginning'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::atBeginning
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData11atBeginning',
      )

    @transitionToSet.GET
    def _getTransitionToSet(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::transitionToSet'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::transitionToSet
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData15transitionToSet',
      )

    @fixingUp.GET
    def _getFixingUp(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::fixingUp'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::fixingUp
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData8fixingUp',
      )

    @inOvershoot.GET
    def _getInOvershoot(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::inOvershoot'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::inOvershoot
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData11inOvershoot',
      )

    @inRebound.GET
    def _getInRebound(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::inRebound'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::inRebound
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData9inRebound',
      )

    @moving.GET
    def _getMoving(self) -> int:
      """
      Reads Qt's data member 'uint QQuickFlickablePrivate::AxisData::moving'.
      """
      #  reads the data member uint QQuickFlickablePrivate::AxisData::moving
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData6moving',
      )

    @flicking.GET
    def _getFlicking(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::flicking'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::flicking
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData8flicking',
      )

    @flickingWhenDragBegan.GET
    def _getFlickingWhenDragBegan(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::flickingWhenDragBegan'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::flickingWhenDragBegan
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData21flickingWhenDragBe'
          'gan',
      )

    @dragging.GET
    def _getDragging(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::dragging'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::dragging
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData8dragging',
      )

    @extentsChanged.GET
    def _getExtentsChanged(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::extentsChanged'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::extentsChanged
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData14extentsChanged',
      )

    @explicitValue.GET
    def _getExplicitValue(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::explicitValue'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::explicitValue
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData13explicitValue',
      )

    @contentPositionChangedExternallyDuringDrag.GET
    def _getContentPositionChangedExternallyDuringDrag(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::contentPositionChangedExternallyDuringDrag'.
      """
      #  reads the data member uint QQuickFlickablePrivate::AxisData::
      #      contentPositionChangedExternallyDuringDrag
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData42contentPositionCha'
          'ngedExternallyDuringDrag',
      )

    @minExtentDirty.GET
    def _getMinExtentDirty(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::minExtentDirty'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::minExtentDirty
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData14minExtentDirty',
      )

    @maxExtentDirty.GET
    def _getMaxExtentDirty(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::maxExtentDirty'.
      """
      #  reads the data member uint
      #      QQuickFlickablePrivate::AxisData::maxExtentDirty
      return self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8AxisData14maxExtentDirty',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @viewSize.SET
    def _setViewSize(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::viewSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('viewSize', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::viewSize
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData8viewSize', value,
      )

    @pressPos.SET
    def _setPressPos(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::pressPos'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('pressPos', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::pressPos
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData8pressPos', value,
      )

    @lastPos.SET
    def _setLastPos(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::lastPos'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('lastPos', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::lastPos
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData7lastPos', value,
      )

    @dragStartOffset.SET
    def _setDragStartOffset(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::dragStartOffset'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dragStartOffset', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::dragStartOffset
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData15dragStartOffset',
          value,
      )

    @dragMinBound.SET
    def _setDragMinBound(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::dragMinBound'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dragMinBound', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::dragMinBound
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData12dragMinBound',
          value,
      )

    @dragMaxBound.SET
    def _setDragMaxBound(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::dragMaxBound'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dragMaxBound', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::dragMaxBound
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData12dragMaxBound',
          value,
      )

    @previousDragDelta.SET
    def _setPreviousDragDelta(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::previousDragDelta'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('previousDragDelta', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::previousDragDelta
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData17previousDragDelta',
          value,
      )

    @velocity.SET
    def _setVelocity(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::velocity'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('velocity', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::velocity
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData8velocity', value,
      )

    @flickTarget.SET
    def _setFlickTarget(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::flickTarget'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('flickTarget', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::flickTarget
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData11flickTarget', value,
      )

    @startMargin.SET
    def _setStartMargin(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::startMargin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('startMargin', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::startMargin
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData11startMargin', value,
      )

    @endMargin.SET
    def _setEndMargin(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::endMargin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('endMargin', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::endMargin
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData9endMargin', value,
      )

    @origin.SET
    def _setOrigin(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::origin'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('origin', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::origin
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData6origin', value,
      )

    @overshoot.SET
    def _setOvershoot(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::overshoot'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('overshoot', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::overshoot
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData9overshoot', value,
      )

    @transitionTo.SET
    def _setTransitionTo(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::transitionTo'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('transitionTo', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::transitionTo
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData12transitionTo',
          value,
      )

    @continuousFlickVelocity.SET
    def _setContinuousFlickVelocity(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickFlickablePrivate::AxisData::continuousFlickVelocity'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('continuousFlickVelocity', value, int, float)
      #  writes the data member qreal
      #      QQuickFlickablePrivate::AxisData::continuousFlickVelocity
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData23continuousFlickVel'
          'ocity',
          value,
      )

    @velocityTime.SET
    def _setVelocityTime(self, value: QElapsedTimer) -> None:
      """
      Writes Qt's data member 'QElapsedTimer
      QQuickFlickablePrivate::AxisData::velocityTime'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QElapsedTimer
      if not isinstance(value, QElapsedTimer):
        raise TypeException('velocityTime', value, QElapsedTimer)
      #  writes the data member QElapsedTimer
      #      QQuickFlickablePrivate::AxisData::velocityTime
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData12velocityTime',
          self._valueOf(value),
      )

    @vTime.SET
    def _setVTime(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQuickFlickablePrivate::AxisData::vTime'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('vTime', value, int)
      #  writes the data member int QQuickFlickablePrivate::AxisData::vTime
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData5vTime', value,
      )

    @atEnd.SET
    def _setAtEnd(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QQuickFlickablePrivate::AxisData::atEnd'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('atEnd', value, int)
      #  writes the data member uint QQuickFlickablePrivate::AxisData::atEnd
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData5atEnd', value,
      )

    @atBeginning.SET
    def _setAtBeginning(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::atBeginning'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('atBeginning', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::atBeginning
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData11atBeginning', value,
      )

    @transitionToSet.SET
    def _setTransitionToSet(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::transitionToSet'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('transitionToSet', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::transitionToSet
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData15transitionToSet',
          value,
      )

    @fixingUp.SET
    def _setFixingUp(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::fixingUp'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fixingUp', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::fixingUp
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData8fixingUp', value,
      )

    @inOvershoot.SET
    def _setInOvershoot(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::inOvershoot'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('inOvershoot', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::inOvershoot
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData11inOvershoot', value,
      )

    @inRebound.SET
    def _setInRebound(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::inRebound'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('inRebound', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::inRebound
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData9inRebound', value,
      )

    @moving.SET
    def _setMoving(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::moving'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('moving', value, int)
      #  writes the data member uint QQuickFlickablePrivate::AxisData::moving
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData6moving', value,
      )

    @flicking.SET
    def _setFlicking(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::flicking'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('flicking', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::flicking
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData8flicking', value,
      )

    @flickingWhenDragBegan.SET
    def _setFlickingWhenDragBegan(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::flickingWhenDragBegan'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('flickingWhenDragBegan', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::flickingWhenDragBegan
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData21flickingWhenDragBe'
          'gan',
          value,
      )

    @dragging.SET
    def _setDragging(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::dragging'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('dragging', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::dragging
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData8dragging', value,
      )

    @extentsChanged.SET
    def _setExtentsChanged(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::extentsChanged'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('extentsChanged', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::extentsChanged
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData14extentsChanged',
          value,
      )

    @explicitValue.SET
    def _setExplicitValue(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::explicitValue'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('explicitValue', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::explicitValue
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData13explicitValue',
          value,
      )

    @contentPositionChangedExternallyDuringDrag.SET
    def _setContentPositionChangedExternallyDuringDrag(
        self,
        value: int,
    ) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::contentPositionChangedExternallyDuringDrag'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException(
            'contentPositionChangedExternallyDuringDrag', value, int)
      #  writes the data member uint QQuickFlickablePrivate::AxisData::
      #      contentPositionChangedExternallyDuringDrag
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData42contentPositionCha'
          'ngedExternallyDuringDrag',
          value,
      )

    @minExtentDirty.SET
    def _setMinExtentDirty(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::minExtentDirty'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('minExtentDirty', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::minExtentDirty
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData14minExtentDirty',
          value,
      )

    @maxExtentDirty.SET
    def _setMaxExtentDirty(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickFlickablePrivate::AxisData::maxExtentDirty'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxExtentDirty', value, int)
      #  writes the data member uint
      #      QQuickFlickablePrivate::AxisData::maxExtentDirty
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8AxisData14maxExtentDirty',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def __init__(*__, **_) -> Never:
      """
      Qt's 'QQuickFlickablePrivate::AxisData::AxisData(QQuickFlickablePrivate
      *fp, void (QQuickFlickablePrivate::*)(qreal) func)': takes or gives a
      type that cannot be passed yet: void
      (QQuickFlickablePrivate::*)(qreal).
      """
      raise NotImplementedError(
          "'QQuickFlickablePrivate.AxisData.__init__' has no cute function "
          "yet. Qt's "
          "'QQuickFlickablePrivate::AxisData::AxisData(QQuickFlickablePrivat"
          "e *fp, void (QQuickFlickablePrivate::*)(qreal) func)': takes or "
          "gives a type that cannot be passed yet: void "
          "(QQuickFlickablePrivate::*)(qreal).")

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

    def reset(self) -> None:
      """
      Calls Qt's 'void QQuickFlickablePrivate::AxisData::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickflickableprivate-axisdata.html#reset
      """
      #  void QQuickFlickablePrivate::AxisData::reset()
      self.uglySide.call(
          'ritual_ZN22QQuickFlickablePrivate8AxisData5resetEv',
      )

    def markExtentsDirty(self) -> None:
      """
      Calls Qt's 'void QQuickFlickablePrivate::AxisData::markExtentsDirty()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickflickableprivate-axisdata.html
      """
      #  void QQuickFlickablePrivate::AxisData::markExtentsDirty()
      self.uglySide.call(
          'ritual_ZN22QQuickFlickablePrivate8AxisData16markExtentsDirtyEv',
      )

    def resetTransitionTo(self) -> None:
      """
      Calls Qt's 'void
      QQuickFlickablePrivate::AxisData::resetTransitionTo()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickflickableprivate-axisdata.html
      """
      #  void QQuickFlickablePrivate::AxisData::resetTransitionTo()
      self.uglySide.call(
          'ritual_ZN22QQuickFlickablePrivate8AxisData17resetTransitionToEv',
      )

    @overload(float, float)
    def addVelocitySample(self, v: float, maxVelocity: float) -> None:
      """
      Calls Qt's 'void
      QQuickFlickablePrivate::AxisData::addVelocitySample(qreal v, qreal
      maxVelocity)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickflickableprivate-axisdata.html

      Parameters
      ----------

      v : float
        Passed on as it is.

      maxVelocity : float
        Passed on as it is.
      """
      #  void QQuickFlickablePrivate::AxisData::addVelocitySample(qreal v,
      #      qreal maxVelocity)
      self.uglySide.call(
          'ritual_ZN22QQuickFlickablePrivate8AxisData17addVelocitySampleEdd',
          v, maxVelocity,
      )

    def updateVelocity(self) -> None:
      """
      Calls Qt's 'void QQuickFlickablePrivate::AxisData::updateVelocity()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickflickableprivate-axisdata.html
      """
      #  void QQuickFlickablePrivate::AxisData::updateVelocity()
      self.uglySide.call(
          'ritual_ZN22QQuickFlickablePrivate8AxisData14updateVelocityEv',
      )

  class Velocity(QQuickTimeLineValue):
    """
    The cute side of Qt's QQuickFlickablePrivate::Velocity: a plain Python
    object standing in front of one C++ QQuickFlickablePrivate::Velocity.

    It is built on the cute 'QQuickTimeLineValue', as Qt's
    QQuickFlickablePrivate::Velocity is built on Qt's QQuickTimeLineValue,
    and has everything that class has.

    C++ hands a QQuickFlickablePrivate::Velocity around as a copy, so every
    C++ QQuickFlickablePrivate::Velocity behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QQuickFlickablePrivate::Velocity that has a ritual
    and that Python can call so far, 1 name in all: 'setValue'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickFlickablePrivate::Velocity that Python can read are attributes, 1
    in all: 'parent'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickFlickablePrivate::Velocity::~Velocity()': the destructor:
      Python removes its C++ QQuickFlickablePrivate::Velocity by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuickFlickablePrivate::Velocity is created at the first use,
      not by 'QQuickFlickablePrivate::Velocity(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickFlickablePrivate::Velocity back gives a copy
      the ritual made for Python, in a new cute
      QQuickFlickablePrivate::Velocity.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQuickFlickablePrivate = WAIT['QQuickFlickablePrivate']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickFlickablePrivate::Velocity'

    #  What C++ makes a QQuickFlickablePrivate::Velocity of, unasked, where a
    #  QQuickFlickablePrivate::Velocity is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QQuickFlickablePrivate::Velocity is taken makes one of it; see
    #  'CuteSpace'.
    __implicit_from__ = ('QQuickFlickablePrivate',)

    #  A C++ QQuickFlickablePrivate::Velocity Python makes is of a Cute++
    #  class, in which Python can take functions over. This ritual hands one
    #  over; see 'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QQuickFlickablePrivate_Velocity'

    #  Qt's '~QQuickFlickablePrivate::Velocity()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickFlickablePrivate::Velocity
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QQuickFlickablePrivate8VelocityD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickFlickablePrivate::Velocity, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    parent = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @parent.GET
    def _getParent(self) -> Optional[QQuickFlickablePrivate]:
      """
      Reads Qt's data member 'QQuickFlickablePrivate *
      QQuickFlickablePrivate::Velocity::parent'.
      """
      #  reads the data member QQuickFlickablePrivate *
      #      QQuickFlickablePrivate::Velocity::parent
      address = self.uglySide.call(
          'ritual_get_22QQuickFlickablePrivate8Velocity6parent',
      )
      return QQuickFlickablePrivate._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @parent.SET
    def _setParent(self, value: QQuickFlickablePrivate) -> None:
      """
      Writes Qt's data member 'QQuickFlickablePrivate *
      QQuickFlickablePrivate::Velocity::parent'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QQuickFlickablePrivate, NoneType)):
        raise TypeException(
            'parent', value, QQuickFlickablePrivate, NoneType)
      #  writes the data member QQuickFlickablePrivate *
      #      QQuickFlickablePrivate::Velocity::parent
      self.uglySide.call(
          'ritual_set_22QQuickFlickablePrivate8Velocity6parent',
          self._addressOf(value),
      )

    @overload(float)
    def setValue(self, v: float) -> None:
      """
      Calls Qt's 'void QQuickFlickablePrivate::Velocity::setValue(qreal v)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickflickableprivate-velocity.html#setValue

      Parameters
      ----------

      v : float
        Passed on as it is.
      """
      #  void QQuickFlickablePrivate::Velocity::setValue(qreal v)
      ritual = 'ritual_ZN22QQuickFlickablePrivate8Velocity8setValueEd'
      if self.uglySide.isOurs():
        ritual = 'ritual_own_ZN22QQuickFlickablePrivate8Velocity8setValueEd'
      self.uglySide.call(ritual, v)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Velocity:
      """
      Gives a new QQuickFlickablePrivate::Velocity made by Qt's copy
      constructor: a C++ QQuickFlickablePrivate::Velocity of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickFlickablePrivate.Velocity(self)

    def __deepcopy__(self, memo: dict) -> Velocity:
      """As '__copy__': C++ copies a QQuickFlickablePrivate::Velocity whole."""
      return QQuickFlickablePrivate.Velocity(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QQuickFlickablePrivate)
    @overload(NoneType)
    def __init__(self, p: Optional[QQuickFlickablePrivate]) -> None:
      """
      Notes what was given, for Qt's
      'QQuickFlickablePrivate::Velocity::Velocity(QQuickFlickablePrivate
      *p)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickflickableprivate-velocity.html#Velocity

      Parameters
      ----------

      p : Optional[QQuickFlickablePrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQuickFlickablePrivate::Velocity::Velocity(QQuickFlickablePrivate
      #      *p)
      self._noteCreation(
          QQuickFlickablePrivate.Velocity, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN22QQuickFlickablePrivate8VelocityC1EPS_',
              self._addressOf(p),
          ))

    @overload(THIS)
    def __init__(self, other: QQuickFlickablePrivate.Velocity) -> None:
      """
      Notes what was given, for Qt's
      'QQuickFlickablePrivate::Velocity::Velocity(const
      QQuickFlickablePrivate::Velocity &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickflickableprivate-velocity.html#Velocity

      Parameters
      ----------

      other : QQuickFlickablePrivate.Velocity
        Passed on as a value: Qt reads the C++
        QQuickFlickablePrivate::Velocity, which stays Python's own.
      """
      #  QQuickFlickablePrivate::Velocity::Velocity(const
      #      QQuickFlickablePrivate::Velocity &other)
      self._noteCreation(
          QQuickFlickablePrivate.Velocity, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN22QQuickFlickablePrivate8VelocityC1ERKS0_',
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
  @overload(QQuickFlickable)
  @overload(NoneType)
  def get(o: Optional[QQuickFlickable]) -> Optional[QQuickFlickablePrivate]:
    """
    Calls Qt's 'QQuickFlickablePrivate
    *QQuickFlickablePrivate::get(QQuickFlickable *o)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickflickableprivate.html#get

    Parameters
    ----------

    o : Optional[QQuickFlickable]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickFlickablePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickFlickablePrivate *QQuickFlickablePrivate::get(QQuickFlickable
    #      *o)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickFlickablePrivate3getEP15QQuickFlickable',
        CuteMixin._addressOf(o),
    )
    return QQuickFlickablePrivate._cuteAt(address)

  @staticmethod
  @overload(object)
  def fixupY_callback(data: object) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::fixupY_callback(void *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#fixupY_callback

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickFlickablePrivate::fixupY_callback(void *a0)
    data = CuteMixin._memoryOf(data, None, True)
    Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickFlickablePrivate15fixupY_callbackEPv',
        data[0],
    )

  @staticmethod
  @overload(object)
  def fixupX_callback(data: object) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::fixupX_callback(void *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#fixupX_callback

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickFlickablePrivate::fixupX_callback(void *a0)
    data = CuteMixin._memoryOf(data, None, True)
    Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickFlickablePrivate15fixupX_callbackEPv',
        data[0],
    )

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def data_append(prop: Optional[int], o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QQuickFlickablePrivate::data_append(QQmlListProperty<QObject> *a0,
    QObject *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#data_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickFlickablePrivate::data_append(QQmlListProperty<QObject>
    #      *a0, QObject *a1)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickFlickablePrivate11data_appendEP16QQmlListProperty'
        'I7QObjectEPS1_',
        prop, CuteMixin._addressOf(o, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_count(a0: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickFlickablePrivate::data_count(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#data_count

    Parameters
    ----------

    a0 : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuickFlickablePrivate::data_count(QQmlListProperty<QObject>
    #      *a0)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickFlickablePrivate10data_countEP16QQmlListPropertyI'
        '7QObjectE',
        a0,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def data_at(a0: Optional[int], a1: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQuickFlickablePrivate::data_at(QQmlListProperty<QObject> *a0, qsizetype
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#data_at

    Parameters
    ----------

    a0 : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    a1 : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickFlickablePrivate::data_at(QQmlListProperty<QObject>
    #      *a0, qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickFlickablePrivate7data_atEP16QQmlListPropertyI7QOb'
        'jectEx',
        a0, a1,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_clear(a0: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickFlickablePrivate::data_clear(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#data_clear

    Parameters
    ----------

    a0 : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickFlickablePrivate::data_clear(QQmlListProperty<QObject> *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickFlickablePrivate10data_clearEP16QQmlListPropertyI'
        '7QObjectE',
        a0,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickFlickablePrivate'

  #  The functions Qt calls itself that QQuickFlickablePrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'flick': (
          ('_ZN22QQuickFlickablePrivate5flickERNS_8AxisDataEdddPFvPvEN6QEve'
           'nt4TypeEd',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQuick:QQuickFlickablePrivate.AxisData'),
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('address', 'memory', ''),
               ('int', 'enum', 'QtCore:QEvent.Type'),
               ('double', 'number', ''),
           )),
      ),
      'fixup': (
          ('_ZN22QQuickFlickablePrivate5fixupERNS_8AxisDataEdd',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQuick:QQuickFlickablePrivate.AxisData'),
               ('double', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
      'itemGeometryChanged': (
          ('_ZN22QQuickFlickablePrivate19itemGeometryChangedEP10QQuickItem2'
           '0QQuickGeometryChangeRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtQuick:QQuickGeometryChange'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'wantsPointerEvent': (
          ('_ZN22QQuickFlickablePrivate17wantsPointerEventEPK13QPointerEven'
           't',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QPointerEvent'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickFlickablePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  contentItem = Field()
  moveReason = Field()
  hMoved = Field()
  vMoved = Field()
  stealGrab = Field()
  pressed = Field()
  scrollingPhase = Field()
  interactive = Field()
  calcVelocity = Field()
  pixelAligned = Field()
  syncDrag = Field()
  acceptedButtons = Field()
  timer = Field()
  lastPosTime = Field()
  lastPressTime = Field()
  lastPos = Field()
  pressPos = Field()
  accumulatedWheelPixelDelta = Field()
  deceleration = Field()
  wheelDeceleration = Field()
  maxVelocity = Field()
  delayedPressEvent = Field()
  pressDelay = Field()
  fixupDuration = Field()
  flickBoost = Field()
  initialWheelFlickDistance = Field()
  fixupMode = Field()
  vTime = Field()
  visibleArea = Field()
  flickableDirection = Field()
  boundsBehavior = Field()
  boundsMovement = Field()
  rebound = Field()
  m_scrollEventTimer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contentItem.GET
  def _getContentItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickFlickablePrivate::contentItem'.
    """
    #  reads the data member QQuickItem * QQuickFlickablePrivate::contentItem
    address = self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate11contentItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @moveReason.GET
  def _getMoveReason(self) -> MovementReason:
    """
    Reads Qt's data member 'QQuickFlickablePrivate::MovementReason
    QQuickFlickablePrivate::moveReason'.
    """
    #  reads the data member MovementReason
    #      QQuickFlickablePrivate::moveReason
    return QQuickFlickablePrivate.MovementReason(self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate10moveReason',
    ))

  @hMoved.GET
  def _getHMoved(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickFlickablePrivate::hMoved'.
    """
    #  reads the data member bool QQuickFlickablePrivate::hMoved
    return self.uglySide.call('ritual_get_22QQuickFlickablePrivate6hMoved')

  @vMoved.GET
  def _getVMoved(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickFlickablePrivate::vMoved'.
    """
    #  reads the data member bool QQuickFlickablePrivate::vMoved
    return self.uglySide.call('ritual_get_22QQuickFlickablePrivate6vMoved')

  @stealGrab.GET
  def _getStealGrab(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickFlickablePrivate::stealGrab'.
    """
    #  reads the data member bool QQuickFlickablePrivate::stealGrab
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate9stealGrab',
    )

  @pressed.GET
  def _getPressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickFlickablePrivate::pressed'.
    """
    #  reads the data member bool QQuickFlickablePrivate::pressed
    return self.uglySide.call('ritual_get_22QQuickFlickablePrivate7pressed')

  @scrollingPhase.GET
  def _getScrollingPhase(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickFlickablePrivate::scrollingPhase'.
    """
    #  reads the data member bool QQuickFlickablePrivate::scrollingPhase
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate14scrollingPhase',
    )

  @interactive.GET
  def _getInteractive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickFlickablePrivate::interactive'.
    """
    #  reads the data member bool QQuickFlickablePrivate::interactive
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate11interactive',
    )

  @calcVelocity.GET
  def _getCalcVelocity(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickFlickablePrivate::calcVelocity'.
    """
    #  reads the data member bool QQuickFlickablePrivate::calcVelocity
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate12calcVelocity',
    )

  @pixelAligned.GET
  def _getPixelAligned(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickFlickablePrivate::pixelAligned'.
    """
    #  reads the data member bool QQuickFlickablePrivate::pixelAligned
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate12pixelAligned',
    )

  @syncDrag.GET
  def _getSyncDrag(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickFlickablePrivate::syncDrag'.
    """
    #  reads the data member bool QQuickFlickablePrivate::syncDrag
    return self.uglySide.call('ritual_get_22QQuickFlickablePrivate8syncDrag')

  @acceptedButtons.GET
  def _getAcceptedButtons(self) -> Qt.MouseButtons:
    """
    Reads Qt's data member 'Qt::MouseButtons
    QQuickFlickablePrivate::acceptedButtons'.
    """
    #  reads the data member Qt::MouseButtons
    #      QQuickFlickablePrivate::acceptedButtons
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate15acceptedButtons',
    ))

  @timer.GET
  def _getTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QQuickFlickablePrivate::timer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickFlickablePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QElapsedTimer QQuickFlickablePrivate::timer
    address = self.uglySide.call('ritual_get_22QQuickFlickablePrivate5timer')
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @lastPosTime.GET
  def _getLastPosTime(self) -> int:
    """
    Reads Qt's data member 'qint64 QQuickFlickablePrivate::lastPosTime'.
    """
    #  reads the data member qint64 QQuickFlickablePrivate::lastPosTime
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate11lastPosTime',
    )

  @lastPressTime.GET
  def _getLastPressTime(self) -> int:
    """
    Reads Qt's data member 'qint64 QQuickFlickablePrivate::lastPressTime'.
    """
    #  reads the data member qint64 QQuickFlickablePrivate::lastPressTime
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate13lastPressTime',
    )

  @lastPos.GET
  def _getLastPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickFlickablePrivate::lastPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickFlickablePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickFlickablePrivate::lastPos
    address = self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate7lastPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @pressPos.GET
  def _getPressPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickFlickablePrivate::pressPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickFlickablePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickFlickablePrivate::pressPos
    address = self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate8pressPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @accumulatedWheelPixelDelta.GET
  def _getAccumulatedWheelPixelDelta(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D
    QQuickFlickablePrivate::accumulatedWheelPixelDelta' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickFlickablePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector2D
    #      QQuickFlickablePrivate::accumulatedWheelPixelDelta
    address = self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate26accumulatedWheelPixelDelta',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @deceleration.GET
  def _getDeceleration(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickFlickablePrivate::deceleration'.
    """
    #  reads the data member qreal QQuickFlickablePrivate::deceleration
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate12deceleration',
    )

  @wheelDeceleration.GET
  def _getWheelDeceleration(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickFlickablePrivate::wheelDeceleration'.
    """
    #  reads the data member qreal QQuickFlickablePrivate::wheelDeceleration
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate17wheelDeceleration',
    )

  @maxVelocity.GET
  def _getMaxVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickFlickablePrivate::maxVelocity'.
    """
    #  reads the data member qreal QQuickFlickablePrivate::maxVelocity
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate11maxVelocity',
    )

  @delayedPressEvent.GET
  def _getDelayedPressEvent(self) -> Optional[QPointerEvent]:
    """
    Reads Qt's data member 'QPointerEvent *
    QQuickFlickablePrivate::delayedPressEvent'.
    """
    #  reads the data member QPointerEvent *
    #      QQuickFlickablePrivate::delayedPressEvent
    address = self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate17delayedPressEvent',
    )
    from ..QtGui import QPointerEvent
    return QPointerEvent._cuteAt(address)

  @pressDelay.GET
  def _getPressDelay(self) -> int:
    """
    Reads Qt's data member 'int QQuickFlickablePrivate::pressDelay'.
    """
    #  reads the data member int QQuickFlickablePrivate::pressDelay
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate10pressDelay',
    )

  @fixupDuration.GET
  def _getFixupDuration(self) -> int:
    """
    Reads Qt's data member 'int QQuickFlickablePrivate::fixupDuration'.
    """
    #  reads the data member int QQuickFlickablePrivate::fixupDuration
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate13fixupDuration',
    )

  @flickBoost.GET
  def _getFlickBoost(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickFlickablePrivate::flickBoost'.
    """
    #  reads the data member qreal QQuickFlickablePrivate::flickBoost
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate10flickBoost',
    )

  @initialWheelFlickDistance.GET
  def _getInitialWheelFlickDistance(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickFlickablePrivate::initialWheelFlickDistance'.
    """
    #  reads the data member qreal
    #      QQuickFlickablePrivate::initialWheelFlickDistance
    return self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate25initialWheelFlickDistance',
    )

  @fixupMode.GET
  def _getFixupMode(self) -> FixupMode:
    """
    Reads Qt's data member 'QQuickFlickablePrivate::FixupMode
    QQuickFlickablePrivate::fixupMode'.
    """
    #  reads the data member FixupMode QQuickFlickablePrivate::fixupMode
    return QQuickFlickablePrivate.FixupMode(self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate9fixupMode',
    ))

  @vTime.GET
  def _getVTime(self) -> int:
    """
    Reads Qt's data member 'int QQuickFlickablePrivate::vTime'.
    """
    #  reads the data member int QQuickFlickablePrivate::vTime
    return self.uglySide.call('ritual_get_22QQuickFlickablePrivate5vTime')

  @visibleArea.GET
  def _getVisibleArea(self) -> Optional[QQuickFlickableVisibleArea]:
    """
    Reads Qt's data member 'QQuickFlickableVisibleArea *
    QQuickFlickablePrivate::visibleArea'.
    """
    #  reads the data member QQuickFlickableVisibleArea *
    #      QQuickFlickablePrivate::visibleArea
    address = self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate11visibleArea',
    )
    from . import QQuickFlickableVisibleArea
    return QQuickFlickableVisibleArea._cuteAt(address)

  @flickableDirection.GET
  def _getFlickableDirection(self) -> QQuickFlickable.FlickableDirection:
    """
    Reads Qt's data member 'QQuickFlickable::FlickableDirection
    QQuickFlickablePrivate::flickableDirection'.
    """
    #  reads the data member QQuickFlickable::FlickableDirection
    #      QQuickFlickablePrivate::flickableDirection
    return QQuickFlickable.FlickableDirection(self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate18flickableDirection',
    ))

  @boundsBehavior.GET
  def _getBoundsBehavior(self) -> QQuickFlickable.BoundsBehavior:
    """
    Reads Qt's data member 'QQuickFlickable::BoundsBehavior
    QQuickFlickablePrivate::boundsBehavior'.
    """
    #  reads the data member QQuickFlickable::BoundsBehavior
    #      QQuickFlickablePrivate::boundsBehavior
    return QQuickFlickable.BoundsBehavior(self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate14boundsBehavior',
    ))

  @boundsMovement.GET
  def _getBoundsMovement(self) -> QQuickFlickable.BoundsMovement:
    """
    Reads Qt's data member 'QQuickFlickable::BoundsMovement
    QQuickFlickablePrivate::boundsMovement'.
    """
    #  reads the data member QQuickFlickable::BoundsMovement
    #      QQuickFlickablePrivate::boundsMovement
    return QQuickFlickable.BoundsMovement(self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate14boundsMovement',
    ))

  @rebound.GET
  def _getRebound(self) -> Optional[QQuickTransition]:
    """
    Reads Qt's data member 'QQuickTransition *
    QQuickFlickablePrivate::rebound'.
    """
    #  reads the data member QQuickTransition *
    #      QQuickFlickablePrivate::rebound
    address = self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate7rebound',
    )
    from . import QQuickTransition
    return QQuickTransition._cuteAt(address)

  @m_scrollEventTimer.GET
  def _getM_scrollEventTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QQuickFlickablePrivate::m_scrollEventTimer' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickFlickablePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      QQuickFlickablePrivate::m_scrollEventTimer
    address = self.uglySide.call(
        'ritual_get_22QQuickFlickablePrivate18m_scrollEventTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @overload(QQuickItem)
  @overload(NoneType)
  def isInnermostPressDelay(self, item: Optional[QQuickItem]) -> bool:
    """
    Calls Qt's 'bool QQuickFlickablePrivate::isInnermostPressDelay(QQuickItem
    *item) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#isInnermostPressDelay

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickFlickablePrivate::isInnermostPressDelay(QQuickItem *item)
    #      const
    return self.uglySide.call(
        'ritual_ZNK22QQuickFlickablePrivate21isInnermostPressDelayEP10QQuic'
        'kItem',
        self._addressOf(item),
    )

  @overload(float)
  def overShootDistance(self, velocity: float) -> float:
    """
    Calls Qt's 'qreal QQuickFlickablePrivate::overShootDistance(qreal
    velocity) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#overShootDistance

    Parameters
    ----------

    velocity : float
      Passed on as it is.
    """
    #  qreal QQuickFlickablePrivate::overShootDistance(qreal velocity) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickFlickablePrivate17overShootDistanceEd', velocity,
    )

  def isViewMoving(self) -> bool:
    """
    Calls Qt's 'bool QQuickFlickablePrivate::isViewMoving() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#isViewMoving
    """
    #  bool QQuickFlickablePrivate::isViewMoving() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickFlickablePrivate12isViewMovingEv',
    )

  @overload(QInputEvent)
  @overload(NoneType)
  def computeCurrentTime(self, event: Optional[QInputEvent]) -> int:
    """
    Calls Qt's 'qint64 QQuickFlickablePrivate::computeCurrentTime(QInputEvent
    *event) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#computeCurrentTime

    Parameters
    ----------

    event : Optional[QInputEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qint64 QQuickFlickablePrivate::computeCurrentTime(QInputEvent *event)
    #      const
    return self.uglySide.call(
        'ritual_ZNK22QQuickFlickablePrivate18computeCurrentTimeEP11QInputEv'
        'ent',
        self._addressOf(event),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contentItem.SET
  def _setContentItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickFlickablePrivate::contentItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('contentItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickFlickablePrivate::contentItem
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate11contentItem',
        self._addressOf(value),
    )

  @moveReason.SET
  def _setMoveReason(self, value: MovementReason) -> None:
    """
    Writes Qt's data member 'QQuickFlickablePrivate::MovementReason
    QQuickFlickablePrivate::moveReason'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickFlickablePrivate.MovementReason):
      raise TypeException(
          'moveReason', value, QQuickFlickablePrivate.MovementReason)
    #  writes the data member MovementReason
    #      QQuickFlickablePrivate::moveReason
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate10moveReason', value.value,
    )

  @hMoved.SET
  def _setHMoved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickFlickablePrivate::hMoved'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hMoved', value, bool)
    #  writes the data member bool QQuickFlickablePrivate::hMoved
    self.uglySide.call('ritual_set_22QQuickFlickablePrivate6hMoved', value)

  @vMoved.SET
  def _setVMoved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickFlickablePrivate::vMoved'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('vMoved', value, bool)
    #  writes the data member bool QQuickFlickablePrivate::vMoved
    self.uglySide.call('ritual_set_22QQuickFlickablePrivate6vMoved', value)

  @stealGrab.SET
  def _setStealGrab(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickFlickablePrivate::stealGrab'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stealGrab', value, bool)
    #  writes the data member bool QQuickFlickablePrivate::stealGrab
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate9stealGrab', value,
    )

  @pressed.SET
  def _setPressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickFlickablePrivate::pressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pressed', value, bool)
    #  writes the data member bool QQuickFlickablePrivate::pressed
    self.uglySide.call('ritual_set_22QQuickFlickablePrivate7pressed', value)

  @scrollingPhase.SET
  def _setScrollingPhase(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickFlickablePrivate::scrollingPhase'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('scrollingPhase', value, bool)
    #  writes the data member bool QQuickFlickablePrivate::scrollingPhase
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate14scrollingPhase', value,
    )

  @interactive.SET
  def _setInteractive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickFlickablePrivate::interactive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('interactive', value, bool)
    #  writes the data member bool QQuickFlickablePrivate::interactive
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate11interactive', value,
    )

  @calcVelocity.SET
  def _setCalcVelocity(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickFlickablePrivate::calcVelocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('calcVelocity', value, bool)
    #  writes the data member bool QQuickFlickablePrivate::calcVelocity
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate12calcVelocity', value,
    )

  @pixelAligned.SET
  def _setPixelAligned(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickFlickablePrivate::pixelAligned'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pixelAligned', value, bool)
    #  writes the data member bool QQuickFlickablePrivate::pixelAligned
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate12pixelAligned', value,
    )

  @syncDrag.SET
  def _setSyncDrag(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickFlickablePrivate::syncDrag'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('syncDrag', value, bool)
    #  writes the data member bool QQuickFlickablePrivate::syncDrag
    self.uglySide.call('ritual_set_22QQuickFlickablePrivate8syncDrag', value)

  @acceptedButtons.SET
  def _setAcceptedButtons(self, value: Qt.MouseButtons) -> None:
    """
    Writes Qt's data member 'Qt::MouseButtons
    QQuickFlickablePrivate::acceptedButtons'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButtons):
      raise TypeException('acceptedButtons', value, Qt.MouseButtons)
    #  writes the data member Qt::MouseButtons
    #      QQuickFlickablePrivate::acceptedButtons
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate15acceptedButtons', value.value,
    )

  @timer.SET
  def _setTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QQuickFlickablePrivate::timer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('timer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QQuickFlickablePrivate::timer
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate5timer', self._valueOf(value),
    )

  @lastPosTime.SET
  def _setLastPosTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QQuickFlickablePrivate::lastPosTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastPosTime', value, int)
    #  writes the data member qint64 QQuickFlickablePrivate::lastPosTime
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate11lastPosTime', value,
    )

  @lastPressTime.SET
  def _setLastPressTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QQuickFlickablePrivate::lastPressTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastPressTime', value, int)
    #  writes the data member qint64 QQuickFlickablePrivate::lastPressTime
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate13lastPressTime', value,
    )

  @lastPos.SET
  def _setLastPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickFlickablePrivate::lastPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastPos', value, QPointF)
    #  writes the data member QPointF QQuickFlickablePrivate::lastPos
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate7lastPos',
        self._valueOf(value, 'QPointF'),
    )

  @pressPos.SET
  def _setPressPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickFlickablePrivate::pressPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pressPos', value, QPointF)
    #  writes the data member QPointF QQuickFlickablePrivate::pressPos
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate8pressPos',
        self._valueOf(value, 'QPointF'),
    )

  @accumulatedWheelPixelDelta.SET
  def _setAccumulatedWheelPixelDelta(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    QQuickFlickablePrivate::accumulatedWheelPixelDelta'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('accumulatedWheelPixelDelta', value, QVector2D)
    #  writes the data member QVector2D
    #      QQuickFlickablePrivate::accumulatedWheelPixelDelta
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate26accumulatedWheelPixelDelta',
        self._valueOf(value),
    )

  @deceleration.SET
  def _setDeceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickFlickablePrivate::deceleration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('deceleration', value, int, float)
    #  writes the data member qreal QQuickFlickablePrivate::deceleration
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate12deceleration', value,
    )

  @wheelDeceleration.SET
  def _setWheelDeceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickFlickablePrivate::wheelDeceleration'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('wheelDeceleration', value, int, float)
    #  writes the data member qreal QQuickFlickablePrivate::wheelDeceleration
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate17wheelDeceleration', value,
    )

  @maxVelocity.SET
  def _setMaxVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickFlickablePrivate::maxVelocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maxVelocity', value, int, float)
    #  writes the data member qreal QQuickFlickablePrivate::maxVelocity
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate11maxVelocity', value,
    )

  @delayedPressEvent.SET
  def _setDelayedPressEvent(self, value: QPointerEvent) -> None:
    """
    Writes Qt's data member 'QPointerEvent *
    QQuickFlickablePrivate::delayedPressEvent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QPointerEvent
    if not isinstance(value, (QPointerEvent, NoneType)):
      raise TypeException(
          'delayedPressEvent', value, QPointerEvent, NoneType)
    #  writes the data member QPointerEvent *
    #      QQuickFlickablePrivate::delayedPressEvent
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate17delayedPressEvent',
        self._addressOf(value),
    )

  @pressDelay.SET
  def _setPressDelay(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickFlickablePrivate::pressDelay'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressDelay', value, int)
    #  writes the data member int QQuickFlickablePrivate::pressDelay
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate10pressDelay', value,
    )

  @fixupDuration.SET
  def _setFixupDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickFlickablePrivate::fixupDuration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fixupDuration', value, int)
    #  writes the data member int QQuickFlickablePrivate::fixupDuration
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate13fixupDuration', value,
    )

  @flickBoost.SET
  def _setFlickBoost(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickFlickablePrivate::flickBoost'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('flickBoost', value, int, float)
    #  writes the data member qreal QQuickFlickablePrivate::flickBoost
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate10flickBoost', value,
    )

  @initialWheelFlickDistance.SET
  def _setInitialWheelFlickDistance(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickFlickablePrivate::initialWheelFlickDistance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('initialWheelFlickDistance', value, int, float)
    #  writes the data member qreal
    #      QQuickFlickablePrivate::initialWheelFlickDistance
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate25initialWheelFlickDistance',
        value,
    )

  @fixupMode.SET
  def _setFixupMode(self, value: FixupMode) -> None:
    """
    Writes Qt's data member 'QQuickFlickablePrivate::FixupMode
    QQuickFlickablePrivate::fixupMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickFlickablePrivate.FixupMode):
      raise TypeException(
          'fixupMode', value, QQuickFlickablePrivate.FixupMode)
    #  writes the data member FixupMode QQuickFlickablePrivate::fixupMode
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate9fixupMode', value.value,
    )

  @vTime.SET
  def _setVTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickFlickablePrivate::vTime'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vTime', value, int)
    #  writes the data member int QQuickFlickablePrivate::vTime
    self.uglySide.call('ritual_set_22QQuickFlickablePrivate5vTime', value)

  @visibleArea.SET
  def _setVisibleArea(self, value: QQuickFlickableVisibleArea) -> None:
    """
    Writes Qt's data member 'QQuickFlickableVisibleArea *
    QQuickFlickablePrivate::visibleArea'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickFlickableVisibleArea
    if not isinstance(value, (QQuickFlickableVisibleArea, NoneType)):
      raise TypeException(
          'visibleArea', value, QQuickFlickableVisibleArea, NoneType)
    #  writes the data member QQuickFlickableVisibleArea *
    #      QQuickFlickablePrivate::visibleArea
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate11visibleArea',
        self._addressOf(value),
    )

  @flickableDirection.SET
  def _setFlickableDirection(
      self,
      value: QQuickFlickable.FlickableDirection,
  ) -> None:
    """
    Writes Qt's data member 'QQuickFlickable::FlickableDirection
    QQuickFlickablePrivate::flickableDirection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickFlickable.FlickableDirection):
      raise TypeException(
          'flickableDirection', value, QQuickFlickable.FlickableDirection)
    #  writes the data member QQuickFlickable::FlickableDirection
    #      QQuickFlickablePrivate::flickableDirection
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate18flickableDirection',
        value.value,
    )

  @boundsBehavior.SET
  def _setBoundsBehavior(
      self,
      value: QQuickFlickable.BoundsBehavior,
  ) -> None:
    """
    Writes Qt's data member 'QQuickFlickable::BoundsBehavior
    QQuickFlickablePrivate::boundsBehavior'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickFlickable.BoundsBehavior):
      raise TypeException(
          'boundsBehavior', value, QQuickFlickable.BoundsBehavior)
    #  writes the data member QQuickFlickable::BoundsBehavior
    #      QQuickFlickablePrivate::boundsBehavior
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate14boundsBehavior', value.value,
    )

  @boundsMovement.SET
  def _setBoundsMovement(
      self,
      value: QQuickFlickable.BoundsMovement,
  ) -> None:
    """
    Writes Qt's data member 'QQuickFlickable::BoundsMovement
    QQuickFlickablePrivate::boundsMovement'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickFlickable.BoundsMovement):
      raise TypeException(
          'boundsMovement', value, QQuickFlickable.BoundsMovement)
    #  writes the data member QQuickFlickable::BoundsMovement
    #      QQuickFlickablePrivate::boundsMovement
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate14boundsMovement', value.value,
    )

  @rebound.SET
  def _setRebound(self, value: QQuickTransition) -> None:
    """
    Writes Qt's data member 'QQuickTransition *
    QQuickFlickablePrivate::rebound'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickTransition
    if not isinstance(value, (QQuickTransition, NoneType)):
      raise TypeException('rebound', value, QQuickTransition, NoneType)
    #  writes the data member QQuickTransition *
    #      QQuickFlickablePrivate::rebound
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate7rebound',
        self._addressOf(value),
    )

  @m_scrollEventTimer.SET
  def _setM_scrollEventTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QQuickFlickablePrivate::m_scrollEventTimer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_scrollEventTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QQuickFlickablePrivate::m_scrollEventTimer
    self.uglySide.call(
        'ritual_set_22QQuickFlickablePrivate18m_scrollEventTimer',
        self._valueOf(value),
    )

  @overload(float)
  def setViewportX(self, x: float) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::setViewportX(qreal x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#setViewportX

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  void QQuickFlickablePrivate::setViewportX(qreal x)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate12setViewportXEd', x,
    )

  @overload(float)
  def setViewportY(self, y: float) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::setViewportY(qreal y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#setViewportY

    Parameters
    ----------

    y : float
      Passed on as it is.
    """
    #  void QQuickFlickablePrivate::setViewportY(qreal y)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate12setViewportYEd', y,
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
    'QQuickFlickablePrivate::QQuickFlickablePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#QQuickFlickablePrivate
    """
    #  QQuickFlickablePrivate::QQuickFlickablePrivate()
    self._noteCreation(QQuickFlickablePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickFlickablePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickFlickable]:
    """
    Calls Qt's 'QQuickFlickable *QQuickFlickablePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickflickableprivate.html#q_func

    Returns
    -------

    Optional[QQuickFlickable]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickFlickable *QQuickFlickablePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate6q_funcEv',
    )
    return QQuickFlickable._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickflickableprivate.html#init
    """
    #  void QQuickFlickablePrivate::init()
    self.uglySide.call('ritual_ZN22QQuickFlickablePrivate4initEv')

  @overload(QEvent.Type, float)
  def flickX(self, eventType: QEvent.Type, velocity: float) -> bool:
    """
    Calls Qt's 'bool QQuickFlickablePrivate::flickX(QEvent::Type eventType,
    qreal velocity)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickflickableprivate.html#flickX

    Parameters
    ----------

    eventType : QEvent.Type
      Passed on as its number.

    velocity : float
      Passed on as it is.
    """
    #  bool QQuickFlickablePrivate::flickX(QEvent::Type eventType, qreal
    #      velocity)
    return self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate6flickXEN6QEvent4TypeEd',
        eventType.value, velocity,
    )

  @overload(QEvent.Type, float)
  def flickY(self, eventType: QEvent.Type, velocity: float) -> bool:
    """
    Calls Qt's 'bool QQuickFlickablePrivate::flickY(QEvent::Type eventType,
    qreal velocity)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickflickableprivate.html#flickY

    Parameters
    ----------

    eventType : QEvent.Type
      Passed on as its number.

    velocity : float
      Passed on as it is.
    """
    #  bool QQuickFlickablePrivate::flickY(QEvent::Type eventType, qreal
    #      velocity)
    return self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate6flickYEN6QEvent4TypeEd',
        eventType.value, velocity,
    )

  @overload(AxisData, float, float, float, int, QEvent.Type, float)
  @overload(AxisData, float, float, float, NoneType, QEvent.Type, float)
  def flick(
      self,
      data: AxisData,
      minExtent: float,
      maxExtent: float,
      vSize: float,
      fixupCallback: Optional[int],
      eventType: QEvent.Type,
      velocity: float,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickFlickablePrivate::flick(AxisData &data, qreal
    minExtent, qreal maxExtent, qreal vSize, QQuickTimeLineCallback::Callback
    fixupCallback, QEvent::Type eventType, qreal velocity)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickflickableprivate.html#flick

    Parameters
    ----------

    data : AxisData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    minExtent : float
      Passed on as it is.

    maxExtent : float
      Passed on as it is.

    vSize : float
      Passed on as it is.

    fixupCallback : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    eventType : QEvent.Type
      Passed on as its number.

    velocity : float
      Passed on as it is.
    """
    #  bool QQuickFlickablePrivate::flick(AxisData &data, qreal minExtent,
    #      qreal maxExtent, qreal vSize, QQuickTimeLineCallback::Callback
    #      fixupCallback, QEvent::Type eventType, qreal velocity)
    ritual = (
        'ritual_ZN22QQuickFlickablePrivate5flickERNS_8AxisDataEdddPFvPvEN6Q'
        'Event4TypeEd')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickFlickablePrivate5flickERNS_8AxisDataEdddPFv'
          'PvEN6QEvent4TypeEd')
    return self.uglySide.call(
        ritual,
        self._addressOf(data), minExtent, maxExtent, vSize, fixupCallback,
        eventType.value, velocity,
    )

  @overload(bool, bool)
  def flickingStarted(self, flickingH: bool, flickingV: bool) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::flickingStarted(bool flickingH,
    bool flickingV)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#flickingStarted

    Parameters
    ----------

    flickingH : bool
      Passed on as it is.

    flickingV : bool
      Passed on as it is.
    """
    #  void QQuickFlickablePrivate::flickingStarted(bool flickingH, bool
    #      flickingV)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate15flickingStartedEbb',
        flickingH, flickingV,
    )

  def fixupX(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::fixupX()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickflickableprivate.html#fixupX
    """
    #  void QQuickFlickablePrivate::fixupX()
    self.uglySide.call('ritual_ZN22QQuickFlickablePrivate6fixupXEv')

  def fixupY(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::fixupY()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickflickableprivate.html#fixupY
    """
    #  void QQuickFlickablePrivate::fixupY()
    self.uglySide.call('ritual_ZN22QQuickFlickablePrivate6fixupYEv')

  @overload(AxisData, float, float)
  def fixup(
      self,
      data: AxisData,
      minExtent: float,
      maxExtent: float,
  ) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::fixup(AxisData &data, qreal
    minExtent, qreal maxExtent)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickflickableprivate.html#fixup

    Parameters
    ----------

    data : AxisData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    minExtent : float
      Passed on as it is.

    maxExtent : float
      Passed on as it is.
    """
    #  void QQuickFlickablePrivate::fixup(AxisData &data, qreal minExtent,
    #      qreal maxExtent)
    ritual = 'ritual_ZN22QQuickFlickablePrivate5fixupERNS_8AxisDataEdd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickFlickablePrivate5fixupERNS_8AxisDataEdd'
    self.uglySide.call(ritual, self._addressOf(data), minExtent, maxExtent)

  @overload(AxisData, float)
  def adjustContentPos(self, data: AxisData, toPos: float) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::adjustContentPos(AxisData &data,
    qreal toPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#adjustContentPos

    Parameters
    ----------

    data : AxisData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    toPos : float
      Passed on as it is.
    """
    #  void QQuickFlickablePrivate::adjustContentPos(AxisData &data, qreal
    #      toPos)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate16adjustContentPosERNS_8AxisDataE'
        'd',
        self._addressOf(data), toPos,
    )

  @overload(AxisData)
  def resetTimeline(self, data: AxisData) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::resetTimeline(AxisData &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#resetTimeline

    Parameters
    ----------

    data : AxisData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickFlickablePrivate::resetTimeline(AxisData &data)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate13resetTimelineERNS_8AxisDataE',
        self._addressOf(data),
    )

  def clearTimeline(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::clearTimeline()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#clearTimeline
    """
    #  void QQuickFlickablePrivate::clearTimeline()
    self.uglySide.call('ritual_ZN22QQuickFlickablePrivate13clearTimelineEv')

  def updateBeginningEnd(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::updateBeginningEnd()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#updateBeginningEnd
    """
    #  void QQuickFlickablePrivate::updateBeginningEnd()
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate18updateBeginningEndEv',
    )

  @overload(QQuickItem, QPointerEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QPointerEvent)
  @overload(NoneType, NoneType)
  def captureDelayedPress(
      self,
      item: Optional[QQuickItem],
      event: Optional[QPointerEvent],
  ) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::captureDelayedPress(QQuickItem
    *item, QPointerEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#captureDelayedPress

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickFlickablePrivate::captureDelayedPress(QQuickItem *item,
    #      QPointerEvent *event)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate19captureDelayedPressEP10QQuickIt'
        'emP13QPointerEvent',
        self._addressOf(item), self._addressOf(event),
    )

  def clearDelayedPress(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::clearDelayedPress()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#clearDelayedPress
    """
    #  void QQuickFlickablePrivate::clearDelayedPress()
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate17clearDelayedPressEv',
    )

  def replayDelayedPress(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::replayDelayedPress()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#replayDelayedPress
    """
    #  void QQuickFlickablePrivate::replayDelayedPress()
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate18replayDelayedPressEv',
    )

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      item: Optional[QQuickItem],
      change: QQuickGeometryChange,
      oldGeom: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::itemGeometryChanged(QQuickItem
    *a0, QQuickGeometryChange a1, const QRectF &a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#itemGeometryChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    oldGeom : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickFlickablePrivate::itemGeometryChanged(QQuickItem *a0,
    #      QQuickGeometryChange a1, const QRectF &a2)
    ritual = (
        'ritual_ZN22QQuickFlickablePrivate19itemGeometryChangedEP10QQuickIt'
        'em20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickFlickablePrivate19itemGeometryChangedEP10QQ'
          'uickItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change), self._valueOf(oldGeom),
    )

  def draggingStarting(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::draggingStarting()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#draggingStarting
    """
    #  void QQuickFlickablePrivate::draggingStarting()
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate16draggingStartingEv',
    )

  def draggingEnding(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::draggingEnding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#draggingEnding
    """
    #  void QQuickFlickablePrivate::draggingEnding()
    self.uglySide.call('ritual_ZN22QQuickFlickablePrivate14draggingEndingEv')

  def cancelInteraction(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::cancelInteraction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#cancelInteraction
    """
    #  void QQuickFlickablePrivate::cancelInteraction()
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate17cancelInteractionEv',
    )

  @overload(QQuickPointerHandler)
  @overload(NoneType)
  def addPointerHandler(self, h: Optional[QQuickPointerHandler]) -> None:
    """
    Calls Qt's 'void
    QQuickFlickablePrivate::addPointerHandler(QQuickPointerHandler *h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#addPointerHandler

    Parameters
    ----------

    h : Optional[QQuickPointerHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickFlickablePrivate::addPointerHandler(QQuickPointerHandler
    #      *h)
    ritual = (
        'ritual_ZN22QQuickFlickablePrivate17addPointerHandlerEP20QQuickPoin'
        'terHandler')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickFlickablePrivate17addPointerHandlerEP20QQui'
          'ckPointerHandler')
    self.uglySide.call(ritual, self._addressOf(h))

  @overload(QPointerEvent)
  @overload(NoneType)
  def wantsPointerEvent(self, event: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickFlickablePrivate::wantsPointerEvent(const
    QPointerEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#wantsPointerEvent

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickFlickablePrivate::wantsPointerEvent(const QPointerEvent
    #      *a0)
    ritual = (
        'ritual_ZN22QQuickFlickablePrivate17wantsPointerEventEPK13QPointerE'
        'vent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickFlickablePrivate17wantsPointerEventEPK13QPo'
          'interEvent')
    return self.uglySide.call(ritual, self._addressOf(event))

  def updateVelocity(self) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::updateVelocity()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#updateVelocity
    """
    #  void QQuickFlickablePrivate::updateVelocity()
    self.uglySide.call('ritual_ZN22QQuickFlickablePrivate14updateVelocityEv')

  @overload(AxisData, float, float, int)
  @overload(AxisData, float, float, NoneType)
  def viewportAxisMoved(
      self,
      data: AxisData,
      minExtent: float,
      maxExtent: float,
      fixupCallback: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::viewportAxisMoved(AxisData
    &data, qreal minExtent, qreal maxExtent, QQuickTimeLineCallback::Callback
    fixupCallback)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#viewportAxisMoved

    Parameters
    ----------

    data : AxisData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    minExtent : float
      Passed on as it is.

    maxExtent : float
      Passed on as it is.

    fixupCallback : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QQuickFlickablePrivate::viewportAxisMoved(AxisData &data, qreal
    #      minExtent, qreal maxExtent, QQuickTimeLineCallback::Callback
    #      fixupCallback)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate17viewportAxisMovedERNS_8AxisData'
        'EddPFvPvE',
        self._addressOf(data), minExtent, maxExtent, fixupCallback,
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  def handlePressEvent(self, event: Optional[QPointerEvent]) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::handlePressEvent(QPointerEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#handlePressEvent

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickFlickablePrivate::handlePressEvent(QPointerEvent *a0)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate16handlePressEventEP13QPointerEve'
        'nt',
        self._addressOf(event),
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  def handleMoveEvent(self, event: Optional[QPointerEvent]) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::handleMoveEvent(QPointerEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#handleMoveEvent

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickFlickablePrivate::handleMoveEvent(QPointerEvent *a0)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate15handleMoveEventEP13QPointerEven'
        't',
        self._addressOf(event),
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  def handleReleaseEvent(self, event: Optional[QPointerEvent]) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::handleReleaseEvent(QPointerEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#handleReleaseEvent

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickFlickablePrivate::handleReleaseEvent(QPointerEvent *a0)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate18handleReleaseEventEP13QPointerE'
        'vent',
        self._addressOf(event),
    )

  @overload(QSinglePointEvent)
  @overload(NoneType)
  def buttonsAccepted(self, event: Optional[QSinglePointEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickFlickablePrivate::buttonsAccepted(const
    QSinglePointEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#buttonsAccepted

    Parameters
    ----------

    event : Optional[QSinglePointEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickFlickablePrivate::buttonsAccepted(const QSinglePointEvent
    #      *event)
    return self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate15buttonsAcceptedEPK17QSinglePoin'
        'tEvent',
        self._addressOf(event),
    )

  @overload(int, QPointF)
  @overload(int, QPointF, Qt.MouseButtons)
  def maybeBeginDrag(
      self,
      currentTimestamp: int,
      pressPosn: QPointF,
      buttons: Qt.MouseButtons = Qt.MouseButtons.NoButton,
  ) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::maybeBeginDrag(qint64
    currentTimestamp, const QPointF &pressPosn, Qt::MouseButtons buttons)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html#maybeBeginDrag

    Parameters
    ----------

    currentTimestamp : int
      Passed on as it is.

    pressPosn : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    buttons : Qt.MouseButtons
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseButtons.NoButton.
    """
    #  void QQuickFlickablePrivate::maybeBeginDrag(qint64 currentTimestamp,
    #      const QPointF &pressPosn, Qt::MouseButtons buttons)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate14maybeBeginDragExRK7QPointF6QFla'
        'gsIN2Qt11MouseButtonEE',
        currentTimestamp, self._valueOf(pressPosn, 'QPointF'), buttons.value,
    )

  @overload(
      int, QEvent.Type, QPointF, QVector2D, bool, bool, bool, QVector2D,
  )
  def drag(
      self,
      currentTimestamp: int,
      eventType: QEvent.Type,
      localPos: QPointF,
      deltas: QVector2D,
      overThreshold: bool,
      momentum: bool,
      velocitySensitiveOverBounds: bool,
      velocity: QVector2D,
  ) -> None:
    """
    Calls Qt's 'void QQuickFlickablePrivate::drag(qint64 currentTimestamp,
    QEvent::Type eventType, const QPointF &localPos, const QVector2D &deltas,
    bool overThreshold, bool momentum, bool velocitySensitiveOverBounds,
    const QVector2D &velocity)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickflickableprivate.html#drag

    Parameters
    ----------

    currentTimestamp : int
      Passed on as it is.

    eventType : QEvent.Type
      Passed on as its number.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    deltas : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    overThreshold : bool
      Passed on as it is.

    momentum : bool
      Passed on as it is.

    velocitySensitiveOverBounds : bool
      Passed on as it is.

    velocity : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.
    """
    #  void QQuickFlickablePrivate::drag(qint64 currentTimestamp,
    #      QEvent::Type eventType, const QPointF &localPos, const QVector2D
    #      &deltas, bool overThreshold, bool momentum, bool
    #      velocitySensitiveOverBounds, const QVector2D &velocity)
    self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate4dragExN6QEvent4TypeERK7QPointFRK'
        '9QVector2DbbbS7_',
        currentTimestamp, eventType.value, self._valueOf(localPos,
        'QPointF'), self._valueOf(deltas), overThreshold, momentum,
        velocitySensitiveOverBounds, self._valueOf(velocity),
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  def firstPointLocalVelocity(
      self,
      event: Optional[QPointerEvent],
  ) -> QVector2D:
    """
    Calls Qt's 'QVector2D
    QQuickFlickablePrivate::firstPointLocalVelocity(QPointerEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickflickableprivate.html

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QVector2D
      A new cute QVector2D around the copy Qt gave back. Python owns it.
    """
    #  QVector2D
    #      QQuickFlickablePrivate::firstPointLocalVelocity(QPointerEvent
    #      *event)
    address = self.uglySide.call(
        'ritual_ZN22QQuickFlickablePrivate23firstPointLocalVelocityEP13QPoi'
        'nterEvent',
        self._addressOf(event),
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)
