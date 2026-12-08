"""
QQuickPathViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpathview_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickPathViewPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickItemPrivate, QQuickPathView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QPointF, QRectF
  from ..QtGui import QInputEvent, QMouseEvent
  from . import QQuickGeometryChange, QQuickItem, QQuickPathViewAttached
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QInputEvent = WAIT['QInputEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QPointF = WAIT['QPointF']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPathViewPrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickPathViewPrivate: a plain Python object standing
  in front of one C++ QQuickPathViewPrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's QQuickPathViewPrivate
  is built on Qt's QQuickItemPrivate, and has everything that class has. Qt's
  QQuickPathViewPrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickPathViewPrivate> as well, which is not
  reflected.

  What exists
  -----------

  Every function of Qt's QQuickPathViewPrivate that has a ritual and that
  Python can call so far, 22 names in all: 'q_func', 'init',
  'itemGeometryChanged', 'itemDestroyed', 'scheduleLayout', 'getItem',
  'attached', 'updateMappedRange', 'positionOfIndex', 'isInBound',
  'createHighlight', 'isValid', 'handleMousePressEvent', 'calcCurrentIndex',
  'fixOffsetCallback', 'fixOffset', 'setOffset', 'setAdjustedOffset',
  'snapToIndex', 'pointNear', 'computeCurrentTime', 'setDragging'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QQuickPathViewPrivate that Python
  can read are attributes, 53 in all: 'path', 'currentIndex', 'currentItem',
  'currentItemOffset', 'startPc', 'startPoint', 'startPos', 'offset',
  'offsetAdj', 'mappedRange', 'mappedCache', 'stealMouse', 'ownModel',
  'interactive', 'haveHighlightRange', 'autoHighlight', 'highlightUp',
  'layoutScheduled', 'moving', 'flicking', 'dragging', 'inRequest',
  'delegateValidated', 'inRefill', 'timer', 'lastPosTime', 'lastPos',
  'dragMargin', 'deceleration', 'maximumFlickVelocity', 'flickDuration',
  'pathItems', 'requestedIndex', 'cacheSize', 'requestedCacheSize',
  'requestedZ', 'items', 'itemCache', 'model', 'modelVariant', 'moveReason',
  'movementDirection', 'moveDirection', 'attType', 'highlightComponent',
  'highlightItem', 'highlightPosition', 'highlightRangeStart',
  'highlightRangeEnd', 'highlightRangeMode', 'highlightMoveDuration',
  'modelCount', 'snapMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickPathView *QQuickPathViewPrivate::q_func() const': takes
    in Python what 'QQuickPathView *QQuickPathViewPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickPathViewPrivate::currentItem': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQmlInstanceModel>
    QQuickPathViewPrivate::model': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  15 of the 38 functions Qt declares: 11 leans on 'QQuickPathViewAttached; 3
  Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file; 1 leans on 'QQuickPathViewPrivate.

  What to expect
  --------------

  - The C++ QQuickPathViewPrivate is created at the first use, not by
    'QQuickPathViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPathViewPrivate.
  - Each name of Qt's QQuickPathViewPrivate that has no cute function yet,
    '__init__', 'addVelocitySample', 'attachedType', 'calcVelocity', 'clear',
    'createCurrentItem', 'handleMouseMoveEvent', 'handleMouseReleaseEvent',
    'regenerate', 'releaseCurrentItem', 'releaseItem',
    'setHighlightPosition', 'updateCurrent', 'updateHighlight', 'updateItem',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The enums Qt writes inside QQuickPathViewPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class MovementReason(CuteNum):
    """
    The enum 'QQuickPathViewPrivate::MovementReason' of Qt, with the 3 names
    Qt gives in it.
    """

    Other = Kee[int](0)
    SetIndex = Kee[int](1)
    Mouse = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(object)
  def fixOffsetCallback(d: object) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::fixOffsetCallback(void *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#fixOffsetCallback

    Parameters
    ----------

    d : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickPathViewPrivate::fixOffsetCallback(void *a0)
    d = CuteMixin._memoryOf(d, None, True)
    Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QQuickPathViewPrivate17fixOffsetCallbackEPv',
        d[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPathViewPrivate'

  #  A C++ QQuickPathViewPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPathViewPrivate'

  #  The functions Qt calls itself that QQuickPathViewPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'itemGeometryChanged': (
          ('_ZN21QQuickPathViewPrivate19itemGeometryChangedEP10QQuickItem20'
           'QQuickGeometryChangeRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtQuick:QQuickGeometryChange'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'itemDestroyed': (
          ('_ZN21QQuickPathViewPrivate13itemDestroyedEP10QQuickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPathViewPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  path = Field()
  currentIndex = Field()
  currentItem = Field()
  currentItemOffset = Field()
  startPc = Field()
  startPoint = Field()
  startPos = Field()
  offset = Field()
  offsetAdj = Field()
  mappedRange = Field()
  mappedCache = Field()
  stealMouse = Field()
  ownModel = Field()
  interactive = Field()
  haveHighlightRange = Field()
  autoHighlight = Field()
  highlightUp = Field()
  layoutScheduled = Field()
  moving = Field()
  flicking = Field()
  dragging = Field()
  inRequest = Field()
  delegateValidated = Field()
  inRefill = Field()
  timer = Field()
  lastPosTime = Field()
  lastPos = Field()
  dragMargin = Field()
  deceleration = Field()
  maximumFlickVelocity = Field()
  flickDuration = Field()
  pathItems = Field()
  requestedIndex = Field()
  cacheSize = Field()
  requestedCacheSize = Field()
  requestedZ = Field()
  items = Field()
  itemCache = Field()
  model = Field()
  modelVariant = Field()
  moveReason = Field()
  movementDirection = Field()
  moveDirection = Field()
  attType = Field()
  highlightComponent = Field()
  highlightItem = Field()
  highlightPosition = Field()
  highlightRangeStart = Field()
  highlightRangeEnd = Field()
  highlightRangeMode = Field()
  highlightMoveDuration = Field()
  modelCount = Field()
  snapMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.GET
  def _getPath(self) -> Optional[QQuickPath]:
    """
    Reads Qt's data member 'QQuickPath * QQuickPathViewPrivate::path'.
    """
    #  reads the data member QQuickPath * QQuickPathViewPrivate::path
    address = self.uglySide.call('ritual_get_21QQuickPathViewPrivate4path')
    from . import QQuickPath
    return QQuickPath._cuteAt(address)

  @currentIndex.GET
  def _getCurrentIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickPathViewPrivate::currentIndex'.
    """
    #  reads the data member int QQuickPathViewPrivate::currentIndex
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate12currentIndex',
    )

  @currentItem.GET
  def _getCurrentItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickPathViewPrivate::currentItem'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickPathViewPrivate::currentItem
    address = self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate11currentItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @currentItemOffset.GET
  def _getCurrentItemOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::currentItemOffset'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::currentItemOffset
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate17currentItemOffset',
    )

  @startPc.GET
  def _getStartPc(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::startPc'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::startPc
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate7startPc')

  @startPoint.GET
  def _getStartPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPathViewPrivate::startPoint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuickPathViewPrivate::startPoint
    address = self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate10startPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @startPos.GET
  def _getStartPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPathViewPrivate::startPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuickPathViewPrivate::startPos
    address = self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate8startPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @offset.GET
  def _getOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::offset'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::offset
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate6offset')

  @offsetAdj.GET
  def _getOffsetAdj(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::offsetAdj'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::offsetAdj
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate9offsetAdj')

  @mappedRange.GET
  def _getMappedRange(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::mappedRange'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::mappedRange
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate11mappedRange',
    )

  @mappedCache.GET
  def _getMappedCache(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::mappedCache'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::mappedCache
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate11mappedCache',
    )

  @stealMouse.GET
  def _getStealMouse(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::stealMouse'.
    """
    #  reads the data member bool QQuickPathViewPrivate::stealMouse
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate10stealMouse',
    )

  @ownModel.GET
  def _getOwnModel(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::ownModel'.
    """
    #  reads the data member bool QQuickPathViewPrivate::ownModel
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate8ownModel')

  @interactive.GET
  def _getInteractive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::interactive'.
    """
    #  reads the data member bool QQuickPathViewPrivate::interactive
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate11interactive',
    )

  @haveHighlightRange.GET
  def _getHaveHighlightRange(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::haveHighlightRange'.
    """
    #  reads the data member bool QQuickPathViewPrivate::haveHighlightRange
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate18haveHighlightRange',
    )

  @autoHighlight.GET
  def _getAutoHighlight(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::autoHighlight'.
    """
    #  reads the data member bool QQuickPathViewPrivate::autoHighlight
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate13autoHighlight',
    )

  @highlightUp.GET
  def _getHighlightUp(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::highlightUp'.
    """
    #  reads the data member bool QQuickPathViewPrivate::highlightUp
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate11highlightUp',
    )

  @layoutScheduled.GET
  def _getLayoutScheduled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::layoutScheduled'.
    """
    #  reads the data member bool QQuickPathViewPrivate::layoutScheduled
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate15layoutScheduled',
    )

  @moving.GET
  def _getMoving(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::moving'.
    """
    #  reads the data member bool QQuickPathViewPrivate::moving
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate6moving')

  @flicking.GET
  def _getFlicking(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::flicking'.
    """
    #  reads the data member bool QQuickPathViewPrivate::flicking
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate8flicking')

  @dragging.GET
  def _getDragging(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::dragging'.
    """
    #  reads the data member bool QQuickPathViewPrivate::dragging
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate8dragging')

  @inRequest.GET
  def _getInRequest(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::inRequest'.
    """
    #  reads the data member bool QQuickPathViewPrivate::inRequest
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate9inRequest')

  @delegateValidated.GET
  def _getDelegateValidated(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::delegateValidated'.
    """
    #  reads the data member bool QQuickPathViewPrivate::delegateValidated
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate17delegateValidated',
    )

  @inRefill.GET
  def _getInRefill(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathViewPrivate::inRefill'.
    """
    #  reads the data member bool QQuickPathViewPrivate::inRefill
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate8inRefill')

  @timer.GET
  def _getTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QQuickPathViewPrivate::timer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer QQuickPathViewPrivate::timer
    address = self.uglySide.call('ritual_get_21QQuickPathViewPrivate5timer')
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @lastPosTime.GET
  def _getLastPosTime(self) -> int:
    """
    Reads Qt's data member 'qint64 QQuickPathViewPrivate::lastPosTime'.
    """
    #  reads the data member qint64 QQuickPathViewPrivate::lastPosTime
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate11lastPosTime',
    )

  @lastPos.GET
  def _getLastPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPathViewPrivate::lastPos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickPathViewPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPointF QQuickPathViewPrivate::lastPos
    address = self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate7lastPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @dragMargin.GET
  def _getDragMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::dragMargin'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::dragMargin
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate10dragMargin',
    )

  @deceleration.GET
  def _getDeceleration(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::deceleration'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::deceleration
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate12deceleration',
    )

  @maximumFlickVelocity.GET
  def _getMaximumFlickVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickPathViewPrivate::maximumFlickVelocity'.
    """
    #  reads the data member qreal
    #      QQuickPathViewPrivate::maximumFlickVelocity
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate20maximumFlickVelocity',
    )

  @flickDuration.GET
  def _getFlickDuration(self) -> int:
    """
    Reads Qt's data member 'int QQuickPathViewPrivate::flickDuration'.
    """
    #  reads the data member int QQuickPathViewPrivate::flickDuration
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate13flickDuration',
    )

  @pathItems.GET
  def _getPathItems(self) -> int:
    """
    Reads Qt's data member 'int QQuickPathViewPrivate::pathItems'.
    """
    #  reads the data member int QQuickPathViewPrivate::pathItems
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate9pathItems')

  @requestedIndex.GET
  def _getRequestedIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickPathViewPrivate::requestedIndex'.
    """
    #  reads the data member int QQuickPathViewPrivate::requestedIndex
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate14requestedIndex',
    )

  @cacheSize.GET
  def _getCacheSize(self) -> int:
    """
    Reads Qt's data member 'int QQuickPathViewPrivate::cacheSize'.
    """
    #  reads the data member int QQuickPathViewPrivate::cacheSize
    return self.uglySide.call('ritual_get_21QQuickPathViewPrivate9cacheSize')

  @requestedCacheSize.GET
  def _getRequestedCacheSize(self) -> int:
    """
    Reads Qt's data member 'int QQuickPathViewPrivate::requestedCacheSize'.
    """
    #  reads the data member int QQuickPathViewPrivate::requestedCacheSize
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate18requestedCacheSize',
    )

  @requestedZ.GET
  def _getRequestedZ(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::requestedZ'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::requestedZ
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate10requestedZ',
    )

  @items.GET
  def _getItems(self) -> QList[QQuickItem]:
    """
    Reads Qt's data member 'QList<QQuickItem *> QQuickPathViewPrivate::items'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QQuickItem *> QQuickPathViewPrivate::items
    address = self.uglySide.call('ritual_get_21QQuickPathViewPrivate5items')
    from . import QQuickItem
    return QList[QQuickItem]._cuteInside(address, self)

  @itemCache.GET
  def _getItemCache(self) -> QList[QQuickItem]:
    """
    Reads Qt's data member 'QList<QQuickItem *>
    QQuickPathViewPrivate::itemCache' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickPathViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickItem *>
    #      QQuickPathViewPrivate::itemCache
    address = self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate9itemCache',
    )
    from . import QQuickItem
    return QList[QQuickItem]._cuteInside(address, self)

  @model.GET
  def _getModel(self) -> Optional[QQmlInstanceModel]:
    """
    Reads Qt's data member 'QPointer<QQmlInstanceModel>
    QQuickPathViewPrivate::model'.
    """
    #  reads the data member QPointer<QQmlInstanceModel>
    #      QQuickPathViewPrivate::model
    address = self.uglySide.call('ritual_get_21QQuickPathViewPrivate5model')
    from ..QtQmlModels import QQmlInstanceModel
    return QQmlInstanceModel._cuteAt(address)

  @modelVariant.GET
  def _getModelVariant(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQuickPathViewPrivate::modelVariant' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariant QQuickPathViewPrivate::modelVariant
    address = self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate12modelVariant',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @moveReason.GET
  def _getMoveReason(self) -> MovementReason:
    """
    Reads Qt's data member 'QQuickPathViewPrivate::MovementReason
    QQuickPathViewPrivate::moveReason'.
    """
    #  reads the data member MovementReason QQuickPathViewPrivate::moveReason
    return QQuickPathViewPrivate.MovementReason(self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate10moveReason',
    ))

  @movementDirection.GET
  def _getMovementDirection(self) -> QQuickPathView.MovementDirection:
    """
    Reads Qt's data member 'QQuickPathView::MovementDirection
    QQuickPathViewPrivate::movementDirection'.
    """
    #  reads the data member QQuickPathView::MovementDirection
    #      QQuickPathViewPrivate::movementDirection
    return QQuickPathView.MovementDirection(self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate17movementDirection',
    ))

  @moveDirection.GET
  def _getMoveDirection(self) -> QQuickPathView.MovementDirection:
    """
    Reads Qt's data member 'QQuickPathView::MovementDirection
    QQuickPathViewPrivate::moveDirection'.
    """
    #  reads the data member QQuickPathView::MovementDirection
    #      QQuickPathViewPrivate::moveDirection
    return QQuickPathView.MovementDirection(self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate13moveDirection',
    ))

  @attType.GET
  def _getAttType(self) -> Optional[QQmlOpenMetaObjectType]:
    """
    Reads Qt's data member 'QQmlOpenMetaObjectType *
    QQuickPathViewPrivate::attType'.
    """
    #  reads the data member QQmlOpenMetaObjectType *
    #      QQuickPathViewPrivate::attType
    address = self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate7attType',
    )
    from ..QtQml import QQmlOpenMetaObjectType
    return QQmlOpenMetaObjectType._cuteAt(address)

  @highlightComponent.GET
  def _getHighlightComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuickPathViewPrivate::highlightComponent'.
    """
    #  reads the data member QQmlComponent *
    #      QQuickPathViewPrivate::highlightComponent
    address = self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate18highlightComponent',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @highlightItem.GET
  def _getHighlightItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickPathViewPrivate::highlightItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickPathViewPrivate::highlightItem
    address = self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate13highlightItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @highlightPosition.GET
  def _getHighlightPosition(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::highlightPosition'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::highlightPosition
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate17highlightPosition',
    )

  @highlightRangeStart.GET
  def _getHighlightRangeStart(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickPathViewPrivate::highlightRangeStart'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::highlightRangeStart
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate19highlightRangeStart',
    )

  @highlightRangeEnd.GET
  def _getHighlightRangeEnd(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathViewPrivate::highlightRangeEnd'.
    """
    #  reads the data member qreal QQuickPathViewPrivate::highlightRangeEnd
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate17highlightRangeEnd',
    )

  @highlightRangeMode.GET
  def _getHighlightRangeMode(self) -> QQuickPathView.HighlightRangeMode:
    """
    Reads Qt's data member 'QQuickPathView::HighlightRangeMode
    QQuickPathViewPrivate::highlightRangeMode'.
    """
    #  reads the data member QQuickPathView::HighlightRangeMode
    #      QQuickPathViewPrivate::highlightRangeMode
    return QQuickPathView.HighlightRangeMode(self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate18highlightRangeMode',
    ))

  @highlightMoveDuration.GET
  def _getHighlightMoveDuration(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickPathViewPrivate::highlightMoveDuration'.
    """
    #  reads the data member int QQuickPathViewPrivate::highlightMoveDuration
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate21highlightMoveDuration',
    )

  @modelCount.GET
  def _getModelCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickPathViewPrivate::modelCount'.
    """
    #  reads the data member int QQuickPathViewPrivate::modelCount
    return self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate10modelCount',
    )

  @snapMode.GET
  def _getSnapMode(self) -> QQuickPathView.SnapMode:
    """
    Reads Qt's data member 'QQuickPathView::SnapMode
    QQuickPathViewPrivate::snapMode'.
    """
    #  reads the data member QQuickPathView::SnapMode
    #      QQuickPathViewPrivate::snapMode
    return QQuickPathView.SnapMode(self.uglySide.call(
        'ritual_get_21QQuickPathViewPrivate8snapMode',
    ))

  @overload(float)
  def positionOfIndex(self, index: float) -> float:
    """
    Calls Qt's 'qreal QQuickPathViewPrivate::positionOfIndex(qreal index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#positionOfIndex

    Parameters
    ----------

    index : float
      Passed on as it is.
    """
    #  qreal QQuickPathViewPrivate::positionOfIndex(qreal index) const
    return self.uglySide.call(
        'ritual_ZNK21QQuickPathViewPrivate15positionOfIndexEd', index,
    )

  @overload(float, float, float)
  @overload(float, float, float, bool)
  def isInBound(
      self,
      position: float,
      lower: float,
      upper: float,
      emptyRangeCheck: bool = True,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickPathViewPrivate::isInBound(qreal position, qreal
    lower, qreal upper, bool emptyRangeCheck) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#isInBound

    Parameters
    ----------

    position : float
      Passed on as it is.

    lower : float
      Passed on as it is.

    upper : float
      Passed on as it is.

    emptyRangeCheck : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  bool QQuickPathViewPrivate::isInBound(qreal position, qreal lower,
    #      qreal upper, bool emptyRangeCheck) const
    return self.uglySide.call(
        'ritual_ZNK21QQuickPathViewPrivate9isInBoundEdddb',
        position, lower, upper, emptyRangeCheck,
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQuickPathViewPrivate::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathviewprivate.html#isValid
    """
    #  bool QQuickPathViewPrivate::isValid() const
    return self.uglySide.call('ritual_ZNK21QQuickPathViewPrivate7isValidEv')

  @overload(QPointF)
  def pointNear(self, point: QPointF) -> Tuple[QPointF, float]:
    """
    Calls Qt's 'QPointF QQuickPathViewPrivate::pointNear(const QPointF
    &point, qreal *nearPercent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#pointNear

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    Tuple[QPointF, float]
      A new cute QPointF around the copy Qt gave back. Python owns it. Then
      what Qt left in 'nearPercent'.
    """
    #  QPointF QQuickPathViewPrivate::pointNear(const QPointF &point, qreal
    #      *nearPercent) const
    nearPercent = ctypes.c_double()
    address = self.uglySide.call(
        'ritual_ZNK21QQuickPathViewPrivate9pointNearERK7QPointFPd',
        self._valueOf(point, 'QPointF'), ctypes.addressof(nearPercent),
    )
    from ..QtCore import QPointF
    given = QPointF._cuteOwning(address)
    return given, nearPercent.value

  @overload(QInputEvent)
  @overload(NoneType)
  def computeCurrentTime(self, event: Optional[QInputEvent]) -> int:
    """
    Calls Qt's 'qint64 QQuickPathViewPrivate::computeCurrentTime(QInputEvent
    *event) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#computeCurrentTime

    Parameters
    ----------

    event : Optional[QInputEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qint64 QQuickPathViewPrivate::computeCurrentTime(QInputEvent *event)
    #      const
    return self.uglySide.call(
        'ritual_ZNK21QQuickPathViewPrivate18computeCurrentTimeEP11QInputEve'
        'nt',
        self._addressOf(event),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.SET
  def _setPath(self, value: QQuickPath) -> None:
    """
    Writes Qt's data member 'QQuickPath * QQuickPathViewPrivate::path'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickPath
    if not isinstance(value, (QQuickPath, NoneType)):
      raise TypeException('path', value, QQuickPath, NoneType)
    #  writes the data member QQuickPath * QQuickPathViewPrivate::path
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate4path', self._addressOf(value),
    )

  @currentIndex.SET
  def _setCurrentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPathViewPrivate::currentIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentIndex', value, int)
    #  writes the data member int QQuickPathViewPrivate::currentIndex
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate12currentIndex', value,
    )

  @currentItemOffset.SET
  def _setCurrentItemOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::currentItemOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('currentItemOffset', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::currentItemOffset
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate17currentItemOffset', value,
    )

  @startPc.SET
  def _setStartPc(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::startPc'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('startPc', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::startPc
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate7startPc', value)

  @startPoint.SET
  def _setStartPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickPathViewPrivate::startPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('startPoint', value, QPointF)
    #  writes the data member QPointF QQuickPathViewPrivate::startPoint
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate10startPoint',
        self._valueOf(value, 'QPointF'),
    )

  @startPos.SET
  def _setStartPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickPathViewPrivate::startPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('startPos', value, QPointF)
    #  writes the data member QPointF QQuickPathViewPrivate::startPos
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate8startPos',
        self._valueOf(value, 'QPointF'),
    )

  @offset.SET
  def _setOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::offset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('offset', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::offset
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate6offset', value)

  @offsetAdj.SET
  def _setOffsetAdj(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::offsetAdj'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('offsetAdj', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::offsetAdj
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate9offsetAdj', value)

  @mappedRange.SET
  def _setMappedRange(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::mappedRange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('mappedRange', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::mappedRange
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate11mappedRange', value,
    )

  @mappedCache.SET
  def _setMappedCache(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::mappedCache'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('mappedCache', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::mappedCache
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate11mappedCache', value,
    )

  @stealMouse.SET
  def _setStealMouse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::stealMouse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stealMouse', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::stealMouse
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate10stealMouse', value,
    )

  @ownModel.SET
  def _setOwnModel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::ownModel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownModel', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::ownModel
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate8ownModel', value)

  @interactive.SET
  def _setInteractive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::interactive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('interactive', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::interactive
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate11interactive', value,
    )

  @haveHighlightRange.SET
  def _setHaveHighlightRange(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::haveHighlightRange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('haveHighlightRange', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::haveHighlightRange
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate18haveHighlightRange', value,
    )

  @autoHighlight.SET
  def _setAutoHighlight(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::autoHighlight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoHighlight', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::autoHighlight
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate13autoHighlight', value,
    )

  @highlightUp.SET
  def _setHighlightUp(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::highlightUp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('highlightUp', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::highlightUp
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate11highlightUp', value,
    )

  @layoutScheduled.SET
  def _setLayoutScheduled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::layoutScheduled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('layoutScheduled', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::layoutScheduled
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate15layoutScheduled', value,
    )

  @moving.SET
  def _setMoving(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::moving'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('moving', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::moving
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate6moving', value)

  @flicking.SET
  def _setFlicking(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::flicking'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('flicking', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::flicking
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate8flicking', value)

  @dragging.SET
  def _setDragging(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::dragging'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dragging', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::dragging
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate8dragging', value)

  @inRequest.SET
  def _setInRequest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::inRequest'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inRequest', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::inRequest
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate9inRequest', value)

  @delegateValidated.SET
  def _setDelegateValidated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::delegateValidated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('delegateValidated', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::delegateValidated
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate17delegateValidated', value,
    )

  @inRefill.SET
  def _setInRefill(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathViewPrivate::inRefill'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inRefill', value, bool)
    #  writes the data member bool QQuickPathViewPrivate::inRefill
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate8inRefill', value)

  @timer.SET
  def _setTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QQuickPathViewPrivate::timer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('timer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QQuickPathViewPrivate::timer
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate5timer', self._valueOf(value),
    )

  @lastPosTime.SET
  def _setLastPosTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QQuickPathViewPrivate::lastPosTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastPosTime', value, int)
    #  writes the data member qint64 QQuickPathViewPrivate::lastPosTime
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate11lastPosTime', value,
    )

  @lastPos.SET
  def _setLastPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickPathViewPrivate::lastPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastPos', value, QPointF)
    #  writes the data member QPointF QQuickPathViewPrivate::lastPos
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate7lastPos',
        self._valueOf(value, 'QPointF'),
    )

  @dragMargin.SET
  def _setDragMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::dragMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dragMargin', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::dragMargin
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate10dragMargin', value,
    )

  @deceleration.SET
  def _setDeceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::deceleration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('deceleration', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::deceleration
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate12deceleration', value,
    )

  @maximumFlickVelocity.SET
  def _setMaximumFlickVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickPathViewPrivate::maximumFlickVelocity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maximumFlickVelocity', value, int, float)
    #  writes the data member qreal
    #      QQuickPathViewPrivate::maximumFlickVelocity
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate20maximumFlickVelocity', value,
    )

  @flickDuration.SET
  def _setFlickDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPathViewPrivate::flickDuration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flickDuration', value, int)
    #  writes the data member int QQuickPathViewPrivate::flickDuration
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate13flickDuration', value,
    )

  @pathItems.SET
  def _setPathItems(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPathViewPrivate::pathItems'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pathItems', value, int)
    #  writes the data member int QQuickPathViewPrivate::pathItems
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate9pathItems', value)

  @requestedIndex.SET
  def _setRequestedIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPathViewPrivate::requestedIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('requestedIndex', value, int)
    #  writes the data member int QQuickPathViewPrivate::requestedIndex
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate14requestedIndex', value,
    )

  @cacheSize.SET
  def _setCacheSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPathViewPrivate::cacheSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cacheSize', value, int)
    #  writes the data member int QQuickPathViewPrivate::cacheSize
    self.uglySide.call('ritual_set_21QQuickPathViewPrivate9cacheSize', value)

  @requestedCacheSize.SET
  def _setRequestedCacheSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPathViewPrivate::requestedCacheSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('requestedCacheSize', value, int)
    #  writes the data member int QQuickPathViewPrivate::requestedCacheSize
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate18requestedCacheSize', value,
    )

  @requestedZ.SET
  def _setRequestedZ(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::requestedZ'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('requestedZ', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::requestedZ
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate10requestedZ', value,
    )

  @items.SET
  def _setItems(self, value: QList[QQuickItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickItem *>
    QQuickPathViewPrivate::items'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickItem
    if isinstance(value, (list, tuple)):
      value = QList[QQuickItem](value)
    if not isinstance(value, QList[QQuickItem]):
      raise TypeException('items', value, QList[QQuickItem])
    #  writes the data member QList<QQuickItem *>
    #      QQuickPathViewPrivate::items
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate5items', self._valueOf(value),
    )

  @itemCache.SET
  def _setItemCache(self, value: QList[QQuickItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickItem *>
    QQuickPathViewPrivate::itemCache'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickItem
    if isinstance(value, (list, tuple)):
      value = QList[QQuickItem](value)
    if not isinstance(value, QList[QQuickItem]):
      raise TypeException('itemCache', value, QList[QQuickItem])
    #  writes the data member QList<QQuickItem *>
    #      QQuickPathViewPrivate::itemCache
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate9itemCache', self._valueOf(value),
    )

  @modelVariant.SET
  def _setModelVariant(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QQuickPathViewPrivate::modelVariant'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('modelVariant', value, QVariant)
    #  writes the data member QVariant QQuickPathViewPrivate::modelVariant
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate12modelVariant',
        self._valueOf(value),
    )

  @moveReason.SET
  def _setMoveReason(self, value: MovementReason) -> None:
    """
    Writes Qt's data member 'QQuickPathViewPrivate::MovementReason
    QQuickPathViewPrivate::moveReason'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPathViewPrivate.MovementReason):
      raise TypeException(
          'moveReason', value, QQuickPathViewPrivate.MovementReason)
    #  writes the data member MovementReason
    #      QQuickPathViewPrivate::moveReason
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate10moveReason', value.value,
    )

  @movementDirection.SET
  def _setMovementDirection(
      self,
      value: QQuickPathView.MovementDirection,
  ) -> None:
    """
    Writes Qt's data member 'QQuickPathView::MovementDirection
    QQuickPathViewPrivate::movementDirection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPathView.MovementDirection):
      raise TypeException(
          'movementDirection', value, QQuickPathView.MovementDirection)
    #  writes the data member QQuickPathView::MovementDirection
    #      QQuickPathViewPrivate::movementDirection
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate17movementDirection', value.value,
    )

  @moveDirection.SET
  def _setMoveDirection(
      self,
      value: QQuickPathView.MovementDirection,
  ) -> None:
    """
    Writes Qt's data member 'QQuickPathView::MovementDirection
    QQuickPathViewPrivate::moveDirection'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPathView.MovementDirection):
      raise TypeException(
          'moveDirection', value, QQuickPathView.MovementDirection)
    #  writes the data member QQuickPathView::MovementDirection
    #      QQuickPathViewPrivate::moveDirection
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate13moveDirection', value.value,
    )

  @attType.SET
  def _setAttType(self, value: QQmlOpenMetaObjectType) -> None:
    """
    Writes Qt's data member 'QQmlOpenMetaObjectType *
    QQuickPathViewPrivate::attType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQml import QQmlOpenMetaObjectType
    if not isinstance(value, (QQmlOpenMetaObjectType, NoneType)):
      raise TypeException('attType', value, QQmlOpenMetaObjectType, NoneType)
    #  writes the data member QQmlOpenMetaObjectType *
    #      QQuickPathViewPrivate::attType
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate7attType', self._addressOf(value),
    )

  @highlightComponent.SET
  def _setHighlightComponent(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuickPathViewPrivate::highlightComponent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException(
          'highlightComponent', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuickPathViewPrivate::highlightComponent
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate18highlightComponent',
        self._addressOf(value),
    )

  @highlightItem.SET
  def _setHighlightItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickPathViewPrivate::highlightItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('highlightItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickPathViewPrivate::highlightItem
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate13highlightItem',
        self._addressOf(value),
    )

  @highlightPosition.SET
  def _setHighlightPosition(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::highlightPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('highlightPosition', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::highlightPosition
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate17highlightPosition', value,
    )

  @highlightRangeStart.SET
  def _setHighlightRangeStart(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickPathViewPrivate::highlightRangeStart'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('highlightRangeStart', value, int, float)
    #  writes the data member qreal
    #      QQuickPathViewPrivate::highlightRangeStart
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate19highlightRangeStart', value,
    )

  @highlightRangeEnd.SET
  def _setHighlightRangeEnd(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathViewPrivate::highlightRangeEnd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('highlightRangeEnd', value, int, float)
    #  writes the data member qreal QQuickPathViewPrivate::highlightRangeEnd
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate17highlightRangeEnd', value,
    )

  @highlightRangeMode.SET
  def _setHighlightRangeMode(
      self,
      value: QQuickPathView.HighlightRangeMode,
  ) -> None:
    """
    Writes Qt's data member 'QQuickPathView::HighlightRangeMode
    QQuickPathViewPrivate::highlightRangeMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPathView.HighlightRangeMode):
      raise TypeException(
          'highlightRangeMode', value, QQuickPathView.HighlightRangeMode)
    #  writes the data member QQuickPathView::HighlightRangeMode
    #      QQuickPathViewPrivate::highlightRangeMode
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate18highlightRangeMode',
        value.value,
    )

  @highlightMoveDuration.SET
  def _setHighlightMoveDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickPathViewPrivate::highlightMoveDuration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('highlightMoveDuration', value, int)
    #  writes the data member int
    #      QQuickPathViewPrivate::highlightMoveDuration
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate21highlightMoveDuration', value,
    )

  @modelCount.SET
  def _setModelCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPathViewPrivate::modelCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('modelCount', value, int)
    #  writes the data member int QQuickPathViewPrivate::modelCount
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate10modelCount', value,
    )

  @snapMode.SET
  def _setSnapMode(self, value: QQuickPathView.SnapMode) -> None:
    """
    Writes Qt's data member 'QQuickPathView::SnapMode
    QQuickPathViewPrivate::snapMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPathView.SnapMode):
      raise TypeException('snapMode', value, QQuickPathView.SnapMode)
    #  writes the data member QQuickPathView::SnapMode
    #      QQuickPathViewPrivate::snapMode
    self.uglySide.call(
        'ritual_set_21QQuickPathViewPrivate8snapMode', value.value,
    )

  @overload(float)
  def setOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::setOffset(qreal offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#setOffset

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QQuickPathViewPrivate::setOffset(qreal offset)
    self.uglySide.call(
        'ritual_ZN21QQuickPathViewPrivate9setOffsetEd', offset,
    )

  @overload(float)
  def setAdjustedOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::setAdjustedOffset(qreal offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#setAdjustedOffset

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QQuickPathViewPrivate::setAdjustedOffset(qreal offset)
    self.uglySide.call(
        'ritual_ZN21QQuickPathViewPrivate17setAdjustedOffsetEd', offset,
    )

  @overload(bool)
  def setDragging(self, d: bool) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::setDragging(bool d)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#setDragging

    Parameters
    ----------

    d : bool
      Passed on as it is.
    """
    #  void QQuickPathViewPrivate::setDragging(bool d)
    self.uglySide.call('ritual_ZN21QQuickPathViewPrivate11setDraggingEb', d)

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
    Qt's 'QQuickPathViewPrivate::QQuickPathViewPrivate()': leans on
    'QQuickPathViewAttached::pathChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.__init__' has no cute function yet. Qt's "
        "'QQuickPathViewPrivate::QQuickPathViewPrivate()': leans on "
        "'QQuickPathViewAttached::pathChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def q_func(self) -> Optional[QQuickPathView]:
    """
    Calls Qt's 'QQuickPathView *QQuickPathViewPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathviewprivate.html#q_func

    Returns
    -------

    Optional[QQuickPathView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPathView *QQuickPathViewPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QQuickPathViewPrivate6q_funcEv')
    return QQuickPathView._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathviewprivate.html#init
    """
    #  void QQuickPathViewPrivate::init()
    self.uglySide.call('ritual_ZN21QQuickPathViewPrivate4initEv')

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      item: Optional[QQuickItem],
      change: QQuickGeometryChange,
      a2: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::itemGeometryChanged(QQuickItem
    *item, QQuickGeometryChange change, const QRectF &a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#itemGeometryChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    a2 : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickPathViewPrivate::itemGeometryChanged(QQuickItem *item,
    #      QQuickGeometryChange change, const QRectF &a2)
    ritual = (
        'ritual_ZN21QQuickPathViewPrivate19itemGeometryChangedEP10QQuickIte'
        'm20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickPathViewPrivate19itemGeometryChangedEP10QQu'
          'ickItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change), self._valueOf(a2),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::itemDestroyed(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPathViewPrivate::itemDestroyed(QQuickItem *item)
    ritual = 'ritual_ZN21QQuickPathViewPrivate13itemDestroyedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickPathViewPrivate13itemDestroyedEP10QQuickIte'
          'm')
    self.uglySide.call(ritual, self._addressOf(item))

  def scheduleLayout(self) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::scheduleLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#scheduleLayout
    """
    #  void QQuickPathViewPrivate::scheduleLayout()
    self.uglySide.call('ritual_ZN21QQuickPathViewPrivate14scheduleLayoutEv')

  @overload(int)
  @overload(int, float)
  @overload(int, float, bool)
  def getItem(
      self,
      modelIndex: int,
      z: float = 0.0,
      async_: bool = False,
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickPathViewPrivate::getItem(int modelIndex,
    qreal z, bool async)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathviewprivate.html#getItem

    Parameters
    ----------

    modelIndex : int
      Passed on as it is.

    z : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    async_ : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickPathViewPrivate::getItem(int modelIndex, qreal z,
    #      bool async)
    address = self.uglySide.call(
        'ritual_ZN21QQuickPathViewPrivate7getItemEidb',
        modelIndex, z, async_,
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @overload(QQuickItem)
  @overload(NoneType)
  def attached(
      self,
      item: Optional[QQuickItem],
  ) -> Optional[QQuickPathViewAttached]:
    """
    Calls Qt's 'QQuickPathViewAttached
    *QQuickPathViewPrivate::attached(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#attached

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickPathViewAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPathViewAttached *QQuickPathViewPrivate::attached(QQuickItem
    #      *item)
    address = self.uglySide.call(
        'ritual_ZN21QQuickPathViewPrivate8attachedEP10QQuickItem',
        self._addressOf(item),
    )
    from . import QQuickPathViewAttached
    return QQuickPathViewAttached._cuteAt(address)

  def updateMappedRange(self) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::updateMappedRange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#updateMappedRange
    """
    #  void QQuickPathViewPrivate::updateMappedRange()
    self.uglySide.call(
        'ritual_ZN21QQuickPathViewPrivate17updateMappedRangeEv',
    )

  def createHighlight(self) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::createHighlight()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#createHighlight
    """
    #  void QQuickPathViewPrivate::createHighlight()
    self.uglySide.call('ritual_ZN21QQuickPathViewPrivate15createHighlightEv')

  @overload(QMouseEvent)
  @overload(NoneType)
  def handleMousePressEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::handleMousePressEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#handleMousePressEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPathViewPrivate::handleMousePressEvent(QMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN21QQuickPathViewPrivate21handleMousePressEventEP11QMouseE'
        'vent',
        self._addressOf(event),
    )

  def calcCurrentIndex(self) -> int:
    """
    Calls Qt's 'int QQuickPathViewPrivate::calcCurrentIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#calcCurrentIndex
    """
    #  int QQuickPathViewPrivate::calcCurrentIndex()
    return self.uglySide.call(
        'ritual_ZN21QQuickPathViewPrivate16calcCurrentIndexEv',
    )

  def fixOffset(self) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::fixOffset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#fixOffset
    """
    #  void QQuickPathViewPrivate::fixOffset()
    self.uglySide.call('ritual_ZN21QQuickPathViewPrivate9fixOffsetEv')

  @overload(int, MovementReason)
  def snapToIndex(self, index: int, reason: MovementReason) -> None:
    """
    Calls Qt's 'void QQuickPathViewPrivate::snapToIndex(int index,
    MovementReason reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathviewprivate.html#snapToIndex

    Parameters
    ----------

    index : int
      Passed on as it is.

    reason : MovementReason
      Passed on as its number.
    """
    #  void QQuickPathViewPrivate::snapToIndex(int index, MovementReason
    #      reason)
    self.uglySide.call(
        'ritual_ZN21QQuickPathViewPrivate11snapToIndexEiNS_14MovementReason'
        'E',
        index, reason.value,
    )

  @staticmethod
  def addVelocitySample(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::addVelocitySample(qreal v)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'lcPathView'.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.addVelocitySample' has no cute function "
        "yet. Qt's 'void QQuickPathViewPrivate::addVelocitySample(qreal "
        "v)': Qt's library has no name for it, and its code in Qt's source "
        "does not compile apart from its file: use of undeclared identifier "
        "'lcPathView'.")

  @staticmethod
  def attachedType(*__, **_) -> Never:
    """
    Qt's 'QQmlOpenMetaObjectType *QQuickPathViewPrivate::attachedType()':
    leans on 'QQuickPathViewAttached::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.attachedType' has no cute function yet. "
        "Qt's 'QQmlOpenMetaObjectType "
        "*QQuickPathViewPrivate::attachedType()': leans on "
        "'QQuickPathViewAttached::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def calcVelocity(*__, **_) -> Never:
    """
    Qt's 'qreal QQuickPathViewPrivate::calcVelocity() const': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'lcPathView'.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.calcVelocity' has no cute function yet. "
        "Qt's 'qreal QQuickPathViewPrivate::calcVelocity() const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'lcPathView'.")

  @staticmethod
  def clear(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::clear()': leans on
    'QQuickPathViewAttached::pathChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.clear' has no cute function yet. Qt's 'void "
        "QQuickPathViewPrivate::clear()': leans on "
        "'QQuickPathViewAttached::pathChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def createCurrentItem(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::createCurrentItem()': leans on
    'QQuickPathViewAttached::pathChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.createCurrentItem' has no cute function "
        "yet. Qt's 'void QQuickPathViewPrivate::createCurrentItem()': leans "
        "on 'QQuickPathViewAttached::pathChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def handleMouseMoveEvent(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::handleMouseMoveEvent(QMouseEvent
    *event)': leans on 'QQuickPathViewPrivate::addVelocitySample(double)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.handleMouseMoveEvent' has no cute function "
        "yet. Qt's 'void "
        "QQuickPathViewPrivate::handleMouseMoveEvent(QMouseEvent *event)': "
        "leans on 'QQuickPathViewPrivate::addVelocitySample(double)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def handleMouseReleaseEvent(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::handleMouseReleaseEvent(QMouseEvent
    *a0)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'lcPathView'.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.handleMouseReleaseEvent' has no cute "
        "function yet. Qt's 'void "
        "QQuickPathViewPrivate::handleMouseReleaseEvent(QMouseEvent *a0)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'lcPathView'.")

  @staticmethod
  def regenerate(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::regenerate()': leans on
    'QQuickPathViewAttached::pathChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.regenerate' has no cute function yet. Qt's "
        "'void QQuickPathViewPrivate::regenerate()': leans on "
        "'QQuickPathViewAttached::pathChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def releaseCurrentItem(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::releaseCurrentItem()': leans on
    'QQuickPathViewAttached::pathChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.releaseCurrentItem' has no cute function "
        "yet. Qt's 'void QQuickPathViewPrivate::releaseCurrentItem()': "
        "leans on 'QQuickPathViewAttached::pathChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def releaseItem(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::releaseItem(QQuickItem *item)': leans
    on 'QQuickPathViewAttached::pathChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.releaseItem' has no cute function yet. Qt's "
        "'void QQuickPathViewPrivate::releaseItem(QQuickItem *item)': leans "
        "on 'QQuickPathViewAttached::pathChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setHighlightPosition(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::setHighlightPosition(qreal pos)': leans
    on 'QQuickPathViewAttached::pathChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.setHighlightPosition' has no cute function "
        "yet. Qt's 'void QQuickPathViewPrivate::setHighlightPosition(qreal "
        "pos)': leans on 'QQuickPathViewAttached::pathChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def updateCurrent(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::updateCurrent()': leans on
    'QQuickPathViewAttached::pathChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.updateCurrent' has no cute function yet. "
        "Qt's 'void QQuickPathViewPrivate::updateCurrent()': leans on "
        "'QQuickPathViewAttached::pathChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def updateHighlight(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::updateHighlight()': leans on
    'QQuickPathViewAttached::pathChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.updateHighlight' has no cute function yet. "
        "Qt's 'void QQuickPathViewPrivate::updateHighlight()': leans on "
        "'QQuickPathViewAttached::pathChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def updateItem(*__, **_) -> Never:
    """
    Qt's 'void QQuickPathViewPrivate::updateItem(QQuickItem *a0, qreal a1)':
    leans on 'QQuickPathViewAttached::pathChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickPathViewPrivate.updateItem' has no cute function yet. Qt's "
        "'void QQuickPathViewPrivate::updateItem(QQuickItem *a0, qreal "
        "a1)': leans on 'QQuickPathViewAttached::pathChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
