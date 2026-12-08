"""
QListViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlistview_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QListViewPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QItemSelectionModel, QList, QSet
from . import QAbstractItemView, QAbstractItemViewPrivate, QListView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QItemSelection, QModelIndex, QPoint, QRect, QSize
  from ..QtGui import QDropEvent
  from . import QItemViewPaintPair, QListViewItem, QStyleOptionViewItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDropEvent = WAIT['QDropEvent']
  QListViewItem = WAIT['QListViewItem']
  QModelIndex = WAIT['QModelIndex']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']
  QStyleOptionViewItem = WAIT['QStyleOptionViewItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QListViewPrivate(QAbstractItemViewPrivate):
  """
  The cute side of Qt's QListViewPrivate: a plain Python object standing in
  front of one C++ QListViewPrivate.

  It is built on the cute 'QAbstractItemViewPrivate', as Qt's
  QListViewPrivate is built on Qt's QAbstractItemViewPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QListViewPrivate that has a ritual and that Python
  can call so far, 44 names in all: 'q_func', 'clear', 'prepareItemsLayout',
  'doItemsLayout', 'intersectingSet', 'resetBatchStartRow', 'batchStartRow',
  'contentsSize', 'setContentsSize', 'flipX', 'viewItemRect',
  'indexToListViewItem', 'listViewItemToIndex', 'hasRectForIndex',
  'rectForIndex', 'cellRectForIndex', 'viewUpdateGeometries',
  'mapToViewport', 'closestIndex', 'itemSize', 'selectionAllowed',
  'horizontalScrollToValue', 'verticalScrollToValue', 'selection',
  'selectAll', 'position', 'dropOn', 'accessibleChildIndex', 'setGridSize',
  'gridSize', 'setWrapping', 'isWrapping', 'setSpacing', 'spacing',
  'setSelectionRectVisible', 'isSelectionRectVisible', 'modelIndex',
  'isHidden', 'hiddenRowIds', 'isHiddenOrDisabled',
  'removeCurrentAndDisabled', 'scrollElasticBandBy', 'draggablePaintPairs',
  'emitIndexesMoved'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QListViewPrivate that Python can read are
  attributes, 19 in all: 'commonListView', 'wrap', 'space', 'grid', 'flow',
  'movement', 'resizeMode', 'layoutMode', 'viewMode', 'modeProperties',
  'layoutBounds', 'hiddenRows', 'column', 'uniformItemSizes',
  'cachedItemSize', 'batchSize', 'elasticBand', 'showElasticBand',
  'itemAlignment'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QListView *QListViewPrivate::q_func() const': takes in Python
    what 'QListView *QListViewPrivate::q_func()' takes.
  - Qt's 'QListViewPrivate::~QListViewPrivate()': the destructor: Python
    never removes a C++ QListViewPrivate.

  What to expect
  --------------

  - The C++ QListViewPrivate is created at the first use, not by
    'QListViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QListViewPrivate.
  """

  #  The enums Qt writes inside QListViewPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ModeProperties(CuteNum):
    """
    The enum 'QListViewPrivate::ModeProperties' of Qt, with the 7 names Qt
    gives in it.
    """

    Wrap = Kee[int](1)
    Spacing = Kee[int](2)
    GridSize = Kee[int](4)
    Flow = Kee[int](8)
    Movement = Kee[int](16)
    ResizeMode = Kee[int](32)
    SelectionRectVisible = Kee[int](64)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QListViewPrivate'

  #  A C++ QListViewPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QListViewPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QListViewPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  commonListView = Field()
  wrap = Field()
  space = Field()
  grid = Field()
  flow = Field()
  movement = Field()
  resizeMode = Field()
  layoutMode = Field()
  viewMode = Field()
  modeProperties = Field()
  layoutBounds = Field()
  hiddenRows = Field()
  column = Field()
  uniformItemSizes = Field()
  cachedItemSize = Field()
  batchSize = Field()
  elasticBand = Field()
  showElasticBand = Field()
  itemAlignment = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commonListView.GET
  def _getCommonListView(self) -> Optional[QCommonListViewBase]:
    """
    Reads Qt's data member 'QCommonListViewBase *
    QListViewPrivate::commonListView'.
    """
    #  reads the data member QCommonListViewBase *
    #      QListViewPrivate::commonListView
    address = self.uglySide.call(
        'ritual_get_16QListViewPrivate14commonListView',
    )
    from . import QCommonListViewBase
    return QCommonListViewBase._cuteAt(address)

  @wrap.GET
  def _getWrap(self) -> bool:
    """
    Reads Qt's data member 'bool QListViewPrivate::wrap'.
    """
    #  reads the data member bool QListViewPrivate::wrap
    return self.uglySide.call('ritual_get_16QListViewPrivate4wrap')

  @space.GET
  def _getSpace(self) -> int:
    """
    Reads Qt's data member 'int QListViewPrivate::space'.
    """
    #  reads the data member int QListViewPrivate::space
    return self.uglySide.call('ritual_get_16QListViewPrivate5space')

  @grid.GET
  def _getGrid(self) -> QSize:
    """
    Reads Qt's data member 'QSize QListViewPrivate::grid' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QListViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QListViewPrivate::grid
    address = self.uglySide.call('ritual_get_16QListViewPrivate4grid')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @flow.GET
  def _getFlow(self) -> QListView.Flow:
    """
    Reads Qt's data member 'QListView::Flow QListViewPrivate::flow'.
    """
    #  reads the data member QListView::Flow QListViewPrivate::flow
    return QListView.Flow(self.uglySide.call(
        'ritual_get_16QListViewPrivate4flow',
    ))

  @movement.GET
  def _getMovement(self) -> QListView.Movement:
    """
    Reads Qt's data member 'QListView::Movement QListViewPrivate::movement'.
    """
    #  reads the data member QListView::Movement QListViewPrivate::movement
    return QListView.Movement(self.uglySide.call(
        'ritual_get_16QListViewPrivate8movement',
    ))

  @resizeMode.GET
  def _getResizeMode(self) -> QListView.ResizeMode:
    """
    Reads Qt's data member 'QListView::ResizeMode
    QListViewPrivate::resizeMode'.
    """
    #  reads the data member QListView::ResizeMode
    #      QListViewPrivate::resizeMode
    return QListView.ResizeMode(self.uglySide.call(
        'ritual_get_16QListViewPrivate10resizeMode',
    ))

  @layoutMode.GET
  def _getLayoutMode(self) -> QListView.LayoutMode:
    """
    Reads Qt's data member 'QListView::LayoutMode
    QListViewPrivate::layoutMode'.
    """
    #  reads the data member QListView::LayoutMode
    #      QListViewPrivate::layoutMode
    return QListView.LayoutMode(self.uglySide.call(
        'ritual_get_16QListViewPrivate10layoutMode',
    ))

  @viewMode.GET
  def _getViewMode(self) -> QListView.ViewMode:
    """
    Reads Qt's data member 'QListView::ViewMode QListViewPrivate::viewMode'.
    """
    #  reads the data member QListView::ViewMode QListViewPrivate::viewMode
    return QListView.ViewMode(self.uglySide.call(
        'ritual_get_16QListViewPrivate8viewMode',
    ))

  @modeProperties.GET
  def _getModeProperties(self) -> int:
    """
    Reads Qt's data member 'uint QListViewPrivate::modeProperties'.
    """
    #  reads the data member uint QListViewPrivate::modeProperties
    return self.uglySide.call(
        'ritual_get_16QListViewPrivate14modeProperties',
    )

  @layoutBounds.GET
  def _getLayoutBounds(self) -> QRect:
    """
    Reads Qt's data member 'QRect QListViewPrivate::layoutBounds' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QListViewPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QListViewPrivate::layoutBounds
    address = self.uglySide.call(
        'ritual_get_16QListViewPrivate12layoutBounds',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @hiddenRows.GET
  def _getHiddenRows(self) -> QSet[QPersistentModelIndex]:
    """
    Reads Qt's data member 'QSet<QPersistentModelIndex>
    QListViewPrivate::hiddenRows' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QListViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QPersistentModelIndex>
    #      QListViewPrivate::hiddenRows
    address = self.uglySide.call('ritual_get_16QListViewPrivate10hiddenRows')
    from ..QtCore import QPersistentModelIndex
    return QSet[QPersistentModelIndex]._cuteInside(address, self)

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'int QListViewPrivate::column'.
    """
    #  reads the data member int QListViewPrivate::column
    return self.uglySide.call('ritual_get_16QListViewPrivate6column')

  @uniformItemSizes.GET
  def _getUniformItemSizes(self) -> bool:
    """
    Reads Qt's data member 'bool QListViewPrivate::uniformItemSizes'.
    """
    #  reads the data member bool QListViewPrivate::uniformItemSizes
    return self.uglySide.call(
        'ritual_get_16QListViewPrivate16uniformItemSizes',
    )

  @cachedItemSize.GET
  def _getCachedItemSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QListViewPrivate::cachedItemSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QListViewPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QListViewPrivate::cachedItemSize
    address = self.uglySide.call(
        'ritual_get_16QListViewPrivate14cachedItemSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @batchSize.GET
  def _getBatchSize(self) -> int:
    """
    Reads Qt's data member 'int QListViewPrivate::batchSize'.
    """
    #  reads the data member int QListViewPrivate::batchSize
    return self.uglySide.call('ritual_get_16QListViewPrivate9batchSize')

  @elasticBand.GET
  def _getElasticBand(self) -> QRect:
    """
    Reads Qt's data member 'QRect QListViewPrivate::elasticBand' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QListViewPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QListViewPrivate::elasticBand
    address = self.uglySide.call(
        'ritual_get_16QListViewPrivate11elasticBand',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @showElasticBand.GET
  def _getShowElasticBand(self) -> bool:
    """
    Reads Qt's data member 'bool QListViewPrivate::showElasticBand'.
    """
    #  reads the data member bool QListViewPrivate::showElasticBand
    return self.uglySide.call(
        'ritual_get_16QListViewPrivate15showElasticBand',
    )

  @itemAlignment.GET
  def _getItemAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QListViewPrivate::itemAlignment'.
    """
    #  reads the data member Qt::Alignment QListViewPrivate::itemAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_16QListViewPrivate13itemAlignment',
    ))

  @overload(QRect)
  @overload(QRect, bool)
  def intersectingSet(
      self,
      area: QRect,
      doLayout: bool = True,
  ) -> QList[QModelIndex]:
    """
    Calls Qt's 'QList<QModelIndex> QListViewPrivate::intersectingSet(const
    QRect &area, bool doLayout) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#intersectingSet

    Parameters
    ----------

    area : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    doLayout : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QModelIndex> QListViewPrivate::intersectingSet(const QRect
    #      &area, bool doLayout) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate15intersectingSetERK5QRectb',
        self._valueOf(area), doLayout,
    )
    from ..QtCore import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

  def batchStartRow(self) -> int:
    """
    Calls Qt's 'int QListViewPrivate::batchStartRow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#batchStartRow
    """
    #  int QListViewPrivate::batchStartRow() const
    return self.uglySide.call(
        'ritual_ZNK16QListViewPrivate13batchStartRowEv',
    )

  def contentsSize(self) -> QSize:
    """
    Calls Qt's 'QSize QListViewPrivate::contentsSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#contentsSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QListViewPrivate::contentsSize() const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate12contentsSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(int)
  def flipX(self, x: int) -> int:
    """
    Calls Qt's 'int QListViewPrivate::flipX(int x) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#flipX

    Parameters
    ----------

    x : int
      Passed on as it is.
    """
    #  int QListViewPrivate::flipX(int x) const
    return self.uglySide.call('ritual_ZNK16QListViewPrivate5flipXEi', x)

  @overload(QPoint)
  def flipX(self, p: QPoint) -> QPoint:
    """
    Calls Qt's 'QPoint QListViewPrivate::flipX(const QPoint &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#flipX

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QListViewPrivate::flipX(const QPoint &p) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate5flipXERK6QPoint', self._valueOf(p),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QRect)
  def flipX(self, r: QRect) -> QRect:
    """
    Calls Qt's 'QRect QListViewPrivate::flipX(const QRect &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#flipX

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QListViewPrivate::flipX(const QRect &r) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate5flipXERK5QRect', self._valueOf(r),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QListViewItem)
  def viewItemRect(self, item: QListViewItem) -> QRect:
    """
    Calls Qt's 'QRect QListViewPrivate::viewItemRect(const QListViewItem
    &item) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#viewItemRect

    Parameters
    ----------

    item : QListViewItem
      Passed on as a value: Qt reads the C++ QListViewItem, which stays
      Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QListViewPrivate::viewItemRect(const QListViewItem &item) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate12viewItemRectERK13QListViewItem',
        self._valueOf(item),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QModelIndex)
  def indexToListViewItem(self, index: QModelIndex) -> QListViewItem:
    """
    Calls Qt's 'QListViewItem QListViewPrivate::indexToListViewItem(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#indexToListViewItem

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QListViewItem
      A new cute QListViewItem around the copy Qt gave back. Python owns it.
    """
    #  QListViewItem QListViewPrivate::indexToListViewItem(const QModelIndex
    #      &index) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate19indexToListViewItemERK11QModelIndex',
        self._valueOf(index),
    )
    from . import QListViewItem
    return QListViewItem._cuteOwning(address)

  @overload(QListViewItem)
  def listViewItemToIndex(self, item: QListViewItem) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QListViewPrivate::listViewItemToIndex(const
    QListViewItem &item) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#listViewItemToIndex

    Parameters
    ----------

    item : QListViewItem
      Passed on as a value: Qt reads the C++ QListViewItem, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QListViewPrivate::listViewItemToIndex(const QListViewItem
    #      &item) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate19listViewItemToIndexERK13QListViewIte'
        'm',
        self._valueOf(item),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  def hasRectForIndex(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QListViewPrivate::hasRectForIndex(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#hasRectForIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QListViewPrivate::hasRectForIndex(const QModelIndex &index) const
    return self.uglySide.call(
        'ritual_ZNK16QListViewPrivate15hasRectForIndexERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def rectForIndex(self, index: QModelIndex) -> QRect:
    """
    Calls Qt's 'QRect QListViewPrivate::rectForIndex(const QModelIndex
    &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#rectForIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QListViewPrivate::rectForIndex(const QModelIndex &index) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate12rectForIndexERK11QModelIndex',
        self._valueOf(index),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QRect)
  @overload(QRect, bool)
  def mapToViewport(self, rect: QRect, extend: bool = True) -> QRect:
    """
    Calls Qt's 'QRect QListViewPrivate::mapToViewport(const QRect &rect, bool
    extend) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#mapToViewport

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    extend : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QListViewPrivate::mapToViewport(const QRect &rect, bool extend)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate13mapToViewportERK5QRectb',
        self._valueOf(rect), extend,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QRect, QList[QModelIndex])
  def closestIndex(
      self,
      target: QRect,
      candidates: QList[QModelIndex],
  ) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QListViewPrivate::closestIndex(const QRect
    &target, const QList<QModelIndex> &candidates) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#closestIndex

    Parameters
    ----------

    target : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    candidates : QList[QModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QListViewPrivate::closestIndex(const QRect &target, const
    #      QList<QModelIndex> &candidates) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate12closestIndexERK5QRectRK5QListI11QMod'
        'elIndexE',
        self._valueOf(target), self._valueOf(candidates),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QStyleOptionViewItem, QModelIndex)
  def itemSize(
      self,
      option: QStyleOptionViewItem,
      index: QModelIndex,
  ) -> QSize:
    """
    Calls Qt's 'QSize QListViewPrivate::itemSize(const QStyleOptionViewItem
    &option, const QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#itemSize

    Parameters
    ----------

    option : QStyleOptionViewItem
      Passed on as a value: Qt reads the C++ QStyleOptionViewItem, which
      stays Python's own.

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QListViewPrivate::itemSize(const QStyleOptionViewItem &option,
    #      const QModelIndex &index) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate8itemSizeERK20QStyleOptionViewItemRK11'
        'QModelIndex',
        self._valueOf(option), self._valueOf(index),
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QModelIndex)
  def selectionAllowed(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QListViewPrivate::selectionAllowed(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#selectionAllowed

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QListViewPrivate::selectionAllowed(const QModelIndex &index)
    #      const
    ritual = 'ritual_ZNK16QListViewPrivate16selectionAllowedERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QListViewPrivate16selectionAllowedERK11QModelInd'
          'ex')
    return self.uglySide.call(ritual, self._valueOf(index))

  @overload(QModelIndex, QRect, QAbstractItemView.ScrollHint)
  def horizontalScrollToValue(
      self,
      index: QModelIndex,
      rect: QRect,
      hint: QAbstractItemView.ScrollHint,
  ) -> int:
    """
    Calls Qt's 'int QListViewPrivate::horizontalScrollToValue(const
    QModelIndex &index, const QRect &rect, QListView::ScrollHint hint)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#horizontalScrollToValue

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    hint : QAbstractItemView.ScrollHint
      Passed on as its number.
    """
    #  int QListViewPrivate::horizontalScrollToValue(const QModelIndex
    #      &index, const QRect &rect, QListView::ScrollHint hint) const
    return self.uglySide.call(
        'ritual_ZNK16QListViewPrivate23horizontalScrollToValueERK11QModelIn'
        'dexRK5QRectN17QAbstractItemView10ScrollHintE',
        self._valueOf(index), self._valueOf(rect), hint.value,
    )

  @overload(QModelIndex, QRect, QAbstractItemView.ScrollHint)
  def verticalScrollToValue(
      self,
      index: QModelIndex,
      rect: QRect,
      hint: QAbstractItemView.ScrollHint,
  ) -> int:
    """
    Calls Qt's 'int QListViewPrivate::verticalScrollToValue(const QModelIndex
    &index, const QRect &rect, QListView::ScrollHint hint) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#verticalScrollToValue

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    hint : QAbstractItemView.ScrollHint
      Passed on as its number.
    """
    #  int QListViewPrivate::verticalScrollToValue(const QModelIndex &index,
    #      const QRect &rect, QListView::ScrollHint hint) const
    return self.uglySide.call(
        'ritual_ZNK16QListViewPrivate21verticalScrollToValueERK11QModelInde'
        'xRK5QRectN17QAbstractItemView10ScrollHintE',
        self._valueOf(index), self._valueOf(rect), hint.value,
    )

  @overload(QRect)
  def selection(self, rect: QRect) -> QItemSelection:
    """
    Calls Qt's 'QItemSelection QListViewPrivate::selection(const QRect &rect)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#selection

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QItemSelection
      A new cute QItemSelection around the copy Qt gave back. Python owns it.
    """
    #  QItemSelection QListViewPrivate::selection(const QRect &rect) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate9selectionERK5QRect',
        self._valueOf(rect),
    )
    from ..QtCore import QItemSelection
    return QItemSelection._cuteOwning(address)

  @overload(QPoint, QRect, QModelIndex)
  def position(
      self,
      pos: QPoint,
      rect: QRect,
      idx: QModelIndex,
  ) -> QAbstractItemView.DropIndicatorPosition:
    """
    Calls Qt's 'QAbstractItemView::DropIndicatorPosition
    QListViewPrivate::position(const QPoint &pos, const QRect &rect, const
    QModelIndex &idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#position

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    idx : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QAbstractItemView.DropIndicatorPosition
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractItemView.DropIndicatorPosition(number)' gives.
    """
    #  QAbstractItemView::DropIndicatorPosition
    #      QListViewPrivate::position(const QPoint &pos, const QRect &rect,
    #      const QModelIndex &idx) const
    ritual = (
        'ritual_ZNK16QListViewPrivate8positionERK6QPointRK5QRectRK11QModelI'
        'ndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QListViewPrivate8positionERK6QPointRK5QRectRK11Q'
          'ModelIndex')
    return QAbstractItemView.DropIndicatorPosition(self.uglySide.call(
        ritual, self._valueOf(pos), self._valueOf(rect), self._valueOf(idx),
    ))

  @overload(QModelIndex)
  def accessibleChildIndex(self, index: QModelIndex) -> int:
    """
    Calls Qt's 'int QListViewPrivate::accessibleChildIndex(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#accessibleChildIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  int QListViewPrivate::accessibleChildIndex(const QModelIndex &index)
    #      const
    ritual = (
        'ritual_ZNK16QListViewPrivate20accessibleChildIndexERK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QListViewPrivate20accessibleChildIndexERK11QMode'
          'lIndex')
    return self.uglySide.call(ritual, self._valueOf(index))

  def gridSize(self) -> QSize:
    """
    Calls Qt's 'QSize QListViewPrivate::gridSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#gridSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QListViewPrivate::gridSize() const
    address = self.uglySide.call('ritual_ZNK16QListViewPrivate8gridSizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def isWrapping(self) -> bool:
    """
    Calls Qt's 'bool QListViewPrivate::isWrapping() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#isWrapping
    """
    #  bool QListViewPrivate::isWrapping() const
    return self.uglySide.call('ritual_ZNK16QListViewPrivate10isWrappingEv')

  def spacing(self) -> int:
    """
    Calls Qt's 'int QListViewPrivate::spacing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#spacing
    """
    #  int QListViewPrivate::spacing() const
    return self.uglySide.call('ritual_ZNK16QListViewPrivate7spacingEv')

  def isSelectionRectVisible(self) -> bool:
    """
    Calls Qt's 'bool QListViewPrivate::isSelectionRectVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#isSelectionRectVisible
    """
    #  bool QListViewPrivate::isSelectionRectVisible() const
    return self.uglySide.call(
        'ritual_ZNK16QListViewPrivate22isSelectionRectVisibleEv',
    )

  @overload(int)
  def modelIndex(self, row: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QListViewPrivate::modelIndex(int row) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#modelIndex

    Parameters
    ----------

    row : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QListViewPrivate::modelIndex(int row) const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate10modelIndexEi', row,
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int)
  def isHidden(self, row: int) -> bool:
    """
    Calls Qt's 'bool QListViewPrivate::isHidden(int row) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#isHidden

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  bool QListViewPrivate::isHidden(int row) const
    return self.uglySide.call('ritual_ZNK16QListViewPrivate8isHiddenEi', row)

  def hiddenRowIds(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QListViewPrivate::hiddenRowIds() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#hiddenRowIds

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QListViewPrivate::hiddenRowIds() const
    address = self.uglySide.call(
        'ritual_ZNK16QListViewPrivate12hiddenRowIdsEv',
    )
    return QList[int]._cuteOwning(address)

  @overload(int)
  def isHiddenOrDisabled(self, row: int) -> bool:
    """
    Calls Qt's 'bool QListViewPrivate::isHiddenOrDisabled(int row) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#isHiddenOrDisabled

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  bool QListViewPrivate::isHiddenOrDisabled(int row) const
    return self.uglySide.call(
        'ritual_ZNK16QListViewPrivate18isHiddenOrDisabledEi', row,
    )

  @overload(QList[QModelIndex], QRect)
  @overload(QList[QModelIndex], NoneType)
  def draggablePaintPairs(
      self,
      indexes: QList[QModelIndex],
      r: Optional[QRect],
  ) -> QList[QItemViewPaintPair]:
    """
    Calls Qt's 'QItemViewPaintPairs
    QListViewPrivate::draggablePaintPairs(const QModelIndexList &indexes,
    QRect *r) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#draggablePaintPairs

    Parameters
    ----------

    indexes : QList[QModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    r : Optional[QRect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QItemViewPaintPair]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QItemViewPaintPairs QListViewPrivate::draggablePaintPairs(const
    #      QModelIndexList &indexes, QRect *r) const
    ritual = (
        'ritual_ZNK16QListViewPrivate19draggablePaintPairsERK5QListI11QMode'
        'lIndexEP5QRect')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16QListViewPrivate19draggablePaintPairsERK5QListI1'
          '1QModelIndexEP5QRect')
    address = self.uglySide.call(
        ritual, self._valueOf(indexes), self._addressOf(r),
    )
    from . import QItemViewPaintPair
    return QList[QItemViewPaintPair]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @commonListView.SET
  def _setCommonListView(self, value: QCommonListViewBase) -> None:
    """
    Writes Qt's data member 'QCommonListViewBase *
    QListViewPrivate::commonListView'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCommonListViewBase
    if not isinstance(value, (QCommonListViewBase, NoneType)):
      raise TypeException(
          'commonListView', value, QCommonListViewBase, NoneType)
    #  writes the data member QCommonListViewBase *
    #      QListViewPrivate::commonListView
    self.uglySide.call(
        'ritual_set_16QListViewPrivate14commonListView',
        self._addressOf(value),
    )

  @wrap.SET
  def _setWrap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QListViewPrivate::wrap'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wrap', value, bool)
    #  writes the data member bool QListViewPrivate::wrap
    self.uglySide.call('ritual_set_16QListViewPrivate4wrap', value)

  @space.SET
  def _setSpace(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListViewPrivate::space'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('space', value, int)
    #  writes the data member int QListViewPrivate::space
    self.uglySide.call('ritual_set_16QListViewPrivate5space', value)

  @grid.SET
  def _setGrid(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QListViewPrivate::grid'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('grid', value, QSize)
    #  writes the data member QSize QListViewPrivate::grid
    self.uglySide.call(
        'ritual_set_16QListViewPrivate4grid', self._valueOf(value),
    )

  @flow.SET
  def _setFlow(self, value: QListView.Flow) -> None:
    """
    Writes Qt's data member 'QListView::Flow QListViewPrivate::flow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QListView.Flow):
      raise TypeException('flow', value, QListView.Flow)
    #  writes the data member QListView::Flow QListViewPrivate::flow
    self.uglySide.call('ritual_set_16QListViewPrivate4flow', value.value)

  @movement.SET
  def _setMovement(self, value: QListView.Movement) -> None:
    """
    Writes Qt's data member 'QListView::Movement QListViewPrivate::movement'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QListView.Movement):
      raise TypeException('movement', value, QListView.Movement)
    #  writes the data member QListView::Movement QListViewPrivate::movement
    self.uglySide.call('ritual_set_16QListViewPrivate8movement', value.value)

  @resizeMode.SET
  def _setResizeMode(self, value: QListView.ResizeMode) -> None:
    """
    Writes Qt's data member 'QListView::ResizeMode
    QListViewPrivate::resizeMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QListView.ResizeMode):
      raise TypeException('resizeMode', value, QListView.ResizeMode)
    #  writes the data member QListView::ResizeMode
    #      QListViewPrivate::resizeMode
    self.uglySide.call(
        'ritual_set_16QListViewPrivate10resizeMode', value.value,
    )

  @layoutMode.SET
  def _setLayoutMode(self, value: QListView.LayoutMode) -> None:
    """
    Writes Qt's data member 'QListView::LayoutMode
    QListViewPrivate::layoutMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QListView.LayoutMode):
      raise TypeException('layoutMode', value, QListView.LayoutMode)
    #  writes the data member QListView::LayoutMode
    #      QListViewPrivate::layoutMode
    self.uglySide.call(
        'ritual_set_16QListViewPrivate10layoutMode', value.value,
    )

  @viewMode.SET
  def _setViewMode(self, value: QListView.ViewMode) -> None:
    """
    Writes Qt's data member 'QListView::ViewMode QListViewPrivate::viewMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QListView.ViewMode):
      raise TypeException('viewMode', value, QListView.ViewMode)
    #  writes the data member QListView::ViewMode QListViewPrivate::viewMode
    self.uglySide.call('ritual_set_16QListViewPrivate8viewMode', value.value)

  @modeProperties.SET
  def _setModeProperties(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QListViewPrivate::modeProperties'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('modeProperties', value, int)
    #  writes the data member uint QListViewPrivate::modeProperties
    self.uglySide.call(
        'ritual_set_16QListViewPrivate14modeProperties', value,
    )

  @layoutBounds.SET
  def _setLayoutBounds(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QListViewPrivate::layoutBounds'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('layoutBounds', value, QRect)
    #  writes the data member QRect QListViewPrivate::layoutBounds
    self.uglySide.call(
        'ritual_set_16QListViewPrivate12layoutBounds', self._valueOf(value),
    )

  @hiddenRows.SET
  def _setHiddenRows(self, value: QSet[QPersistentModelIndex]) -> None:
    """
    Writes Qt's data member 'QSet<QPersistentModelIndex>
    QListViewPrivate::hiddenRows'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if isinstance(value, (list, tuple)):
      value = QSet[QPersistentModelIndex](value)
    if not isinstance(value, QSet[QPersistentModelIndex]):
      raise TypeException('hiddenRows', value, QSet[QPersistentModelIndex])
    #  writes the data member QSet<QPersistentModelIndex>
    #      QListViewPrivate::hiddenRows
    self.uglySide.call(
        'ritual_set_16QListViewPrivate10hiddenRows', self._valueOf(value),
    )

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListViewPrivate::column'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member int QListViewPrivate::column
    self.uglySide.call('ritual_set_16QListViewPrivate6column', value)

  @uniformItemSizes.SET
  def _setUniformItemSizes(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QListViewPrivate::uniformItemSizes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('uniformItemSizes', value, bool)
    #  writes the data member bool QListViewPrivate::uniformItemSizes
    self.uglySide.call(
        'ritual_set_16QListViewPrivate16uniformItemSizes', value,
    )

  @cachedItemSize.SET
  def _setCachedItemSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QListViewPrivate::cachedItemSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('cachedItemSize', value, QSize)
    #  writes the data member QSize QListViewPrivate::cachedItemSize
    self.uglySide.call(
        'ritual_set_16QListViewPrivate14cachedItemSize',
        self._valueOf(value),
    )

  @batchSize.SET
  def _setBatchSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListViewPrivate::batchSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('batchSize', value, int)
    #  writes the data member int QListViewPrivate::batchSize
    self.uglySide.call('ritual_set_16QListViewPrivate9batchSize', value)

  @elasticBand.SET
  def _setElasticBand(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QListViewPrivate::elasticBand'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('elasticBand', value, QRect)
    #  writes the data member QRect QListViewPrivate::elasticBand
    self.uglySide.call(
        'ritual_set_16QListViewPrivate11elasticBand', self._valueOf(value),
    )

  @showElasticBand.SET
  def _setShowElasticBand(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QListViewPrivate::showElasticBand'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showElasticBand', value, bool)
    #  writes the data member bool QListViewPrivate::showElasticBand
    self.uglySide.call(
        'ritual_set_16QListViewPrivate15showElasticBand', value,
    )

  @itemAlignment.SET
  def _setItemAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment QListViewPrivate::itemAlignment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('itemAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QListViewPrivate::itemAlignment
    self.uglySide.call(
        'ritual_set_16QListViewPrivate13itemAlignment', value.value,
    )

  @overload(int, int)
  def setContentsSize(self, w: int, h: int) -> None:
    """
    Calls Qt's 'void QListViewPrivate::setContentsSize(int w, int h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#setContentsSize

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.
    """
    #  void QListViewPrivate::setContentsSize(int w, int h)
    self.uglySide.call(
        'ritual_ZN16QListViewPrivate15setContentsSizeEii', w, h,
    )

  @overload(QSize)
  def setGridSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QListViewPrivate::setGridSize(const QSize &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#setGridSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QListViewPrivate::setGridSize(const QSize &size)
    self.uglySide.call(
        'ritual_ZN16QListViewPrivate11setGridSizeERK5QSize',
        self._valueOf(size),
    )

  @overload(bool)
  def setWrapping(self, b: bool) -> None:
    """
    Calls Qt's 'void QListViewPrivate::setWrapping(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#setWrapping

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QListViewPrivate::setWrapping(bool b)
    self.uglySide.call('ritual_ZN16QListViewPrivate11setWrappingEb', b)

  @overload(int)
  def setSpacing(self, s: int) -> None:
    """
    Calls Qt's 'void QListViewPrivate::setSpacing(int s)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#setSpacing

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QListViewPrivate::setSpacing(int s)
    self.uglySide.call('ritual_ZN16QListViewPrivate10setSpacingEi', s)

  @overload(bool)
  def setSelectionRectVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QListViewPrivate::setSelectionRectVisible(bool
    visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#setSelectionRectVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QListViewPrivate::setSelectionRectVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN16QListViewPrivate23setSelectionRectVisibleEb', visible,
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
    Notes what was given, for Qt's 'QListViewPrivate::QListViewPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#QListViewPrivate
    """
    #  QListViewPrivate::QListViewPrivate()
    self._noteCreation(QListViewPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QListViewPrivateC1Ev',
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

  def q_func(self) -> Optional[QListView]:
    """
    Calls Qt's 'QListView *QListViewPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#q_func

    Returns
    -------

    Optional[QListView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QListView *QListViewPrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QListViewPrivate6q_funcEv')
    return QListView._cuteAt(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void QListViewPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#clear
    """
    #  void QListViewPrivate::clear()
    self.uglySide.call('ritual_ZN16QListViewPrivate5clearEv')

  def prepareItemsLayout(self) -> None:
    """
    Calls Qt's 'void QListViewPrivate::prepareItemsLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#prepareItemsLayout
    """
    #  void QListViewPrivate::prepareItemsLayout()
    self.uglySide.call('ritual_ZN16QListViewPrivate18prepareItemsLayoutEv')

  @overload(int)
  def doItemsLayout(self, num: int) -> bool:
    """
    Calls Qt's 'bool QListViewPrivate::doItemsLayout(int num)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#doItemsLayout

    Parameters
    ----------

    num : int
      Passed on as it is.
    """
    #  bool QListViewPrivate::doItemsLayout(int num)
    return self.uglySide.call(
        'ritual_ZN16QListViewPrivate13doItemsLayoutEi', num,
    )

  def resetBatchStartRow(self) -> None:
    """
    Calls Qt's 'void QListViewPrivate::resetBatchStartRow()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#resetBatchStartRow
    """
    #  void QListViewPrivate::resetBatchStartRow()
    self.uglySide.call('ritual_ZN16QListViewPrivate18resetBatchStartRowEv')

  @overload(QModelIndex)
  def cellRectForIndex(self, index: QModelIndex) -> QRect:
    """
    Calls Qt's 'QRect QListViewPrivate::cellRectForIndex(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#cellRectForIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QListViewPrivate::cellRectForIndex(const QModelIndex &index)
    address = self.uglySide.call(
        'ritual_ZN16QListViewPrivate16cellRectForIndexERK11QModelIndex',
        self._valueOf(index),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def viewUpdateGeometries(self) -> None:
    """
    Calls Qt's 'void QListViewPrivate::viewUpdateGeometries()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#viewUpdateGeometries
    """
    #  void QListViewPrivate::viewUpdateGeometries()
    self.uglySide.call('ritual_ZN16QListViewPrivate20viewUpdateGeometriesEv')

  @overload(QItemSelectionModel.SelectionFlags)
  def selectAll(self, command: QItemSelectionModel.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    QListViewPrivate::selectAll(QItemSelectionModel::SelectionFlags
    command)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#selectAll

    Parameters
    ----------

    command : QItemSelectionModel.SelectionFlags
      Passed on as its number.
    """
    #  void QListViewPrivate::selectAll(QItemSelectionModel::SelectionFlags
    #      command)
    ritual = (
        'ritual_ZN16QListViewPrivate9selectAllE6QFlagsIN19QItemSelectionMod'
        'el13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QListViewPrivate9selectAllE6QFlagsIN19QItemSelect'
          'ionModel13SelectionFlagEE')
    self.uglySide.call(ritual, command.value)

  @overload(QDropEvent, QModelIndex)
  @overload(QDropEvent, NoneType)
  @overload(NoneType, QModelIndex)
  @overload(NoneType, NoneType)
  def dropOn(
      self,
      event: Optional[QDropEvent],
      index: Optional[QModelIndex],
  ) -> Tuple[bool, int, int]:
    """
    Calls Qt's 'bool QListViewPrivate::dropOn(QDropEvent *event, int *row,
    int *col, QModelIndex *index)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewprivate.html#dropOn

    Parameters
    ----------

    event : Optional[QDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : Optional[QModelIndex]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, int, int]
      What Qt gave back. Then what Qt left in 'row' and 'col'.
    """
    #  bool QListViewPrivate::dropOn(QDropEvent *event, int *row, int *col,
    #      QModelIndex *index)
    row = ctypes.c_int()
    col = ctypes.c_int()
    ritual = (
        'ritual_ZN16QListViewPrivate6dropOnEP10QDropEventPiS2_P11QModelInde'
        'x')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QListViewPrivate6dropOnEP10QDropEventPiS2_P11QMod'
          'elIndex')
    given = self.uglySide.call(
        ritual,
        self._addressOf(event), ctypes.addressof(row), ctypes.addressof(col),
        self._addressOf(index),
    )
    return given, row.value, col.value

  @overload(int, QModelIndex)
  @overload(NoneType, QModelIndex)
  def removeCurrentAndDisabled(
      self,
      indexes: Optional[int],
      current: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void
    QListViewPrivate::removeCurrentAndDisabled(QList<QModelIndex> *indexes,
    const QModelIndex &current) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#removeCurrentAndDisabled

    Parameters
    ----------

    indexes : Optional[int]
      The address of a 'QList<QModelIndex>', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    current : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QListViewPrivate::removeCurrentAndDisabled(QList<QModelIndex>
    #      *indexes, const QModelIndex &current) const
    self.uglySide.call(
        'ritual_ZNK16QListViewPrivate24removeCurrentAndDisabledEP5QListI11Q'
        'ModelIndexERKS1_',
        indexes, self._valueOf(current),
    )

  @overload(int, int)
  def scrollElasticBandBy(self, dx: int, dy: int) -> None:
    """
    Calls Qt's 'void QListViewPrivate::scrollElasticBandBy(int dx, int dy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#scrollElasticBandBy

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.
    """
    #  void QListViewPrivate::scrollElasticBandBy(int dx, int dy)
    self.uglySide.call(
        'ritual_ZN16QListViewPrivate19scrollElasticBandByEii', dx, dy,
    )

  @overload(QList[QModelIndex])
  def emitIndexesMoved(self, indexes: QList[QModelIndex]) -> None:
    """
    Calls Qt's 'void QListViewPrivate::emitIndexesMoved(const QModelIndexList
    &indexes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistviewprivate.html#emitIndexesMoved

    Parameters
    ----------

    indexes : QList[QModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QListViewPrivate::emitIndexesMoved(const QModelIndexList
    #      &indexes)
    self.uglySide.call(
        'ritual_ZN16QListViewPrivate16emitIndexesMovedERK5QListI11QModelInd'
        'exE',
        self._valueOf(indexes),
    )
