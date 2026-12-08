"""
QGraphicsViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsview_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsViewPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtGui import QPainter
from . import QAbstractScrollAreaPrivate, QGraphicsView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QPoint, QPointF, QRect, QRectF
  from ..QtGui import QCursor, QDropEvent, QMouseEvent, QRegion, QTouchEvent
  from ..QtGui import QTransform
  from . import QGraphicsItem, QGraphicsSceneDragDropEvent
  from . import QStyleOptionGraphicsItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCursor = WAIT['QCursor']
  QDropEvent = WAIT['QDropEvent']
  QGraphicsItem = WAIT['QGraphicsItem']
  QGraphicsSceneDragDropEvent = WAIT['QGraphicsSceneDragDropEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QRegion = WAIT['QRegion']
  QStyleOptionGraphicsItem = WAIT['QStyleOptionGraphicsItem']
  QTouchEvent = WAIT['QTouchEvent']
  QTransform = WAIT['QTransform']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsViewPrivate(QAbstractScrollAreaPrivate):
  """
  The cute side of Qt's QGraphicsViewPrivate: a plain Python object standing
  in front of one C++ QGraphicsViewPrivate.

  It is built on the cute 'QAbstractScrollAreaPrivate', as Qt's
  QGraphicsViewPrivate is built on Qt's QAbstractScrollAreaPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsViewPrivate that has a ritual and that
  Python can call so far, 36 names in all: 'q_func',
  'recalculateContentSize', 'centerView', 'updateLastCenterPoint',
  'horizontalScroll', 'verticalScroll', 'mapRectToScene', 'mapRectFromScene',
  'updateScroll', 'canStartScrollingAt', 'replayLastMouseEvent',
  'storeMouseEvent', 'mouseMoveEventHandler', 'rubberBandRegion',
  'updateRubberBand', 'clearRubberBand', 'allocStyleOptionsArray',
  'freeStyleOptionsArray', '_q_setViewportCursor', '_q_unsetViewportCursor',
  'storeDragDropEvent', 'populateSceneDragDropEvent', 'mapToViewTransform',
  'mapToViewRect', 'mapToViewRegion', 'processPendingUpdates', 'updateAll',
  'dispatchPendingUpdateRequests', 'setUpdateClip', 'updateRectF',
  'updateRect', 'updateRegion', 'findItems', 'mapToScene',
  'translateTouchEvent', 'updateInputMethodSensitivity'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphicsViewPrivate that Python can read are attributes, 59 in all:
  'renderHints', 'dragMode', 'sceneInteractionAllowed', 'hasSceneRect',
  'connectedToScene', 'useLastMouseEvent', 'identityMatrix', 'dirtyScroll',
  'accelerateScrolling', 'keepLastCenterPoint', 'transforming',
  'handScrolling', 'mustAllocateStyleOptions', 'mustResizeBackgroundPixmap',
  'fullUpdatePending', 'hasUpdateClip', 'padding', 'sceneRect', 'updateClip',
  'mousePressItemPoint', 'mousePressScenePoint', 'mousePressViewPoint',
  'mousePressScreenPoint', 'lastMouseMoveScenePoint',
  'lastRubberbandScenePoint', 'lastMouseMoveScreenPoint',
  'dirtyScrollOffset', 'mousePressButton', 'matrix', 'scrollX', 'scrollY',
  'leftIndent', 'topIndent', 'lastCenterPoint', 'alignment',
  'transformationAnchor', 'resizeAnchor', 'viewportUpdateMode',
  'optimizationFlags', 'stereoEnabled', 'scene', 'rubberBandRect',
  'rubberBanding', 'rubberBandSelectionMode', 'rubberBandSelectionOperation',
  'handScrollMotions', 'cacheMode', 'styleOptions', 'backgroundBrush',
  'foregroundBrush', 'backgroundPixmap', 'backgroundPixmapExposed',
  'originalCursor', 'hasStoredOriginalCursor', 'lastDragDropEvent',
  'dirtyRegion', 'dirtyBoundingRect', 'updateSceneSlotReimplementedChecked',
  'exposedRegion'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsView *QGraphicsViewPrivate::q_func() const': takes
    in Python what 'QGraphicsView *QGraphicsViewPrivate::q_func()' takes.
  - Qt's 'QGraphicsViewPrivate::~QGraphicsViewPrivate()': the destructor:
    Python never removes a C++ QGraphicsViewPrivate.
  - Qt's 'writes the data member QPointer<QGraphicsScene>
    QGraphicsViewPrivate::scene': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QGraphicsViewPrivate is created at the first use, not by
    'QGraphicsViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsViewPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS, QTouchEvent)
  @overload(THIS, NoneType)
  @overload(NoneType, QTouchEvent)
  @overload(NoneType, NoneType)
  def translateTouchEvent(
      d: Optional[QGraphicsViewPrivate],
      touchEvent: Optional[QTouchEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsViewPrivate::translateTouchEvent(QGraphicsViewPrivate *d,
    QTouchEvent *touchEvent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#translateTouchEvent

    Parameters
    ----------

    d : Optional[QGraphicsViewPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    touchEvent : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsViewPrivate::translateTouchEvent(QGraphicsViewPrivate
    #      *d, QTouchEvent *touchEvent)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN20QGraphicsViewPrivate19translateTouchEventEPS_P11QTouchE'
        'vent',
        CuteMixin._addressOf(d), CuteMixin._addressOf(touchEvent),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsViewPrivate'

  #  A C++ QGraphicsViewPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsViewPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsViewPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  renderHints = Field()
  dragMode = Field()
  sceneInteractionAllowed = Field()
  hasSceneRect = Field()
  connectedToScene = Field()
  useLastMouseEvent = Field()
  identityMatrix = Field()
  dirtyScroll = Field()
  accelerateScrolling = Field()
  keepLastCenterPoint = Field()
  transforming = Field()
  handScrolling = Field()
  mustAllocateStyleOptions = Field()
  mustResizeBackgroundPixmap = Field()
  fullUpdatePending = Field()
  hasUpdateClip = Field()
  padding = Field()
  sceneRect = Field()
  updateClip = Field()
  mousePressItemPoint = Field()
  mousePressScenePoint = Field()
  mousePressViewPoint = Field()
  mousePressScreenPoint = Field()
  lastMouseMoveScenePoint = Field()
  lastRubberbandScenePoint = Field()
  lastMouseMoveScreenPoint = Field()
  dirtyScrollOffset = Field()
  mousePressButton = Field()
  matrix = Field()
  scrollX = Field()
  scrollY = Field()
  leftIndent = Field()
  topIndent = Field()
  lastCenterPoint = Field()
  alignment = Field()
  transformationAnchor = Field()
  resizeAnchor = Field()
  viewportUpdateMode = Field()
  optimizationFlags = Field()
  stereoEnabled = Field()
  scene = Field()
  rubberBandRect = Field()
  rubberBanding = Field()
  rubberBandSelectionMode = Field()
  rubberBandSelectionOperation = Field()
  handScrollMotions = Field()
  cacheMode = Field()
  styleOptions = Field()
  backgroundBrush = Field()
  foregroundBrush = Field()
  backgroundPixmap = Field()
  backgroundPixmapExposed = Field()
  originalCursor = Field()
  hasStoredOriginalCursor = Field()
  lastDragDropEvent = Field()
  dirtyRegion = Field()
  dirtyBoundingRect = Field()
  updateSceneSlotReimplementedChecked = Field()
  exposedRegion = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderHints.GET
  def _getRenderHints(self) -> QPainter.RenderHints:
    """
    Reads Qt's data member 'QPainter::RenderHints
    QGraphicsViewPrivate::renderHints'.
    """
    #  reads the data member QPainter::RenderHints
    #      QGraphicsViewPrivate::renderHints
    return QPainter.RenderHints(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate11renderHints',
    ))

  @dragMode.GET
  def _getDragMode(self) -> QGraphicsView.DragMode:
    """
    Reads Qt's data member 'QGraphicsView::DragMode
    QGraphicsViewPrivate::dragMode'.
    """
    #  reads the data member QGraphicsView::DragMode
    #      QGraphicsViewPrivate::dragMode
    return QGraphicsView.DragMode(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate8dragMode',
    ))

  @sceneInteractionAllowed.GET
  def _getSceneInteractionAllowed(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsViewPrivate::sceneInteractionAllowed'.
    """
    #  reads the data member quint32
    #      QGraphicsViewPrivate::sceneInteractionAllowed
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate23sceneInteractionAllowed',
    )

  @hasSceneRect.GET
  def _getHasSceneRect(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsViewPrivate::hasSceneRect'.
    """
    #  reads the data member quint32 QGraphicsViewPrivate::hasSceneRect
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate12hasSceneRect',
    )

  @connectedToScene.GET
  def _getConnectedToScene(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsViewPrivate::connectedToScene'.
    """
    #  reads the data member quint32 QGraphicsViewPrivate::connectedToScene
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate16connectedToScene',
    )

  @useLastMouseEvent.GET
  def _getUseLastMouseEvent(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsViewPrivate::useLastMouseEvent'.
    """
    #  reads the data member quint32 QGraphicsViewPrivate::useLastMouseEvent
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate17useLastMouseEvent',
    )

  @identityMatrix.GET
  def _getIdentityMatrix(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsViewPrivate::identityMatrix'.
    """
    #  reads the data member quint32 QGraphicsViewPrivate::identityMatrix
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate14identityMatrix',
    )

  @dirtyScroll.GET
  def _getDirtyScroll(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsViewPrivate::dirtyScroll'.
    """
    #  reads the data member quint32 QGraphicsViewPrivate::dirtyScroll
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate11dirtyScroll',
    )

  @accelerateScrolling.GET
  def _getAccelerateScrolling(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsViewPrivate::accelerateScrolling'.
    """
    #  reads the data member quint32
    #      QGraphicsViewPrivate::accelerateScrolling
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate19accelerateScrolling',
    )

  @keepLastCenterPoint.GET
  def _getKeepLastCenterPoint(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsViewPrivate::keepLastCenterPoint'.
    """
    #  reads the data member quint32
    #      QGraphicsViewPrivate::keepLastCenterPoint
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate19keepLastCenterPoint',
    )

  @transforming.GET
  def _getTransforming(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsViewPrivate::transforming'.
    """
    #  reads the data member quint32 QGraphicsViewPrivate::transforming
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate12transforming',
    )

  @handScrolling.GET
  def _getHandScrolling(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsViewPrivate::handScrolling'.
    """
    #  reads the data member quint32 QGraphicsViewPrivate::handScrolling
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate13handScrolling',
    )

  @mustAllocateStyleOptions.GET
  def _getMustAllocateStyleOptions(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsViewPrivate::mustAllocateStyleOptions'.
    """
    #  reads the data member quint32
    #      QGraphicsViewPrivate::mustAllocateStyleOptions
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate24mustAllocateStyleOptions',
    )

  @mustResizeBackgroundPixmap.GET
  def _getMustResizeBackgroundPixmap(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsViewPrivate::mustResizeBackgroundPixmap'.
    """
    #  reads the data member quint32
    #      QGraphicsViewPrivate::mustResizeBackgroundPixmap
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate26mustResizeBackgroundPixmap',
    )

  @fullUpdatePending.GET
  def _getFullUpdatePending(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsViewPrivate::fullUpdatePending'.
    """
    #  reads the data member quint32 QGraphicsViewPrivate::fullUpdatePending
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate17fullUpdatePending',
    )

  @hasUpdateClip.GET
  def _getHasUpdateClip(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsViewPrivate::hasUpdateClip'.
    """
    #  reads the data member quint32 QGraphicsViewPrivate::hasUpdateClip
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate13hasUpdateClip',
    )

  @padding.GET
  def _getPadding(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsViewPrivate::padding'.
    """
    #  reads the data member quint32 QGraphicsViewPrivate::padding
    return self.uglySide.call('ritual_get_20QGraphicsViewPrivate7padding')

  @sceneRect.GET
  def _getSceneRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGraphicsViewPrivate::sceneRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGraphicsViewPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF QGraphicsViewPrivate::sceneRect
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate9sceneRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @updateClip.GET
  def _getUpdateClip(self) -> QRect:
    """
    Reads Qt's data member 'QRect QGraphicsViewPrivate::updateClip' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGraphicsViewPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QGraphicsViewPrivate::updateClip
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate10updateClip',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @mousePressItemPoint.GET
  def _getMousePressItemPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QGraphicsViewPrivate::mousePressItemPoint' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGraphicsViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QGraphicsViewPrivate::mousePressItemPoint
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate19mousePressItemPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @mousePressScenePoint.GET
  def _getMousePressScenePoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QGraphicsViewPrivate::mousePressScenePoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QGraphicsViewPrivate::mousePressScenePoint
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate20mousePressScenePoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @mousePressViewPoint.GET
  def _getMousePressViewPoint(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QGraphicsViewPrivate::mousePressViewPoint'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QGraphicsViewPrivate::mousePressViewPoint
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate19mousePressViewPoint',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @mousePressScreenPoint.GET
  def _getMousePressScreenPoint(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    QGraphicsViewPrivate::mousePressScreenPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint
    #      QGraphicsViewPrivate::mousePressScreenPoint
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate21mousePressScreenPoint',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @lastMouseMoveScenePoint.GET
  def _getLastMouseMoveScenePoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QGraphicsViewPrivate::lastMouseMoveScenePoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QGraphicsViewPrivate::lastMouseMoveScenePoint
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate23lastMouseMoveScenePoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastRubberbandScenePoint.GET
  def _getLastRubberbandScenePoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QGraphicsViewPrivate::lastRubberbandScenePoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QGraphicsViewPrivate::lastRubberbandScenePoint
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate24lastRubberbandScenePoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastMouseMoveScreenPoint.GET
  def _getLastMouseMoveScreenPoint(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    QGraphicsViewPrivate::lastMouseMoveScreenPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint
    #      QGraphicsViewPrivate::lastMouseMoveScreenPoint
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate24lastMouseMoveScreenPoint',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @dirtyScrollOffset.GET
  def _getDirtyScrollOffset(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QGraphicsViewPrivate::dirtyScrollOffset'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QGraphicsViewPrivate::dirtyScrollOffset
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate17dirtyScrollOffset',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @mousePressButton.GET
  def _getMousePressButton(self) -> Qt.MouseButton:
    """
    Reads Qt's data member 'Qt::MouseButton
    QGraphicsViewPrivate::mousePressButton'.
    """
    #  reads the data member Qt::MouseButton
    #      QGraphicsViewPrivate::mousePressButton
    return Qt.MouseButton(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate16mousePressButton',
    ))

  @matrix.GET
  def _getMatrix(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QGraphicsViewPrivate::matrix' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTransform QGraphicsViewPrivate::matrix
    address = self.uglySide.call('ritual_get_20QGraphicsViewPrivate6matrix')
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @scrollX.GET
  def _getScrollX(self) -> int:
    """
    Reads Qt's data member 'qint64 QGraphicsViewPrivate::scrollX'.
    """
    #  reads the data member qint64 QGraphicsViewPrivate::scrollX
    return self.uglySide.call('ritual_get_20QGraphicsViewPrivate7scrollX')

  @scrollY.GET
  def _getScrollY(self) -> int:
    """
    Reads Qt's data member 'qint64 QGraphicsViewPrivate::scrollY'.
    """
    #  reads the data member qint64 QGraphicsViewPrivate::scrollY
    return self.uglySide.call('ritual_get_20QGraphicsViewPrivate7scrollY')

  @leftIndent.GET
  def _getLeftIndent(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsViewPrivate::leftIndent'.
    """
    #  reads the data member qreal QGraphicsViewPrivate::leftIndent
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate10leftIndent',
    )

  @topIndent.GET
  def _getTopIndent(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsViewPrivate::topIndent'.
    """
    #  reads the data member qreal QGraphicsViewPrivate::topIndent
    return self.uglySide.call('ritual_get_20QGraphicsViewPrivate9topIndent')

  @lastCenterPoint.GET
  def _getLastCenterPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QGraphicsViewPrivate::lastCenterPoint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QGraphicsViewPrivate::lastCenterPoint
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate15lastCenterPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @alignment.GET
  def _getAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QGraphicsViewPrivate::alignment'.
    """
    #  reads the data member Qt::Alignment QGraphicsViewPrivate::alignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate9alignment',
    ))

  @transformationAnchor.GET
  def _getTransformationAnchor(self) -> QGraphicsView.ViewportAnchor:
    """
    Reads Qt's data member 'QGraphicsView::ViewportAnchor
    QGraphicsViewPrivate::transformationAnchor'.
    """
    #  reads the data member QGraphicsView::ViewportAnchor
    #      QGraphicsViewPrivate::transformationAnchor
    return QGraphicsView.ViewportAnchor(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate20transformationAnchor',
    ))

  @resizeAnchor.GET
  def _getResizeAnchor(self) -> QGraphicsView.ViewportAnchor:
    """
    Reads Qt's data member 'QGraphicsView::ViewportAnchor
    QGraphicsViewPrivate::resizeAnchor'.
    """
    #  reads the data member QGraphicsView::ViewportAnchor
    #      QGraphicsViewPrivate::resizeAnchor
    return QGraphicsView.ViewportAnchor(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate12resizeAnchor',
    ))

  @viewportUpdateMode.GET
  def _getViewportUpdateMode(self) -> QGraphicsView.ViewportUpdateMode:
    """
    Reads Qt's data member 'QGraphicsView::ViewportUpdateMode
    QGraphicsViewPrivate::viewportUpdateMode'.
    """
    #  reads the data member QGraphicsView::ViewportUpdateMode
    #      QGraphicsViewPrivate::viewportUpdateMode
    return QGraphicsView.ViewportUpdateMode(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate18viewportUpdateMode',
    ))

  @optimizationFlags.GET
  def _getOptimizationFlags(self) -> QGraphicsView.OptimizationFlags:
    """
    Reads Qt's data member 'QGraphicsView::OptimizationFlags
    QGraphicsViewPrivate::optimizationFlags'.
    """
    #  reads the data member QGraphicsView::OptimizationFlags
    #      QGraphicsViewPrivate::optimizationFlags
    return QGraphicsView.OptimizationFlags(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate17optimizationFlags',
    ))

  @stereoEnabled.GET
  def _getStereoEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphicsViewPrivate::stereoEnabled'.
    """
    #  reads the data member bool QGraphicsViewPrivate::stereoEnabled
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate13stereoEnabled',
    )

  @scene.GET
  def _getScene(self) -> Optional[QGraphicsScene]:
    """
    Reads Qt's data member 'QPointer<QGraphicsScene>
    QGraphicsViewPrivate::scene'.
    """
    #  reads the data member QPointer<QGraphicsScene>
    #      QGraphicsViewPrivate::scene
    address = self.uglySide.call('ritual_get_20QGraphicsViewPrivate5scene')
    from . import QGraphicsScene
    return QGraphicsScene._cuteAt(address)

  @rubberBandRect.GET
  def _getRubberBandRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QGraphicsViewPrivate::rubberBandRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect QGraphicsViewPrivate::rubberBandRect
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate14rubberBandRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @rubberBanding.GET
  def _getRubberBanding(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphicsViewPrivate::rubberBanding'.
    """
    #  reads the data member bool QGraphicsViewPrivate::rubberBanding
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate13rubberBanding',
    )

  @rubberBandSelectionMode.GET
  def _getRubberBandSelectionMode(self) -> Qt.ItemSelectionMode:
    """
    Reads Qt's data member 'Qt::ItemSelectionMode
    QGraphicsViewPrivate::rubberBandSelectionMode'.
    """
    #  reads the data member Qt::ItemSelectionMode
    #      QGraphicsViewPrivate::rubberBandSelectionMode
    return Qt.ItemSelectionMode(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate23rubberBandSelectionMode',
    ))

  @rubberBandSelectionOperation.GET
  def _getRubberBandSelectionOperation(self) -> Qt.ItemSelectionOperation:
    """
    Reads Qt's data member 'Qt::ItemSelectionOperation
    QGraphicsViewPrivate::rubberBandSelectionOperation'.
    """
    #  reads the data member Qt::ItemSelectionOperation
    #      QGraphicsViewPrivate::rubberBandSelectionOperation
    return Qt.ItemSelectionOperation(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate28rubberBandSelectionOperation',
    ))

  @handScrollMotions.GET
  def _getHandScrollMotions(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsViewPrivate::handScrollMotions'.
    """
    #  reads the data member int QGraphicsViewPrivate::handScrollMotions
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate17handScrollMotions',
    )

  @cacheMode.GET
  def _getCacheMode(self) -> QGraphicsView.CacheMode:
    """
    Reads Qt's data member 'QGraphicsView::CacheMode
    QGraphicsViewPrivate::cacheMode'.
    """
    #  reads the data member QGraphicsView::CacheMode
    #      QGraphicsViewPrivate::cacheMode
    return QGraphicsView.CacheMode(self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate9cacheMode',
    ))

  @styleOptions.GET
  def _getStyleOptions(self) -> QList[QStyleOptionGraphicsItem]:
    """
    Reads Qt's data member 'QList<QStyleOptionGraphicsItem>
    QGraphicsViewPrivate::styleOptions' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphicsViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QStyleOptionGraphicsItem>
    #      QGraphicsViewPrivate::styleOptions
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate12styleOptions',
    )
    from . import QStyleOptionGraphicsItem
    return QList[QStyleOptionGraphicsItem]._cuteInside(address, self)

  @backgroundBrush.GET
  def _getBackgroundBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QGraphicsViewPrivate::backgroundBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QGraphicsViewPrivate::backgroundBrush
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate15backgroundBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @foregroundBrush.GET
  def _getForegroundBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QGraphicsViewPrivate::foregroundBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QGraphicsViewPrivate::foregroundBrush
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate15foregroundBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @backgroundPixmap.GET
  def _getBackgroundPixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap QGraphicsViewPrivate::backgroundPixmap'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPixmap QGraphicsViewPrivate::backgroundPixmap
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate16backgroundPixmap',
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteInside(address, self)

  @backgroundPixmapExposed.GET
  def _getBackgroundPixmapExposed(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion
    QGraphicsViewPrivate::backgroundPixmapExposed' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRegion
    #      QGraphicsViewPrivate::backgroundPixmapExposed
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate23backgroundPixmapExposed',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @originalCursor.GET
  def _getOriginalCursor(self) -> QCursor:
    """
    Reads Qt's data member 'QCursor QGraphicsViewPrivate::originalCursor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QCursor QGraphicsViewPrivate::originalCursor
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate14originalCursor',
    )
    from ..QtGui import QCursor
    return QCursor._cuteInside(address, self)

  @hasStoredOriginalCursor.GET
  def _getHasStoredOriginalCursor(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphicsViewPrivate::hasStoredOriginalCursor'.
    """
    #  reads the data member bool
    #      QGraphicsViewPrivate::hasStoredOriginalCursor
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate23hasStoredOriginalCursor',
    )

  @lastDragDropEvent.GET
  def _getLastDragDropEvent(self) -> Optional[QGraphicsSceneDragDropEvent]:
    """
    Reads Qt's data member 'QGraphicsSceneDragDropEvent *
    QGraphicsViewPrivate::lastDragDropEvent'.
    """
    #  reads the data member QGraphicsSceneDragDropEvent *
    #      QGraphicsViewPrivate::lastDragDropEvent
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate17lastDragDropEvent',
    )
    from . import QGraphicsSceneDragDropEvent
    return QGraphicsSceneDragDropEvent._cuteAt(address)

  @dirtyRegion.GET
  def _getDirtyRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QGraphicsViewPrivate::dirtyRegion' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRegion QGraphicsViewPrivate::dirtyRegion
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate11dirtyRegion',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @dirtyBoundingRect.GET
  def _getDirtyBoundingRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QGraphicsViewPrivate::dirtyBoundingRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect QGraphicsViewPrivate::dirtyBoundingRect
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate17dirtyBoundingRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @updateSceneSlotReimplementedChecked.GET
  def _getUpdateSceneSlotReimplementedChecked(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphicsViewPrivate::updateSceneSlotReimplementedChecked'.
    """
    #  reads the data member bool
    #      QGraphicsViewPrivate::updateSceneSlotReimplementedChecked
    return self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate35updateSceneSlotReimplementedChe'
        'cked',
    )

  @exposedRegion.GET
  def _getExposedRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QGraphicsViewPrivate::exposedRegion' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRegion QGraphicsViewPrivate::exposedRegion
    address = self.uglySide.call(
        'ritual_get_20QGraphicsViewPrivate13exposedRegion',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  def horizontalScroll(self) -> int:
    """
    Calls Qt's 'qint64 QGraphicsViewPrivate::horizontalScroll() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#horizontalScroll
    """
    #  qint64 QGraphicsViewPrivate::horizontalScroll() const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate16horizontalScrollEv',
    )

  def verticalScroll(self) -> int:
    """
    Calls Qt's 'qint64 QGraphicsViewPrivate::verticalScroll() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#verticalScroll
    """
    #  qint64 QGraphicsViewPrivate::verticalScroll() const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate14verticalScrollEv',
    )

  @overload(QRect)
  def mapRectToScene(self, rect: QRect) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsViewPrivate::mapRectToScene(const QRect
    &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#mapRectToScene

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsViewPrivate::mapRectToScene(const QRect &rect) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate14mapRectToSceneERK5QRect',
        self._valueOf(rect),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QRectF)
  def mapRectFromScene(self, rect: QRectF) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsViewPrivate::mapRectFromScene(const QRectF
    &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#mapRectFromScene

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsViewPrivate::mapRectFromScene(const QRectF &rect)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate16mapRectFromSceneERK6QRectF',
        self._valueOf(rect),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QPoint)
  def canStartScrollingAt(self, startPos: QPoint) -> bool:
    """
    Calls Qt's 'bool QGraphicsViewPrivate::canStartScrollingAt(const QPoint
    &startPos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#canStartScrollingAt

    Parameters
    ----------

    startPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool QGraphicsViewPrivate::canStartScrollingAt(const QPoint &startPos)
    #      const
    ritual = (
        'ritual_ZNK20QGraphicsViewPrivate19canStartScrollingAtERK6QPoint')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK20QGraphicsViewPrivate19canStartScrollingAtERK6QPo'
          'int')
    return self.uglySide.call(ritual, self._valueOf(startPos))

  @overload(QWidget, QRect)
  @overload(NoneType, QRect)
  def rubberBandRegion(
      self,
      widget: Optional[QWidget],
      rect: QRect,
  ) -> QRegion:
    """
    Calls Qt's 'QRegion QGraphicsViewPrivate::rubberBandRegion(const QWidget
    *widget, const QRect &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#rubberBandRegion

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QGraphicsViewPrivate::rubberBandRegion(const QWidget *widget,
    #      const QRect &rect) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate16rubberBandRegionEPK7QWidgetRK5QR'
        'ect',
        self._addressOf(widget), self._valueOf(rect),
    )
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  @overload(QGraphicsItem)
  @overload(NoneType)
  def mapToViewTransform(self, item: Optional[QGraphicsItem]) -> QTransform:
    """
    Calls Qt's 'QTransform QGraphicsViewPrivate::mapToViewTransform(const
    QGraphicsItem *item) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#mapToViewTransform

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QGraphicsViewPrivate::mapToViewTransform(const
    #      QGraphicsItem *item) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate18mapToViewTransformEPK13QGraphics'
        'Item',
        self._addressOf(item, 'QGraphicsItem'),
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  @overload(QGraphicsItem, QRectF)
  @overload(NoneType, QRectF)
  def mapToViewRect(
      self,
      item: Optional[QGraphicsItem],
      rect: QRectF,
  ) -> QRect:
    """
    Calls Qt's 'QRect QGraphicsViewPrivate::mapToViewRect(const QGraphicsItem
    *item, const QRectF &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#mapToViewRect

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QGraphicsViewPrivate::mapToViewRect(const QGraphicsItem *item,
    #      const QRectF &rect) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate13mapToViewRectEPK13QGraphicsItemR'
        'K6QRectF',
        self._addressOf(item, 'QGraphicsItem'), self._valueOf(rect),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QGraphicsItem, QRectF)
  @overload(NoneType, QRectF)
  def mapToViewRegion(
      self,
      item: Optional[QGraphicsItem],
      rect: QRectF,
  ) -> QRegion:
    """
    Calls Qt's 'QRegion QGraphicsViewPrivate::mapToViewRegion(const
    QGraphicsItem *item, const QRectF &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#mapToViewRegion

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QGraphicsViewPrivate::mapToViewRegion(const QGraphicsItem
    #      *item, const QRectF &rect) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate15mapToViewRegionEPK13QGraphicsIte'
        'mRK6QRectF',
        self._addressOf(item, 'QGraphicsItem'), self._valueOf(rect),
    )
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  @overload(QRegion, QTransform)
  def findItems(
      self,
      exposedRegion: QRegion,
      viewTransform: QTransform,
  ) -> Tuple[QList[QGraphicsItem], bool]:
    """
    Calls Qt's 'QList<QGraphicsItem *> QGraphicsViewPrivate::findItems(const
    QRegion &exposedRegion, bool *allItems, const QTransform &viewTransform)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#findItems

    Parameters
    ----------

    exposedRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    viewTransform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    Tuple[QList[QGraphicsItem], bool]
      A new cute list around the copy Qt gave back. Python owns it. Then what
      Qt left in 'allItems'.
    """
    #  QList<QGraphicsItem *> QGraphicsViewPrivate::findItems(const QRegion
    #      &exposedRegion, bool *allItems, const QTransform &viewTransform)
    #      const
    allItems = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate9findItemsERK7QRegionPbRK10QTransf'
        'orm',
        self._valueOf(exposedRegion), ctypes.addressof(allItems),
        self._valueOf(viewTransform),
    )
    from . import QGraphicsItem
    given = QList[QGraphicsItem]._cuteOwning(address)
    return given, allItems.value

  @overload(QPointF)
  def mapToScene(self, point: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF QGraphicsViewPrivate::mapToScene(const QPointF
    &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#mapToScene

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QGraphicsViewPrivate::mapToScene(const QPointF &point) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate10mapToSceneERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QRectF)
  def mapToScene(self, rect: QRectF) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsViewPrivate::mapToScene(const QRectF &rect)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#mapToScene

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsViewPrivate::mapToScene(const QRectF &rect) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsViewPrivate10mapToSceneERK6QRectF',
        self._valueOf(rect),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderHints.SET
  def _setRenderHints(self, value: QPainter.RenderHints) -> None:
    """
    Writes Qt's data member 'QPainter::RenderHints
    QGraphicsViewPrivate::renderHints'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPainter.RenderHints):
      raise TypeException('renderHints', value, QPainter.RenderHints)
    #  writes the data member QPainter::RenderHints
    #      QGraphicsViewPrivate::renderHints
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate11renderHints', value.value,
    )

  @dragMode.SET
  def _setDragMode(self, value: QGraphicsView.DragMode) -> None:
    """
    Writes Qt's data member 'QGraphicsView::DragMode
    QGraphicsViewPrivate::dragMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGraphicsView.DragMode):
      raise TypeException('dragMode', value, QGraphicsView.DragMode)
    #  writes the data member QGraphicsView::DragMode
    #      QGraphicsViewPrivate::dragMode
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate8dragMode', value.value,
    )

  @sceneInteractionAllowed.SET
  def _setSceneInteractionAllowed(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsViewPrivate::sceneInteractionAllowed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sceneInteractionAllowed', value, int)
    #  writes the data member quint32
    #      QGraphicsViewPrivate::sceneInteractionAllowed
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate23sceneInteractionAllowed', value,
    )

  @hasSceneRect.SET
  def _setHasSceneRect(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsViewPrivate::hasSceneRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasSceneRect', value, int)
    #  writes the data member quint32 QGraphicsViewPrivate::hasSceneRect
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate12hasSceneRect', value,
    )

  @connectedToScene.SET
  def _setConnectedToScene(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsViewPrivate::connectedToScene'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('connectedToScene', value, int)
    #  writes the data member quint32 QGraphicsViewPrivate::connectedToScene
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate16connectedToScene', value,
    )

  @useLastMouseEvent.SET
  def _setUseLastMouseEvent(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsViewPrivate::useLastMouseEvent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('useLastMouseEvent', value, int)
    #  writes the data member quint32 QGraphicsViewPrivate::useLastMouseEvent
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate17useLastMouseEvent', value,
    )

  @identityMatrix.SET
  def _setIdentityMatrix(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsViewPrivate::identityMatrix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('identityMatrix', value, int)
    #  writes the data member quint32 QGraphicsViewPrivate::identityMatrix
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate14identityMatrix', value,
    )

  @dirtyScroll.SET
  def _setDirtyScroll(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsViewPrivate::dirtyScroll'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dirtyScroll', value, int)
    #  writes the data member quint32 QGraphicsViewPrivate::dirtyScroll
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate11dirtyScroll', value,
    )

  @accelerateScrolling.SET
  def _setAccelerateScrolling(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsViewPrivate::accelerateScrolling'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('accelerateScrolling', value, int)
    #  writes the data member quint32
    #      QGraphicsViewPrivate::accelerateScrolling
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate19accelerateScrolling', value,
    )

  @keepLastCenterPoint.SET
  def _setKeepLastCenterPoint(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsViewPrivate::keepLastCenterPoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('keepLastCenterPoint', value, int)
    #  writes the data member quint32
    #      QGraphicsViewPrivate::keepLastCenterPoint
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate19keepLastCenterPoint', value,
    )

  @transforming.SET
  def _setTransforming(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsViewPrivate::transforming'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('transforming', value, int)
    #  writes the data member quint32 QGraphicsViewPrivate::transforming
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate12transforming', value,
    )

  @handScrolling.SET
  def _setHandScrolling(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsViewPrivate::handScrolling'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('handScrolling', value, int)
    #  writes the data member quint32 QGraphicsViewPrivate::handScrolling
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate13handScrolling', value,
    )

  @mustAllocateStyleOptions.SET
  def _setMustAllocateStyleOptions(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsViewPrivate::mustAllocateStyleOptions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mustAllocateStyleOptions', value, int)
    #  writes the data member quint32
    #      QGraphicsViewPrivate::mustAllocateStyleOptions
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate24mustAllocateStyleOptions', value,
    )

  @mustResizeBackgroundPixmap.SET
  def _setMustResizeBackgroundPixmap(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsViewPrivate::mustResizeBackgroundPixmap'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mustResizeBackgroundPixmap', value, int)
    #  writes the data member quint32
    #      QGraphicsViewPrivate::mustResizeBackgroundPixmap
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate26mustResizeBackgroundPixmap',
        value,
    )

  @fullUpdatePending.SET
  def _setFullUpdatePending(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsViewPrivate::fullUpdatePending'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fullUpdatePending', value, int)
    #  writes the data member quint32 QGraphicsViewPrivate::fullUpdatePending
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate17fullUpdatePending', value,
    )

  @hasUpdateClip.SET
  def _setHasUpdateClip(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsViewPrivate::hasUpdateClip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasUpdateClip', value, int)
    #  writes the data member quint32 QGraphicsViewPrivate::hasUpdateClip
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate13hasUpdateClip', value,
    )

  @padding.SET
  def _setPadding(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsViewPrivate::padding'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('padding', value, int)
    #  writes the data member quint32 QGraphicsViewPrivate::padding
    self.uglySide.call('ritual_set_20QGraphicsViewPrivate7padding', value)

  @sceneRect.SET
  def _setSceneRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGraphicsViewPrivate::sceneRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('sceneRect', value, QRectF)
    #  writes the data member QRectF QGraphicsViewPrivate::sceneRect
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate9sceneRect', self._valueOf(value),
    )

  @updateClip.SET
  def _setUpdateClip(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QGraphicsViewPrivate::updateClip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('updateClip', value, QRect)
    #  writes the data member QRect QGraphicsViewPrivate::updateClip
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate10updateClip',
        self._valueOf(value),
    )

  @mousePressItemPoint.SET
  def _setMousePressItemPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QGraphicsViewPrivate::mousePressItemPoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('mousePressItemPoint', value, QPointF)
    #  writes the data member QPointF
    #      QGraphicsViewPrivate::mousePressItemPoint
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate19mousePressItemPoint',
        self._valueOf(value, 'QPointF'),
    )

  @mousePressScenePoint.SET
  def _setMousePressScenePoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QGraphicsViewPrivate::mousePressScenePoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('mousePressScenePoint', value, QPointF)
    #  writes the data member QPointF
    #      QGraphicsViewPrivate::mousePressScenePoint
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate20mousePressScenePoint',
        self._valueOf(value, 'QPointF'),
    )

  @mousePressViewPoint.SET
  def _setMousePressViewPoint(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QGraphicsViewPrivate::mousePressViewPoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('mousePressViewPoint', value, QPoint)
    #  writes the data member QPoint
    #      QGraphicsViewPrivate::mousePressViewPoint
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate19mousePressViewPoint',
        self._valueOf(value),
    )

  @mousePressScreenPoint.SET
  def _setMousePressScreenPoint(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QGraphicsViewPrivate::mousePressScreenPoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('mousePressScreenPoint', value, QPoint)
    #  writes the data member QPoint
    #      QGraphicsViewPrivate::mousePressScreenPoint
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate21mousePressScreenPoint',
        self._valueOf(value),
    )

  @lastMouseMoveScenePoint.SET
  def _setLastMouseMoveScenePoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QGraphicsViewPrivate::lastMouseMoveScenePoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastMouseMoveScenePoint', value, QPointF)
    #  writes the data member QPointF
    #      QGraphicsViewPrivate::lastMouseMoveScenePoint
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate23lastMouseMoveScenePoint',
        self._valueOf(value, 'QPointF'),
    )

  @lastRubberbandScenePoint.SET
  def _setLastRubberbandScenePoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QGraphicsViewPrivate::lastRubberbandScenePoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastRubberbandScenePoint', value, QPointF)
    #  writes the data member QPointF
    #      QGraphicsViewPrivate::lastRubberbandScenePoint
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate24lastRubberbandScenePoint',
        self._valueOf(value, 'QPointF'),
    )

  @lastMouseMoveScreenPoint.SET
  def _setLastMouseMoveScreenPoint(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QGraphicsViewPrivate::lastMouseMoveScreenPoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('lastMouseMoveScreenPoint', value, QPoint)
    #  writes the data member QPoint
    #      QGraphicsViewPrivate::lastMouseMoveScreenPoint
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate24lastMouseMoveScreenPoint',
        self._valueOf(value),
    )

  @dirtyScrollOffset.SET
  def _setDirtyScrollOffset(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QGraphicsViewPrivate::dirtyScrollOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('dirtyScrollOffset', value, QPoint)
    #  writes the data member QPoint QGraphicsViewPrivate::dirtyScrollOffset
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate17dirtyScrollOffset',
        self._valueOf(value),
    )

  @mousePressButton.SET
  def _setMousePressButton(self, value: Qt.MouseButton) -> None:
    """
    Writes Qt's data member 'Qt::MouseButton
    QGraphicsViewPrivate::mousePressButton'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButton):
      raise TypeException('mousePressButton', value, Qt.MouseButton)
    #  writes the data member Qt::MouseButton
    #      QGraphicsViewPrivate::mousePressButton
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate16mousePressButton', value.value,
    )

  @matrix.SET
  def _setMatrix(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QGraphicsViewPrivate::matrix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('matrix', value, QTransform)
    #  writes the data member QTransform QGraphicsViewPrivate::matrix
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate6matrix', self._valueOf(value),
    )

  @scrollX.SET
  def _setScrollX(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QGraphicsViewPrivate::scrollX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('scrollX', value, int)
    #  writes the data member qint64 QGraphicsViewPrivate::scrollX
    self.uglySide.call('ritual_set_20QGraphicsViewPrivate7scrollX', value)

  @scrollY.SET
  def _setScrollY(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QGraphicsViewPrivate::scrollY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('scrollY', value, int)
    #  writes the data member qint64 QGraphicsViewPrivate::scrollY
    self.uglySide.call('ritual_set_20QGraphicsViewPrivate7scrollY', value)

  @leftIndent.SET
  def _setLeftIndent(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsViewPrivate::leftIndent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('leftIndent', value, int, float)
    #  writes the data member qreal QGraphicsViewPrivate::leftIndent
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate10leftIndent', value,
    )

  @topIndent.SET
  def _setTopIndent(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsViewPrivate::topIndent'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('topIndent', value, int, float)
    #  writes the data member qreal QGraphicsViewPrivate::topIndent
    self.uglySide.call('ritual_set_20QGraphicsViewPrivate9topIndent', value)

  @lastCenterPoint.SET
  def _setLastCenterPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QGraphicsViewPrivate::lastCenterPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastCenterPoint', value, QPointF)
    #  writes the data member QPointF QGraphicsViewPrivate::lastCenterPoint
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate15lastCenterPoint',
        self._valueOf(value, 'QPointF'),
    )

  @alignment.SET
  def _setAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment QGraphicsViewPrivate::alignment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('alignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QGraphicsViewPrivate::alignment
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate9alignment', value.value,
    )

  @transformationAnchor.SET
  def _setTransformationAnchor(
      self,
      value: QGraphicsView.ViewportAnchor,
  ) -> None:
    """
    Writes Qt's data member 'QGraphicsView::ViewportAnchor
    QGraphicsViewPrivate::transformationAnchor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGraphicsView.ViewportAnchor):
      raise TypeException(
          'transformationAnchor', value, QGraphicsView.ViewportAnchor)
    #  writes the data member QGraphicsView::ViewportAnchor
    #      QGraphicsViewPrivate::transformationAnchor
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate20transformationAnchor',
        value.value,
    )

  @resizeAnchor.SET
  def _setResizeAnchor(self, value: QGraphicsView.ViewportAnchor) -> None:
    """
    Writes Qt's data member 'QGraphicsView::ViewportAnchor
    QGraphicsViewPrivate::resizeAnchor'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QGraphicsView.ViewportAnchor):
      raise TypeException(
          'resizeAnchor', value, QGraphicsView.ViewportAnchor)
    #  writes the data member QGraphicsView::ViewportAnchor
    #      QGraphicsViewPrivate::resizeAnchor
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate12resizeAnchor', value.value,
    )

  @viewportUpdateMode.SET
  def _setViewportUpdateMode(
      self,
      value: QGraphicsView.ViewportUpdateMode,
  ) -> None:
    """
    Writes Qt's data member 'QGraphicsView::ViewportUpdateMode
    QGraphicsViewPrivate::viewportUpdateMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGraphicsView.ViewportUpdateMode):
      raise TypeException(
          'viewportUpdateMode', value, QGraphicsView.ViewportUpdateMode)
    #  writes the data member QGraphicsView::ViewportUpdateMode
    #      QGraphicsViewPrivate::viewportUpdateMode
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate18viewportUpdateMode', value.value,
    )

  @optimizationFlags.SET
  def _setOptimizationFlags(
      self,
      value: QGraphicsView.OptimizationFlags,
  ) -> None:
    """
    Writes Qt's data member 'QGraphicsView::OptimizationFlags
    QGraphicsViewPrivate::optimizationFlags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGraphicsView.OptimizationFlags):
      raise TypeException(
          'optimizationFlags', value, QGraphicsView.OptimizationFlags)
    #  writes the data member QGraphicsView::OptimizationFlags
    #      QGraphicsViewPrivate::optimizationFlags
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate17optimizationFlags', value.value,
    )

  @stereoEnabled.SET
  def _setStereoEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphicsViewPrivate::stereoEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stereoEnabled', value, bool)
    #  writes the data member bool QGraphicsViewPrivate::stereoEnabled
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate13stereoEnabled', value,
    )

  @rubberBandRect.SET
  def _setRubberBandRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QGraphicsViewPrivate::rubberBandRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rubberBandRect', value, QRect)
    #  writes the data member QRect QGraphicsViewPrivate::rubberBandRect
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate14rubberBandRect',
        self._valueOf(value),
    )

  @rubberBanding.SET
  def _setRubberBanding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphicsViewPrivate::rubberBanding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('rubberBanding', value, bool)
    #  writes the data member bool QGraphicsViewPrivate::rubberBanding
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate13rubberBanding', value,
    )

  @rubberBandSelectionMode.SET
  def _setRubberBandSelectionMode(self, value: Qt.ItemSelectionMode) -> None:
    """
    Writes Qt's data member 'Qt::ItemSelectionMode
    QGraphicsViewPrivate::rubberBandSelectionMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ItemSelectionMode):
      raise TypeException(
          'rubberBandSelectionMode', value, Qt.ItemSelectionMode)
    #  writes the data member Qt::ItemSelectionMode
    #      QGraphicsViewPrivate::rubberBandSelectionMode
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate23rubberBandSelectionMode',
        value.value,
    )

  @rubberBandSelectionOperation.SET
  def _setRubberBandSelectionOperation(
      self,
      value: Qt.ItemSelectionOperation,
  ) -> None:
    """
    Writes Qt's data member 'Qt::ItemSelectionOperation
    QGraphicsViewPrivate::rubberBandSelectionOperation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ItemSelectionOperation):
      raise TypeException(
          'rubberBandSelectionOperation', value, Qt.ItemSelectionOperation)
    #  writes the data member Qt::ItemSelectionOperation
    #      QGraphicsViewPrivate::rubberBandSelectionOperation
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate28rubberBandSelectionOperation',
        value.value,
    )

  @handScrollMotions.SET
  def _setHandScrollMotions(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsViewPrivate::handScrollMotions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('handScrollMotions', value, int)
    #  writes the data member int QGraphicsViewPrivate::handScrollMotions
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate17handScrollMotions', value,
    )

  @cacheMode.SET
  def _setCacheMode(self, value: QGraphicsView.CacheMode) -> None:
    """
    Writes Qt's data member 'QGraphicsView::CacheMode
    QGraphicsViewPrivate::cacheMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGraphicsView.CacheMode):
      raise TypeException('cacheMode', value, QGraphicsView.CacheMode)
    #  writes the data member QGraphicsView::CacheMode
    #      QGraphicsViewPrivate::cacheMode
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate9cacheMode', value.value,
    )

  @styleOptions.SET
  def _setStyleOptions(self, value: QList[QStyleOptionGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QStyleOptionGraphicsItem>
    QGraphicsViewPrivate::styleOptions'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QStyleOptionGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QStyleOptionGraphicsItem](value)
    if not isinstance(value, QList[QStyleOptionGraphicsItem]):
      raise TypeException(
          'styleOptions', value, QList[QStyleOptionGraphicsItem])
    #  writes the data member QList<QStyleOptionGraphicsItem>
    #      QGraphicsViewPrivate::styleOptions
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate12styleOptions',
        self._valueOf(value),
    )

  @backgroundBrush.SET
  def _setBackgroundBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QGraphicsViewPrivate::backgroundBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('backgroundBrush', value, QBrush)
    #  writes the data member QBrush QGraphicsViewPrivate::backgroundBrush
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate15backgroundBrush',
        self._valueOf(value),
    )

  @foregroundBrush.SET
  def _setForegroundBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QGraphicsViewPrivate::foregroundBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('foregroundBrush', value, QBrush)
    #  writes the data member QBrush QGraphicsViewPrivate::foregroundBrush
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate15foregroundBrush',
        self._valueOf(value),
    )

  @backgroundPixmap.SET
  def _setBackgroundPixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap QGraphicsViewPrivate::backgroundPixmap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('backgroundPixmap', value, QPixmap)
    #  writes the data member QPixmap QGraphicsViewPrivate::backgroundPixmap
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate16backgroundPixmap',
        self._valueOf(value),
    )

  @backgroundPixmapExposed.SET
  def _setBackgroundPixmapExposed(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion
    QGraphicsViewPrivate::backgroundPixmapExposed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('backgroundPixmapExposed', value, QRegion)
    #  writes the data member QRegion
    #      QGraphicsViewPrivate::backgroundPixmapExposed
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate23backgroundPixmapExposed',
        self._valueOf(value),
    )

  @originalCursor.SET
  def _setOriginalCursor(self, value: QCursor) -> None:
    """
    Writes Qt's data member 'QCursor QGraphicsViewPrivate::originalCursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QCursor
    if not isinstance(value, QCursor):
      raise TypeException('originalCursor', value, QCursor)
    #  writes the data member QCursor QGraphicsViewPrivate::originalCursor
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate14originalCursor',
        self._valueOf(value),
    )

  @hasStoredOriginalCursor.SET
  def _setHasStoredOriginalCursor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphicsViewPrivate::hasStoredOriginalCursor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasStoredOriginalCursor', value, bool)
    #  writes the data member bool
    #      QGraphicsViewPrivate::hasStoredOriginalCursor
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate23hasStoredOriginalCursor', value,
    )

  @lastDragDropEvent.SET
  def _setLastDragDropEvent(
      self,
      value: QGraphicsSceneDragDropEvent,
  ) -> None:
    """
    Writes Qt's data member 'QGraphicsSceneDragDropEvent *
    QGraphicsViewPrivate::lastDragDropEvent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsSceneDragDropEvent
    if not isinstance(value, (QGraphicsSceneDragDropEvent, NoneType)):
      raise TypeException(
          'lastDragDropEvent', value, QGraphicsSceneDragDropEvent, NoneType)
    #  writes the data member QGraphicsSceneDragDropEvent *
    #      QGraphicsViewPrivate::lastDragDropEvent
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate17lastDragDropEvent',
        self._addressOf(value),
    )

  @dirtyRegion.SET
  def _setDirtyRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QGraphicsViewPrivate::dirtyRegion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('dirtyRegion', value, QRegion)
    #  writes the data member QRegion QGraphicsViewPrivate::dirtyRegion
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate11dirtyRegion',
        self._valueOf(value),
    )

  @dirtyBoundingRect.SET
  def _setDirtyBoundingRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QGraphicsViewPrivate::dirtyBoundingRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('dirtyBoundingRect', value, QRect)
    #  writes the data member QRect QGraphicsViewPrivate::dirtyBoundingRect
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate17dirtyBoundingRect',
        self._valueOf(value),
    )

  @updateSceneSlotReimplementedChecked.SET
  def _setUpdateSceneSlotReimplementedChecked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphicsViewPrivate::updateSceneSlotReimplementedChecked'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updateSceneSlotReimplementedChecked', value, bool)
    #  writes the data member bool
    #      QGraphicsViewPrivate::updateSceneSlotReimplementedChecked
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate35updateSceneSlotReimplementedChe'
        'cked',
        value,
    )

  @exposedRegion.SET
  def _setExposedRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QGraphicsViewPrivate::exposedRegion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('exposedRegion', value, QRegion)
    #  writes the data member QRegion QGraphicsViewPrivate::exposedRegion
    self.uglySide.call(
        'ritual_set_20QGraphicsViewPrivate13exposedRegion',
        self._valueOf(value),
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  def setUpdateClip(self, item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::setUpdateClip(QGraphicsItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#setUpdateClip

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsViewPrivate::setUpdateClip(QGraphicsItem *a0)
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate13setUpdateClipEP13QGraphicsItem',
        self._addressOf(item, 'QGraphicsItem'),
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
    'QGraphicsViewPrivate::QGraphicsViewPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#QGraphicsViewPrivate
    """
    #  QGraphicsViewPrivate::QGraphicsViewPrivate()
    self._noteCreation(QGraphicsViewPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QGraphicsViewPrivateC1Ev',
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

  def q_func(self) -> Optional[QGraphicsView]:
    """
    Calls Qt's 'QGraphicsView *QGraphicsViewPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsviewprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsView *QGraphicsViewPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QGraphicsViewPrivate6q_funcEv')
    return QGraphicsView._cuteAt(address)

  def recalculateContentSize(self) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::recalculateContentSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#recalculateContentSize
    """
    #  void QGraphicsViewPrivate::recalculateContentSize()
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate22recalculateContentSizeEv',
    )

  @overload(QGraphicsView.ViewportAnchor)
  def centerView(self, anchor: QGraphicsView.ViewportAnchor) -> None:
    """
    Calls Qt's 'void
    QGraphicsViewPrivate::centerView(QGraphicsView::ViewportAnchor anchor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#centerView

    Parameters
    ----------

    anchor : QGraphicsView.ViewportAnchor
      Passed on as its number.
    """
    #  void QGraphicsViewPrivate::centerView(QGraphicsView::ViewportAnchor
    #      anchor)
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate10centerViewEN13QGraphicsView14View'
        'portAnchorE',
        anchor.value,
    )

  def updateLastCenterPoint(self) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::updateLastCenterPoint()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#updateLastCenterPoint
    """
    #  void QGraphicsViewPrivate::updateLastCenterPoint()
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate21updateLastCenterPointEv',
    )

  def updateScroll(self) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::updateScroll()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#updateScroll
    """
    #  void QGraphicsViewPrivate::updateScroll()
    self.uglySide.call('ritual_ZN20QGraphicsViewPrivate12updateScrollEv')

  def replayLastMouseEvent(self) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::replayLastMouseEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#replayLastMouseEvent
    """
    #  void QGraphicsViewPrivate::replayLastMouseEvent()
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate20replayLastMouseEventEv',
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def storeMouseEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::storeMouseEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#storeMouseEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsViewPrivate::storeMouseEvent(QMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate15storeMouseEventEP11QMouseEvent',
        self._addressOf(event),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseMoveEventHandler(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::mouseMoveEventHandler(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#mouseMoveEventHandler

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsViewPrivate::mouseMoveEventHandler(QMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate21mouseMoveEventHandlerEP11QMouseEv'
        'ent',
        self._addressOf(event),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def updateRubberBand(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::updateRubberBand(const QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#updateRubberBand

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsViewPrivate::updateRubberBand(const QMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate16updateRubberBandEPK11QMouseEvent',
        self._addressOf(event),
    )

  def clearRubberBand(self) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::clearRubberBand()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#clearRubberBand
    """
    #  void QGraphicsViewPrivate::clearRubberBand()
    self.uglySide.call('ritual_ZN20QGraphicsViewPrivate15clearRubberBandEv')

  @overload(int)
  def allocStyleOptionsArray(
      self,
      numItems: int,
  ) -> Optional[QStyleOptionGraphicsItem]:
    """
    Calls Qt's 'QStyleOptionGraphicsItem
    *QGraphicsViewPrivate::allocStyleOptionsArray(int numItems)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#allocStyleOptionsArray

    Parameters
    ----------

    numItems : int
      Passed on as it is.

    Returns
    -------

    Optional[QStyleOptionGraphicsItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStyleOptionGraphicsItem
    #      *QGraphicsViewPrivate::allocStyleOptionsArray(int numItems)
    address = self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate22allocStyleOptionsArrayEi',
        numItems,
    )
    from . import QStyleOptionGraphicsItem
    return QStyleOptionGraphicsItem._cuteAt(address)

  @overload(QStyleOptionGraphicsItem)
  @overload(NoneType)
  def freeStyleOptionsArray(
      self,
      array: Optional[QStyleOptionGraphicsItem],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsViewPrivate::freeStyleOptionsArray(QStyleOptionGraphicsItem
    *array)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#freeStyleOptionsArray

    Parameters
    ----------

    array : Optional[QStyleOptionGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsViewPrivate::freeStyleOptionsArray(
    #      QStyleOptionGraphicsItem *array)
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate21freeStyleOptionsArrayEP24QStyleOp'
        'tionGraphicsItem',
        self._addressOf(array),
    )

  @overload(QCursor)
  def _q_setViewportCursor(self, cursor: QCursor) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::_q_setViewportCursor(const QCursor
    &cursor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#_q_setViewportCursor

    Parameters
    ----------

    cursor : QCursor
      Passed on as a value: Qt reads the C++ QCursor, which stays Python's
      own.
    """
    #  void QGraphicsViewPrivate::_q_setViewportCursor(const QCursor &cursor)
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate20_q_setViewportCursorERK7QCursor',
        self._valueOf(cursor),
    )

  def _q_unsetViewportCursor(self) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::_q_unsetViewportCursor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#_q_unsetViewportCursor
    """
    #  void QGraphicsViewPrivate::_q_unsetViewportCursor()
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate22_q_unsetViewportCursorEv',
    )

  @overload(QGraphicsSceneDragDropEvent)
  @overload(NoneType)
  def storeDragDropEvent(
      self,
      event: Optional[QGraphicsSceneDragDropEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::storeDragDropEvent(const
    QGraphicsSceneDragDropEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#storeDragDropEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneDragDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsViewPrivate::storeDragDropEvent(const
    #      QGraphicsSceneDragDropEvent *event)
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate18storeDragDropEventEPK27QGraphicsS'
        'ceneDragDropEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneDragDropEvent, QDropEvent)
  @overload(QGraphicsSceneDragDropEvent, NoneType)
  @overload(NoneType, QDropEvent)
  @overload(NoneType, NoneType)
  def populateSceneDragDropEvent(
      self,
      dest: Optional[QGraphicsSceneDragDropEvent],
      source: Optional[QDropEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::populateSceneDragDropEvent(
    QGraphicsSceneDragDropEvent *dest, QDropEvent *source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html

    Parameters
    ----------

    dest : Optional[QGraphicsSceneDragDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    source : Optional[QDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsViewPrivate::populateSceneDragDropEvent(
    #      QGraphicsSceneDragDropEvent *dest, QDropEvent *source)
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate26populateSceneDragDropEventEP27QGr'
        'aphicsSceneDragDropEventP10QDropEvent',
        self._addressOf(dest), self._addressOf(source),
    )

  def processPendingUpdates(self) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::processPendingUpdates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#processPendingUpdates
    """
    #  void QGraphicsViewPrivate::processPendingUpdates()
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate21processPendingUpdatesEv',
    )

  def updateAll(self) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::updateAll()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#updateAll
    """
    #  void QGraphicsViewPrivate::updateAll()
    self.uglySide.call('ritual_ZN20QGraphicsViewPrivate9updateAllEv')

  def dispatchPendingUpdateRequests(self) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::dispatchPendingUpdateRequests()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html
    """
    #  void QGraphicsViewPrivate::dispatchPendingUpdateRequests()
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate29dispatchPendingUpdateRequestsEv',
    )

  @overload(QRectF)
  def updateRectF(self, rect: QRectF) -> bool:
    """
    Calls Qt's 'bool QGraphicsViewPrivate::updateRectF(const QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#updateRectF

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool QGraphicsViewPrivate::updateRectF(const QRectF &rect)
    return self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate11updateRectFERK6QRectF',
        self._valueOf(rect),
    )

  @overload(QRect)
  def updateRect(self, rect: QRect) -> bool:
    """
    Calls Qt's 'bool QGraphicsViewPrivate::updateRect(const QRect &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#updateRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  bool QGraphicsViewPrivate::updateRect(const QRect &rect)
    return self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate10updateRectERK5QRect',
        self._valueOf(rect),
    )

  @overload(QRectF, QTransform)
  def updateRegion(self, rect: QRectF, xform: QTransform) -> bool:
    """
    Calls Qt's 'bool QGraphicsViewPrivate::updateRegion(const QRectF &rect,
    const QTransform &xform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html#updateRegion

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    xform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  bool QGraphicsViewPrivate::updateRegion(const QRectF &rect, const
    #      QTransform &xform)
    return self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate12updateRegionERK6QRectFRK10QTransf'
        'orm',
        self._valueOf(rect), self._valueOf(xform),
    )

  def updateInputMethodSensitivity(self) -> None:
    """
    Calls Qt's 'void QGraphicsViewPrivate::updateInputMethodSensitivity()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsviewprivate.html
    """
    #  void QGraphicsViewPrivate::updateInputMethodSensitivity()
    self.uglySide.call(
        'ritual_ZN20QGraphicsViewPrivate28updateInputMethodSensitivityEv',
    )
