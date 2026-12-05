"""
QGraphicsScenePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsscene_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsScenePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QList, QMap, QMultiMap, QObjectPrivate, QSet
from . import QGraphicsScene

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QPoint, QPointF, QRectF
  from ..QtGui import QFont, QPainter, QPalette, QRegion, QTouchEvent
  from ..QtGui import QTransform
  from . import QGesture, QGraphicsItem, QGraphicsSceneDragDropEvent
  from . import QGraphicsSceneMouseEvent, QGraphicsView
  from . import QStyleOptionGraphicsItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QFont = WAIT['QFont']
  QGesture = WAIT['QGesture']
  QGraphicsItem = WAIT['QGraphicsItem']
  QGraphicsSceneDragDropEvent = WAIT['QGraphicsSceneDragDropEvent']
  QGraphicsSceneMouseEvent = WAIT['QGraphicsSceneMouseEvent']
  QGraphicsView = WAIT['QGraphicsView']
  QPainter = WAIT['QPainter']
  QPalette = WAIT['QPalette']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QRegion = WAIT['QRegion']
  QStyleOptionGraphicsItem = WAIT['QStyleOptionGraphicsItem']
  QTouchEvent = WAIT['QTouchEvent']
  QTransform = WAIT['QTransform']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsScenePrivate(QObjectPrivate):
  """
  The cute side of Qt's QGraphicsScenePrivate: a plain Python object standing
  in front of one C++ QGraphicsScenePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QGraphicsScenePrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsScenePrivate that has a ritual and that
  Python can call so far, 43 names in all: 'q_func', 'get', '_q_emitUpdated',
  'registerTopLevelItem', 'unregisterTopLevelItem', '_q_polishItems',
  '_q_processDirtyItems', 'setScenePosItemEnabled', 'registerScenePosItem',
  'unregisterScenePosItem', '_q_updateScenePosDescendants',
  'clearMouseGrabber', 'enableMouseTrackingOnViews', 'itemsAtPosition',
  'storeMouseButtonsForMouseGrabber', 'addView', 'removeView',
  'installSceneEventFilter', 'removeSceneEventFilter',
  'filterDescendantEvent', 'filterEvent', 'itemAcceptsHoverEvents_helper',
  'cloneDragDropEvent', 'drawItemHelper', 'drawItems',
  'drawSubtreeRecursive', 'draw', 'markDirty', 'processDirtyItemsRecursive',
  'resetDirtyItem', 'ensureSortedTopLevelItems',
  'ensureSequentialTopLevelSiblingIndexes', 'setFont_helper', 'resolveFont',
  'updateFont', 'setPalette_helper', 'resolvePalette', 'updatePalette',
  'updateTouchPointsForItem', 'findClosestTouchPointId',
  'enableTouchEventsOnViews', 'gestureTargetsAtHotSpots',
  'updateInputMethodSensitivityInViews'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QGraphicsScenePrivate that
  Python can read are attributes, 67 in all: 'changedSignalIndex',
  'processDirtyItemsIndex', 'polishItemsIndex', 'indexMethod', 'index',
  'lastItemCount', 'sceneRect', 'hasSceneRect',
  'dirtyGrowingItemsBoundingRect', 'updateAll', 'calledEmitUpdated',
  'processDirtyItemsEmitted', 'needSortTopLevelItems',
  'holesInTopLevelSiblingIndex', 'topLevelSequentialOrdering',
  'scenePosDescendantsUpdatePending', 'stickyFocus', 'hasFocus',
  'lastMouseGrabberItemHasImplicitMouseGrab', 'allItemsIgnoreHoverEvents',
  'allItemsUseDefaultCursor', 'painterStateProtection', 'sortCacheEnabled',
  'allItemsIgnoreTouchEvents', 'focusOnTouch', 'padding',
  'minimumRenderSize', 'growingItemsBoundingRect', 'selectionArea',
  'selectionChanging', 'selectedItems', 'unpolishedItems', 'topLevelItems',
  'movingItemsInitialPositions', 'scenePosItems', 'backgroundBrush',
  'foregroundBrush', 'rectAdjust', 'focusItem', 'lastFocusItem',
  'passiveFocusItem', 'tabFocusFirst', 'activePanel', 'lastActivePanel',
  'activationRefCount', 'childExplicitActivation', 'popupWidgets',
  'lastMouseGrabberItem', 'mouseGrabberItems', 'keyboardGrabberItems',
  'dragDropItem', 'enterWidget', 'lastDropAction', 'cachedItemsUnderMouse',
  'hoverItems', 'lastSceneMousePos', 'views', 'sceneEventFilters', 'style',
  'font', 'palette', 'styleOptionTmp', 'sceneCurrentTouchPoints',
  'itemForTouchPointId', 'cachedTargetItems', 'gestureTargets',
  'modalPanels'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsScene *QGraphicsScenePrivate::q_func() const': takes
    in Python what 'QGraphicsScene *QGraphicsScenePrivate::q_func()' takes.

  What has no ritual
  ------------------

  28 of the 73 functions Qt declares: 22 leans on 'QGraphicsScenePrivate; 2
  cannot be called and cannot be called through the meta-object and cannot be
  copied; 2 leans on 'QGestureManager; 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'vtable for QGraphicsSceneBspTreeIndex', which Qt's source does not mark
  for use from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QGraphicsScenePrivate is created at the first use, not by
    'QGraphicsScenePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsScenePrivate.
  - Each name of Qt's QGraphicsScenePrivate that has no cute function yet,
    '_q_updateLater', 'addPopup', 'cancelGesturesForChildren',
    'clearKeyboardGrabber', 'dispatchHoverEvent', 'enterModal',
    'gestureEventHandler', 'grabGesture', 'grabKeyboard', 'grabMouse',
    'init', 'leaveModal', 'leaveScene', 'mousePressEventHandler',
    'removeItemHelper', 'removePopup', 'sendDragDropEvent', 'sendEvent',
    'sendHoverEvent', 'sendMouseEvent', 'sendTouchBeginEvent',
    'setActivePanelHelper', 'setFocusItemHelper', 'touchEventHandler',
    'ungrabGesture', 'ungrabKeyboard', 'ungrabMouse', 'windowForItem', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QGraphicsScenePrivate, each a class in here
  #  as in C++.

  class UpdatedRectsCmp(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGraphicsScenePrivate::UpdatedRectsCmp: a plain
    Python object standing in front of one C++
    QGraphicsScenePrivate::UpdatedRectsCmp.

    C++ hands a QGraphicsScenePrivate::UpdatedRectsCmp around as a copy, so
    every C++ QGraphicsScenePrivate::UpdatedRectsCmp behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QGraphicsScenePrivate::UpdatedRectsCmp that has a
    ritual and that Python can call so far, 1 name in all: '__call__'. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGraphicsScenePrivate::UpdatedRectsCmp::~UpdatedRectsCmp()': the
      destructor: Python removes its C++
      QGraphicsScenePrivate::UpdatedRectsCmp by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QGraphicsScenePrivate::UpdatedRectsCmp is created at the first
      use, not by 'QGraphicsScenePrivate::UpdatedRectsCmp(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGraphicsScenePrivate::UpdatedRectsCmp back gives a
      copy the ritual made for Python, in a new cute
      QGraphicsScenePrivate::UpdatedRectsCmp.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRectF = WAIT['QRectF']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGraphicsScenePrivate::UpdatedRectsCmp'

    #  Qt's '~QGraphicsScenePrivate::UpdatedRectsCmp()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QGraphicsScenePrivate::UpdatedRectsCmp behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QGraphicsScenePrivate15UpdatedRectsCmpD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UpdatedRectsCmp:
      """
      Gives a new QGraphicsScenePrivate::UpdatedRectsCmp made by Qt's copy
      constructor: a C++ QGraphicsScenePrivate::UpdatedRectsCmp of its own,
      which Python owns, holding what this one holds.
      """
      return QGraphicsScenePrivate.UpdatedRectsCmp(self)

    def __deepcopy__(self, memo: dict) -> UpdatedRectsCmp:
      """As '__copy__': C++ copies a QGraphicsScenePrivate::UpdatedRectsCmp whole."""
      return QGraphicsScenePrivate.UpdatedRectsCmp(self)

    @overload(QRectF, QRectF)
    def __call__(self, a: QRectF, b: QRectF) -> bool:
      """
      Calls Qt's 'bool
      QGraphicsScenePrivate::UpdatedRectsCmp::operator()(const QRectF &a,
      const QRectF &b) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicssceneprivate-updatedrectscmp.html

      Parameters
      ----------

      a : QRectF
        Passed on as a value: Qt reads the C++ QRectF, which stays Python's
        own.

      b : QRectF
        Passed on as a value: Qt reads the C++ QRectF, which stays Python's
        own.
      """
      #  bool QGraphicsScenePrivate::UpdatedRectsCmp::operator()(const QRectF
      #      &a, const QRectF &b) const
      return self.uglySide.call(
          'ritual_ZNK21QGraphicsScenePrivate15UpdatedRectsCmpclERK6QRectFS3'
          '_',
          self._valueOf(a), self._valueOf(b),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsScenePrivate::UpdatedRectsCmp::UpdatedRectsCmp()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicssceneprivate-updatedrectscmp.html
      """
      #  QGraphicsScenePrivate::UpdatedRectsCmp::UpdatedRectsCmp()
      self._noteCreation(
          QGraphicsScenePrivate.UpdatedRectsCmp, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN21QGraphicsScenePrivate15UpdatedRectsCmpC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGraphicsScenePrivate.UpdatedRectsCmp) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsScenePrivate::UpdatedRectsCmp::UpdatedRectsCmp(const
      QGraphicsScenePrivate::UpdatedRectsCmp &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicssceneprivate-updatedrectscmp.html

      Parameters
      ----------

      other : QGraphicsScenePrivate.UpdatedRectsCmp
        Passed on as a value: Qt reads the C++
        QGraphicsScenePrivate::UpdatedRectsCmp, which stays Python's own.
      """
      #  QGraphicsScenePrivate::UpdatedRectsCmp::UpdatedRectsCmp(const
      #      QGraphicsScenePrivate::UpdatedRectsCmp &other)
      self._noteCreation(
          QGraphicsScenePrivate.UpdatedRectsCmp, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN21QGraphicsScenePrivate15UpdatedRectsCmpC1ERKS0_',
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
  @overload(QGraphicsScene)
  @overload(NoneType)
  def get(q: Optional[QGraphicsScene]) -> Optional[QGraphicsScenePrivate]:
    """
    Calls Qt's 'QGraphicsScenePrivate
    *QGraphicsScenePrivate::get(QGraphicsScene *q)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicssceneprivate.html#get

    Parameters
    ----------

    q : Optional[QGraphicsScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGraphicsScenePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsScenePrivate *QGraphicsScenePrivate::get(QGraphicsScene *q)
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN21QGraphicsScenePrivate3getEP14QGraphicsScene',
        CuteMixin._addressOf(q),
    )
    return QGraphicsScenePrivate._cuteAt(address)

  @staticmethod
  @overload(QGraphicsItem, QTouchEvent)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QTouchEvent)
  @overload(NoneType, NoneType)
  def updateTouchPointsForItem(
      item: Optional[QGraphicsItem],
      touchEvent: Optional[QTouchEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::updateTouchPointsForItem(QGraphicsItem *item,
    QTouchEvent *touchEvent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    touchEvent : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::updateTouchPointsForItem(QGraphicsItem
    #      *item, QTouchEvent *touchEvent)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN21QGraphicsScenePrivate24updateTouchPointsForItemEP13QGra'
        'phicsItemP11QTouchEvent',
        CuteMixin._addressOf(item, 'QGraphicsItem'),
        CuteMixin._addressOf(touchEvent),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsScenePrivate'

  #  A C++ QGraphicsScenePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsScenePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsScenePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  changedSignalIndex = Field()
  processDirtyItemsIndex = Field()
  polishItemsIndex = Field()
  indexMethod = Field()
  index = Field()
  lastItemCount = Field()
  sceneRect = Field()
  hasSceneRect = Field()
  dirtyGrowingItemsBoundingRect = Field()
  updateAll = Field()
  calledEmitUpdated = Field()
  processDirtyItemsEmitted = Field()
  needSortTopLevelItems = Field()
  holesInTopLevelSiblingIndex = Field()
  topLevelSequentialOrdering = Field()
  scenePosDescendantsUpdatePending = Field()
  stickyFocus = Field()
  hasFocus = Field()
  lastMouseGrabberItemHasImplicitMouseGrab = Field()
  allItemsIgnoreHoverEvents = Field()
  allItemsUseDefaultCursor = Field()
  painterStateProtection = Field()
  sortCacheEnabled = Field()
  allItemsIgnoreTouchEvents = Field()
  focusOnTouch = Field()
  padding = Field()
  minimumRenderSize = Field()
  growingItemsBoundingRect = Field()
  selectionArea = Field()
  selectionChanging = Field()
  selectedItems = Field()
  unpolishedItems = Field()
  topLevelItems = Field()
  movingItemsInitialPositions = Field()
  scenePosItems = Field()
  backgroundBrush = Field()
  foregroundBrush = Field()
  rectAdjust = Field()
  focusItem = Field()
  lastFocusItem = Field()
  passiveFocusItem = Field()
  tabFocusFirst = Field()
  activePanel = Field()
  lastActivePanel = Field()
  activationRefCount = Field()
  childExplicitActivation = Field()
  popupWidgets = Field()
  lastMouseGrabberItem = Field()
  mouseGrabberItems = Field()
  keyboardGrabberItems = Field()
  dragDropItem = Field()
  enterWidget = Field()
  lastDropAction = Field()
  cachedItemsUnderMouse = Field()
  hoverItems = Field()
  lastSceneMousePos = Field()
  views = Field()
  sceneEventFilters = Field()
  style = Field()
  font = Field()
  palette = Field()
  styleOptionTmp = Field()
  sceneCurrentTouchPoints = Field()
  itemForTouchPointId = Field()
  cachedTargetItems = Field()
  gestureTargets = Field()
  modalPanels = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @changedSignalIndex.GET
  def _getChangedSignalIndex(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsScenePrivate::changedSignalIndex'.
    """
    #  reads the data member int QGraphicsScenePrivate::changedSignalIndex
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate18changedSignalIndex',
    )

  @processDirtyItemsIndex.GET
  def _getProcessDirtyItemsIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QGraphicsScenePrivate::processDirtyItemsIndex'.
    """
    #  reads the data member int
    #      QGraphicsScenePrivate::processDirtyItemsIndex
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate22processDirtyItemsIndex',
    )

  @polishItemsIndex.GET
  def _getPolishItemsIndex(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsScenePrivate::polishItemsIndex'.
    """
    #  reads the data member int QGraphicsScenePrivate::polishItemsIndex
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate16polishItemsIndex',
    )

  @indexMethod.GET
  def _getIndexMethod(self) -> QGraphicsScene.ItemIndexMethod:
    """
    Reads Qt's data member 'QGraphicsScene::ItemIndexMethod
    QGraphicsScenePrivate::indexMethod'.
    """
    #  reads the data member QGraphicsScene::ItemIndexMethod
    #      QGraphicsScenePrivate::indexMethod
    return QGraphicsScene.ItemIndexMethod(self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate11indexMethod',
    ))

  @index.GET
  def _getIndex(self) -> Optional[QGraphicsSceneIndex]:
    """
    Reads Qt's data member 'QGraphicsSceneIndex *
    QGraphicsScenePrivate::index'.
    """
    #  reads the data member QGraphicsSceneIndex *
    #      QGraphicsScenePrivate::index
    address = self.uglySide.call('ritual_get_21QGraphicsScenePrivate5index')
    from . import QGraphicsSceneIndex
    return QGraphicsSceneIndex._cuteAt(address)

  @lastItemCount.GET
  def _getLastItemCount(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsScenePrivate::lastItemCount'.
    """
    #  reads the data member int QGraphicsScenePrivate::lastItemCount
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate13lastItemCount',
    )

  @sceneRect.GET
  def _getSceneRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGraphicsScenePrivate::sceneRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsScenePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QGraphicsScenePrivate::sceneRect
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate9sceneRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @hasSceneRect.GET
  def _getHasSceneRect(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsScenePrivate::hasSceneRect'.
    """
    #  reads the data member quint32 QGraphicsScenePrivate::hasSceneRect
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate12hasSceneRect',
    )

  @dirtyGrowingItemsBoundingRect.GET
  def _getDirtyGrowingItemsBoundingRect(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::dirtyGrowingItemsBoundingRect'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::dirtyGrowingItemsBoundingRect
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate29dirtyGrowingItemsBoundingRect',
    )

  @updateAll.GET
  def _getUpdateAll(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsScenePrivate::updateAll'.
    """
    #  reads the data member quint32 QGraphicsScenePrivate::updateAll
    return self.uglySide.call('ritual_get_21QGraphicsScenePrivate9updateAll')

  @calledEmitUpdated.GET
  def _getCalledEmitUpdated(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::calledEmitUpdated'.
    """
    #  reads the data member quint32 QGraphicsScenePrivate::calledEmitUpdated
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate17calledEmitUpdated',
    )

  @processDirtyItemsEmitted.GET
  def _getProcessDirtyItemsEmitted(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::processDirtyItemsEmitted'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::processDirtyItemsEmitted
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate24processDirtyItemsEmitted',
    )

  @needSortTopLevelItems.GET
  def _getNeedSortTopLevelItems(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::needSortTopLevelItems'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::needSortTopLevelItems
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate21needSortTopLevelItems',
    )

  @holesInTopLevelSiblingIndex.GET
  def _getHolesInTopLevelSiblingIndex(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::holesInTopLevelSiblingIndex'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::holesInTopLevelSiblingIndex
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate27holesInTopLevelSiblingIndex',
    )

  @topLevelSequentialOrdering.GET
  def _getTopLevelSequentialOrdering(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::topLevelSequentialOrdering'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::topLevelSequentialOrdering
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate26topLevelSequentialOrdering',
    )

  @scenePosDescendantsUpdatePending.GET
  def _getScenePosDescendantsUpdatePending(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::scenePosDescendantsUpdatePending'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::scenePosDescendantsUpdatePending
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate32scenePosDescendantsUpdatePendi'
        'ng',
    )

  @stickyFocus.GET
  def _getStickyFocus(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsScenePrivate::stickyFocus'.
    """
    #  reads the data member quint32 QGraphicsScenePrivate::stickyFocus
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate11stickyFocus',
    )

  @hasFocus.GET
  def _getHasFocus(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsScenePrivate::hasFocus'.
    """
    #  reads the data member quint32 QGraphicsScenePrivate::hasFocus
    return self.uglySide.call('ritual_get_21QGraphicsScenePrivate8hasFocus')

  @lastMouseGrabberItemHasImplicitMouseGrab.GET
  def _getLastMouseGrabberItemHasImplicitMouseGrab(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::lastMouseGrabberItemHasImplicitMouseGrab'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::lastMouseGrabberItemHasImplicitMouseGrab
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate40lastMouseGrabberItemHasImplici'
        'tMouseGrab',
    )

  @allItemsIgnoreHoverEvents.GET
  def _getAllItemsIgnoreHoverEvents(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::allItemsIgnoreHoverEvents'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::allItemsIgnoreHoverEvents
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate25allItemsIgnoreHoverEvents',
    )

  @allItemsUseDefaultCursor.GET
  def _getAllItemsUseDefaultCursor(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::allItemsUseDefaultCursor'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::allItemsUseDefaultCursor
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate24allItemsUseDefaultCursor',
    )

  @painterStateProtection.GET
  def _getPainterStateProtection(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::painterStateProtection'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::painterStateProtection
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate22painterStateProtection',
    )

  @sortCacheEnabled.GET
  def _getSortCacheEnabled(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsScenePrivate::sortCacheEnabled'.
    """
    #  reads the data member quint32 QGraphicsScenePrivate::sortCacheEnabled
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate16sortCacheEnabled',
    )

  @allItemsIgnoreTouchEvents.GET
  def _getAllItemsIgnoreTouchEvents(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsScenePrivate::allItemsIgnoreTouchEvents'.
    """
    #  reads the data member quint32
    #      QGraphicsScenePrivate::allItemsIgnoreTouchEvents
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate25allItemsIgnoreTouchEvents',
    )

  @focusOnTouch.GET
  def _getFocusOnTouch(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsScenePrivate::focusOnTouch'.
    """
    #  reads the data member quint32 QGraphicsScenePrivate::focusOnTouch
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate12focusOnTouch',
    )

  @padding.GET
  def _getPadding(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsScenePrivate::padding'.
    """
    #  reads the data member quint32 QGraphicsScenePrivate::padding
    return self.uglySide.call('ritual_get_21QGraphicsScenePrivate7padding')

  @minimumRenderSize.GET
  def _getMinimumRenderSize(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsScenePrivate::minimumRenderSize'.
    """
    #  reads the data member qreal QGraphicsScenePrivate::minimumRenderSize
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate17minimumRenderSize',
    )

  @growingItemsBoundingRect.GET
  def _getGrowingItemsBoundingRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QGraphicsScenePrivate::growingItemsBoundingRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF
    #      QGraphicsScenePrivate::growingItemsBoundingRect
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate24growingItemsBoundingRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @selectionArea.GET
  def _getSelectionArea(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath
    QGraphicsScenePrivate::selectionArea' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath
    #      QGraphicsScenePrivate::selectionArea
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate13selectionArea',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @selectionChanging.GET
  def _getSelectionChanging(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsScenePrivate::selectionChanging'.
    """
    #  reads the data member int QGraphicsScenePrivate::selectionChanging
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate17selectionChanging',
    )

  @selectedItems.GET
  def _getSelectedItems(self) -> QSet[QGraphicsItem]:
    """
    Reads Qt's data member 'QSet<QGraphicsItem *>
    QGraphicsScenePrivate::selectedItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QGraphicsItem *>
    #      QGraphicsScenePrivate::selectedItems
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate13selectedItems',
    )
    from . import QGraphicsItem
    return QSet[QGraphicsItem]._cuteInside(address, self)

  @unpolishedItems.GET
  def _getUnpolishedItems(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::unpolishedItems' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::unpolishedItems
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate15unpolishedItems',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteInside(address, self)

  @topLevelItems.GET
  def _getTopLevelItems(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::topLevelItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::topLevelItems
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate13topLevelItems',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteInside(address, self)

  @movingItemsInitialPositions.GET
  def _getMovingItemsInitialPositions(self) -> QHash[QGraphicsItem, QPointF]:
    """
    Reads Qt's data member 'QHash<QGraphicsItem *, QPointF>
    QGraphicsScenePrivate::movingItemsInitialPositions' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QGraphicsItem *, QPointF>
    #      QGraphicsScenePrivate::movingItemsInitialPositions
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate27movingItemsInitialPositions',
    )
    from ..QtCore import QPointF
    return QHash[QGraphicsItem, QPointF]._cuteInside(address, self)

  @scenePosItems.GET
  def _getScenePosItems(self) -> QSet[QGraphicsItem]:
    """
    Reads Qt's data member 'QSet<QGraphicsItem *>
    QGraphicsScenePrivate::scenePosItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QGraphicsItem *>
    #      QGraphicsScenePrivate::scenePosItems
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate13scenePosItems',
    )
    from . import QGraphicsItem
    return QSet[QGraphicsItem]._cuteInside(address, self)

  @backgroundBrush.GET
  def _getBackgroundBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QGraphicsScenePrivate::backgroundBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsScenePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QGraphicsScenePrivate::backgroundBrush
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate15backgroundBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @foregroundBrush.GET
  def _getForegroundBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QGraphicsScenePrivate::foregroundBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsScenePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QGraphicsScenePrivate::foregroundBrush
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate15foregroundBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @rectAdjust.GET
  def _getRectAdjust(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsScenePrivate::rectAdjust'.
    """
    #  reads the data member quint32 QGraphicsScenePrivate::rectAdjust
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate10rectAdjust',
    )

  @focusItem.GET
  def _getFocusItem(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::focusItem'.
    """
    #  reads the data member QGraphicsItem * QGraphicsScenePrivate::focusItem
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate9focusItem',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  @lastFocusItem.GET
  def _getLastFocusItem(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::lastFocusItem'.
    """
    #  reads the data member QGraphicsItem *
    #      QGraphicsScenePrivate::lastFocusItem
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate13lastFocusItem',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  @passiveFocusItem.GET
  def _getPassiveFocusItem(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::passiveFocusItem'.
    """
    #  reads the data member QGraphicsItem *
    #      QGraphicsScenePrivate::passiveFocusItem
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate16passiveFocusItem',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  @tabFocusFirst.GET
  def _getTabFocusFirst(self) -> Optional[QGraphicsWidget]:
    """
    Reads Qt's data member 'QGraphicsWidget *
    QGraphicsScenePrivate::tabFocusFirst'.
    """
    #  reads the data member QGraphicsWidget *
    #      QGraphicsScenePrivate::tabFocusFirst
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate13tabFocusFirst',
    )
    from . import QGraphicsWidget
    return QGraphicsWidget._cuteAt(address)

  @activePanel.GET
  def _getActivePanel(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::activePanel'.
    """
    #  reads the data member QGraphicsItem *
    #      QGraphicsScenePrivate::activePanel
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate11activePanel',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  @lastActivePanel.GET
  def _getLastActivePanel(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::lastActivePanel'.
    """
    #  reads the data member QGraphicsItem *
    #      QGraphicsScenePrivate::lastActivePanel
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate15lastActivePanel',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  @activationRefCount.GET
  def _getActivationRefCount(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsScenePrivate::activationRefCount'.
    """
    #  reads the data member int QGraphicsScenePrivate::activationRefCount
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate18activationRefCount',
    )

  @childExplicitActivation.GET
  def _getChildExplicitActivation(self) -> int:
    """
    Reads Qt's data member 'int
    QGraphicsScenePrivate::childExplicitActivation'.
    """
    #  reads the data member int
    #      QGraphicsScenePrivate::childExplicitActivation
    return self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate23childExplicitActivation',
    )

  @popupWidgets.GET
  def _getPopupWidgets(self) -> QList[QGraphicsWidget]:
    """
    Reads Qt's data member 'QList<QGraphicsWidget *>
    QGraphicsScenePrivate::popupWidgets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsWidget *>
    #      QGraphicsScenePrivate::popupWidgets
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate12popupWidgets',
    )
    from . import QGraphicsWidget
    return QList[QGraphicsWidget]._cuteInside(address, self)

  @lastMouseGrabberItem.GET
  def _getLastMouseGrabberItem(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::lastMouseGrabberItem'.
    """
    #  reads the data member QGraphicsItem *
    #      QGraphicsScenePrivate::lastMouseGrabberItem
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate20lastMouseGrabberItem',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  @mouseGrabberItems.GET
  def _getMouseGrabberItems(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::mouseGrabberItems' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::mouseGrabberItems
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate17mouseGrabberItems',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteInside(address, self)

  @keyboardGrabberItems.GET
  def _getKeyboardGrabberItems(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::keyboardGrabberItems' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::keyboardGrabberItems
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate20keyboardGrabberItems',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteInside(address, self)

  @dragDropItem.GET
  def _getDragDropItem(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::dragDropItem'.
    """
    #  reads the data member QGraphicsItem *
    #      QGraphicsScenePrivate::dragDropItem
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate12dragDropItem',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  @enterWidget.GET
  def _getEnterWidget(self) -> Optional[QGraphicsWidget]:
    """
    Reads Qt's data member 'QGraphicsWidget *
    QGraphicsScenePrivate::enterWidget'.
    """
    #  reads the data member QGraphicsWidget *
    #      QGraphicsScenePrivate::enterWidget
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate11enterWidget',
    )
    from . import QGraphicsWidget
    return QGraphicsWidget._cuteAt(address)

  @lastDropAction.GET
  def _getLastDropAction(self) -> Qt.DropAction:
    """
    Reads Qt's data member 'Qt::DropAction
    QGraphicsScenePrivate::lastDropAction'.
    """
    #  reads the data member Qt::DropAction
    #      QGraphicsScenePrivate::lastDropAction
    return Qt.DropAction(self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate14lastDropAction',
    ))

  @cachedItemsUnderMouse.GET
  def _getCachedItemsUnderMouse(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::cachedItemsUnderMouse' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::cachedItemsUnderMouse
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate21cachedItemsUnderMouse',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteInside(address, self)

  @hoverItems.GET
  def _getHoverItems(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::hoverItems' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::hoverItems
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate10hoverItems',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteInside(address, self)

  @lastSceneMousePos.GET
  def _getLastSceneMousePos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QGraphicsScenePrivate::lastSceneMousePos'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsScenePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QGraphicsScenePrivate::lastSceneMousePos
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate17lastSceneMousePos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @views.GET
  def _getViews(self) -> QList[QGraphicsView]:
    """
    Reads Qt's data member 'QList<QGraphicsView *>
    QGraphicsScenePrivate::views' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsView *>
    #      QGraphicsScenePrivate::views
    address = self.uglySide.call('ritual_get_21QGraphicsScenePrivate5views')
    from . import QGraphicsView
    return QList[QGraphicsView]._cuteInside(address, self)

  @sceneEventFilters.GET
  def _getSceneEventFilters(self) -> QMultiMap[QGraphicsItem, QGraphicsItem]:
    """
    Reads Qt's data member 'QMultiMap<QGraphicsItem *, QGraphicsItem *>
    QGraphicsScenePrivate::sceneEventFilters' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMultiMap<QGraphicsItem *, QGraphicsItem *>
    #      QGraphicsScenePrivate::sceneEventFilters
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate17sceneEventFilters',
    )
    from . import QGraphicsItem
    return QMultiMap[QGraphicsItem, QGraphicsItem]._cuteInside(address, self)

  @style.GET
  def _getStyle(self) -> Optional[QStyle]:
    """
    Reads Qt's data member 'QStyle * QGraphicsScenePrivate::style'.
    """
    #  reads the data member QStyle * QGraphicsScenePrivate::style
    address = self.uglySide.call('ritual_get_21QGraphicsScenePrivate5style')
    from . import QStyle
    return QStyle._cuteAt(address)

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QGraphicsScenePrivate::font' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QGraphicsScenePrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QFont QGraphicsScenePrivate::font
    address = self.uglySide.call('ritual_get_21QGraphicsScenePrivate4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @palette.GET
  def _getPalette(self) -> QPalette:
    """
    Reads Qt's data member 'QPalette QGraphicsScenePrivate::palette' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsScenePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPalette QGraphicsScenePrivate::palette
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate7palette',
    )
    from ..QtGui import QPalette
    return QPalette._cuteInside(address, self)

  @styleOptionTmp.GET
  def _getStyleOptionTmp(self) -> QStyleOptionGraphicsItem:
    """
    Reads Qt's data member 'QStyleOptionGraphicsItem
    QGraphicsScenePrivate::styleOptionTmp' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QStyleOptionGraphicsItem
    #      QGraphicsScenePrivate::styleOptionTmp
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate14styleOptionTmp',
    )
    from . import QStyleOptionGraphicsItem
    return QStyleOptionGraphicsItem._cuteInside(address, self)

  @sceneCurrentTouchPoints.GET
  def _getSceneCurrentTouchPoints(self) -> QMap[int, QEventPoint]:
    """
    Reads Qt's data member 'QMap<int, QEventPoint>
    QGraphicsScenePrivate::sceneCurrentTouchPoints' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<int, QEventPoint>
    #      QGraphicsScenePrivate::sceneCurrentTouchPoints
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate23sceneCurrentTouchPoints',
    )
    from ..QtGui import QEventPoint
    return QMap[int, QEventPoint]._cuteInside(address, self)

  @itemForTouchPointId.GET
  def _getItemForTouchPointId(self) -> QMap[int, QGraphicsItem]:
    """
    Reads Qt's data member 'QMap<int, QGraphicsItem *>
    QGraphicsScenePrivate::itemForTouchPointId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<int, QGraphicsItem *>
    #      QGraphicsScenePrivate::itemForTouchPointId
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate19itemForTouchPointId',
    )
    from . import QGraphicsItem
    return QMap[int, QGraphicsItem]._cuteInside(address, self)

  @cachedTargetItems.GET
  def _getCachedTargetItems(self) -> QList[QGraphicsObject]:
    """
    Reads Qt's data member 'QList<QGraphicsObject *>
    QGraphicsScenePrivate::cachedTargetItems' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsObject *>
    #      QGraphicsScenePrivate::cachedTargetItems
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate17cachedTargetItems',
    )
    from . import QGraphicsObject
    return QList[QGraphicsObject]._cuteInside(address, self)

  @gestureTargets.GET
  def _getGestureTargets(self) -> QHash[QGesture, QGraphicsObject]:
    """
    Reads Qt's data member 'QHash<QGesture *, QGraphicsObject *>
    QGraphicsScenePrivate::gestureTargets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QGesture *, QGraphicsObject *>
    #      QGraphicsScenePrivate::gestureTargets
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate14gestureTargets',
    )
    from . import QGraphicsObject
    return QHash[QGesture, QGraphicsObject]._cuteInside(address, self)

  @modalPanels.GET
  def _getModalPanels(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::modalPanels' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphicsScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::modalPanels
    address = self.uglySide.call(
        'ritual_get_21QGraphicsScenePrivate11modalPanels',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteInside(address, self)

  @overload(QPoint, QPointF, QWidget)
  @overload(QPoint, QPointF, NoneType)
  def itemsAtPosition(
      self,
      screenPos: QPoint,
      scenePos: QPointF,
      widget: Optional[QWidget],
  ) -> QList[QGraphicsItem]:
    """
    Calls Qt's 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::itemsAtPosition(const QPoint &screenPos, const
    QPointF &scenePos, QWidget *widget) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#itemsAtPosition

    Parameters
    ----------

    screenPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QGraphicsItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphicsItem *> QGraphicsScenePrivate::itemsAtPosition(const
    #      QPoint &screenPos, const QPointF &scenePos, QWidget *widget) const
    address = self.uglySide.call(
        'ritual_ZNK21QGraphicsScenePrivate15itemsAtPositionERK6QPointRK7QPo'
        'intFP7QWidget',
        self._valueOf(screenPos), self._valueOf(scenePos, 'QPointF'),
        self._addressOf(widget),
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteOwning(address)

  @overload(QGraphicsItem)
  @overload(NoneType)
  def itemAcceptsHoverEvents_helper(
      self,
      item: Optional[QGraphicsItem],
  ) -> bool:
    """
    Calls Qt's 'bool
    QGraphicsScenePrivate::itemAcceptsHoverEvents_helper(const QGraphicsItem
    *item) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsScenePrivate::itemAcceptsHoverEvents_helper(const
    #      QGraphicsItem *item) const
    return self.uglySide.call(
        'ritual_ZNK21QGraphicsScenePrivate29itemAcceptsHoverEvents_helperEP'
        'K13QGraphicsItem',
        self._addressOf(item, 'QGraphicsItem'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @changedSignalIndex.SET
  def _setChangedSignalIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsScenePrivate::changedSignalIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('changedSignalIndex', value, int)
    #  writes the data member int QGraphicsScenePrivate::changedSignalIndex
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate18changedSignalIndex', value,
    )

  @processDirtyItemsIndex.SET
  def _setProcessDirtyItemsIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGraphicsScenePrivate::processDirtyItemsIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('processDirtyItemsIndex', value, int)
    #  writes the data member int
    #      QGraphicsScenePrivate::processDirtyItemsIndex
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate22processDirtyItemsIndex', value,
    )

  @polishItemsIndex.SET
  def _setPolishItemsIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsScenePrivate::polishItemsIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('polishItemsIndex', value, int)
    #  writes the data member int QGraphicsScenePrivate::polishItemsIndex
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate16polishItemsIndex', value,
    )

  @indexMethod.SET
  def _setIndexMethod(self, value: QGraphicsScene.ItemIndexMethod) -> None:
    """
    Writes Qt's data member 'QGraphicsScene::ItemIndexMethod
    QGraphicsScenePrivate::indexMethod'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QGraphicsScene.ItemIndexMethod):
      raise TypeException(
          'indexMethod', value, QGraphicsScene.ItemIndexMethod)
    #  writes the data member QGraphicsScene::ItemIndexMethod
    #      QGraphicsScenePrivate::indexMethod
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate11indexMethod', value.value,
    )

  @index.SET
  def _setIndex(self, value: QGraphicsSceneIndex) -> None:
    """
    Writes Qt's data member 'QGraphicsSceneIndex *
    QGraphicsScenePrivate::index'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsSceneIndex
    if not isinstance(value, (QGraphicsSceneIndex, NoneType)):
      raise TypeException('index', value, QGraphicsSceneIndex, NoneType)
    #  writes the data member QGraphicsSceneIndex *
    #      QGraphicsScenePrivate::index
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate5index', self._addressOf(value),
    )

  @lastItemCount.SET
  def _setLastItemCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsScenePrivate::lastItemCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastItemCount', value, int)
    #  writes the data member int QGraphicsScenePrivate::lastItemCount
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate13lastItemCount', value,
    )

  @sceneRect.SET
  def _setSceneRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGraphicsScenePrivate::sceneRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('sceneRect', value, QRectF)
    #  writes the data member QRectF QGraphicsScenePrivate::sceneRect
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate9sceneRect', self._valueOf(value),
    )

  @hasSceneRect.SET
  def _setHasSceneRect(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsScenePrivate::hasSceneRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasSceneRect', value, int)
    #  writes the data member quint32 QGraphicsScenePrivate::hasSceneRect
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate12hasSceneRect', value,
    )

  @dirtyGrowingItemsBoundingRect.SET
  def _setDirtyGrowingItemsBoundingRect(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::dirtyGrowingItemsBoundingRect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dirtyGrowingItemsBoundingRect', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::dirtyGrowingItemsBoundingRect
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate29dirtyGrowingItemsBoundingRect',
        value,
    )

  @updateAll.SET
  def _setUpdateAll(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsScenePrivate::updateAll'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updateAll', value, int)
    #  writes the data member quint32 QGraphicsScenePrivate::updateAll
    self.uglySide.call('ritual_set_21QGraphicsScenePrivate9updateAll', value)

  @calledEmitUpdated.SET
  def _setCalledEmitUpdated(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::calledEmitUpdated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('calledEmitUpdated', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::calledEmitUpdated
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate17calledEmitUpdated', value,
    )

  @processDirtyItemsEmitted.SET
  def _setProcessDirtyItemsEmitted(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::processDirtyItemsEmitted'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('processDirtyItemsEmitted', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::processDirtyItemsEmitted
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate24processDirtyItemsEmitted',
        value,
    )

  @needSortTopLevelItems.SET
  def _setNeedSortTopLevelItems(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::needSortTopLevelItems'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('needSortTopLevelItems', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::needSortTopLevelItems
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate21needSortTopLevelItems', value,
    )

  @holesInTopLevelSiblingIndex.SET
  def _setHolesInTopLevelSiblingIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::holesInTopLevelSiblingIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('holesInTopLevelSiblingIndex', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::holesInTopLevelSiblingIndex
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate27holesInTopLevelSiblingIndex',
        value,
    )

  @topLevelSequentialOrdering.SET
  def _setTopLevelSequentialOrdering(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::topLevelSequentialOrdering'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('topLevelSequentialOrdering', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::topLevelSequentialOrdering
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate26topLevelSequentialOrdering',
        value,
    )

  @scenePosDescendantsUpdatePending.SET
  def _setScenePosDescendantsUpdatePending(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::scenePosDescendantsUpdatePending'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('scenePosDescendantsUpdatePending', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::scenePosDescendantsUpdatePending
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate32scenePosDescendantsUpdatePendi'
        'ng',
        value,
    )

  @stickyFocus.SET
  def _setStickyFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsScenePrivate::stickyFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stickyFocus', value, int)
    #  writes the data member quint32 QGraphicsScenePrivate::stickyFocus
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate11stickyFocus', value,
    )

  @hasFocus.SET
  def _setHasFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsScenePrivate::hasFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasFocus', value, int)
    #  writes the data member quint32 QGraphicsScenePrivate::hasFocus
    self.uglySide.call('ritual_set_21QGraphicsScenePrivate8hasFocus', value)

  @lastMouseGrabberItemHasImplicitMouseGrab.SET
  def _setLastMouseGrabberItemHasImplicitMouseGrab(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::lastMouseGrabberItemHasImplicitMouseGrab'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException(
          'lastMouseGrabberItemHasImplicitMouseGrab', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::lastMouseGrabberItemHasImplicitMouseGrab
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate40lastMouseGrabberItemHasImplici'
        'tMouseGrab',
        value,
    )

  @allItemsIgnoreHoverEvents.SET
  def _setAllItemsIgnoreHoverEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::allItemsIgnoreHoverEvents'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('allItemsIgnoreHoverEvents', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::allItemsIgnoreHoverEvents
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate25allItemsIgnoreHoverEvents',
        value,
    )

  @allItemsUseDefaultCursor.SET
  def _setAllItemsUseDefaultCursor(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::allItemsUseDefaultCursor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('allItemsUseDefaultCursor', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::allItemsUseDefaultCursor
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate24allItemsUseDefaultCursor',
        value,
    )

  @painterStateProtection.SET
  def _setPainterStateProtection(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::painterStateProtection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('painterStateProtection', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::painterStateProtection
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate22painterStateProtection', value,
    )

  @sortCacheEnabled.SET
  def _setSortCacheEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::sortCacheEnabled'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sortCacheEnabled', value, int)
    #  writes the data member quint32 QGraphicsScenePrivate::sortCacheEnabled
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate16sortCacheEnabled', value,
    )

  @allItemsIgnoreTouchEvents.SET
  def _setAllItemsIgnoreTouchEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsScenePrivate::allItemsIgnoreTouchEvents'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('allItemsIgnoreTouchEvents', value, int)
    #  writes the data member quint32
    #      QGraphicsScenePrivate::allItemsIgnoreTouchEvents
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate25allItemsIgnoreTouchEvents',
        value,
    )

  @focusOnTouch.SET
  def _setFocusOnTouch(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsScenePrivate::focusOnTouch'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('focusOnTouch', value, int)
    #  writes the data member quint32 QGraphicsScenePrivate::focusOnTouch
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate12focusOnTouch', value,
    )

  @padding.SET
  def _setPadding(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsScenePrivate::padding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('padding', value, int)
    #  writes the data member quint32 QGraphicsScenePrivate::padding
    self.uglySide.call('ritual_set_21QGraphicsScenePrivate7padding', value)

  @minimumRenderSize.SET
  def _setMinimumRenderSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsScenePrivate::minimumRenderSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minimumRenderSize', value, int, float)
    #  writes the data member qreal QGraphicsScenePrivate::minimumRenderSize
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate17minimumRenderSize', value,
    )

  @growingItemsBoundingRect.SET
  def _setGrowingItemsBoundingRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QGraphicsScenePrivate::growingItemsBoundingRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('growingItemsBoundingRect', value, QRectF)
    #  writes the data member QRectF
    #      QGraphicsScenePrivate::growingItemsBoundingRect
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate24growingItemsBoundingRect',
        self._valueOf(value),
    )

  @selectionArea.SET
  def _setSelectionArea(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath
    QGraphicsScenePrivate::selectionArea'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('selectionArea', value, QPainterPath)
    #  writes the data member QPainterPath
    #      QGraphicsScenePrivate::selectionArea
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate13selectionArea',
        self._valueOf(value),
    )

  @selectionChanging.SET
  def _setSelectionChanging(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsScenePrivate::selectionChanging'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('selectionChanging', value, int)
    #  writes the data member int QGraphicsScenePrivate::selectionChanging
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate17selectionChanging', value,
    )

  @selectedItems.SET
  def _setSelectedItems(self, value: QSet[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QSet<QGraphicsItem *>
    QGraphicsScenePrivate::selectedItems'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QSet[QGraphicsItem](value)
    if not isinstance(value, QSet[QGraphicsItem]):
      raise TypeException('selectedItems', value, QSet[QGraphicsItem])
    #  writes the data member QSet<QGraphicsItem *>
    #      QGraphicsScenePrivate::selectedItems
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate13selectedItems',
        self._valueOf(value),
    )

  @unpolishedItems.SET
  def _setUnpolishedItems(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::unpolishedItems'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException('unpolishedItems', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::unpolishedItems
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate15unpolishedItems',
        self._valueOf(value),
    )

  @topLevelItems.SET
  def _setTopLevelItems(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::topLevelItems'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException('topLevelItems', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::topLevelItems
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate13topLevelItems',
        self._valueOf(value),
    )

  @movingItemsInitialPositions.SET
  def _setMovingItemsInitialPositions(
      self,
      value: QHash[QGraphicsItem, QPointF],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QGraphicsItem *, QPointF>
    QGraphicsScenePrivate::movingItemsInitialPositions'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QHash[QGraphicsItem, QPointF](value)
    if not isinstance(value, QHash[QGraphicsItem, QPointF]):
      raise TypeException(
          'movingItemsInitialPositions', value, QHash[QGraphicsItem, QPointF])
    #  writes the data member QHash<QGraphicsItem *, QPointF>
    #      QGraphicsScenePrivate::movingItemsInitialPositions
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate27movingItemsInitialPositions',
        self._valueOf(value),
    )

  @scenePosItems.SET
  def _setScenePosItems(self, value: QSet[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QSet<QGraphicsItem *>
    QGraphicsScenePrivate::scenePosItems'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QSet[QGraphicsItem](value)
    if not isinstance(value, QSet[QGraphicsItem]):
      raise TypeException('scenePosItems', value, QSet[QGraphicsItem])
    #  writes the data member QSet<QGraphicsItem *>
    #      QGraphicsScenePrivate::scenePosItems
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate13scenePosItems',
        self._valueOf(value),
    )

  @backgroundBrush.SET
  def _setBackgroundBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QGraphicsScenePrivate::backgroundBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('backgroundBrush', value, QBrush)
    #  writes the data member QBrush QGraphicsScenePrivate::backgroundBrush
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate15backgroundBrush',
        self._valueOf(value),
    )

  @foregroundBrush.SET
  def _setForegroundBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QGraphicsScenePrivate::foregroundBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('foregroundBrush', value, QBrush)
    #  writes the data member QBrush QGraphicsScenePrivate::foregroundBrush
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate15foregroundBrush',
        self._valueOf(value),
    )

  @rectAdjust.SET
  def _setRectAdjust(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsScenePrivate::rectAdjust'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rectAdjust', value, int)
    #  writes the data member quint32 QGraphicsScenePrivate::rectAdjust
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate10rectAdjust', value,
    )

  @focusItem.SET
  def _setFocusItem(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::focusItem'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('focusItem', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsScenePrivate::focusItem
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate9focusItem',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @lastFocusItem.SET
  def _setLastFocusItem(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::lastFocusItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('lastFocusItem', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsScenePrivate::lastFocusItem
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate13lastFocusItem',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @passiveFocusItem.SET
  def _setPassiveFocusItem(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::passiveFocusItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('passiveFocusItem', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsScenePrivate::passiveFocusItem
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate16passiveFocusItem',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @tabFocusFirst.SET
  def _setTabFocusFirst(self, value: QGraphicsWidget) -> None:
    """
    Writes Qt's data member 'QGraphicsWidget *
    QGraphicsScenePrivate::tabFocusFirst'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsWidget
    if not isinstance(value, (QGraphicsWidget, NoneType)):
      raise TypeException('tabFocusFirst', value, QGraphicsWidget, NoneType)
    #  writes the data member QGraphicsWidget *
    #      QGraphicsScenePrivate::tabFocusFirst
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate13tabFocusFirst',
        self._addressOf(value),
    )

  @activePanel.SET
  def _setActivePanel(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::activePanel'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('activePanel', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsScenePrivate::activePanel
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate11activePanel',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @lastActivePanel.SET
  def _setLastActivePanel(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::lastActivePanel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('lastActivePanel', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsScenePrivate::lastActivePanel
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate15lastActivePanel',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @activationRefCount.SET
  def _setActivationRefCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsScenePrivate::activationRefCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('activationRefCount', value, int)
    #  writes the data member int QGraphicsScenePrivate::activationRefCount
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate18activationRefCount', value,
    )

  @childExplicitActivation.SET
  def _setChildExplicitActivation(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGraphicsScenePrivate::childExplicitActivation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('childExplicitActivation', value, int)
    #  writes the data member int
    #      QGraphicsScenePrivate::childExplicitActivation
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate23childExplicitActivation', value,
    )

  @popupWidgets.SET
  def _setPopupWidgets(self, value: QList[QGraphicsWidget]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsWidget *>
    QGraphicsScenePrivate::popupWidgets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsWidget
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsWidget](value)
    if not isinstance(value, QList[QGraphicsWidget]):
      raise TypeException('popupWidgets', value, QList[QGraphicsWidget])
    #  writes the data member QList<QGraphicsWidget *>
    #      QGraphicsScenePrivate::popupWidgets
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate12popupWidgets',
        self._valueOf(value),
    )

  @lastMouseGrabberItem.SET
  def _setLastMouseGrabberItem(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::lastMouseGrabberItem'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException(
          'lastMouseGrabberItem', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsScenePrivate::lastMouseGrabberItem
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate20lastMouseGrabberItem',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @mouseGrabberItems.SET
  def _setMouseGrabberItems(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::mouseGrabberItems'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException('mouseGrabberItems', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::mouseGrabberItems
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate17mouseGrabberItems',
        self._valueOf(value),
    )

  @keyboardGrabberItems.SET
  def _setKeyboardGrabberItems(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::keyboardGrabberItems'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException(
          'keyboardGrabberItems', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::keyboardGrabberItems
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate20keyboardGrabberItems',
        self._valueOf(value),
    )

  @dragDropItem.SET
  def _setDragDropItem(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsScenePrivate::dragDropItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('dragDropItem', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsScenePrivate::dragDropItem
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate12dragDropItem',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @enterWidget.SET
  def _setEnterWidget(self, value: QGraphicsWidget) -> None:
    """
    Writes Qt's data member 'QGraphicsWidget *
    QGraphicsScenePrivate::enterWidget'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsWidget
    if not isinstance(value, (QGraphicsWidget, NoneType)):
      raise TypeException('enterWidget', value, QGraphicsWidget, NoneType)
    #  writes the data member QGraphicsWidget *
    #      QGraphicsScenePrivate::enterWidget
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate11enterWidget',
        self._addressOf(value),
    )

  @lastDropAction.SET
  def _setLastDropAction(self, value: Qt.DropAction) -> None:
    """
    Writes Qt's data member 'Qt::DropAction
    QGraphicsScenePrivate::lastDropAction'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropAction):
      raise TypeException('lastDropAction', value, Qt.DropAction)
    #  writes the data member Qt::DropAction
    #      QGraphicsScenePrivate::lastDropAction
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate14lastDropAction', value.value,
    )

  @cachedItemsUnderMouse.SET
  def _setCachedItemsUnderMouse(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::cachedItemsUnderMouse'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException(
          'cachedItemsUnderMouse', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::cachedItemsUnderMouse
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate21cachedItemsUnderMouse',
        self._valueOf(value),
    )

  @hoverItems.SET
  def _setHoverItems(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::hoverItems'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException('hoverItems', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::hoverItems
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate10hoverItems',
        self._valueOf(value),
    )

  @lastSceneMousePos.SET
  def _setLastSceneMousePos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QGraphicsScenePrivate::lastSceneMousePos'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastSceneMousePos', value, QPointF)
    #  writes the data member QPointF
    #      QGraphicsScenePrivate::lastSceneMousePos
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate17lastSceneMousePos',
        self._valueOf(value, 'QPointF'),
    )

  @views.SET
  def _setViews(self, value: QList[QGraphicsView]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsView *>
    QGraphicsScenePrivate::views'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsView
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsView](value)
    if not isinstance(value, QList[QGraphicsView]):
      raise TypeException('views', value, QList[QGraphicsView])
    #  writes the data member QList<QGraphicsView *>
    #      QGraphicsScenePrivate::views
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate5views', self._valueOf(value),
    )

  @sceneEventFilters.SET
  def _setSceneEventFilters(
      self,
      value: QMultiMap[QGraphicsItem, QGraphicsItem],
  ) -> None:
    """
    Writes Qt's data member 'QMultiMap<QGraphicsItem *, QGraphicsItem *>
    QGraphicsScenePrivate::sceneEventFilters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QMultiMap[QGraphicsItem, QGraphicsItem](value)
    if not isinstance(value, QMultiMap[QGraphicsItem, QGraphicsItem]):
      raise TypeException(
          'sceneEventFilters', value, QMultiMap[QGraphicsItem, QGraphicsItem])
    #  writes the data member QMultiMap<QGraphicsItem *, QGraphicsItem *>
    #      QGraphicsScenePrivate::sceneEventFilters
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate17sceneEventFilters',
        self._valueOf(value),
    )

  @style.SET
  def _setStyle(self, value: QStyle) -> None:
    """
    Writes Qt's data member 'QStyle * QGraphicsScenePrivate::style'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QStyle
    if not isinstance(value, (QStyle, NoneType)):
      raise TypeException('style', value, QStyle, NoneType)
    #  writes the data member QStyle * QGraphicsScenePrivate::style
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate5style', self._addressOf(value),
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QGraphicsScenePrivate::font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QGraphicsScenePrivate::font
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate4font', self._valueOf(value),
    )

  @palette.SET
  def _setPalette(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette QGraphicsScenePrivate::palette'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPalette
    if not isinstance(value, QPalette):
      raise TypeException('palette', value, QPalette)
    #  writes the data member QPalette QGraphicsScenePrivate::palette
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate7palette', self._valueOf(value),
    )

  @styleOptionTmp.SET
  def _setStyleOptionTmp(self, value: QStyleOptionGraphicsItem) -> None:
    """
    Writes Qt's data member 'QStyleOptionGraphicsItem
    QGraphicsScenePrivate::styleOptionTmp'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QStyleOptionGraphicsItem
    if not isinstance(value, QStyleOptionGraphicsItem):
      raise TypeException('styleOptionTmp', value, QStyleOptionGraphicsItem)
    #  writes the data member QStyleOptionGraphicsItem
    #      QGraphicsScenePrivate::styleOptionTmp
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate14styleOptionTmp',
        self._valueOf(value),
    )

  @sceneCurrentTouchPoints.SET
  def _setSceneCurrentTouchPoints(
      self,
      value: QMap[int, QEventPoint],
  ) -> None:
    """
    Writes Qt's data member 'QMap<int, QEventPoint>
    QGraphicsScenePrivate::sceneCurrentTouchPoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QEventPoint
    if isinstance(value, (list, tuple)):
      value = QMap[int, QEventPoint](value)
    if not isinstance(value, QMap[int, QEventPoint]):
      raise TypeException(
          'sceneCurrentTouchPoints', value, QMap[int, QEventPoint])
    #  writes the data member QMap<int, QEventPoint>
    #      QGraphicsScenePrivate::sceneCurrentTouchPoints
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate23sceneCurrentTouchPoints',
        self._valueOf(value),
    )

  @itemForTouchPointId.SET
  def _setItemForTouchPointId(self, value: QMap[int, QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QMap<int, QGraphicsItem *>
    QGraphicsScenePrivate::itemForTouchPointId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QMap[int, QGraphicsItem](value)
    if not isinstance(value, QMap[int, QGraphicsItem]):
      raise TypeException(
          'itemForTouchPointId', value, QMap[int, QGraphicsItem])
    #  writes the data member QMap<int, QGraphicsItem *>
    #      QGraphicsScenePrivate::itemForTouchPointId
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate19itemForTouchPointId',
        self._valueOf(value),
    )

  @cachedTargetItems.SET
  def _setCachedTargetItems(self, value: QList[QGraphicsObject]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsObject *>
    QGraphicsScenePrivate::cachedTargetItems'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsObject
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsObject](value)
    if not isinstance(value, QList[QGraphicsObject]):
      raise TypeException('cachedTargetItems', value, QList[QGraphicsObject])
    #  writes the data member QList<QGraphicsObject *>
    #      QGraphicsScenePrivate::cachedTargetItems
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate17cachedTargetItems',
        self._valueOf(value),
    )

  @gestureTargets.SET
  def _setGestureTargets(
      self,
      value: QHash[QGesture, QGraphicsObject],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QGesture *, QGraphicsObject *>
    QGraphicsScenePrivate::gestureTargets'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsObject
    if isinstance(value, (list, tuple)):
      value = QHash[QGesture, QGraphicsObject](value)
    if not isinstance(value, QHash[QGesture, QGraphicsObject]):
      raise TypeException(
          'gestureTargets', value, QHash[QGesture, QGraphicsObject])
    #  writes the data member QHash<QGesture *, QGraphicsObject *>
    #      QGraphicsScenePrivate::gestureTargets
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate14gestureTargets',
        self._valueOf(value),
    )

  @modalPanels.SET
  def _setModalPanels(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsScenePrivate::modalPanels'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException('modalPanels', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsScenePrivate::modalPanels
    self.uglySide.call(
        'ritual_set_21QGraphicsScenePrivate11modalPanels',
        self._valueOf(value),
    )

  @overload(QGraphicsItem, bool)
  @overload(NoneType, bool)
  def setScenePosItemEnabled(
      self,
      item: Optional[QGraphicsItem],
      enabled: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::setScenePosItemEnabled(QGraphicsItem *item, bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#setScenePosItemEnabled

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    enabled : bool
      Passed on as it is.
    """
    #  void QGraphicsScenePrivate::setScenePosItemEnabled(QGraphicsItem
    #      *item, bool enabled)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate22setScenePosItemEnabledEP13QGraph'
        'icsItemb',
        self._addressOf(item, 'QGraphicsItem'), enabled,
    )

  @overload(QFont)
  def setFont_helper(self, font: QFont) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::setFont_helper(const QFont
    &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#setFont_helper

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QGraphicsScenePrivate::setFont_helper(const QFont &font)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate14setFont_helperERK5QFont',
        self._valueOf(font),
    )

  @overload(QPalette)
  def setPalette_helper(self, palette: QPalette) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::setPalette_helper(const QPalette
    &palette)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#setPalette_helper

    Parameters
    ----------

    palette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QGraphicsScenePrivate::setPalette_helper(const QPalette &palette)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate17setPalette_helperERK8QPalette',
        self._valueOf(palette),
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
    'QGraphicsScenePrivate::QGraphicsScenePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#QGraphicsScenePrivate
    """
    #  QGraphicsScenePrivate::QGraphicsScenePrivate()
    self._noteCreation(QGraphicsScenePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QGraphicsScenePrivateC1Ev',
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

  def q_func(self) -> Optional[QGraphicsScene]:
    """
    Calls Qt's 'QGraphicsScene *QGraphicsScenePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicssceneprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsScene]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsScene *QGraphicsScenePrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QGraphicsScenePrivate6q_funcEv')
    return QGraphicsScene._cuteAt(address)

  def _q_emitUpdated(self) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::_q_emitUpdated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#_q_emitUpdated
    """
    #  void QGraphicsScenePrivate::_q_emitUpdated()
    self.uglySide.call('ritual_ZN21QGraphicsScenePrivate14_q_emitUpdatedEv')

  @overload(QGraphicsItem)
  @overload(NoneType)
  def registerTopLevelItem(self, item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::registerTopLevelItem(QGraphicsItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#registerTopLevelItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::registerTopLevelItem(QGraphicsItem *item)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate20registerTopLevelItemEP13QGraphic'
        'sItem',
        self._addressOf(item, 'QGraphicsItem'),
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  def unregisterTopLevelItem(self, item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::unregisterTopLevelItem(QGraphicsItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#unregisterTopLevelItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::unregisterTopLevelItem(QGraphicsItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate22unregisterTopLevelItemEP13QGraph'
        'icsItem',
        self._addressOf(item, 'QGraphicsItem'),
    )

  def _q_polishItems(self) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::_q_polishItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#_q_polishItems
    """
    #  void QGraphicsScenePrivate::_q_polishItems()
    self.uglySide.call('ritual_ZN21QGraphicsScenePrivate14_q_polishItemsEv')

  def _q_processDirtyItems(self) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::_q_processDirtyItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#_q_processDirtyItems
    """
    #  void QGraphicsScenePrivate::_q_processDirtyItems()
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate20_q_processDirtyItemsEv',
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  def registerScenePosItem(self, item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::registerScenePosItem(QGraphicsItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#registerScenePosItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::registerScenePosItem(QGraphicsItem *item)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate20registerScenePosItemEP13QGraphic'
        'sItem',
        self._addressOf(item, 'QGraphicsItem'),
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  def unregisterScenePosItem(self, item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::unregisterScenePosItem(QGraphicsItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#unregisterScenePosItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::unregisterScenePosItem(QGraphicsItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate22unregisterScenePosItemEP13QGraph'
        'icsItem',
        self._addressOf(item, 'QGraphicsItem'),
    )

  def _q_updateScenePosDescendants(self) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::_q_updateScenePosDescendants()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html
    """
    #  void QGraphicsScenePrivate::_q_updateScenePosDescendants()
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate28_q_updateScenePosDescendantsEv',
    )

  def clearMouseGrabber(self) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::clearMouseGrabber()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#clearMouseGrabber
    """
    #  void QGraphicsScenePrivate::clearMouseGrabber()
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate17clearMouseGrabberEv',
    )

  def enableMouseTrackingOnViews(self) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::enableMouseTrackingOnViews()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html
    """
    #  void QGraphicsScenePrivate::enableMouseTrackingOnViews()
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate26enableMouseTrackingOnViewsEv',
    )

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def storeMouseButtonsForMouseGrabber(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::storeMouseButtonsForMouseGrabber(
    QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::storeMouseButtonsForMouseGrabber(
    #      QGraphicsSceneMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate32storeMouseButtonsForMouseGrabber'
        'EP24QGraphicsSceneMouseEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsView)
  @overload(NoneType)
  def addView(self, view: Optional[QGraphicsView]) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::addView(QGraphicsView *view)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicssceneprivate.html#addView

    Parameters
    ----------

    view : Optional[QGraphicsView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::addView(QGraphicsView *view)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate7addViewEP13QGraphicsView',
        self._addressOf(view),
    )

  @overload(QGraphicsView)
  @overload(NoneType)
  def removeView(self, view: Optional[QGraphicsView]) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::removeView(QGraphicsView *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#removeView

    Parameters
    ----------

    view : Optional[QGraphicsView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::removeView(QGraphicsView *view)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate10removeViewEP13QGraphicsView',
        self._addressOf(view),
    )

  @overload(QGraphicsItem, QGraphicsItem)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def installSceneEventFilter(
      self,
      watched: Optional[QGraphicsItem],
      filter: Optional[QGraphicsItem],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::installSceneEventFilter(QGraphicsItem *watched,
    QGraphicsItem *filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#installSceneEventFilter

    Parameters
    ----------

    watched : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    filter : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::installSceneEventFilter(QGraphicsItem
    #      *watched, QGraphicsItem *filter)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate23installSceneEventFilterEP13QGrap'
        'hicsItemS1_',
        self._addressOf(watched, 'QGraphicsItem'), self._addressOf(filter,
        'QGraphicsItem'),
    )

  @overload(QGraphicsItem, QGraphicsItem)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def removeSceneEventFilter(
      self,
      watched: Optional[QGraphicsItem],
      filter: Optional[QGraphicsItem],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::removeSceneEventFilter(QGraphicsItem *watched,
    QGraphicsItem *filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#removeSceneEventFilter

    Parameters
    ----------

    watched : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    filter : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::removeSceneEventFilter(QGraphicsItem
    #      *watched, QGraphicsItem *filter)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate22removeSceneEventFilterEP13QGraph'
        'icsItemS1_',
        self._addressOf(watched, 'QGraphicsItem'), self._addressOf(filter,
        'QGraphicsItem'),
    )

  @overload(QGraphicsItem, QEvent)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def filterDescendantEvent(
      self,
      item: Optional[QGraphicsItem],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QGraphicsScenePrivate::filterDescendantEvent(QGraphicsItem *item, QEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#filterDescendantEvent

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsScenePrivate::filterDescendantEvent(QGraphicsItem *item,
    #      QEvent *event)
    return self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate21filterDescendantEventEP13QGraphi'
        'csItemP6QEvent',
        self._addressOf(item, 'QGraphicsItem'), self._addressOf(event),
    )

  @overload(QGraphicsItem, QEvent)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def filterEvent(
      self,
      item: Optional[QGraphicsItem],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QGraphicsScenePrivate::filterEvent(QGraphicsItem *item,
    QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#filterEvent

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsScenePrivate::filterEvent(QGraphicsItem *item, QEvent
    #      *event)
    return self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate11filterEventEP13QGraphicsItemP6QE'
        'vent',
        self._addressOf(item, 'QGraphicsItem'), self._addressOf(event),
    )

  @overload(QGraphicsSceneDragDropEvent, QGraphicsSceneDragDropEvent)
  @overload(QGraphicsSceneDragDropEvent, NoneType)
  @overload(NoneType, QGraphicsSceneDragDropEvent)
  @overload(NoneType, NoneType)
  def cloneDragDropEvent(
      self,
      dest: Optional[QGraphicsSceneDragDropEvent],
      source: Optional[QGraphicsSceneDragDropEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::cloneDragDropEvent(QGraphicsSceneDragDropEvent
    *dest, QGraphicsSceneDragDropEvent *source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#cloneDragDropEvent

    Parameters
    ----------

    dest : Optional[QGraphicsSceneDragDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    source : Optional[QGraphicsSceneDragDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::cloneDragDropEvent(
    #      QGraphicsSceneDragDropEvent *dest, QGraphicsSceneDragDropEvent
    #      *source)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate18cloneDragDropEventEP27QGraphicsS'
        'ceneDragDropEventS1_',
        self._addressOf(dest), self._addressOf(source),
    )

  @overload(QGraphicsItem, QPainter, QStyleOptionGraphicsItem, QWidget, bool)
  @overload(
      QGraphicsItem, QPainter, QStyleOptionGraphicsItem, NoneType, bool,
  )
  @overload(QGraphicsItem, QPainter, NoneType, QWidget, bool)
  @overload(QGraphicsItem, QPainter, NoneType, NoneType, bool)
  @overload(QGraphicsItem, NoneType, QStyleOptionGraphicsItem, QWidget, bool)
  @overload(
      QGraphicsItem, NoneType, QStyleOptionGraphicsItem, NoneType, bool,
  )
  @overload(QGraphicsItem, NoneType, NoneType, QWidget, bool)
  @overload(QGraphicsItem, NoneType, NoneType, NoneType, bool)
  @overload(NoneType, QPainter, QStyleOptionGraphicsItem, QWidget, bool)
  @overload(NoneType, QPainter, QStyleOptionGraphicsItem, NoneType, bool)
  @overload(NoneType, QPainter, NoneType, QWidget, bool)
  @overload(NoneType, QPainter, NoneType, NoneType, bool)
  @overload(NoneType, NoneType, QStyleOptionGraphicsItem, QWidget, bool)
  @overload(NoneType, NoneType, QStyleOptionGraphicsItem, NoneType, bool)
  @overload(NoneType, NoneType, NoneType, QWidget, bool)
  @overload(NoneType, NoneType, NoneType, NoneType, bool)
  def drawItemHelper(
      self,
      item: Optional[QGraphicsItem],
      painter: Optional[QPainter],
      option: Optional[QStyleOptionGraphicsItem],
      widget: Optional[QWidget],
      painterStateProtection: bool,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::drawItemHelper(QGraphicsItem
    *item, QPainter *painter, const QStyleOptionGraphicsItem *option, QWidget
    *widget, bool painterStateProtection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#drawItemHelper

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    option : Optional[QStyleOptionGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    painterStateProtection : bool
      Passed on as it is.
    """
    #  void QGraphicsScenePrivate::drawItemHelper(QGraphicsItem *item,
    #      QPainter *painter, const QStyleOptionGraphicsItem *option, QWidget
    #      *widget, bool painterStateProtection)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate14drawItemHelperEP13QGraphicsItemP'
        '8QPainterPK24QStyleOptionGraphicsItemP7QWidgetb',
        self._addressOf(item, 'QGraphicsItem'), self._addressOf(painter),
        self._addressOf(option), self._addressOf(widget),
        painterStateProtection,
    )

  @overload(QPainter, QTransform, QRegion, QWidget)
  @overload(QPainter, QTransform, QRegion, NoneType)
  @overload(QPainter, QTransform, NoneType, QWidget)
  @overload(QPainter, QTransform, NoneType, NoneType)
  @overload(QPainter, NoneType, QRegion, QWidget)
  @overload(QPainter, NoneType, QRegion, NoneType)
  @overload(QPainter, NoneType, NoneType, QWidget)
  @overload(QPainter, NoneType, NoneType, NoneType)
  @overload(NoneType, QTransform, QRegion, QWidget)
  @overload(NoneType, QTransform, QRegion, NoneType)
  @overload(NoneType, QTransform, NoneType, QWidget)
  @overload(NoneType, QTransform, NoneType, NoneType)
  @overload(NoneType, NoneType, QRegion, QWidget)
  @overload(NoneType, NoneType, QRegion, NoneType)
  @overload(NoneType, NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType, NoneType)
  def drawItems(
      self,
      painter: Optional[QPainter],
      viewTransform: Optional[QTransform],
      exposedRegion: Optional[QRegion],
      widget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::drawItems(QPainter *painter,
    const QTransform *const viewTransform, QRegion *exposedRegion, QWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#drawItems

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewTransform : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exposedRegion : Optional[QRegion]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScenePrivate::drawItems(QPainter *painter, const
    #      QTransform *const viewTransform, QRegion *exposedRegion, QWidget
    #      *widget)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate9drawItemsEP8QPainterPK10QTransfor'
        'mP7QRegionP7QWidget',
        self._addressOf(painter), self._addressOf(viewTransform),
        self._addressOf(exposedRegion), self._addressOf(widget),
    )

  @overload(QGraphicsItem, QPainter, QTransform, QRegion, QWidget)
  @overload(QGraphicsItem, QPainter, QTransform, QRegion, NoneType)
  @overload(QGraphicsItem, QPainter, QTransform, NoneType, QWidget)
  @overload(QGraphicsItem, QPainter, QTransform, NoneType, NoneType)
  @overload(QGraphicsItem, QPainter, NoneType, QRegion, QWidget)
  @overload(QGraphicsItem, QPainter, NoneType, QRegion, NoneType)
  @overload(QGraphicsItem, QPainter, NoneType, NoneType, QWidget)
  @overload(QGraphicsItem, QPainter, NoneType, NoneType, NoneType)
  @overload(QGraphicsItem, NoneType, QTransform, QRegion, QWidget)
  @overload(QGraphicsItem, NoneType, QTransform, QRegion, NoneType)
  @overload(QGraphicsItem, NoneType, QTransform, NoneType, QWidget)
  @overload(QGraphicsItem, NoneType, QTransform, NoneType, NoneType)
  @overload(QGraphicsItem, NoneType, NoneType, QRegion, QWidget)
  @overload(QGraphicsItem, NoneType, NoneType, QRegion, NoneType)
  @overload(QGraphicsItem, NoneType, NoneType, NoneType, QWidget)
  @overload(QGraphicsItem, NoneType, NoneType, NoneType, NoneType)
  @overload(NoneType, QPainter, QTransform, QRegion, QWidget)
  @overload(NoneType, QPainter, QTransform, QRegion, NoneType)
  @overload(NoneType, QPainter, QTransform, NoneType, QWidget)
  @overload(NoneType, QPainter, QTransform, NoneType, NoneType)
  @overload(NoneType, QPainter, NoneType, QRegion, QWidget)
  @overload(NoneType, QPainter, NoneType, QRegion, NoneType)
  @overload(NoneType, QPainter, NoneType, NoneType, QWidget)
  @overload(NoneType, QPainter, NoneType, NoneType, NoneType)
  @overload(NoneType, NoneType, QTransform, QRegion, QWidget)
  @overload(NoneType, NoneType, QTransform, QRegion, NoneType)
  @overload(NoneType, NoneType, QTransform, NoneType, QWidget)
  @overload(NoneType, NoneType, QTransform, NoneType, NoneType)
  @overload(NoneType, NoneType, NoneType, QRegion, QWidget)
  @overload(NoneType, NoneType, NoneType, QRegion, NoneType)
  @overload(NoneType, NoneType, NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType, NoneType, NoneType)
  @overload(QGraphicsItem, QPainter, QTransform, QRegion, QWidget, float)
  @overload(QGraphicsItem, QPainter, QTransform, QRegion, NoneType, float)
  @overload(QGraphicsItem, QPainter, QTransform, NoneType, QWidget, float)
  @overload(QGraphicsItem, QPainter, QTransform, NoneType, NoneType, float)
  @overload(QGraphicsItem, QPainter, NoneType, QRegion, QWidget, float)
  @overload(QGraphicsItem, QPainter, NoneType, QRegion, NoneType, float)
  @overload(QGraphicsItem, QPainter, NoneType, NoneType, QWidget, float)
  @overload(QGraphicsItem, QPainter, NoneType, NoneType, NoneType, float)
  @overload(QGraphicsItem, NoneType, QTransform, QRegion, QWidget, float)
  @overload(QGraphicsItem, NoneType, QTransform, QRegion, NoneType, float)
  @overload(QGraphicsItem, NoneType, QTransform, NoneType, QWidget, float)
  @overload(QGraphicsItem, NoneType, QTransform, NoneType, NoneType, float)
  @overload(QGraphicsItem, NoneType, NoneType, QRegion, QWidget, float)
  @overload(QGraphicsItem, NoneType, NoneType, QRegion, NoneType, float)
  @overload(QGraphicsItem, NoneType, NoneType, NoneType, QWidget, float)
  @overload(QGraphicsItem, NoneType, NoneType, NoneType, NoneType, float)
  @overload(NoneType, QPainter, QTransform, QRegion, QWidget, float)
  @overload(NoneType, QPainter, QTransform, QRegion, NoneType, float)
  @overload(NoneType, QPainter, QTransform, NoneType, QWidget, float)
  @overload(NoneType, QPainter, QTransform, NoneType, NoneType, float)
  @overload(NoneType, QPainter, NoneType, QRegion, QWidget, float)
  @overload(NoneType, QPainter, NoneType, QRegion, NoneType, float)
  @overload(NoneType, QPainter, NoneType, NoneType, QWidget, float)
  @overload(NoneType, QPainter, NoneType, NoneType, NoneType, float)
  @overload(NoneType, NoneType, QTransform, QRegion, QWidget, float)
  @overload(NoneType, NoneType, QTransform, QRegion, NoneType, float)
  @overload(NoneType, NoneType, QTransform, NoneType, QWidget, float)
  @overload(NoneType, NoneType, QTransform, NoneType, NoneType, float)
  @overload(NoneType, NoneType, NoneType, QRegion, QWidget, float)
  @overload(NoneType, NoneType, NoneType, QRegion, NoneType, float)
  @overload(NoneType, NoneType, NoneType, NoneType, QWidget, float)
  @overload(NoneType, NoneType, NoneType, NoneType, NoneType, float)
  @overload(
      QGraphicsItem, QPainter, QTransform, QRegion, QWidget, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, QRegion, QWidget, float, NoneType,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, QRegion, NoneType, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, QRegion, NoneType, float,
      NoneType,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, QWidget, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, QWidget, float,
      NoneType,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, NoneType, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, NoneType, float,
      NoneType,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QRegion, QWidget, float, QTransform,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QRegion, QWidget, float, NoneType,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QRegion, NoneType, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QRegion, NoneType, float, NoneType,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, QWidget, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, QWidget, float, NoneType,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, NoneType, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, NoneType, float, NoneType,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QRegion, QWidget, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QRegion, QWidget, float, NoneType,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QRegion, NoneType, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QRegion, NoneType, float,
      NoneType,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, QWidget, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, QWidget, float,
      NoneType,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, NoneType, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, NoneType, float,
      NoneType,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QRegion, QWidget, float, QTransform,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QRegion, QWidget, float, NoneType,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QRegion, NoneType, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QRegion, NoneType, float, NoneType,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, QWidget, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, QWidget, float, NoneType,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, NoneType, float,
      QTransform,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, NoneType, float, NoneType,
  )
  @overload(
      NoneType, QPainter, QTransform, QRegion, QWidget, float, QTransform,
  )
  @overload(
      NoneType, QPainter, QTransform, QRegion, QWidget, float, NoneType,
  )
  @overload(
      NoneType, QPainter, QTransform, QRegion, NoneType, float, QTransform,
  )
  @overload(
      NoneType, QPainter, QTransform, QRegion, NoneType, float, NoneType,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, QWidget, float, QTransform,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, QWidget, float, NoneType,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, NoneType, float, QTransform,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, NoneType, float, NoneType,
  )
  @overload(
      NoneType, QPainter, NoneType, QRegion, QWidget, float, QTransform,
  )
  @overload(NoneType, QPainter, NoneType, QRegion, QWidget, float, NoneType)
  @overload(
      NoneType, QPainter, NoneType, QRegion, NoneType, float, QTransform,
  )
  @overload(NoneType, QPainter, NoneType, QRegion, NoneType, float, NoneType)
  @overload(
      NoneType, QPainter, NoneType, NoneType, QWidget, float, QTransform,
  )
  @overload(NoneType, QPainter, NoneType, NoneType, QWidget, float, NoneType)
  @overload(
      NoneType, QPainter, NoneType, NoneType, NoneType, float, QTransform,
  )
  @overload(
      NoneType, QPainter, NoneType, NoneType, NoneType, float, NoneType,
  )
  @overload(
      NoneType, NoneType, QTransform, QRegion, QWidget, float, QTransform,
  )
  @overload(
      NoneType, NoneType, QTransform, QRegion, QWidget, float, NoneType,
  )
  @overload(
      NoneType, NoneType, QTransform, QRegion, NoneType, float, QTransform,
  )
  @overload(
      NoneType, NoneType, QTransform, QRegion, NoneType, float, NoneType,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, QWidget, float, QTransform,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, QWidget, float, NoneType,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, NoneType, float, QTransform,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, NoneType, float, NoneType,
  )
  @overload(
      NoneType, NoneType, NoneType, QRegion, QWidget, float, QTransform,
  )
  @overload(NoneType, NoneType, NoneType, QRegion, QWidget, float, NoneType)
  @overload(
      NoneType, NoneType, NoneType, QRegion, NoneType, float, QTransform,
  )
  @overload(NoneType, NoneType, NoneType, QRegion, NoneType, float, NoneType)
  @overload(
      NoneType, NoneType, NoneType, NoneType, QWidget, float, QTransform,
  )
  @overload(NoneType, NoneType, NoneType, NoneType, QWidget, float, NoneType)
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, float, QTransform,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, float, NoneType,
  )
  def drawSubtreeRecursive(
      self,
      item: Optional[QGraphicsItem],
      painter: Optional[QPainter],
      viewTransform: Optional[QTransform],
      exposedRegion: Optional[QRegion],
      widget: Optional[QWidget],
      parentOpacity: float = 1.0,
      effectTransform: Optional[QTransform] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::drawSubtreeRecursive(QGraphicsItem *item, QPainter
    *painter, const QTransform *const a2, QRegion *exposedRegion, QWidget
    *widget, qreal parentOpacity, const QTransform *const effectTransform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#drawSubtreeRecursive

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewTransform : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exposedRegion : Optional[QRegion]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentOpacity : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.

    effectTransform : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QGraphicsScenePrivate::drawSubtreeRecursive(QGraphicsItem *item,
    #      QPainter *painter, const QTransform *const a2, QRegion
    #      *exposedRegion, QWidget *widget, qreal parentOpacity, const
    #      QTransform *const effectTransform)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate20drawSubtreeRecursiveEP13QGraphic'
        'sItemP8QPainterPK10QTransformP7QRegionP7QWidgetdS6_',
        self._addressOf(item, 'QGraphicsItem'), self._addressOf(painter),
        self._addressOf(viewTransform), self._addressOf(exposedRegion),
        self._addressOf(widget), parentOpacity,
        self._addressOf(effectTransform),
    )

  @overload(
      QGraphicsItem, QPainter, QTransform, QTransform, QRegion, QWidget,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, QTransform, QRegion, QWidget,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, QTransform, QRegion, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, QTransform, QRegion, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, QTransform, NoneType, QWidget,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, QTransform, NoneType, QWidget,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, QTransform, NoneType, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, QTransform, NoneType, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, QRegion, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, QRegion, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, NoneType, QWidget,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, NoneType, QWidget,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, NoneType, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, QTransform, NoneType, NoneType, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QTransform, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QTransform, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QTransform, QRegion, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QTransform, QRegion, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QTransform, NoneType, QWidget,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QTransform, NoneType, QWidget,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QTransform, NoneType, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, QTransform, NoneType, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, QRegion, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, QRegion, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, NoneType, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, NoneType, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, NoneType, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, QPainter, NoneType, NoneType, NoneType, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QTransform, QRegion, QWidget,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QTransform, QRegion, QWidget,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QTransform, QRegion, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QTransform, QRegion, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QTransform, NoneType, QWidget,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QTransform, NoneType, QWidget,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QTransform, NoneType, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, QTransform, NoneType, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, QRegion, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, QRegion, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, NoneType, QWidget,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, NoneType, QWidget,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, NoneType, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, QTransform, NoneType, NoneType, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QTransform, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QTransform, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QTransform, QRegion, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QTransform, QRegion, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QTransform, NoneType, QWidget,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QTransform, NoneType, QWidget,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QTransform, NoneType, NoneType,
      float, QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, QTransform, NoneType, NoneType,
      float, NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, QRegion, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, QRegion, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, NoneType, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, NoneType, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, NoneType, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      QGraphicsItem, NoneType, NoneType, NoneType, NoneType, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, QTransform, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, QTransform, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, QTransform, QRegion, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, QTransform, QRegion, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, QTransform, NoneType, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, QTransform, NoneType, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, QTransform, NoneType, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, QTransform, NoneType, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, QRegion, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, QRegion, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, NoneType, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, NoneType, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, NoneType, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, QTransform, NoneType, NoneType, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, QTransform, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, QTransform, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, QTransform, QRegion, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, QTransform, QRegion, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, QTransform, NoneType, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, QTransform, NoneType, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, QTransform, NoneType, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, QTransform, NoneType, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, NoneType, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, NoneType, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, NoneType, QRegion, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, NoneType, QRegion, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, NoneType, NoneType, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, NoneType, NoneType, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, NoneType, NoneType, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, QPainter, NoneType, NoneType, NoneType, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, QTransform, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, QTransform, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, QTransform, QRegion, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, QTransform, QRegion, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, QTransform, NoneType, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, QTransform, NoneType, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, QTransform, NoneType, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, QTransform, NoneType, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, QRegion, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, QRegion, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, NoneType, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, NoneType, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, NoneType, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, QTransform, NoneType, NoneType, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, QTransform, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, QTransform, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, QTransform, QRegion, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, QTransform, QRegion, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, QTransform, NoneType, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, QTransform, NoneType, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, QTransform, NoneType, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, QTransform, NoneType, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QRegion, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QRegion, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QRegion, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, QRegion, NoneType, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, QWidget, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, QWidget, float,
      NoneType, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, NoneType, float,
      QTransform, bool, bool,
  )
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, NoneType, float,
      NoneType, bool, bool,
  )
  def draw(
      self,
      item: Optional[QGraphicsItem],
      painter: Optional[QPainter],
      viewTransform: Optional[QTransform],
      transformPtr: Optional[QTransform],
      exposedRegion: Optional[QRegion],
      widget: Optional[QWidget],
      opacity: float,
      effectTransform: Optional[QTransform],
      wasDirtyParentSceneTransform: bool,
      drawItem: bool,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::draw(QGraphicsItem *a0, QPainter
    *a1, const QTransform *const a2, const QTransform *const a3, QRegion *a4,
    QWidget *a5, qreal a6, const QTransform *const a7, bool a8, bool a9)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicssceneprivate.html#draw

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewTransform : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    transformPtr : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exposedRegion : Optional[QRegion]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    opacity : float
      Passed on as it is.

    effectTransform : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    wasDirtyParentSceneTransform : bool
      Passed on as it is.

    drawItem : bool
      Passed on as it is.
    """
    #  void QGraphicsScenePrivate::draw(QGraphicsItem *a0, QPainter *a1,
    #      const QTransform *const a2, const QTransform *const a3, QRegion
    #      *a4, QWidget *a5, qreal a6, const QTransform *const a7, bool a8,
    #      bool a9)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate4drawEP13QGraphicsItemP8QPainterPK'
        '10QTransformS6_P7QRegionP7QWidgetdS6_bb',
        self._addressOf(item, 'QGraphicsItem'), self._addressOf(painter),
        self._addressOf(viewTransform), self._addressOf(transformPtr),
        self._addressOf(exposedRegion), self._addressOf(widget), opacity,
        self._addressOf(effectTransform), wasDirtyParentSceneTransform,
        drawItem,
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  @overload(QGraphicsItem, QRectF)
  @overload(NoneType, QRectF)
  @overload(QGraphicsItem, QRectF, bool)
  @overload(NoneType, QRectF, bool)
  @overload(QGraphicsItem, QRectF, bool, bool)
  @overload(NoneType, QRectF, bool, bool)
  @overload(QGraphicsItem, QRectF, bool, bool, bool)
  @overload(NoneType, QRectF, bool, bool, bool)
  @overload(QGraphicsItem, QRectF, bool, bool, bool, bool)
  @overload(NoneType, QRectF, bool, bool, bool, bool)
  @overload(QGraphicsItem, QRectF, bool, bool, bool, bool, bool)
  @overload(NoneType, QRectF, bool, bool, bool, bool, bool)
  def markDirty(
      self,
      item: Optional[QGraphicsItem],
      rect: Optional[QRectF] = None,
      invalidateChildren: bool = False,
      force: bool = False,
      ignoreOpacity: bool = False,
      removingItemFromScene: bool = False,
      updateBoundingRect: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::markDirty(QGraphicsItem *item,
    const QRectF &rect, bool invalidateChildren, bool force, bool
    ignoreOpacity, bool removingItemFromScene, bool updateBoundingRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#markDirty

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.

    invalidateChildren : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    force : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    ignoreOpacity : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    removingItemFromScene : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    updateBoundingRect : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QGraphicsScenePrivate::markDirty(QGraphicsItem *item, const
    #      QRectF &rect, bool invalidateChildren, bool force, bool
    #      ignoreOpacity, bool removingItemFromScene, bool
    #      updateBoundingRect)
    if rect is None:
      from ..QtCore import QRectF
      rect = QRectF()
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate9markDirtyEP13QGraphicsItemRK6QRec'
        'tFbbbbb',
        self._addressOf(item, 'QGraphicsItem'), self._valueOf(rect),
        invalidateChildren, force, ignoreOpacity, removingItemFromScene,
        updateBoundingRect,
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  @overload(QGraphicsItem, bool)
  @overload(NoneType, bool)
  @overload(QGraphicsItem, bool, float)
  @overload(NoneType, bool, float)
  def processDirtyItemsRecursive(
      self,
      item: Optional[QGraphicsItem],
      dirtyAncestorContainsChildren: bool = False,
      parentOpacity: float = 1.0,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::processDirtyItemsRecursive(QGraphicsItem *item,
    bool dirtyAncestorContainsChildren, qreal parentOpacity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dirtyAncestorContainsChildren : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    parentOpacity : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.
    """
    #  void QGraphicsScenePrivate::processDirtyItemsRecursive(QGraphicsItem
    #      *item, bool dirtyAncestorContainsChildren, qreal parentOpacity)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate26processDirtyItemsRecursiveEP13QG'
        'raphicsItembd',
        self._addressOf(item, 'QGraphicsItem'),
        dirtyAncestorContainsChildren, parentOpacity,
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  @overload(QGraphicsItem, bool)
  @overload(NoneType, bool)
  def resetDirtyItem(
      self,
      item: Optional[QGraphicsItem],
      recursive: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::resetDirtyItem(QGraphicsItem
    *item, bool recursive)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#resetDirtyItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    recursive : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QGraphicsScenePrivate::resetDirtyItem(QGraphicsItem *item, bool
    #      recursive)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate14resetDirtyItemEP13QGraphicsItemb',
        self._addressOf(item, 'QGraphicsItem'), recursive,
    )

  def ensureSortedTopLevelItems(self) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::ensureSortedTopLevelItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html
    """
    #  void QGraphicsScenePrivate::ensureSortedTopLevelItems()
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate25ensureSortedTopLevelItemsEv',
    )

  def ensureSequentialTopLevelSiblingIndexes(self) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::ensureSequentialTopLevelSiblingIndexes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html
    """
    #  void QGraphicsScenePrivate::ensureSequentialTopLevelSiblingIndexes()
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate38ensureSequentialTopLevelSiblingI'
        'ndexesEv',
    )

  def resolveFont(self) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::resolveFont()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#resolveFont
    """
    #  void QGraphicsScenePrivate::resolveFont()
    self.uglySide.call('ritual_ZN21QGraphicsScenePrivate11resolveFontEv')

  @overload(QFont)
  def updateFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::updateFont(const QFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#updateFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QGraphicsScenePrivate::updateFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate10updateFontERK5QFont',
        self._valueOf(font),
    )

  def resolvePalette(self) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::resolvePalette()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#resolvePalette
    """
    #  void QGraphicsScenePrivate::resolvePalette()
    self.uglySide.call('ritual_ZN21QGraphicsScenePrivate14resolvePaletteEv')

  @overload(QPalette)
  def updatePalette(self, palette: QPalette) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::updatePalette(const QPalette
    &palette)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#updatePalette

    Parameters
    ----------

    palette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QGraphicsScenePrivate::updatePalette(const QPalette &palette)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate13updatePaletteERK8QPalette',
        self._valueOf(palette),
    )

  @overload(QPointF)
  def findClosestTouchPointId(self, scenePos: QPointF) -> int:
    """
    Calls Qt's 'int QGraphicsScenePrivate::findClosestTouchPointId(const
    QPointF &scenePos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html#findClosestTouchPointId

    Parameters
    ----------

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  int QGraphicsScenePrivate::findClosestTouchPointId(const QPointF
    #      &scenePos)
    return self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate23findClosestTouchPointIdERK7QPoin'
        'tF',
        self._valueOf(scenePos, 'QPointF'),
    )

  def enableTouchEventsOnViews(self) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::enableTouchEventsOnViews()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html
    """
    #  void QGraphicsScenePrivate::enableTouchEventsOnViews()
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate24enableTouchEventsOnViewsEv',
    )

  @overload(QSet[QGesture], Qt.GestureFlag, object)
  @overload(QSet[QGesture], Qt.GestureFlag, object, object)
  @overload(QSet[QGesture], Qt.GestureFlag, object, object, object)
  @overload(QSet[QGesture], Qt.GestureFlag, object, object, object, object)
  def gestureTargetsAtHotSpots(
      self,
      gestures: QSet[QGesture],
      flag: Qt.GestureFlag,
      targets: object,
      itemsSet: object = None,
      normal: object = None,
      conflicts: object = None,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScenePrivate::gestureTargetsAtHotSpots(const
    QSet<QGesture *> &gestures, Qt::GestureFlag flag, QHash<QGraphicsObject
    *, QSet<QGesture *>> *targets, QSet<QGraphicsObject *> *itemsSet,
    QSet<QGesture *> *normal, QSet<QGesture *> *conflicts)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html

    Parameters
    ----------

    gestures : QSet[QGesture]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.

    flag : Qt.GestureFlag
      Passed on as its number.

    targets : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    itemsSet : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.

    normal : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.

    conflicts : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.
    """
    #  void QGraphicsScenePrivate::gestureTargetsAtHotSpots(const
    #      QSet<QGesture *> &gestures, Qt::GestureFlag flag,
    #      QHash<QGraphicsObject *, QSet<QGesture *>> *targets,
    #      QSet<QGraphicsObject *> *itemsSet, QSet<QGesture *> *normal,
    #      QSet<QGesture *> *conflicts)
    targets = self._memoryOf(targets, ctypes.c_void_p, True)
    itemsSet = self._memoryOf(itemsSet, ctypes.c_void_p, True)
    normal = self._memoryOf(normal, ctypes.c_void_p, True)
    conflicts = self._memoryOf(conflicts, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate24gestureTargetsAtHotSpotsERK4QSet'
        'IP8QGestureEN2Qt11GestureFlagEP5QHashIP15QGraphicsObjectS3_EPS0_IS'
        'A_EPS3_SF_',
        self._valueOf(gestures), flag.value, targets[0], itemsSet[0],
        normal[0], conflicts[0],
    )

  def updateInputMethodSensitivityInViews(self) -> None:
    """
    Calls Qt's 'void
    QGraphicsScenePrivate::updateInputMethodSensitivityInViews()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneprivate.html
    """
    #  void QGraphicsScenePrivate::updateInputMethodSensitivityInViews()
    self.uglySide.call(
        'ritual_ZN21QGraphicsScenePrivate35updateInputMethodSensitivityInVi'
        'ewsEv',
    )

  @staticmethod
  def _q_updateLater(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::_q_updateLater()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate._q_updateLater' has no cute function yet. "
        "Qt's 'void QGraphicsScenePrivate::_q_updateLater()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def addPopup(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::addPopup(QGraphicsWidget *widget)':
    leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.addPopup' has no cute function yet. Qt's "
        "'void QGraphicsScenePrivate::addPopup(QGraphicsWidget *widget)': "
        "leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, "
        "QEvent*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def cancelGesturesForChildren(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::cancelGesturesForChildren(QGesture
    *original)': leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*,
    QEvent*)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.cancelGesturesForChildren' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsScenePrivate::cancelGesturesForChildren(QGesture "
        "*original)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def clearKeyboardGrabber(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::clearKeyboardGrabber()': leans on
    'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.clearKeyboardGrabber' has no cute function "
        "yet. Qt's 'void QGraphicsScenePrivate::clearKeyboardGrabber()': "
        "leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, "
        "QEvent*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def dispatchHoverEvent(*__, **_) -> Never:
    """
    Qt's 'bool
    QGraphicsScenePrivate::dispatchHoverEvent(QGraphicsSceneHoverEvent
    *hoverEvent)': leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*,
    QEvent*)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.dispatchHoverEvent' has no cute function "
        "yet. Qt's 'bool "
        "QGraphicsScenePrivate::dispatchHoverEvent(QGraphicsSceneHoverEvent "
        "*hoverEvent)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def enterModal(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::enterModal(QGraphicsItem *item,
    QGraphicsItem::PanelModality panelModality)': leans on
    'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.enterModal' has no cute function yet. Qt's "
        "'void QGraphicsScenePrivate::enterModal(QGraphicsItem *item, "
        "QGraphicsItem::PanelModality panelModality)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def gestureEventHandler(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::gestureEventHandler(QGestureEvent
    *event)': leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*,
    QEvent*)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.gestureEventHandler' has no cute function "
        "yet. Qt's 'void "
        "QGraphicsScenePrivate::gestureEventHandler(QGestureEvent *event)': "
        "leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, "
        "QEvent*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def grabGesture(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::grabGesture(QGraphicsItem *a0,
    Qt::GestureType gesture)': leans on
    'QGestureManager::QGestureManager(QObject*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.grabGesture' has no cute function yet. Qt's "
        "'void QGraphicsScenePrivate::grabGesture(QGraphicsItem *a0, "
        "Qt::GestureType gesture)': leans on "
        "'QGestureManager::QGestureManager(QObject*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def grabKeyboard(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::grabKeyboard(QGraphicsItem *item)':
    leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.grabKeyboard' has no cute function yet. "
        "Qt's 'void QGraphicsScenePrivate::grabKeyboard(QGraphicsItem "
        "*item)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def grabMouse(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::grabMouse(QGraphicsItem *item, bool
    implicit)': leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*,
    QEvent*)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.grabMouse' has no cute function yet. Qt's "
        "'void QGraphicsScenePrivate::grabMouse(QGraphicsItem *item, bool "
        "implicit)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::init()': leans on 'vtable for
    QGraphicsSceneBspTreeIndex', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.init' has no cute function yet. Qt's 'void "
        "QGraphicsScenePrivate::init()': leans on 'vtable for "
        "QGraphicsSceneBspTreeIndex', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def leaveModal(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::leaveModal(QGraphicsItem *item)': leans
    on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.leaveModal' has no cute function yet. Qt's "
        "'void QGraphicsScenePrivate::leaveModal(QGraphicsItem *item)': "
        "leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, "
        "QEvent*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def leaveScene(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::leaveScene(QWidget *viewport)': leans
    on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.leaveScene' has no cute function yet. Qt's "
        "'void QGraphicsScenePrivate::leaveScene(QWidget *viewport)': leans "
        "on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def mousePressEventHandler(*__, **_) -> Never:
    """
    Qt's 'void
    QGraphicsScenePrivate::mousePressEventHandler(QGraphicsSceneMouseEvent
    *mouseEvent)': leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*,
    QEvent*)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.mousePressEventHandler' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsScenePrivate::mousePressEventHandler(QGraphicsSceneMouseEv"
        "ent *mouseEvent)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def removeItemHelper(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::removeItemHelper(QGraphicsItem *item)':
    leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.removeItemHelper' has no cute function yet. "
        "Qt's 'void QGraphicsScenePrivate::removeItemHelper(QGraphicsItem "
        "*item)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def removePopup(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::removePopup(QGraphicsWidget *widget,
    bool itemIsDying)': leans on
    'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.removePopup' has no cute function yet. Qt's "
        "'void QGraphicsScenePrivate::removePopup(QGraphicsWidget *widget, "
        "bool itemIsDying)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def sendDragDropEvent(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::sendDragDropEvent(QGraphicsItem *item,
    QGraphicsSceneDragDropEvent *dragDropEvent)': leans on
    'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.sendDragDropEvent' has no cute function "
        "yet. Qt's 'void "
        "QGraphicsScenePrivate::sendDragDropEvent(QGraphicsItem *item, "
        "QGraphicsSceneDragDropEvent *dragDropEvent)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def sendEvent(*__, **_) -> Never:
    """
    Qt's 'bool QGraphicsScenePrivate::sendEvent(QGraphicsItem *item, QEvent
    *event)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'qt_sendSpontaneousEvent'.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.sendEvent' has no cute function yet. Qt's "
        "'bool QGraphicsScenePrivate::sendEvent(QGraphicsItem *item, QEvent "
        "*event)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'qt_sendSpontaneousEvent'.")

  @staticmethod
  def sendHoverEvent(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::sendHoverEvent(QEvent::Type type,
    QGraphicsItem *item, QGraphicsSceneHoverEvent *hoverEvent)': leans on
    'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.sendHoverEvent' has no cute function yet. "
        "Qt's 'void QGraphicsScenePrivate::sendHoverEvent(QEvent::Type "
        "type, QGraphicsItem *item, QGraphicsSceneHoverEvent *hoverEvent)': "
        "leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, "
        "QEvent*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def sendMouseEvent(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::sendMouseEvent(QGraphicsSceneMouseEvent
    *mouseEvent)': leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*,
    QEvent*)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.sendMouseEvent' has no cute function yet. "
        "Qt's 'void "
        "QGraphicsScenePrivate::sendMouseEvent(QGraphicsSceneMouseEvent "
        "*mouseEvent)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def sendTouchBeginEvent(*__, **_) -> Never:
    """
    Qt's 'bool QGraphicsScenePrivate::sendTouchBeginEvent(QGraphicsItem
    *item, QTouchEvent *touchEvent)': leans on
    'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.sendTouchBeginEvent' has no cute function "
        "yet. Qt's 'bool "
        "QGraphicsScenePrivate::sendTouchBeginEvent(QGraphicsItem *item, "
        "QTouchEvent *touchEvent)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setActivePanelHelper(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::setActivePanelHelper(QGraphicsItem
    *item, bool duringActivationEvent)': leans on
    'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.setActivePanelHelper' has no cute function "
        "yet. Qt's 'void "
        "QGraphicsScenePrivate::setActivePanelHelper(QGraphicsItem *item, "
        "bool duringActivationEvent)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setFocusItemHelper(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::setFocusItemHelper(QGraphicsItem *item,
    Qt::FocusReason focusReason, bool emitFocusChanged)': leans on
    'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.setFocusItemHelper' has no cute function "
        "yet. Qt's 'void "
        "QGraphicsScenePrivate::setFocusItemHelper(QGraphicsItem *item, "
        "Qt::FocusReason focusReason, bool emitFocusChanged)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def touchEventHandler(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::touchEventHandler(QTouchEvent
    *touchEvent)': leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*,
    QEvent*)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.touchEventHandler' has no cute function "
        "yet. Qt's 'void "
        "QGraphicsScenePrivate::touchEventHandler(QTouchEvent "
        "*touchEvent)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def ungrabGesture(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::ungrabGesture(QGraphicsItem *a0,
    Qt::GestureType gesture)': leans on
    'QGestureManager::QGestureManager(QObject*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.ungrabGesture' has no cute function yet. "
        "Qt's 'void QGraphicsScenePrivate::ungrabGesture(QGraphicsItem *a0, "
        "Qt::GestureType gesture)': leans on "
        "'QGestureManager::QGestureManager(QObject*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def ungrabKeyboard(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::ungrabKeyboard(QGraphicsItem *item,
    bool itemIsDying)': leans on
    'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.ungrabKeyboard' has no cute function yet. "
        "Qt's 'void QGraphicsScenePrivate::ungrabKeyboard(QGraphicsItem "
        "*item, bool itemIsDying)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def ungrabMouse(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsScenePrivate::ungrabMouse(QGraphicsItem *item, bool
    itemIsDying)': leans on 'QGraphicsScenePrivate::sendEvent(QGraphicsItem*,
    QEvent*)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.ungrabMouse' has no cute function yet. Qt's "
        "'void QGraphicsScenePrivate::ungrabMouse(QGraphicsItem *item, bool "
        "itemIsDying)': leans on "
        "'QGraphicsScenePrivate::sendEvent(QGraphicsItem*, QEvent*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def windowForItem(*__, **_) -> Never:
    """
    Qt's 'QGraphicsWidget *QGraphicsScenePrivate::windowForItem(const
    QGraphicsItem *item) const': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QGraphicsScenePrivate.windowForItem' has no cute function yet. "
        "Qt's 'QGraphicsWidget *QGraphicsScenePrivate::windowForItem(const "
        "QGraphicsItem *item) const': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
