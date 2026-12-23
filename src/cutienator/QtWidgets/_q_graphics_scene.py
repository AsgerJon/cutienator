"""
QGraphicsScene binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qgraphicsscene.h, Qt 6.12.0. Changes made here are lost, save
#  'setBspTreeDepth', written by hand on 2026-12-18, and 'drawItems', written
#  by hand on 2026-12-18, and '__virtual_functions__', '__virtual_turns__',
#  'drawItems', written by hand on 2026-12-22, and 'addEllipse', 'addRect',
#  'addLine', 'addPath', 'addPolygon', 'addPixmap', 'addSimpleText',
#  'createItemGroup', written by hand on 2026-12-23, and 'addText', written
#  by hand on 2026-12-23, and 'createItemGroup', written by hand on
#  2026-12-23, and '_cuteHandItems', written by hand on 2026-12-23, and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Sized
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional, Sequence, Tuple, Union

  from ..QtCore import QEvent, QLineF, QMetaObject, QPointF, QRectF, QVariant
  from ..QtGui import QBrush, QFocusEvent, QFont, QInputMethodEvent
  from ..QtGui import QKeyEvent, QPainter, QPainterPath, QPalette, QPen
  from ..QtGui import QPixmap, QPolygonF, QTransform
  from . import QGraphicsEllipseItem, QGraphicsItem, QGraphicsItemGroup
  from . import QGraphicsLineItem, QGraphicsPathItem, QGraphicsPixmapItem
  from . import QGraphicsPolygonItem, QGraphicsProxyWidget, QGraphicsRectItem
  from . import QGraphicsSceneContextMenuEvent, QGraphicsSceneDragDropEvent
  from . import QGraphicsSceneHelpEvent, QGraphicsSceneMouseEvent
  from . import QGraphicsSceneWheelEvent, QGraphicsSimpleTextItem
  from . import QGraphicsTextItem, QGraphicsView, QGraphicsWidget, QStyle
  from . import QStyleOptionGraphicsItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QEvent = WAIT['QEvent']
  QFocusEvent = WAIT['QFocusEvent']
  QFont = WAIT['QFont']
  QGraphicsItem = WAIT['QGraphicsItem']
  QGraphicsItemGroup = WAIT['QGraphicsItemGroup']
  QGraphicsSceneContextMenuEvent = WAIT['QGraphicsSceneContextMenuEvent']
  QGraphicsSceneDragDropEvent = WAIT['QGraphicsSceneDragDropEvent']
  QGraphicsSceneHelpEvent = WAIT['QGraphicsSceneHelpEvent']
  QGraphicsSceneMouseEvent = WAIT['QGraphicsSceneMouseEvent']
  QGraphicsSceneWheelEvent = WAIT['QGraphicsSceneWheelEvent']
  QGraphicsWidget = WAIT['QGraphicsWidget']
  QInputMethodEvent = WAIT['QInputMethodEvent']
  QKeyEvent = WAIT['QKeyEvent']
  QLineF = WAIT['QLineF']
  QPainter = WAIT['QPainter']
  QPainterPath = WAIT['QPainterPath']
  QPalette = WAIT['QPalette']
  QPen = WAIT['QPen']
  QPixmap = WAIT['QPixmap']
  QPointF = WAIT['QPointF']
  QPolygonF = WAIT['QPolygonF']
  QRectF = WAIT['QRectF']
  QStyle = WAIT['QStyle']
  QStyleOptionGraphicsItem = WAIT['QStyleOptionGraphicsItem']
  QTransform = WAIT['QTransform']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsScene(QObject):
  """
  The cute side of Qt's QGraphicsScene: a plain Python object standing in
  front of one C++ QGraphicsScene.

  It is built on the cute 'QObject', as Qt's QGraphicsScene is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsScene that has a ritual and that Python can
  call so far, 92 names in all: 'metaObject', 'tr', 'sceneRect', 'width',
  'height', 'setSceneRect', 'render', 'itemIndexMethod',
  'setItemIndexMethod', 'bspTreeDepth', 'setBspTreeDepth',
  'itemsBoundingRect', 'items', 'collidingItems', 'itemAt', 'selectedItems',
  'selectionArea', 'setSelectionArea', 'createItemGroup', 'destroyItemGroup',
  'addItem', 'addEllipse', 'addLine', 'addPath', 'addPixmap', 'addPolygon',
  'addRect', 'addText', 'addSimpleText', 'addWidget', 'removeItem',
  'focusItem', 'setFocusItem', 'hasFocus', 'setFocus', 'clearFocus',
  'setStickyFocus', 'stickyFocus', 'mouseGrabberItem', 'backgroundBrush',
  'setBackgroundBrush', 'foregroundBrush', 'setForegroundBrush',
  'inputMethodQuery', 'views', 'update', 'invalidate', 'style', 'setStyle',
  'font', 'setFont', 'palette', 'setPalette', 'isActive', 'activePanel',
  'setActivePanel', 'activeWindow', 'setActiveWindow', 'sendEvent',
  'minimumRenderSize', 'setMinimumRenderSize', 'focusOnTouch',
  'setFocusOnTouch', 'advance', 'clearSelection', 'clear', 'event',
  'eventFilter', 'contextMenuEvent', 'dragEnterEvent', 'dragMoveEvent',
  'dragLeaveEvent', 'dropEvent', 'focusInEvent', 'focusOutEvent',
  'helpEvent', 'keyPressEvent', 'keyReleaseEvent', 'mousePressEvent',
  'mouseMoveEvent', 'mouseReleaseEvent', 'mouseDoubleClickEvent',
  'wheelEvent', 'inputMethodEvent', 'drawBackground', 'drawForeground',
  'drawItems', 'focusNextPrevChild', 'changed', 'sceneRectChanged',
  'selectionChanged', 'focusItemChanged'. It can be made from Python, in 3
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QGraphicsScene::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QGraphicsScene::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QGraphicsScene::~QGraphicsScene()': the destructor: Python never
    removes a C++ QGraphicsScene.

  What has no ritual
  ------------------

  6 of the 117 functions Qt declares: 4 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QGraphicsScene is created by 'QGraphicsScene(...)' at once, as Qt
    watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsScene.
  - Qt tells when it has removed the C++ QGraphicsScene. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A class of a program built on QGraphicsScene writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QGraphicsScene, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ItemIndexMethod(CuteNum):
    """
    The enum 'QGraphicsScene::ItemIndexMethod' of Qt, with the 2 names Qt
    gives in it.
    """

    BspTreeIndex = Kee[int](0)
    NoIndex = Kee[int](-1)

  class SceneLayer(CuteFlags):
    """
    The flags enum 'QGraphicsScene::SceneLayer' of Qt, with the 4 names Qt
    gives in it. Qt names the type of its combinations
    'QGraphicsScene::SceneLayers'.
    """

    ItemLayer = 0x1
    BackgroundLayer = 0x2
    ForegroundLayer = 0x4
    AllLayers = 0xffff

  SceneLayers = SceneLayer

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
    Calls Qt's 'QString QGraphicsScene::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#tr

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
    #  QString QGraphicsScene::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QGraphicsScene2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsScene'
  #  The signals Qt declares in QGraphicsScene, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'changed', 'sceneRectChanged', 'selectionChanged', 'focusItemChanged',
  )

  #  What C++ makes a QGraphicsScene of, unasked, where a QGraphicsScene is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QGraphicsScene is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject', 'QRectF',)

  #  A C++ QGraphicsScene Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsScene'

  #  The functions Qt calls itself that QGraphicsScene is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'inputMethodQuery': (
          ('_ZNK14QGraphicsScene16inputMethodQueryEN2Qt16InputMethodQueryE',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'enum', 'QtCore:Qt.InputMethodQuery'),
           )),
      ),
      'contextMenuEvent': (
          ('_ZN14QGraphicsScene16contextMenuEventEP30QGraphicsSceneContextM'
           'enuEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtWidgets:QGraphicsSceneContextMenuEvent'),
           )),
      ),
      'dragEnterEvent': (
          ('_ZN14QGraphicsScene14dragEnterEventEP27QGraphicsSceneDragDropEv'
           'ent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtWidgets:QGraphicsSceneDragDropEvent'),
           )),
      ),
      'dragMoveEvent': (
          ('_ZN14QGraphicsScene13dragMoveEventEP27QGraphicsSceneDragDropEve'
           'nt',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtWidgets:QGraphicsSceneDragDropEvent'),
           )),
      ),
      'dragLeaveEvent': (
          ('_ZN14QGraphicsScene14dragLeaveEventEP27QGraphicsSceneDragDropEv'
           'ent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtWidgets:QGraphicsSceneDragDropEvent'),
           )),
      ),
      'dropEvent': (
          ('_ZN14QGraphicsScene9dropEventEP27QGraphicsSceneDragDropEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtWidgets:QGraphicsSceneDragDropEvent'),
           )),
      ),
      'focusInEvent': (
          ('_ZN14QGraphicsScene12focusInEventEP11QFocusEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QFocusEvent'),
           )),
      ),
      'focusOutEvent': (
          ('_ZN14QGraphicsScene13focusOutEventEP11QFocusEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QFocusEvent'),
           )),
      ),
      'helpEvent': (
          ('_ZN14QGraphicsScene9helpEventEP23QGraphicsSceneHelpEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QGraphicsSceneHelpEvent'),
           )),
      ),
      'keyPressEvent': (
          ('_ZN14QGraphicsScene13keyPressEventEP9QKeyEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QKeyEvent'),
           )),
      ),
      'keyReleaseEvent': (
          ('_ZN14QGraphicsScene15keyReleaseEventEP9QKeyEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QKeyEvent'),
           )),
      ),
      'mousePressEvent': (
          ('_ZN14QGraphicsScene15mousePressEventEP24QGraphicsSceneMouseEven'
           't',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QGraphicsSceneMouseEvent'),
           )),
      ),
      'mouseMoveEvent': (
          ('_ZN14QGraphicsScene14mouseMoveEventEP24QGraphicsSceneMouseEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QGraphicsSceneMouseEvent'),
           )),
      ),
      'mouseReleaseEvent': (
          ('_ZN14QGraphicsScene17mouseReleaseEventEP24QGraphicsSceneMouseEv'
           'ent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QGraphicsSceneMouseEvent'),
           )),
      ),
      'mouseDoubleClickEvent': (
          ('_ZN14QGraphicsScene21mouseDoubleClickEventEP24QGraphicsSceneMou'
           'seEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QGraphicsSceneMouseEvent'),
           )),
      ),
      'wheelEvent': (
          ('_ZN14QGraphicsScene10wheelEventEP24QGraphicsSceneWheelEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QGraphicsSceneWheelEvent'),
           )),
      ),
      'inputMethodEvent': (
          ('_ZN14QGraphicsScene16inputMethodEventEP17QInputMethodEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QInputMethodEvent'),
           )),
      ),
      'drawBackground': (
          ('_ZN14QGraphicsScene14drawBackgroundEP8QPainterRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'drawForeground': (
          ('_ZN14QGraphicsScene14drawForegroundEP8QPainterRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'drawItems': (
          ('_ZN14QGraphicsScene9drawItemsEP8QPainteriPP13QGraphicsItemPK24Q'
           'StyleOptionGraphicsItemP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('int', 'number', ''),
               ('address', 'memory', ''),
               ('address', 'memory', ''),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'focusNextPrevChild': (
          ('_ZN14QGraphicsScene18focusNextPrevChildEb',
           ('bool', 'number', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
  }

  #  Qt hands 'drawItems' two arrays by their addresses. This makes lists of
  #  them before the function a program wrote is called.
  __virtual_turns__ = {'drawItems': '_cuteHandItems'}

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QGraphicsScene::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QGraphicsScene::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QGraphicsScene10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def sceneRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsScene::sceneRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#sceneRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsScene::sceneRect() const
    address = self.uglySide.call('ritual_ZNK14QGraphicsScene9sceneRectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def width(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsScene::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#width
    """
    #  qreal QGraphicsScene::width() const
    return self.uglySide.call('ritual_ZNK14QGraphicsScene5widthEv')

  def height(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsScene::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#height
    """
    #  qreal QGraphicsScene::height() const
    return self.uglySide.call('ritual_ZNK14QGraphicsScene6heightEv')

  def itemIndexMethod(self) -> ItemIndexMethod:
    """
    Calls Qt's 'ItemIndexMethod QGraphicsScene::itemIndexMethod() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#itemIndexMethod

    Returns
    -------

    ItemIndexMethod
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ItemIndexMethod(number)'
      gives.
    """
    #  ItemIndexMethod QGraphicsScene::itemIndexMethod() const
    return QGraphicsScene.ItemIndexMethod(self.uglySide.call(
        'ritual_ZNK14QGraphicsScene15itemIndexMethodEv',
    ))

  def bspTreeDepth(self) -> int:
    """
    Calls Qt's 'int QGraphicsScene::bspTreeDepth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#bspTreeDepth
    """
    #  int QGraphicsScene::bspTreeDepth() const
    return self.uglySide.call('ritual_ZNK14QGraphicsScene12bspTreeDepthEv')

  def itemsBoundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsScene::itemsBoundingRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#itemsBoundingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsScene::itemsBoundingRect() const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene17itemsBoundingRectEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload()
  @overload(Qt.SortOrder)
  def items(
      self,
      order: Qt.SortOrder = Qt.SortOrder.DescendingOrder,
  ) -> QList[QGraphicsItem]:
    """
    Calls Qt's 'QList<QGraphicsItem *> QGraphicsScene::items(Qt::SortOrder
    order) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#items

    Parameters
    ----------

    order : Qt.SortOrder
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SortOrder.DescendingOrder.

    Returns
    -------

    QList[QGraphicsItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphicsItem *> QGraphicsScene::items(Qt::SortOrder order)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene5itemsEN2Qt9SortOrderE', order.value,
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteOwning(address)

  @overload(QPointF)
  @overload(QPointF, Qt.ItemSelectionMode)
  @overload(QPointF, Qt.ItemSelectionMode, Qt.SortOrder)
  @overload(QPointF, Qt.ItemSelectionMode, Qt.SortOrder, QTransform)
  def items(
      self,
      pos: QPointF,
      mode: Qt.ItemSelectionMode = Qt.ItemSelectionMode.IntersectsItemShape,
      order: Qt.SortOrder = Qt.SortOrder.DescendingOrder,
      deviceTransform: Optional[QTransform] = None,
  ) -> QList[QGraphicsItem]:
    """
    Calls Qt's 'QList<QGraphicsItem *> QGraphicsScene::items(const QPointF
    &pos, Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
    &deviceTransform) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#items

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    mode : Qt.ItemSelectionMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ItemSelectionMode.IntersectsItemShape.

    order : Qt.SortOrder
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SortOrder.DescendingOrder.

    deviceTransform : Optional[QTransform]
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own. May be left out, as in Qt: a new 'QTransform()' is then passed on.

    Returns
    -------

    QList[QGraphicsItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphicsItem *> QGraphicsScene::items(const QPointF &pos,
    #      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
    #      &deviceTransform) const
    if deviceTransform is None:
      from ..QtGui import QTransform
      deviceTransform = QTransform()
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene5itemsERK7QPointFN2Qt17ItemSelectionMode'
        'ENS3_9SortOrderERK10QTransform',
        self._valueOf(pos), mode.value, order.value,
        self._valueOf(deviceTransform),
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteOwning(address)

  @overload(QRectF)
  @overload(QRectF, Qt.ItemSelectionMode)
  @overload(QRectF, Qt.ItemSelectionMode, Qt.SortOrder)
  @overload(QRectF, Qt.ItemSelectionMode, Qt.SortOrder, QTransform)
  def items(
      self,
      rect: QRectF,
      mode: Qt.ItemSelectionMode = Qt.ItemSelectionMode.IntersectsItemShape,
      order: Qt.SortOrder = Qt.SortOrder.DescendingOrder,
      deviceTransform: Optional[QTransform] = None,
  ) -> QList[QGraphicsItem]:
    """
    Calls Qt's 'QList<QGraphicsItem *> QGraphicsScene::items(const QRectF
    &rect, Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
    &deviceTransform) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#items

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    mode : Qt.ItemSelectionMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ItemSelectionMode.IntersectsItemShape.

    order : Qt.SortOrder
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SortOrder.DescendingOrder.

    deviceTransform : Optional[QTransform]
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own. May be left out, as in Qt: a new 'QTransform()' is then passed on.

    Returns
    -------

    QList[QGraphicsItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphicsItem *> QGraphicsScene::items(const QRectF &rect,
    #      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
    #      &deviceTransform) const
    if deviceTransform is None:
      from ..QtGui import QTransform
      deviceTransform = QTransform()
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene5itemsERK6QRectFN2Qt17ItemSelectionModeE'
        'NS3_9SortOrderERK10QTransform',
        self._valueOf(rect), mode.value, order.value,
        self._valueOf(deviceTransform),
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteOwning(address)

  @overload(QPolygonF)
  @overload(QPolygonF, Qt.ItemSelectionMode)
  @overload(QPolygonF, Qt.ItemSelectionMode, Qt.SortOrder)
  @overload(QPolygonF, Qt.ItemSelectionMode, Qt.SortOrder, QTransform)
  def items(
      self,
      polygon: QPolygonF,
      mode: Qt.ItemSelectionMode = Qt.ItemSelectionMode.IntersectsItemShape,
      order: Qt.SortOrder = Qt.SortOrder.DescendingOrder,
      deviceTransform: Optional[QTransform] = None,
  ) -> QList[QGraphicsItem]:
    """
    Calls Qt's 'QList<QGraphicsItem *> QGraphicsScene::items(const QPolygonF
    &polygon, Qt::ItemSelectionMode mode, Qt::SortOrder order, const
    QTransform &deviceTransform) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#items

    Parameters
    ----------

    polygon : QPolygonF
      Passed on as a value: Qt reads the C++ QPolygonF, which stays Python's
      own.

    mode : Qt.ItemSelectionMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ItemSelectionMode.IntersectsItemShape.

    order : Qt.SortOrder
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SortOrder.DescendingOrder.

    deviceTransform : Optional[QTransform]
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own. May be left out, as in Qt: a new 'QTransform()' is then passed on.

    Returns
    -------

    QList[QGraphicsItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphicsItem *> QGraphicsScene::items(const QPolygonF &polygon,
    #      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
    #      &deviceTransform) const
    if deviceTransform is None:
      from ..QtGui import QTransform
      deviceTransform = QTransform()
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene5itemsERK9QPolygonFN2Qt17ItemSelectionMo'
        'deENS3_9SortOrderERK10QTransform',
        self._valueOf(polygon), mode.value, order.value,
        self._valueOf(deviceTransform),
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteOwning(address)

  @overload(QPainterPath)
  @overload(QPainterPath, Qt.ItemSelectionMode)
  @overload(QPainterPath, Qt.ItemSelectionMode, Qt.SortOrder)
  @overload(QPainterPath, Qt.ItemSelectionMode, Qt.SortOrder, QTransform)
  def items(
      self,
      path: QPainterPath,
      mode: Qt.ItemSelectionMode = Qt.ItemSelectionMode.IntersectsItemShape,
      order: Qt.SortOrder = Qt.SortOrder.DescendingOrder,
      deviceTransform: Optional[QTransform] = None,
  ) -> QList[QGraphicsItem]:
    """
    Calls Qt's 'QList<QGraphicsItem *> QGraphicsScene::items(const
    QPainterPath &path, Qt::ItemSelectionMode mode, Qt::SortOrder order,
    const QTransform &deviceTransform) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#items

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    mode : Qt.ItemSelectionMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ItemSelectionMode.IntersectsItemShape.

    order : Qt.SortOrder
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SortOrder.DescendingOrder.

    deviceTransform : Optional[QTransform]
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own. May be left out, as in Qt: a new 'QTransform()' is then passed on.

    Returns
    -------

    QList[QGraphicsItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphicsItem *> QGraphicsScene::items(const QPainterPath &path,
    #      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
    #      &deviceTransform) const
    if deviceTransform is None:
      from ..QtGui import QTransform
      deviceTransform = QTransform()
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene5itemsERK12QPainterPathN2Qt17ItemSelecti'
        'onModeENS3_9SortOrderERK10QTransform',
        self._valueOf(path), mode.value, order.value,
        self._valueOf(deviceTransform),
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteOwning(address)

  @overload(float, float, float, float, Qt.ItemSelectionMode, Qt.SortOrder)
  @overload(
      float, float, float, float, Qt.ItemSelectionMode, Qt.SortOrder,
      QTransform,
  )
  def items(
      self,
      x: float,
      y: float,
      w: float,
      h: float,
      mode: Qt.ItemSelectionMode,
      order: Qt.SortOrder,
      deviceTransform: Optional[QTransform] = None,
  ) -> QList[QGraphicsItem]:
    """
    Calls Qt's 'QList<QGraphicsItem *> QGraphicsScene::items(qreal x, qreal
    y, qreal w, qreal h, Qt::ItemSelectionMode mode, Qt::SortOrder order,
    const QTransform &deviceTransform) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#items

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.

    mode : Qt.ItemSelectionMode
      Passed on as its number.

    order : Qt.SortOrder
      Passed on as its number.

    deviceTransform : Optional[QTransform]
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own. May be left out, as in Qt: a new 'QTransform()' is then passed on.

    Returns
    -------

    QList[QGraphicsItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphicsItem *> QGraphicsScene::items(qreal x, qreal y, qreal
    #      w, qreal h, Qt::ItemSelectionMode mode, Qt::SortOrder order, const
    #      QTransform &deviceTransform) const
    if deviceTransform is None:
      from ..QtGui import QTransform
      deviceTransform = QTransform()
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene5itemsEddddN2Qt17ItemSelectionModeENS0_9'
        'SortOrderERK10QTransform',
        x, y, w, h, mode.value, order.value, self._valueOf(deviceTransform),
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteOwning(address)

  @overload(QGraphicsItem)
  @overload(NoneType)
  @overload(QGraphicsItem, Qt.ItemSelectionMode)
  @overload(NoneType, Qt.ItemSelectionMode)
  def collidingItems(
      self,
      item: Optional[QGraphicsItem],
      mode: Qt.ItemSelectionMode = Qt.ItemSelectionMode.IntersectsItemShape,
  ) -> QList[QGraphicsItem]:
    """
    Calls Qt's 'QList<QGraphicsItem *> QGraphicsScene::collidingItems(const
    QGraphicsItem *item, Qt::ItemSelectionMode mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#collidingItems

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mode : Qt.ItemSelectionMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ItemSelectionMode.IntersectsItemShape.

    Returns
    -------

    QList[QGraphicsItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphicsItem *> QGraphicsScene::collidingItems(const
    #      QGraphicsItem *item, Qt::ItemSelectionMode mode) const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene14collidingItemsEPK13QGraphicsItemN2Qt17'
        'ItemSelectionModeE',
        self._addressOf(item, 'QGraphicsItem'), mode.value,
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteOwning(address)

  @overload(QPointF, QTransform)
  def itemAt(
      self,
      pos: QPointF,
      deviceTransform: QTransform,
  ) -> Optional[QGraphicsItem]:
    """
    Calls Qt's 'QGraphicsItem *QGraphicsScene::itemAt(const QPointF &pos,
    const QTransform &deviceTransform) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#itemAt

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    deviceTransform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    Optional[QGraphicsItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItem *QGraphicsScene::itemAt(const QPointF &pos, const
    #      QTransform &deviceTransform) const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene6itemAtERK7QPointFRK10QTransform',
        self._valueOf(pos), self._valueOf(deviceTransform),
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  @overload(float, float, QTransform)
  def itemAt(
      self,
      x: float,
      y: float,
      deviceTransform: QTransform,
  ) -> Optional[QGraphicsItem]:
    """
    Calls Qt's 'QGraphicsItem *QGraphicsScene::itemAt(qreal x, qreal y, const
    QTransform &deviceTransform) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#itemAt

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    deviceTransform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    Optional[QGraphicsItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItem *QGraphicsScene::itemAt(qreal x, qreal y, const
    #      QTransform &deviceTransform) const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene6itemAtEddRK10QTransform',
        x, y, self._valueOf(deviceTransform),
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  def selectedItems(self) -> QList[QGraphicsItem]:
    """
    Calls Qt's 'QList<QGraphicsItem *> QGraphicsScene::selectedItems()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#selectedItems

    Returns
    -------

    QList[QGraphicsItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphicsItem *> QGraphicsScene::selectedItems() const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene13selectedItemsEv',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteOwning(address)

  def selectionArea(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QGraphicsScene::selectionArea() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#selectionArea

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QGraphicsScene::selectionArea() const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene13selectionAreaEv',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  def focusItem(self) -> Optional[QGraphicsItem]:
    """
    Calls Qt's 'QGraphicsItem *QGraphicsScene::focusItem() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#focusItem

    Returns
    -------

    Optional[QGraphicsItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItem *QGraphicsScene::focusItem() const
    address = self.uglySide.call('ritual_ZNK14QGraphicsScene9focusItemEv')
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  def hasFocus(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsScene::hasFocus() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#hasFocus
    """
    #  bool QGraphicsScene::hasFocus() const
    return self.uglySide.call('ritual_ZNK14QGraphicsScene8hasFocusEv')

  def stickyFocus(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsScene::stickyFocus() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#stickyFocus
    """
    #  bool QGraphicsScene::stickyFocus() const
    return self.uglySide.call('ritual_ZNK14QGraphicsScene11stickyFocusEv')

  def mouseGrabberItem(self) -> Optional[QGraphicsItem]:
    """
    Calls Qt's 'QGraphicsItem *QGraphicsScene::mouseGrabberItem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#mouseGrabberItem

    Returns
    -------

    Optional[QGraphicsItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItem *QGraphicsScene::mouseGrabberItem() const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene16mouseGrabberItemEv',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  def backgroundBrush(self) -> QBrush:
    """
    Calls Qt's 'QBrush QGraphicsScene::backgroundBrush() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#backgroundBrush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QGraphicsScene::backgroundBrush() const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene15backgroundBrushEv',
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def foregroundBrush(self) -> QBrush:
    """
    Calls Qt's 'QBrush QGraphicsScene::foregroundBrush() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#foregroundBrush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QGraphicsScene::foregroundBrush() const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene15foregroundBrushEv',
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  @overload(Qt.InputMethodQuery)
  def inputMethodQuery(self, query: Qt.InputMethodQuery) -> QVariant:
    """
    Calls Qt's 'QVariant
    QGraphicsScene::inputMethodQuery(Qt::InputMethodQuery query) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#inputMethodQuery

    Parameters
    ----------

    query : Qt.InputMethodQuery
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QGraphicsScene::inputMethodQuery(Qt::InputMethodQuery query)
    #      const
    ritual = (
        'ritual_ZNK14QGraphicsScene16inputMethodQueryEN2Qt16InputMethodQuer'
        'yE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14QGraphicsScene16inputMethodQueryEN2Qt16InputMeth'
          'odQueryE')
    address = self.uglySide.call(ritual, query.value)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def views(self) -> QList[QGraphicsView]:
    """
    Calls Qt's 'QList<QGraphicsView *> QGraphicsScene::views() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#views

    Returns
    -------

    QList[QGraphicsView]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGraphicsView *> QGraphicsScene::views() const
    address = self.uglySide.call('ritual_ZNK14QGraphicsScene5viewsEv')
    from . import QGraphicsView
    return QList[QGraphicsView]._cuteOwning(address)

  def style(self) -> Optional[QStyle]:
    """
    Calls Qt's 'QStyle *QGraphicsScene::style() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#style

    Returns
    -------

    Optional[QStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStyle *QGraphicsScene::style() const
    address = self.uglySide.call('ritual_ZNK14QGraphicsScene5styleEv')
    from . import QStyle
    return QStyle._cuteAt(address)

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QGraphicsScene::font() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QGraphicsScene::font() const
    address = self.uglySide.call('ritual_ZNK14QGraphicsScene4fontEv')
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def palette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QGraphicsScene::palette() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#palette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QGraphicsScene::palette() const
    address = self.uglySide.call('ritual_ZNK14QGraphicsScene7paletteEv')
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsScene::isActive() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#isActive
    """
    #  bool QGraphicsScene::isActive() const
    return self.uglySide.call('ritual_ZNK14QGraphicsScene8isActiveEv')

  def activePanel(self) -> Optional[QGraphicsItem]:
    """
    Calls Qt's 'QGraphicsItem *QGraphicsScene::activePanel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#activePanel

    Returns
    -------

    Optional[QGraphicsItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItem *QGraphicsScene::activePanel() const
    address = self.uglySide.call('ritual_ZNK14QGraphicsScene11activePanelEv')
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  def activeWindow(self) -> Optional[QGraphicsWidget]:
    """
    Calls Qt's 'QGraphicsWidget *QGraphicsScene::activeWindow() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#activeWindow

    Returns
    -------

    Optional[QGraphicsWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsWidget *QGraphicsScene::activeWindow() const
    address = self.uglySide.call(
        'ritual_ZNK14QGraphicsScene12activeWindowEv',
    )
    from . import QGraphicsWidget
    return QGraphicsWidget._cuteAt(address)

  def minimumRenderSize(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsScene::minimumRenderSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#minimumRenderSize
    """
    #  qreal QGraphicsScene::minimumRenderSize() const
    return self.uglySide.call(
        'ritual_ZNK14QGraphicsScene17minimumRenderSizeEv',
    )

  def focusOnTouch(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsScene::focusOnTouch() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#focusOnTouch
    """
    #  bool QGraphicsScene::focusOnTouch() const
    return self.uglySide.call('ritual_ZNK14QGraphicsScene12focusOnTouchEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRectF)
  def setSceneRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setSceneRect(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#setSceneRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGraphicsScene::setSceneRect(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene12setSceneRectERK6QRectF',
        self._valueOf(rect),
    )

  @overload(float, float, float, float)
  def setSceneRect(self, x: float, y: float, w: float, h: float) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setSceneRect(qreal x, qreal y, qreal w,
    qreal h)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#setSceneRect

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.
    """
    #  void QGraphicsScene::setSceneRect(qreal x, qreal y, qreal w, qreal h)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene12setSceneRectEdddd', x, y, w, h,
    )

  @overload(ItemIndexMethod)
  def setItemIndexMethod(self, method: ItemIndexMethod) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setItemIndexMethod(ItemIndexMethod
    method)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#setItemIndexMethod

    Parameters
    ----------

    method : ItemIndexMethod
      Passed on as its number.
    """
    #  void QGraphicsScene::setItemIndexMethod(ItemIndexMethod method)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene18setItemIndexMethodENS_15ItemIndexMethod'
        'E',
        method.value,
    )

  @overload(int)
  def setBspTreeDepth(self, depth: int) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setBspTreeDepth(int depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#setBspTreeDepth

    Parameters
    ----------

    depth : int
      Passed on as it is.

    Raises
    ------

    OverflowError
      'depth' is more than 29: Qt's count of the parts of the tree
      overflows an int.

    MemoryError
      The system has no room for so deep a tree: C++ would end the program
      the next time the scene looks for an item.
    """
    #  void QGraphicsScene::setBspTreeDepth(int depth)
    if depth > 29:
      infoSpec = """Qt counts the 2 ** (depth + 1) parts of the tree of
      a scene in an int, which holds them up to a depth of 29, not %d."""
      raise OverflowError(' '.join((infoSpec % depth).split()))
    if depth > 0:
      self._roomFor(1 << depth, 56, 'QGraphicsScene::setBspTreeDepth')
    self.uglySide.call('ritual_ZN14QGraphicsScene15setBspTreeDepthEi', depth)

  @overload(QPainterPath, QTransform)
  def setSelectionArea(
      self,
      path: QPainterPath,
      deviceTransform: QTransform,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setSelectionArea(const QPainterPath
    &path, const QTransform &deviceTransform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#setSelectionArea

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    deviceTransform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QGraphicsScene::setSelectionArea(const QPainterPath &path, const
    #      QTransform &deviceTransform)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene16setSelectionAreaERK12QPainterPathRK10QT'
        'ransform',
        self._valueOf(path), self._valueOf(deviceTransform),
    )

  @overload(QPainterPath)
  @overload(QPainterPath, Qt.ItemSelectionOperation)
  @overload(QPainterPath, Qt.ItemSelectionOperation, Qt.ItemSelectionMode)
  @overload(
      QPainterPath, Qt.ItemSelectionOperation, Qt.ItemSelectionMode,
      QTransform,
  )
  def setSelectionArea(
      self,
      path: QPainterPath,
      selectionOperation: Qt.ItemSelectionOperation = (
          Qt.ItemSelectionOperation.ReplaceSelection),
      mode: Qt.ItemSelectionMode = Qt.ItemSelectionMode.IntersectsItemShape,
      deviceTransform: Optional[QTransform] = None,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setSelectionArea(const QPainterPath
    &path, Qt::ItemSelectionOperation selectionOperation,
    Qt::ItemSelectionMode mode, const QTransform &deviceTransform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#setSelectionArea

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    selectionOperation : Qt.ItemSelectionOperation
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ItemSelectionOperation.ReplaceSelection.

    mode : Qt.ItemSelectionMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ItemSelectionMode.IntersectsItemShape.

    deviceTransform : Optional[QTransform]
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own. May be left out, as in Qt: a new 'QTransform()' is then passed on.
    """
    #  void QGraphicsScene::setSelectionArea(const QPainterPath &path,
    #      Qt::ItemSelectionOperation selectionOperation,
    #      Qt::ItemSelectionMode mode, const QTransform &deviceTransform)
    if deviceTransform is None:
      from ..QtGui import QTransform
      deviceTransform = QTransform()
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene16setSelectionAreaERK12QPainterPathN2Qt22'
        'ItemSelectionOperationENS3_17ItemSelectionModeERK10QTransform',
        self._valueOf(path), selectionOperation.value, mode.value,
        self._valueOf(deviceTransform),
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  @overload(QGraphicsItem, Qt.FocusReason)
  @overload(NoneType, Qt.FocusReason)
  def setFocusItem(
      self,
      item: Optional[QGraphicsItem],
      focusReason: Qt.FocusReason = Qt.FocusReason.OtherFocusReason,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setFocusItem(QGraphicsItem *item,
    Qt::FocusReason focusReason)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#setFocusItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    focusReason : Qt.FocusReason
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.FocusReason.OtherFocusReason.
    """
    #  void QGraphicsScene::setFocusItem(QGraphicsItem *item, Qt::FocusReason
    #      focusReason)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene12setFocusItemEP13QGraphicsItemN2Qt11Focu'
        'sReasonE',
        self._addressOf(item, 'QGraphicsItem'), focusReason.value,
    )

  @overload()
  @overload(Qt.FocusReason)
  def setFocus(
      self,
      focusReason: Qt.FocusReason = Qt.FocusReason.OtherFocusReason,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setFocus(Qt::FocusReason focusReason)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#setFocus

    Parameters
    ----------

    focusReason : Qt.FocusReason
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.FocusReason.OtherFocusReason.
    """
    #  void QGraphicsScene::setFocus(Qt::FocusReason focusReason)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene8setFocusEN2Qt11FocusReasonE',
        focusReason.value,
    )

  @overload(bool)
  def setStickyFocus(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setStickyFocus(bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#setStickyFocus

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QGraphicsScene::setStickyFocus(bool enabled)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene14setStickyFocusEb', enabled,
    )

  @overload(QBrush)
  def setBackgroundBrush(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setBackgroundBrush(const QBrush
    &brush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#setBackgroundBrush

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QGraphicsScene::setBackgroundBrush(const QBrush &brush)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene18setBackgroundBrushERK6QBrush',
        self._valueOf(brush),
    )

  @overload(QBrush)
  def setForegroundBrush(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setForegroundBrush(const QBrush
    &brush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#setForegroundBrush

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QGraphicsScene::setForegroundBrush(const QBrush &brush)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene18setForegroundBrushERK6QBrush',
        self._valueOf(brush),
    )

  @overload(QStyle)
  @overload(NoneType)
  def setStyle(self, style: Optional[QStyle]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setStyle(QStyle *style)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#setStyle

    Parameters
    ----------

    style : Optional[QStyle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::setStyle(QStyle *style)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene8setStyleEP6QStyle',
        self._addressOf(style),
    )

  @overload(QFont)
  def setFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setFont(const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#setFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QGraphicsScene::setFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene7setFontERK5QFont', self._valueOf(font),
    )

  @overload(QPalette)
  def setPalette(self, palette: QPalette) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setPalette(const QPalette &palette)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#setPalette

    Parameters
    ----------

    palette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QGraphicsScene::setPalette(const QPalette &palette)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene10setPaletteERK8QPalette',
        self._valueOf(palette),
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  def setActivePanel(self, item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setActivePanel(QGraphicsItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#setActivePanel

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::setActivePanel(QGraphicsItem *item)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene14setActivePanelEP13QGraphicsItem',
        self._addressOf(item, 'QGraphicsItem'),
    )

  @overload(QGraphicsWidget)
  @overload(NoneType)
  def setActiveWindow(self, widget: Optional[QGraphicsWidget]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setActiveWindow(QGraphicsWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#setActiveWindow

    Parameters
    ----------

    widget : Optional[QGraphicsWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::setActiveWindow(QGraphicsWidget *widget)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene15setActiveWindowEP15QGraphicsWidget',
        self._addressOf(widget),
    )

  @overload(float)
  def setMinimumRenderSize(self, minSize: float) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setMinimumRenderSize(qreal minSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#setMinimumRenderSize

    Parameters
    ----------

    minSize : float
      Passed on as it is.
    """
    #  void QGraphicsScene::setMinimumRenderSize(qreal minSize)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene20setMinimumRenderSizeEd', minSize,
    )

  @overload(bool)
  def setFocusOnTouch(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QGraphicsScene::setFocusOnTouch(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#setFocusOnTouch

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QGraphicsScene::setFocusOnTouch(bool enabled)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene15setFocusOnTouchEb', enabled,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QGraphicsScene::QGraphicsScene(QObject *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#QGraphicsScene

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QGraphicsScene::QGraphicsScene(QObject *parent)
    self._noteCreation(QGraphicsScene, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QGraphicsSceneC1EP7QObject',
        self._addressOf(parent),
    ))

  @overload(QRectF)
  @overload(QRectF, QObject)
  @overload(QRectF, NoneType)
  def __init__(
      self,
      sceneRect: QRectF,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QGraphicsScene::QGraphicsScene(const QRectF &sceneRect,
    QObject *parent)' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#QGraphicsScene

    Parameters
    ----------

    sceneRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QGraphicsScene::QGraphicsScene(const QRectF &sceneRect, QObject
    #      *parent)
    self._noteCreation(QGraphicsScene, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QGraphicsSceneC1ERK6QRectFP7QObject',
        self._valueOf(sceneRect), self._addressOf(parent),
    ))

  @overload(float, float, float, float)
  @overload(float, float, float, float, QObject)
  @overload(float, float, float, float, NoneType)
  def __init__(
      self,
      x: float,
      y: float,
      width: float,
      height: float,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QGraphicsScene::QGraphicsScene(qreal x, qreal y, qreal width,
    qreal height, QObject *parent)' at once: Qt watches the object from then
    on.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#QGraphicsScene

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    width : float
      Passed on as it is.

    height : float
      Passed on as it is.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QGraphicsScene::QGraphicsScene(qreal x, qreal y, qreal width, qreal
    #      height, QObject *parent)
    self._noteCreation(QGraphicsScene, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QGraphicsSceneC1EddddP7QObject',
        x, y, width, height, self._addressOf(parent),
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

  @overload(QPainter)
  @overload(NoneType)
  @overload(QPainter, QRectF)
  @overload(NoneType, QRectF)
  @overload(QPainter, QRectF, QRectF)
  @overload(NoneType, QRectF, QRectF)
  @overload(QPainter, QRectF, QRectF, Qt.AspectRatioMode)
  @overload(NoneType, QRectF, QRectF, Qt.AspectRatioMode)
  def render(
      self,
      painter: Optional[QPainter],
      target: Optional[QRectF] = None,
      source: Optional[QRectF] = None,
      aspectRatioMode: Qt.AspectRatioMode = (
          Qt.AspectRatioMode.KeepAspectRatio),
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::render(QPainter *painter, const QRectF
    &target, const QRectF &source, Qt::AspectRatioMode aspectRatioMode)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#render

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.

    source : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.

    aspectRatioMode : Qt.AspectRatioMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.AspectRatioMode.KeepAspectRatio.
    """
    #  void QGraphicsScene::render(QPainter *painter, const QRectF &target,
    #      const QRectF &source, Qt::AspectRatioMode aspectRatioMode)
    if target is None:
      from ..QtCore import QRectF
      target = QRectF()
    if source is None:
      from ..QtCore import QRectF
      source = QRectF()
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene6renderEP8QPainterRK6QRectFS4_N2Qt15Aspec'
        'tRatioModeE',
        self._addressOf(painter), self._valueOf(target),
        self._valueOf(source), aspectRatioMode.value,
    )

  @overload(QList[QGraphicsItem])
  def createItemGroup(
      self,
      items: QList[QGraphicsItem],
  ) -> Optional[QGraphicsItemGroup]:
    """
    Calls Qt's 'QGraphicsItemGroup *QGraphicsScene::createItemGroup(const
    QList<QGraphicsItem *> &items)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#createItemGroup

    Parameters
    ----------

    items : QList[QGraphicsItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QGraphicsItemGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItemGroup *QGraphicsScene::createItemGroup(const
    #      QList<QGraphicsItem *> &items)
    #  By a ritual by hand, as Qt does it: the group tells of its end; see
    #  'Ugly.noteEnd' (2026-12-23, the ledger's P223). The outermost go
    #  first: Qt puts the group beside the first of them, and with a child
    #  before its parent it would put the parent into the group and the group
    #  into the parent (the ledger's P231).
    from . import QGraphicsItem, QGraphicsItemGroup
    items = [each for each in items if each is not None]
    items.sort(key=lambda each: Rituals.callFrom(
        'QtWidgets', 'ritual_cute_item_depth',
        each._addressAs('QGraphicsItem')))
    items = QList[QGraphicsItem](items)
    address = self.uglySide.call(
        'ritual_cute_scene_create_item_group', self._valueOf(items))
    return QGraphicsItemGroup._cuteAt(address)

  @overload(QGraphicsItemGroup)
  @overload(NoneType)
  def destroyItemGroup(self, group: Optional[QGraphicsItemGroup]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::destroyItemGroup(QGraphicsItemGroup
    *group)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#destroyItemGroup

    Parameters
    ----------

    group : Optional[QGraphicsItemGroup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::destroyItemGroup(QGraphicsItemGroup *group)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene16destroyItemGroupEP18QGraphicsItemGroup',
        self._addressOf(group),
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  def addItem(self, item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::addItem(QGraphicsItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::addItem(QGraphicsItem *item)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene7addItemEP13QGraphicsItem',
        self._addressOf(item, 'QGraphicsItem'),
    )

  @overload(QRectF)
  @overload(QRectF, QPen)
  @overload(QRectF, QPen, QBrush)
  def addEllipse(
      self,
      rect: QRectF,
      pen: Optional[QPen] = None,
      brush: Optional[QBrush] = None,
  ) -> Optional[QGraphicsEllipseItem]:
    """
    Calls Qt's 'QGraphicsEllipseItem *QGraphicsScene::addEllipse(const QRectF
    &rect, const QPen &pen, const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addEllipse

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    pen : Optional[QPen]
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
      May be left out, as in Qt: a new 'QPen()' is then passed on.

    brush : Optional[QBrush]
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own. May be left out, as in Qt: a new 'QBrush()' is then passed on.

    Returns
    -------

    Optional[QGraphicsEllipseItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsEllipseItem *QGraphicsScene::addEllipse(const QRectF &rect,
    #      const QPen &pen, const QBrush &brush)
    if pen is None:
      from ..QtGui import QPen
      pen = QPen()
    if brush is None:
      from ..QtGui import QBrush
      brush = QBrush()
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsEllipseItem
    item = QGraphicsEllipseItem(rect)
    item.setPen(pen)
    item.setBrush(brush)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(float, float, float, float)
  @overload(float, float, float, float, QPen)
  @overload(float, float, float, float, QPen, QBrush)
  def addEllipse(
      self,
      x: float,
      y: float,
      w: float,
      h: float,
      pen: Optional[QPen] = None,
      brush: Optional[QBrush] = None,
  ) -> Optional[QGraphicsEllipseItem]:
    """
    Calls Qt's 'QGraphicsEllipseItem *QGraphicsScene::addEllipse(qreal x,
    qreal y, qreal w, qreal h, const QPen &pen, const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addEllipse

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.

    pen : Optional[QPen]
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
      May be left out, as in Qt: a new 'QPen()' is then passed on.

    brush : Optional[QBrush]
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own. May be left out, as in Qt: a new 'QBrush()' is then passed on.

    Returns
    -------

    Optional[QGraphicsEllipseItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsEllipseItem *QGraphicsScene::addEllipse(qreal x, qreal y,
    #      qreal w, qreal h, const QPen &pen, const QBrush &brush)
    if pen is None:
      from ..QtGui import QPen
      pen = QPen()
    if brush is None:
      from ..QtGui import QBrush
      brush = QBrush()
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsEllipseItem
    item = QGraphicsEllipseItem(x, y, w, h)
    item.setPen(pen)
    item.setBrush(brush)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(QLineF)
  @overload(QLineF, QPen)
  def addLine(
      self,
      line: QLineF,
      pen: Optional[QPen] = None,
  ) -> Optional[QGraphicsLineItem]:
    """
    Calls Qt's 'QGraphicsLineItem *QGraphicsScene::addLine(const QLineF
    &line, const QPen &pen)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addLine

    Parameters
    ----------

    line : QLineF
      Passed on as a value: Qt reads the C++ QLineF, which stays Python's
      own.

    pen : Optional[QPen]
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
      May be left out, as in Qt: a new 'QPen()' is then passed on.

    Returns
    -------

    Optional[QGraphicsLineItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsLineItem *QGraphicsScene::addLine(const QLineF &line, const
    #      QPen &pen)
    if pen is None:
      from ..QtGui import QPen
      pen = QPen()
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsLineItem
    item = QGraphicsLineItem(line)
    item.setPen(pen)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(float, float, float, float)
  @overload(float, float, float, float, QPen)
  def addLine(
      self,
      x1: float,
      y1: float,
      x2: float,
      y2: float,
      pen: Optional[QPen] = None,
  ) -> Optional[QGraphicsLineItem]:
    """
    Calls Qt's 'QGraphicsLineItem *QGraphicsScene::addLine(qreal x1, qreal
    y1, qreal x2, qreal y2, const QPen &pen)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addLine

    Parameters
    ----------

    x1 : float
      Passed on as it is.

    y1 : float
      Passed on as it is.

    x2 : float
      Passed on as it is.

    y2 : float
      Passed on as it is.

    pen : Optional[QPen]
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
      May be left out, as in Qt: a new 'QPen()' is then passed on.

    Returns
    -------

    Optional[QGraphicsLineItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsLineItem *QGraphicsScene::addLine(qreal x1, qreal y1, qreal
    #      x2, qreal y2, const QPen &pen)
    if pen is None:
      from ..QtGui import QPen
      pen = QPen()
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsLineItem
    item = QGraphicsLineItem(x1, y1, x2, y2)
    item.setPen(pen)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(QPainterPath)
  @overload(QPainterPath, QPen)
  @overload(QPainterPath, QPen, QBrush)
  def addPath(
      self,
      path: QPainterPath,
      pen: Optional[QPen] = None,
      brush: Optional[QBrush] = None,
  ) -> Optional[QGraphicsPathItem]:
    """
    Calls Qt's 'QGraphicsPathItem *QGraphicsScene::addPath(const QPainterPath
    &path, const QPen &pen, const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    pen : Optional[QPen]
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
      May be left out, as in Qt: a new 'QPen()' is then passed on.

    brush : Optional[QBrush]
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own. May be left out, as in Qt: a new 'QBrush()' is then passed on.

    Returns
    -------

    Optional[QGraphicsPathItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsPathItem *QGraphicsScene::addPath(const QPainterPath &path,
    #      const QPen &pen, const QBrush &brush)
    if pen is None:
      from ..QtGui import QPen
      pen = QPen()
    if brush is None:
      from ..QtGui import QBrush
      brush = QBrush()
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsPathItem
    item = QGraphicsPathItem(path)
    item.setPen(pen)
    item.setBrush(brush)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(QPixmap)
  def addPixmap(self, pixmap: QPixmap) -> Optional[QGraphicsPixmapItem]:
    """
    Calls Qt's 'QGraphicsPixmapItem *QGraphicsScene::addPixmap(const QPixmap
    &pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addPixmap

    Parameters
    ----------

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    Returns
    -------

    Optional[QGraphicsPixmapItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsPixmapItem *QGraphicsScene::addPixmap(const QPixmap &pixmap)
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsPixmapItem
    item = QGraphicsPixmapItem(pixmap)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(QPolygonF)
  @overload(QPolygonF, QPen)
  @overload(QPolygonF, QPen, QBrush)
  def addPolygon(
      self,
      polygon: QPolygonF,
      pen: Optional[QPen] = None,
      brush: Optional[QBrush] = None,
  ) -> Optional[QGraphicsPolygonItem]:
    """
    Calls Qt's 'QGraphicsPolygonItem *QGraphicsScene::addPolygon(const
    QPolygonF &polygon, const QPen &pen, const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addPolygon

    Parameters
    ----------

    polygon : QPolygonF
      Passed on as a value: Qt reads the C++ QPolygonF, which stays Python's
      own.

    pen : Optional[QPen]
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
      May be left out, as in Qt: a new 'QPen()' is then passed on.

    brush : Optional[QBrush]
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own. May be left out, as in Qt: a new 'QBrush()' is then passed on.

    Returns
    -------

    Optional[QGraphicsPolygonItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsPolygonItem *QGraphicsScene::addPolygon(const QPolygonF
    #      &polygon, const QPen &pen, const QBrush &brush)
    if pen is None:
      from ..QtGui import QPen
      pen = QPen()
    if brush is None:
      from ..QtGui import QBrush
      brush = QBrush()
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsPolygonItem
    item = QGraphicsPolygonItem(polygon)
    item.setPen(pen)
    item.setBrush(brush)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(QRectF)
  @overload(QRectF, QPen)
  @overload(QRectF, QPen, QBrush)
  def addRect(
      self,
      rect: QRectF,
      pen: Optional[QPen] = None,
      brush: Optional[QBrush] = None,
  ) -> Optional[QGraphicsRectItem]:
    """
    Calls Qt's 'QGraphicsRectItem *QGraphicsScene::addRect(const QRectF
    &rect, const QPen &pen, const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    pen : Optional[QPen]
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
      May be left out, as in Qt: a new 'QPen()' is then passed on.

    brush : Optional[QBrush]
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own. May be left out, as in Qt: a new 'QBrush()' is then passed on.

    Returns
    -------

    Optional[QGraphicsRectItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsRectItem *QGraphicsScene::addRect(const QRectF &rect, const
    #      QPen &pen, const QBrush &brush)
    if pen is None:
      from ..QtGui import QPen
      pen = QPen()
    if brush is None:
      from ..QtGui import QBrush
      brush = QBrush()
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsRectItem
    item = QGraphicsRectItem(rect)
    item.setPen(pen)
    item.setBrush(brush)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(float, float, float, float)
  @overload(float, float, float, float, QPen)
  @overload(float, float, float, float, QPen, QBrush)
  def addRect(
      self,
      x: float,
      y: float,
      w: float,
      h: float,
      pen: Optional[QPen] = None,
      brush: Optional[QBrush] = None,
  ) -> Optional[QGraphicsRectItem]:
    """
    Calls Qt's 'QGraphicsRectItem *QGraphicsScene::addRect(qreal x, qreal y,
    qreal w, qreal h, const QPen &pen, const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addRect

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.

    pen : Optional[QPen]
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
      May be left out, as in Qt: a new 'QPen()' is then passed on.

    brush : Optional[QBrush]
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own. May be left out, as in Qt: a new 'QBrush()' is then passed on.

    Returns
    -------

    Optional[QGraphicsRectItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsRectItem *QGraphicsScene::addRect(qreal x, qreal y, qreal w,
    #      qreal h, const QPen &pen, const QBrush &brush)
    if pen is None:
      from ..QtGui import QPen
      pen = QPen()
    if brush is None:
      from ..QtGui import QBrush
      brush = QBrush()
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsRectItem
    item = QGraphicsRectItem(x, y, w, h)
    item.setPen(pen)
    item.setBrush(brush)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(str)
  @overload(str, QFont)
  def addText(
      self,
      text: str,
      font: Optional[QFont] = None,
  ) -> Optional[QGraphicsTextItem]:
    """
    Calls Qt's 'QGraphicsTextItem *QGraphicsScene::addText(const QString
    &text, const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    font : Optional[QFont]
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
      May be left out, as in Qt: a new 'QFont()' is then passed on.

    Returns
    -------

    Optional[QGraphicsTextItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsTextItem *QGraphicsScene::addText(const QString &text, const
    #      QFont &font)
    if font is None:
      from ..QtGui import QFont
      font = QFont()
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsTextItem
    item = QGraphicsTextItem(text)
    item.setFont(font)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(str)
  @overload(str, QFont)
  def addSimpleText(
      self,
      text: str,
      font: Optional[QFont] = None,
  ) -> Optional[QGraphicsSimpleTextItem]:
    """
    Calls Qt's 'QGraphicsSimpleTextItem *QGraphicsScene::addSimpleText(const
    QString &text, const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addSimpleText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    font : Optional[QFont]
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
      May be left out, as in Qt: a new 'QFont()' is then passed on.

    Returns
    -------

    Optional[QGraphicsSimpleTextItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsSimpleTextItem *QGraphicsScene::addSimpleText(const QString
    #      &text, const QFont &font)
    if font is None:
      from ..QtGui import QFont
      font = QFont()
    #  As Qt does it, by an item that tells of its end; see 'Ugly.noteEnd'.
    from . import QGraphicsSimpleTextItem
    item = QGraphicsSimpleTextItem(text)
    item.setFont(font)
    QGraphicsScene.addItem(self, item)
    return item

  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, Qt.WindowFlags)
  @overload(NoneType, Qt.WindowFlags)
  def addWidget(
      self,
      widget: Optional[QWidget],
      wFlags: Qt.WindowFlags = Qt.WindowFlags(),
  ) -> Optional[QGraphicsProxyWidget]:
    """
    Calls Qt's 'QGraphicsProxyWidget *QGraphicsScene::addWidget(QWidget
    *widget, Qt::WindowFlags wFlags)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#addWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    wFlags : Qt.WindowFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.WindowFlags().

    Returns
    -------

    Optional[QGraphicsProxyWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsProxyWidget *QGraphicsScene::addWidget(QWidget *widget,
    #      Qt::WindowFlags wFlags)
    address = self.uglySide.call(
        'ritual_ZN14QGraphicsScene9addWidgetEP7QWidget6QFlagsIN2Qt10WindowT'
        'ypeEE',
        self._addressOf(widget), wFlags.value,
    )
    from . import QGraphicsProxyWidget
    return QGraphicsProxyWidget._cuteAt(address)

  @overload(QGraphicsItem)
  @overload(NoneType)
  def removeItem(self, item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::removeItem(QGraphicsItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#removeItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::removeItem(QGraphicsItem *item)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene10removeItemEP13QGraphicsItem',
        self._addressOf(item, 'QGraphicsItem'),
    )

  def clearFocus(self) -> None:
    """
    Calls Qt's 'void QGraphicsScene::clearFocus()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#clearFocus
    """
    #  void QGraphicsScene::clearFocus()
    self.uglySide.call('ritual_ZN14QGraphicsScene10clearFocusEv')

  @overload(float, float, float, float)
  def update(self, x: float, y: float, w: float, h: float) -> None:
    """
    Calls Qt's 'void QGraphicsScene::update(qreal x, qreal y, qreal w, qreal
    h)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#update

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.
    """
    #  void QGraphicsScene::update(qreal x, qreal y, qreal w, qreal h)
    self.uglySide.call('ritual_ZN14QGraphicsScene6updateEdddd', x, y, w, h)

  @overload()
  @overload(QRectF)
  def update(self, rect: Optional[QRectF] = None) -> None:
    """
    Calls Qt's 'void QGraphicsScene::update(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#update

    Parameters
    ----------

    rect : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.
    """
    #  void QGraphicsScene::update(const QRectF &rect)
    if rect is None:
      from ..QtCore import QRectF
      rect = QRectF()
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene6updateERK6QRectF', self._valueOf(rect),
    )

  @overload(float, float, float, float)
  @overload(float, float, float, float, SceneLayers)
  def invalidate(
      self,
      x: float,
      y: float,
      w: float,
      h: float,
      layers: SceneLayers = SceneLayers.AllLayers,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::invalidate(qreal x, qreal y, qreal w,
    qreal h, SceneLayers layers)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#invalidate

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.

    layers : SceneLayers
      Passed on as its number. May be left out, as in Qt: it is then
      SceneLayers.AllLayers.
    """
    #  void QGraphicsScene::invalidate(qreal x, qreal y, qreal w, qreal h,
    #      SceneLayers layers)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene10invalidateEdddd6QFlagsINS_10SceneLayerE'
        'E',
        x, y, w, h, layers.value,
    )

  @overload()
  @overload(QRectF)
  @overload(QRectF, SceneLayers)
  def invalidate(
      self,
      rect: Optional[QRectF] = None,
      layers: SceneLayers = SceneLayers.AllLayers,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::invalidate(const QRectF &rect,
    SceneLayers layers)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#invalidate

    Parameters
    ----------

    rect : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.

    layers : SceneLayers
      Passed on as its number. May be left out, as in Qt: it is then
      SceneLayers.AllLayers.
    """
    #  void QGraphicsScene::invalidate(const QRectF &rect, SceneLayers
    #      layers)
    if rect is None:
      from ..QtCore import QRectF
      rect = QRectF()
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene10invalidateERK6QRectF6QFlagsINS_10SceneL'
        'ayerEE',
        self._valueOf(rect), layers.value,
    )

  @overload(QGraphicsItem, QEvent)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def sendEvent(
      self,
      item: Optional[QGraphicsItem],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QGraphicsScene::sendEvent(QGraphicsItem *item, QEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#sendEvent

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsScene::sendEvent(QGraphicsItem *item, QEvent *event)
    return self.uglySide.call(
        'ritual_ZN14QGraphicsScene9sendEventEP13QGraphicsItemP6QEvent',
        self._addressOf(item, 'QGraphicsItem'), self._addressOf(event),
    )

  def advance(self) -> None:
    """
    Calls Qt's 'void QGraphicsScene::advance()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#advance
    """
    #  void QGraphicsScene::advance()
    self.uglySide.call('ritual_ZN14QGraphicsScene7advanceEv')

  def clearSelection(self) -> None:
    """
    Calls Qt's 'void QGraphicsScene::clearSelection()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#clearSelection
    """
    #  void QGraphicsScene::clearSelection()
    self.uglySide.call('ritual_ZN14QGraphicsScene14clearSelectionEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QGraphicsScene::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#clear
    """
    #  void QGraphicsScene::clear()
    self.uglySide.call('ritual_ZN14QGraphicsScene5clearEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QGraphicsScene::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsScene::event(QEvent *event)
    ritual = 'ritual_ZN14QGraphicsScene5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QGraphicsScene5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def eventFilter(
      self,
      watched: Optional[QObject],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QGraphicsScene::eventFilter(QObject *watched, QEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#eventFilter

    Parameters
    ----------

    watched : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsScene::eventFilter(QObject *watched, QEvent *event)
    ritual = 'ritual_ZN14QGraphicsScene11eventFilterEP7QObjectP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QGraphicsScene11eventFilterEP7QObjectP6QEvent'
    return self.uglySide.call(
        ritual, self._addressOf(watched), self._addressOf(event),
    )

  @overload(QGraphicsSceneContextMenuEvent)
  @overload(NoneType)
  def contextMenuEvent(
      self,
      event: Optional[QGraphicsSceneContextMenuEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScene::contextMenuEvent(QGraphicsSceneContextMenuEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#contextMenuEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneContextMenuEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::contextMenuEvent(QGraphicsSceneContextMenuEvent
    #      *event)
    ritual = (
        'ritual_ZN14QGraphicsScene16contextMenuEventEP30QGraphicsSceneConte'
        'xtMenuEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene16contextMenuEventEP30QGraphicsScen'
          'eContextMenuEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneDragDropEvent)
  @overload(NoneType)
  def dragEnterEvent(
      self,
      event: Optional[QGraphicsSceneDragDropEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScene::dragEnterEvent(QGraphicsSceneDragDropEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#dragEnterEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneDragDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::dragEnterEvent(QGraphicsSceneDragDropEvent
    #      *event)
    ritual = (
        'ritual_ZN14QGraphicsScene14dragEnterEventEP27QGraphicsSceneDragDro'
        'pEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene14dragEnterEventEP27QGraphicsSceneD'
          'ragDropEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneDragDropEvent)
  @overload(NoneType)
  def dragMoveEvent(
      self,
      event: Optional[QGraphicsSceneDragDropEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScene::dragMoveEvent(QGraphicsSceneDragDropEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#dragMoveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneDragDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
    ritual = (
        'ritual_ZN14QGraphicsScene13dragMoveEventEP27QGraphicsSceneDragDrop'
        'Event')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene13dragMoveEventEP27QGraphicsSceneDr'
          'agDropEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneDragDropEvent)
  @overload(NoneType)
  def dragLeaveEvent(
      self,
      event: Optional[QGraphicsSceneDragDropEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScene::dragLeaveEvent(QGraphicsSceneDragDropEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#dragLeaveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneDragDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::dragLeaveEvent(QGraphicsSceneDragDropEvent
    #      *event)
    ritual = (
        'ritual_ZN14QGraphicsScene14dragLeaveEventEP27QGraphicsSceneDragDro'
        'pEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene14dragLeaveEventEP27QGraphicsSceneD'
          'ragDropEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneDragDropEvent)
  @overload(NoneType)
  def dropEvent(self, event: Optional[QGraphicsSceneDragDropEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::dropEvent(QGraphicsSceneDragDropEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#dropEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneDragDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::dropEvent(QGraphicsSceneDragDropEvent *event)
    ritual = (
        'ritual_ZN14QGraphicsScene9dropEventEP27QGraphicsSceneDragDropEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene9dropEventEP27QGraphicsSceneDragDro'
          'pEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QFocusEvent)
  @overload(NoneType)
  def focusInEvent(self, event: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::focusInEvent(QFocusEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#focusInEvent

    Parameters
    ----------

    event : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::focusInEvent(QFocusEvent *event)
    ritual = 'ritual_ZN14QGraphicsScene12focusInEventEP11QFocusEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QGraphicsScene12focusInEventEP11QFocusEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QFocusEvent)
  @overload(NoneType)
  def focusOutEvent(self, event: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::focusOutEvent(QFocusEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#focusOutEvent

    Parameters
    ----------

    event : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::focusOutEvent(QFocusEvent *event)
    ritual = 'ritual_ZN14QGraphicsScene13focusOutEventEP11QFocusEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QGraphicsScene13focusOutEventEP11QFocusEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneHelpEvent)
  @overload(NoneType)
  def helpEvent(self, event: Optional[QGraphicsSceneHelpEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::helpEvent(QGraphicsSceneHelpEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#helpEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHelpEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::helpEvent(QGraphicsSceneHelpEvent *event)
    ritual = 'ritual_ZN14QGraphicsScene9helpEventEP23QGraphicsSceneHelpEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene9helpEventEP23QGraphicsSceneHelpEve'
          'nt')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyPressEvent(self, event: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::keyPressEvent(QKeyEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#keyPressEvent

    Parameters
    ----------

    event : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::keyPressEvent(QKeyEvent *event)
    ritual = 'ritual_ZN14QGraphicsScene13keyPressEventEP9QKeyEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QGraphicsScene13keyPressEventEP9QKeyEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyReleaseEvent(self, event: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::keyReleaseEvent(QKeyEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#keyReleaseEvent

    Parameters
    ----------

    event : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::keyReleaseEvent(QKeyEvent *event)
    ritual = 'ritual_ZN14QGraphicsScene15keyReleaseEventEP9QKeyEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QGraphicsScene15keyReleaseEventEP9QKeyEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mousePressEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::mousePressEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::mousePressEvent(QGraphicsSceneMouseEvent *event)
    ritual = (
        'ritual_ZN14QGraphicsScene15mousePressEventEP24QGraphicsSceneMouseE'
        'vent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene15mousePressEventEP24QGraphicsScene'
          'MouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mouseMoveEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::mouseMoveEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#mouseMoveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
    ritual = (
        'ritual_ZN14QGraphicsScene14mouseMoveEventEP24QGraphicsSceneMouseEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene14mouseMoveEventEP24QGraphicsSceneM'
          'ouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScene::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#mouseReleaseEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::mouseReleaseEvent(QGraphicsSceneMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN14QGraphicsScene17mouseReleaseEventEP24QGraphicsSceneMous'
        'eEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene17mouseReleaseEventEP24QGraphicsSce'
          'neMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def mouseDoubleClickEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsScene::mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#mouseDoubleClickEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN14QGraphicsScene21mouseDoubleClickEventEP24QGraphicsScene'
        'MouseEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene21mouseDoubleClickEventEP24QGraphic'
          'sSceneMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QGraphicsSceneWheelEvent)
  @overload(NoneType)
  def wheelEvent(self, event: Optional[QGraphicsSceneWheelEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::wheelEvent(QGraphicsSceneWheelEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#wheelEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneWheelEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::wheelEvent(QGraphicsSceneWheelEvent *event)
    ritual = (
        'ritual_ZN14QGraphicsScene10wheelEventEP24QGraphicsSceneWheelEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene10wheelEventEP24QGraphicsSceneWheel'
          'Event')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QInputMethodEvent)
  @overload(NoneType)
  def inputMethodEvent(self, event: Optional[QInputMethodEvent]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::inputMethodEvent(QInputMethodEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#inputMethodEvent

    Parameters
    ----------

    event : Optional[QInputMethodEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsScene::inputMethodEvent(QInputMethodEvent *event)
    ritual = (
        'ritual_ZN14QGraphicsScene16inputMethodEventEP17QInputMethodEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene16inputMethodEventEP17QInputMethodE'
          'vent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QPainter, QRectF)
  @overload(NoneType, QRectF)
  def drawBackground(
      self,
      painter: Optional[QPainter],
      rect: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::drawBackground(QPainter *painter, const
    QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#drawBackground

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGraphicsScene::drawBackground(QPainter *painter, const QRectF
    #      &rect)
    ritual = 'ritual_ZN14QGraphicsScene14drawBackgroundEP8QPainterRK6QRectF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene14drawBackgroundEP8QPainterRK6QRect'
          'F')
    self.uglySide.call(ritual, self._addressOf(painter), self._valueOf(rect))

  @overload(QPainter, QRectF)
  @overload(NoneType, QRectF)
  def drawForeground(
      self,
      painter: Optional[QPainter],
      rect: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::drawForeground(QPainter *painter, const
    QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#drawForeground

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGraphicsScene::drawForeground(QPainter *painter, const QRectF
    #      &rect)
    ritual = 'ritual_ZN14QGraphicsScene14drawForegroundEP8QPainterRK6QRectF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene14drawForegroundEP8QPainterRK6QRect'
          'F')
    self.uglySide.call(ritual, self._addressOf(painter), self._valueOf(rect))

  @overload(QPainter, int, object, object)
  @overload(QPainter, int, object, object, QWidget)
  @overload(QPainter, int, object, object, NoneType)
  def drawItems(
      self,
      painter: QPainter,
      numItems: int,
      items: Sequence[QGraphicsItem],
      options: Union[
          Sequence[QStyleOptionGraphicsItem], QStyleOptionGraphicsItem],
      widget: Optional[QWidget] = None,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::drawItems(QPainter *painter, int
    numItems, QGraphicsItem **items, const QStyleOptionGraphicsItem *options,
    QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#drawItems

    Parameters
    ----------

    painter : QPainter
      Passed on as the address of its C++ object.

    numItems : int
      How many there are: Qt reads so many items and options without a look,
      so more than the lists have are refused.

    items : Sequence[QGraphicsItem]
      The items, as an override of this function is handed them: a list, a
      tuple, or a QList, as 'scene.items()' gives. Qt is handed their
      addresses, one after the other.

    options : Union[Sequence[QStyleOptionGraphicsItem], \
        QStyleOptionGraphicsItem]
      An option for each item, or the one alone where there is one item. Qt
      is handed copies, one after the other.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Raises
    ------

    TypeException
      Something in 'items' is no QGraphicsItem, or something in 'options' no
      QStyleOptionGraphicsItem.

    ValueError
      There are fewer items or options than 'numItems'.
    """
    #  void QGraphicsScene::drawItems(QPainter *painter, int numItems,
    #      QGraphicsItem **items, const QStyleOptionGraphicsItem *options,
    #      QWidget *widget)
    ritual = (
        'ritual_ZN14QGraphicsScene9drawItemsEP8QPainteriPP13QGraphicsItemPK'
        '24QStyleOptionGraphicsItemP7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGraphicsScene9drawItemsEP8QPainteriPP13QGraphics'
          'ItemPK24QStyleOptionGraphicsItemP7QWidget')
    QGraphicsScene._cuteLayItems(
        'QGraphicsScene::drawItems', numItems, items, options,
        lambda *laid: self.uglySide.call(
            ritual, self._addressOf(painter), numItems, *laid,
            self._addressOf(widget)))

  def _cuteHandItems(
      self,
      painter: QPainter,
      numItems: int,
      items: int,
      options: int,
      widget: Optional[QWidget],
  ) -> None:
    """Called by Qt in the place of the 'drawItems' a program wrote, which it
    calls with lists in the place of the two arrays; see
    '__virtual_turns__'."""
    self._askVirtual('drawItems',
        painter, numItems, *self._cuteItemsAt(numItems, items, options),
        widget)

  @staticmethod
  def _cuteItemsAt(
      count: int,
      items: int,
      options: int,
  ) -> Tuple[List[QGraphicsItem], List[QStyleOptionGraphicsItem]]:
    """
    Gives the lists standing for the two arrays Qt hands 'drawItems', of the
    scene or of a view: the items themselves, and a copy of each option,
    which Qt hands over to be read alone and removes after the call.

    Parameters
    ----------

    count : int
      How many there are in each array.

    items : int
      Where the addresses of the items begin.

    options : int
      Where the options begin.
    """
    if count <= 0:
      return [], []
    from ..QtCore import QMetaType
    from . import QStyleOptionGraphicsItem
    size = QMetaType.fromType(QStyleOptionGraphicsItem).sizeOf()
    return [
        CuteMixin._cuteOfHanded('address', 'QtWidgets:QGraphicsItem', each)
        for each in (ctypes.c_void_p * count).from_address(items)
    ], [
        QStyleOptionGraphicsItem._cuteOwning(Rituals.callFrom(
            'QtWidgets', 'ritual_ZN24QStyleOptionGraphicsItemC1ERKS_',
            options + place * size))
        for place in range(count)]

  @staticmethod
  def _cuteLayItems(
      function: str,
      count: int,
      items: Sequence[QGraphicsItem],
      options: Union[
          Sequence[QStyleOptionGraphicsItem], QStyleOptionGraphicsItem],
      call: Callable[[Optional[int], Optional[int]], None],
  ) -> None:
    """
    Lays the first 'count' items and options out as the two arrays
    'drawItems' of a scene or a view reads, and calls with where they begin.
    The arrays are gone after the call, in which Qt lets go of them.

    Parameters
    ----------

    function : str
      The function of Qt, for the words of the error.

    count : int
      How many Qt reads.

    items, options
      As 'drawItems' takes them.

    call : Callable[[Optional[int], Optional[int]], None]
      Called with the two addresses.

    Raises
    ------

    TypeException
      One of them is of no such class.

    ValueError
      There are fewer than 'count'.
    """
    from . import QGraphicsItem, QStyleOptionGraphicsItem
    if isinstance(options, QStyleOptionGraphicsItem):
      options = [options]
    laid = []
    for name, given, wanted in (
        ('items', items, QGraphicsItem),
        ('options', options, QStyleOptionGraphicsItem)):
      #  What tells no length may have no end, as 'itertools.repeat'.
      if not isinstance(given, Sized):
        raise TypeException(name, given, list, tuple)
      given = [*given]
      if len(given) < count:
        infoSpec = """Qt's '%s' reads %d %s without a look, and %d are
        given."""
        info = infoSpec % (function, count, name, len(given))
        raise ValueError(' '.join(info.split()))
      for each in given:
        if not isinstance(each, wanted):
          raise TypeException(name, each, wanted)
      laid.append(given[:max(count, 0)])
    places = (ctypes.c_void_p * len(laid[0]))(*(
        CuteMixin._lentAddressOf(each, 'QGraphicsItem') for each in laid[0]))
    held = Rituals.callFrom(
        'QtWidgets', 'ritual_list_make_QStyleOptionGraphicsItem')
    try:
      for each in laid[1]:
        Rituals.callFrom(
            'QtWidgets', 'ritual_list_add_QStyleOptionGraphicsItem',
            held, CuteMixin._valueOf(each))
      call(ctypes.addressof(places), Rituals.callFrom(
          'QtWidgets', 'ritual_cute_style_options_start', held))
    finally:
      Rituals.callFrom(
          'QtWidgets', 'ritual_list_drop_QStyleOptionGraphicsItem', held)

  @overload(bool)
  def focusNextPrevChild(self, next: bool) -> bool:
    """
    Calls Qt's 'bool QGraphicsScene::focusNextPrevChild(bool next)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#focusNextPrevChild

    Parameters
    ----------

    next : bool
      Passed on as it is.
    """
    #  bool QGraphicsScene::focusNextPrevChild(bool next)
    ritual = 'ritual_ZN14QGraphicsScene18focusNextPrevChildEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QGraphicsScene18focusNextPrevChildEb'
    return self.uglySide.call(ritual, next)

  @overload(QList[QRectF])
  def changed(self, region: QList[QRectF]) -> None:
    """
    Calls Qt's 'void QGraphicsScene::changed(const QList<QRectF> &region)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscene.html#changed

    Parameters
    ----------

    region : QList[QRectF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGraphicsScene::changed(const QList<QRectF> &region)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene7changedERK5QListI6QRectFE',
        self._valueOf(region),
    )

  @overload(QRectF)
  def sceneRectChanged(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QGraphicsScene::sceneRectChanged(const QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#sceneRectChanged

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGraphicsScene::sceneRectChanged(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene16sceneRectChangedERK6QRectF',
        self._valueOf(rect),
    )

  def selectionChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsScene::selectionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#selectionChanged
    """
    #  void QGraphicsScene::selectionChanged()
    self.uglySide.call('ritual_ZN14QGraphicsScene16selectionChangedEv')

  @overload(QGraphicsItem, QGraphicsItem, Qt.FocusReason)
  @overload(QGraphicsItem, NoneType, Qt.FocusReason)
  @overload(NoneType, QGraphicsItem, Qt.FocusReason)
  @overload(NoneType, NoneType, Qt.FocusReason)
  def focusItemChanged(
      self,
      newFocus: Optional[QGraphicsItem],
      oldFocus: Optional[QGraphicsItem],
      reason: Qt.FocusReason,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsScene::focusItemChanged(QGraphicsItem
    *newFocus, QGraphicsItem *oldFocus, Qt::FocusReason reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscene.html#focusItemChanged

    Parameters
    ----------

    newFocus : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldFocus : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    reason : Qt.FocusReason
      Passed on as its number.
    """
    #  void QGraphicsScene::focusItemChanged(QGraphicsItem *newFocus,
    #      QGraphicsItem *oldFocus, Qt::FocusReason reason)
    self.uglySide.call(
        'ritual_ZN14QGraphicsScene16focusItemChangedEP13QGraphicsItemS1_N2Q'
        't11FocusReasonE',
        self._addressOf(newFocus, 'QGraphicsItem'), self._addressOf(oldFocus,
        'QGraphicsItem'), reason.value,
    )
