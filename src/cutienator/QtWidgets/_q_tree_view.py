"""
QTreeView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qtreeview.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QItemSelectionModel, QList
from . import QAbstractItemView, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QAbstractItemModel, QEvent, QItemSelection
  from ..QtCore import QMetaObject, QModelIndex, QPoint, QRect, QSize
  from ..QtCore import QTimerEvent
  from ..QtGui import QDragMoveEvent, QKeyEvent, QMouseEvent, QPaintEvent
  from ..QtGui import QPainter, QRegion
  from . import QHeaderView, QStyleOptionViewItem, QTreeViewPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractItemModel = WAIT['QAbstractItemModel']
  QDragMoveEvent = WAIT['QDragMoveEvent']
  QEvent = WAIT['QEvent']
  QHeaderView = WAIT['QHeaderView']
  QItemSelection = WAIT['QItemSelection']
  QKeyEvent = WAIT['QKeyEvent']
  QModelIndex = WAIT['QModelIndex']
  QMouseEvent = WAIT['QMouseEvent']
  QPaintEvent = WAIT['QPaintEvent']
  QPainter = WAIT['QPainter']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QRegion = WAIT['QRegion']
  QStyleOptionViewItem = WAIT['QStyleOptionViewItem']
  QTimerEvent = WAIT['QTimerEvent']
  QTreeViewPrivate = WAIT['QTreeViewPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTreeView(QAbstractItemView):
  """
  The cute side of Qt's QTreeView: a plain Python object standing in front of
  one C++ QTreeView.

  It is built on the cute 'QAbstractItemView', as Qt's QTreeView is built on
  Qt's QAbstractItemView, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTreeView that has a ritual and that Python can call
  so far, 106 names in all: 'metaObject', 'tr', 'setModel', 'setRootIndex',
  'setSelectionModel', 'header', 'setHeader', 'autoExpandDelay',
  'setAutoExpandDelay', 'indentation', 'setIndentation', 'resetIndentation',
  'rootIsDecorated', 'setRootIsDecorated', 'uniformRowHeights',
  'setUniformRowHeights', 'itemsExpandable', 'setItemsExpandable',
  'expandsOnDoubleClick', 'setExpandsOnDoubleClick',
  'columnViewportPosition', 'columnWidth', 'setColumnWidth', 'columnAt',
  'isColumnHidden', 'setColumnHidden', 'isHeaderHidden', 'setHeaderHidden',
  'isRowHidden', 'setRowHidden', 'isFirstColumnSpanned',
  'setFirstColumnSpanned', 'isExpanded', 'setExpanded', 'setSortingEnabled',
  'isSortingEnabled', 'setAnimated', 'isAnimated', 'setAllColumnsShowFocus',
  'allColumnsShowFocus', 'setWordWrap', 'wordWrap', 'setTreePosition',
  'treePosition', 'keyboardSearch', 'visualRect', 'itemDecorationRect',
  'scrollTo', 'indexAt', 'indexAbove', 'indexBelow', 'doItemsLayout',
  'reset', 'dataChanged', 'selectAll', 'expanded', 'collapsed', 'hideColumn',
  'showColumn', 'expand', 'collapse', 'resizeColumnToContents',
  'sortByColumn', 'expandAll', 'expandRecursively', 'collapseAll',
  'expandToDepth', 'columnResized', 'columnCountChanged', 'columnMoved',
  'reexpand', 'rowsRemoved', 'verticalScrollbarValueChanged',
  'scrollContentsBy', 'rowsInserted', 'rowsAboutToBeRemoved', 'moveCursor',
  'horizontalOffset', 'verticalOffset', 'setSelection',
  'visualRegionForSelection', 'selectedIndexes', 'changeEvent', 'timerEvent',
  'paintEvent', 'drawTree', 'drawRow', 'drawBranches', 'mousePressEvent',
  'mouseReleaseEvent', 'mouseDoubleClickEvent', 'mouseMoveEvent',
  'keyPressEvent', 'dragMoveEvent', 'viewportEvent', 'updateGeometries',
  'viewportSizeHint', 'sizeHintForColumn', 'indexRowSizeHint', 'rowHeight',
  'horizontalScrollbarAction', 'isIndexHidden', 'selectionChanged',
  'currentChanged', 'visualIndex', 'd_func'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QTreeView::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QTreeView::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QTreeView::~QTreeView()': the destructor: Python never removes a
    C++ QTreeView.
  - Qt's 'const QTreeViewPrivate *QTreeView::d_func() const': takes in Python
    what 'QTreeViewPrivate *QTreeView::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 116 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QTreeView is created at the first use, not by 'QTreeView(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTreeView.
  - Qt tells when it has removed the C++ QTreeView. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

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
    Calls Qt's 'QString QTreeView::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#tr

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
    #  QString QTreeView::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN9QTreeView2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTreeView'
  #  The signals Qt declares in QTreeView, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('expanded', 'collapsed')

  #  What C++ makes a QTreeView of, unasked, where a QTreeView is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QTreeView is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QTreeViewPrivate',)

  #  A C++ QTreeView Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTreeView'

  #  The functions Qt calls itself that QTreeView is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'drawRow': (
          ('_ZNK9QTreeView7drawRowEP8QPainterRK20QStyleOptionViewItemRK11QM'
           'odelIndex',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'value', 'QtWidgets:QStyleOptionViewItem'),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'drawBranches': (
          ('_ZNK9QTreeView12drawBranchesEP8QPainterRK5QRectRK11QModelIndex',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'value', 'QtCore:QRect'),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QTreeView::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QTreeView::metaObject() const
    address = self.uglySide.call('ritual_ZNK9QTreeView10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def header(self) -> Optional[QHeaderView]:
    """
    Calls Qt's 'QHeaderView *QTreeView::header() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#header

    Returns
    -------

    Optional[QHeaderView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHeaderView *QTreeView::header() const
    address = self.uglySide.call('ritual_ZNK9QTreeView6headerEv')
    from . import QHeaderView
    return QHeaderView._cuteAt(address)

  def autoExpandDelay(self) -> int:
    """
    Calls Qt's 'int QTreeView::autoExpandDelay() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#autoExpandDelay
    """
    #  int QTreeView::autoExpandDelay() const
    return self.uglySide.call('ritual_ZNK9QTreeView15autoExpandDelayEv')

  def indentation(self) -> int:
    """
    Calls Qt's 'int QTreeView::indentation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#indentation
    """
    #  int QTreeView::indentation() const
    return self.uglySide.call('ritual_ZNK9QTreeView11indentationEv')

  def rootIsDecorated(self) -> bool:
    """
    Calls Qt's 'bool QTreeView::rootIsDecorated() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#rootIsDecorated
    """
    #  bool QTreeView::rootIsDecorated() const
    return self.uglySide.call('ritual_ZNK9QTreeView15rootIsDecoratedEv')

  def uniformRowHeights(self) -> bool:
    """
    Calls Qt's 'bool QTreeView::uniformRowHeights() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#uniformRowHeights
    """
    #  bool QTreeView::uniformRowHeights() const
    return self.uglySide.call('ritual_ZNK9QTreeView17uniformRowHeightsEv')

  def itemsExpandable(self) -> bool:
    """
    Calls Qt's 'bool QTreeView::itemsExpandable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#itemsExpandable
    """
    #  bool QTreeView::itemsExpandable() const
    return self.uglySide.call('ritual_ZNK9QTreeView15itemsExpandableEv')

  def expandsOnDoubleClick(self) -> bool:
    """
    Calls Qt's 'bool QTreeView::expandsOnDoubleClick() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#expandsOnDoubleClick
    """
    #  bool QTreeView::expandsOnDoubleClick() const
    return self.uglySide.call('ritual_ZNK9QTreeView20expandsOnDoubleClickEv')

  @overload(int)
  def columnViewportPosition(self, column: int) -> int:
    """
    Calls Qt's 'int QTreeView::columnViewportPosition(int column) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#columnViewportPosition

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  int QTreeView::columnViewportPosition(int column) const
    return self.uglySide.call(
        'ritual_ZNK9QTreeView22columnViewportPositionEi', column,
    )

  @overload(int)
  def columnWidth(self, column: int) -> int:
    """
    Calls Qt's 'int QTreeView::columnWidth(int column) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#columnWidth

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  int QTreeView::columnWidth(int column) const
    return self.uglySide.call('ritual_ZNK9QTreeView11columnWidthEi', column)

  @overload(int)
  def columnAt(self, x: int) -> int:
    """
    Calls Qt's 'int QTreeView::columnAt(int x) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#columnAt

    Parameters
    ----------

    x : int
      Passed on as it is.
    """
    #  int QTreeView::columnAt(int x) const
    return self.uglySide.call('ritual_ZNK9QTreeView8columnAtEi', x)

  @overload(int)
  def isColumnHidden(self, column: int) -> bool:
    """
    Calls Qt's 'bool QTreeView::isColumnHidden(int column) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#isColumnHidden

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  bool QTreeView::isColumnHidden(int column) const
    return self.uglySide.call(
        'ritual_ZNK9QTreeView14isColumnHiddenEi', column,
    )

  def isHeaderHidden(self) -> bool:
    """
    Calls Qt's 'bool QTreeView::isHeaderHidden() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#isHeaderHidden
    """
    #  bool QTreeView::isHeaderHidden() const
    return self.uglySide.call('ritual_ZNK9QTreeView14isHeaderHiddenEv')

  @overload(int, QModelIndex)
  def isRowHidden(self, row: int, parent: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QTreeView::isRowHidden(int row, const QModelIndex
    &parent) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#isRowHidden

    Parameters
    ----------

    row : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QTreeView::isRowHidden(int row, const QModelIndex &parent) const
    return self.uglySide.call(
        'ritual_ZNK9QTreeView11isRowHiddenEiRK11QModelIndex',
        row, self._valueOf(parent),
    )

  @overload(int, QModelIndex)
  def isFirstColumnSpanned(self, row: int, parent: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QTreeView::isFirstColumnSpanned(int row, const
    QModelIndex &parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#isFirstColumnSpanned

    Parameters
    ----------

    row : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QTreeView::isFirstColumnSpanned(int row, const QModelIndex
    #      &parent) const
    return self.uglySide.call(
        'ritual_ZNK9QTreeView20isFirstColumnSpannedEiRK11QModelIndex',
        row, self._valueOf(parent),
    )

  @overload(QModelIndex)
  def isExpanded(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QTreeView::isExpanded(const QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#isExpanded

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QTreeView::isExpanded(const QModelIndex &index) const
    return self.uglySide.call(
        'ritual_ZNK9QTreeView10isExpandedERK11QModelIndex',
        self._valueOf(index),
    )

  def isSortingEnabled(self) -> bool:
    """
    Calls Qt's 'bool QTreeView::isSortingEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#isSortingEnabled
    """
    #  bool QTreeView::isSortingEnabled() const
    return self.uglySide.call('ritual_ZNK9QTreeView16isSortingEnabledEv')

  def isAnimated(self) -> bool:
    """
    Calls Qt's 'bool QTreeView::isAnimated() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#isAnimated
    """
    #  bool QTreeView::isAnimated() const
    return self.uglySide.call('ritual_ZNK9QTreeView10isAnimatedEv')

  def allColumnsShowFocus(self) -> bool:
    """
    Calls Qt's 'bool QTreeView::allColumnsShowFocus() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#allColumnsShowFocus
    """
    #  bool QTreeView::allColumnsShowFocus() const
    return self.uglySide.call('ritual_ZNK9QTreeView19allColumnsShowFocusEv')

  def wordWrap(self) -> bool:
    """
    Calls Qt's 'bool QTreeView::wordWrap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#wordWrap
    """
    #  bool QTreeView::wordWrap() const
    return self.uglySide.call('ritual_ZNK9QTreeView8wordWrapEv')

  def treePosition(self) -> int:
    """
    Calls Qt's 'int QTreeView::treePosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#treePosition
    """
    #  int QTreeView::treePosition() const
    return self.uglySide.call('ritual_ZNK9QTreeView12treePositionEv')

  @overload(QModelIndex)
  def visualRect(self, index: QModelIndex) -> QRect:
    """
    Calls Qt's 'QRect QTreeView::visualRect(const QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#visualRect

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
    #  QRect QTreeView::visualRect(const QModelIndex &index) const
    ritual = 'ritual_ZNK9QTreeView10visualRectERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QTreeView10visualRectERK11QModelIndex'
    address = self.uglySide.call(ritual, self._valueOf(index))
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QModelIndex)
  def itemDecorationRect(self, index: QModelIndex) -> QRect:
    """
    Calls Qt's 'QRect QTreeView::itemDecorationRect(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#itemDecorationRect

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
    #  QRect QTreeView::itemDecorationRect(const QModelIndex &index) const
    address = self.uglySide.call(
        'ritual_ZNK9QTreeView18itemDecorationRectERK11QModelIndex',
        self._valueOf(index),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QPoint)
  def indexAt(self, p: QPoint) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QTreeView::indexAt(const QPoint &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#indexAt

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QTreeView::indexAt(const QPoint &p) const
    ritual = 'ritual_ZNK9QTreeView7indexAtERK6QPoint'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QTreeView7indexAtERK6QPoint'
    address = self.uglySide.call(ritual, self._valueOf(p))
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  def indexAbove(self, index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QTreeView::indexAbove(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#indexAbove

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QTreeView::indexAbove(const QModelIndex &index) const
    address = self.uglySide.call(
        'ritual_ZNK9QTreeView10indexAboveERK11QModelIndex',
        self._valueOf(index),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  def indexBelow(self, index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QTreeView::indexBelow(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#indexBelow

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QTreeView::indexBelow(const QModelIndex &index) const
    address = self.uglySide.call(
        'ritual_ZNK9QTreeView10indexBelowERK11QModelIndex',
        self._valueOf(index),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  def horizontalOffset(self) -> int:
    """
    Calls Qt's 'int QTreeView::horizontalOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#horizontalOffset
    """
    #  int QTreeView::horizontalOffset() const
    ritual = 'ritual_ZNK9QTreeView16horizontalOffsetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QTreeView16horizontalOffsetEv'
    return self.uglySide.call(ritual)

  def verticalOffset(self) -> int:
    """
    Calls Qt's 'int QTreeView::verticalOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#verticalOffset
    """
    #  int QTreeView::verticalOffset() const
    ritual = 'ritual_ZNK9QTreeView14verticalOffsetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QTreeView14verticalOffsetEv'
    return self.uglySide.call(ritual)

  @overload(QItemSelection)
  def visualRegionForSelection(self, selection: QItemSelection) -> QRegion:
    """
    Calls Qt's 'QRegion QTreeView::visualRegionForSelection(const
    QItemSelection &selection) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#visualRegionForSelection

    Parameters
    ----------

    selection : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QTreeView::visualRegionForSelection(const QItemSelection
    #      &selection) const
    ritual = (
        'ritual_ZNK9QTreeView24visualRegionForSelectionERK14QItemSelection')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9QTreeView24visualRegionForSelectionERK14QItemSele'
          'ction')
    address = self.uglySide.call(ritual, self._valueOf(selection))
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  def selectedIndexes(self) -> QList[QModelIndex]:
    """
    Calls Qt's 'QModelIndexList QTreeView::selectedIndexes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#selectedIndexes

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QModelIndexList QTreeView::selectedIndexes() const
    ritual = 'ritual_ZNK9QTreeView15selectedIndexesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QTreeView15selectedIndexesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

  def viewportSizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QTreeView::viewportSizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#viewportSizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QTreeView::viewportSizeHint() const
    ritual = 'ritual_ZNK9QTreeView16viewportSizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QTreeView16viewportSizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(int)
  def sizeHintForColumn(self, column: int) -> int:
    """
    Calls Qt's 'int QTreeView::sizeHintForColumn(int column) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#sizeHintForColumn

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  int QTreeView::sizeHintForColumn(int column) const
    ritual = 'ritual_ZNK9QTreeView17sizeHintForColumnEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QTreeView17sizeHintForColumnEi'
    return self.uglySide.call(ritual, column)

  @overload(QModelIndex)
  def indexRowSizeHint(self, index: QModelIndex) -> int:
    """
    Calls Qt's 'int QTreeView::indexRowSizeHint(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#indexRowSizeHint

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  int QTreeView::indexRowSizeHint(const QModelIndex &index) const
    return self.uglySide.call(
        'ritual_ZNK9QTreeView16indexRowSizeHintERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def rowHeight(self, index: QModelIndex) -> int:
    """
    Calls Qt's 'int QTreeView::rowHeight(const QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#rowHeight

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  int QTreeView::rowHeight(const QModelIndex &index) const
    return self.uglySide.call(
        'ritual_ZNK9QTreeView9rowHeightERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def isIndexHidden(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QTreeView::isIndexHidden(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#isIndexHidden

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QTreeView::isIndexHidden(const QModelIndex &index) const
    ritual = 'ritual_ZNK9QTreeView13isIndexHiddenERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QTreeView13isIndexHiddenERK11QModelIndex'
    return self.uglySide.call(ritual, self._valueOf(index))

  @overload(QModelIndex)
  def visualIndex(self, index: QModelIndex) -> int:
    """
    Calls Qt's 'int QTreeView::visualIndex(const QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#visualIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  int QTreeView::visualIndex(const QModelIndex &index) const
    return self.uglySide.call(
        'ritual_ZNK9QTreeView11visualIndexERK11QModelIndex',
        self._valueOf(index),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstractItemModel)
  @overload(NoneType)
  def setModel(self, model: Optional[QAbstractItemModel]) -> None:
    """
    Calls Qt's 'void QTreeView::setModel(QAbstractItemModel *model)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setModel

    Parameters
    ----------

    model : Optional[QAbstractItemModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::setModel(QAbstractItemModel *model)
    ritual = 'ritual_ZN9QTreeView8setModelEP18QAbstractItemModel'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView8setModelEP18QAbstractItemModel'
    self.uglySide.call(ritual, self._addressOf(model))

  @overload(QModelIndex)
  def setRootIndex(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QTreeView::setRootIndex(const QModelIndex &index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setRootIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QTreeView::setRootIndex(const QModelIndex &index)
    ritual = 'ritual_ZN9QTreeView12setRootIndexERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView12setRootIndexERK11QModelIndex'
    self.uglySide.call(ritual, self._valueOf(index))

  @overload(QItemSelectionModel)
  @overload(NoneType)
  def setSelectionModel(
      self,
      selectionModel: Optional[QItemSelectionModel],
  ) -> None:
    """
    Calls Qt's 'void QTreeView::setSelectionModel(QItemSelectionModel
    *selectionModel)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setSelectionModel

    Parameters
    ----------

    selectionModel : Optional[QItemSelectionModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::setSelectionModel(QItemSelectionModel *selectionModel)
    ritual = 'ritual_ZN9QTreeView17setSelectionModelEP19QItemSelectionModel'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QTreeView17setSelectionModelEP19QItemSelectionMode'
          'l')
    self.uglySide.call(ritual, self._addressOf(selectionModel))

  @overload(QHeaderView)
  @overload(NoneType)
  def setHeader(self, header: Optional[QHeaderView]) -> None:
    """
    Calls Qt's 'void QTreeView::setHeader(QHeaderView *header)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setHeader

    Parameters
    ----------

    header : Optional[QHeaderView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::setHeader(QHeaderView *header)
    self.uglySide.call(
        'ritual_ZN9QTreeView9setHeaderEP11QHeaderView',
        self._addressOf(header),
    )

  @overload(int)
  def setAutoExpandDelay(self, delay: int) -> None:
    """
    Calls Qt's 'void QTreeView::setAutoExpandDelay(int delay)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setAutoExpandDelay

    Parameters
    ----------

    delay : int
      Passed on as it is.
    """
    #  void QTreeView::setAutoExpandDelay(int delay)
    self.uglySide.call('ritual_ZN9QTreeView18setAutoExpandDelayEi', delay)

  @overload(int)
  def setIndentation(self, i: int) -> None:
    """
    Calls Qt's 'void QTreeView::setIndentation(int i)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setIndentation

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QTreeView::setIndentation(int i)
    self.uglySide.call('ritual_ZN9QTreeView14setIndentationEi', i)

  @overload(bool)
  def setRootIsDecorated(self, show: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setRootIsDecorated(bool show)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setRootIsDecorated

    Parameters
    ----------

    show : bool
      Passed on as it is.
    """
    #  void QTreeView::setRootIsDecorated(bool show)
    self.uglySide.call('ritual_ZN9QTreeView18setRootIsDecoratedEb', show)

  @overload(bool)
  def setUniformRowHeights(self, uniform: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setUniformRowHeights(bool uniform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#setUniformRowHeights

    Parameters
    ----------

    uniform : bool
      Passed on as it is.
    """
    #  void QTreeView::setUniformRowHeights(bool uniform)
    self.uglySide.call(
        'ritual_ZN9QTreeView20setUniformRowHeightsEb', uniform,
    )

  @overload(bool)
  def setItemsExpandable(self, enable: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setItemsExpandable(bool enable)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setItemsExpandable

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QTreeView::setItemsExpandable(bool enable)
    self.uglySide.call('ritual_ZN9QTreeView18setItemsExpandableEb', enable)

  @overload(bool)
  def setExpandsOnDoubleClick(self, enable: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setExpandsOnDoubleClick(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#setExpandsOnDoubleClick

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QTreeView::setExpandsOnDoubleClick(bool enable)
    self.uglySide.call(
        'ritual_ZN9QTreeView23setExpandsOnDoubleClickEb', enable,
    )

  @overload(int, int)
  def setColumnWidth(self, column: int, width: int) -> None:
    """
    Calls Qt's 'void QTreeView::setColumnWidth(int column, int width)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setColumnWidth

    Parameters
    ----------

    column : int
      Passed on as it is.

    width : int
      Passed on as it is.
    """
    #  void QTreeView::setColumnWidth(int column, int width)
    self.uglySide.call(
        'ritual_ZN9QTreeView14setColumnWidthEii', column, width,
    )

  @overload(int, bool)
  def setColumnHidden(self, column: int, hide: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setColumnHidden(int column, bool hide)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setColumnHidden

    Parameters
    ----------

    column : int
      Passed on as it is.

    hide : bool
      Passed on as it is.
    """
    #  void QTreeView::setColumnHidden(int column, bool hide)
    self.uglySide.call(
        'ritual_ZN9QTreeView15setColumnHiddenEib', column, hide,
    )

  @overload(bool)
  def setHeaderHidden(self, hide: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setHeaderHidden(bool hide)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setHeaderHidden

    Parameters
    ----------

    hide : bool
      Passed on as it is.
    """
    #  void QTreeView::setHeaderHidden(bool hide)
    self.uglySide.call('ritual_ZN9QTreeView15setHeaderHiddenEb', hide)

  @overload(int, QModelIndex, bool)
  def setRowHidden(self, row: int, parent: QModelIndex, hide: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setRowHidden(int row, const QModelIndex
    &parent, bool hide)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setRowHidden

    Parameters
    ----------

    row : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    hide : bool
      Passed on as it is.
    """
    #  void QTreeView::setRowHidden(int row, const QModelIndex &parent, bool
    #      hide)
    self.uglySide.call(
        'ritual_ZN9QTreeView12setRowHiddenEiRK11QModelIndexb',
        row, self._valueOf(parent), hide,
    )

  @overload(int, QModelIndex, bool)
  def setFirstColumnSpanned(
      self,
      row: int,
      parent: QModelIndex,
      span: bool,
  ) -> None:
    """
    Calls Qt's 'void QTreeView::setFirstColumnSpanned(int row, const
    QModelIndex &parent, bool span)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#setFirstColumnSpanned

    Parameters
    ----------

    row : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    span : bool
      Passed on as it is.
    """
    #  void QTreeView::setFirstColumnSpanned(int row, const QModelIndex
    #      &parent, bool span)
    self.uglySide.call(
        'ritual_ZN9QTreeView21setFirstColumnSpannedEiRK11QModelIndexb',
        row, self._valueOf(parent), span,
    )

  @overload(QModelIndex, bool)
  def setExpanded(self, index: QModelIndex, expand: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setExpanded(const QModelIndex &index, bool
    expand)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setExpanded

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    expand : bool
      Passed on as it is.
    """
    #  void QTreeView::setExpanded(const QModelIndex &index, bool expand)
    self.uglySide.call(
        'ritual_ZN9QTreeView11setExpandedERK11QModelIndexb',
        self._valueOf(index), expand,
    )

  @overload(bool)
  def setSortingEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setSortingEnabled(bool enable)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setSortingEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QTreeView::setSortingEnabled(bool enable)
    self.uglySide.call('ritual_ZN9QTreeView17setSortingEnabledEb', enable)

  @overload(bool)
  def setAnimated(self, enable: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setAnimated(bool enable)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setAnimated

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QTreeView::setAnimated(bool enable)
    self.uglySide.call('ritual_ZN9QTreeView11setAnimatedEb', enable)

  @overload(bool)
  def setAllColumnsShowFocus(self, enable: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setAllColumnsShowFocus(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#setAllColumnsShowFocus

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QTreeView::setAllColumnsShowFocus(bool enable)
    self.uglySide.call(
        'ritual_ZN9QTreeView22setAllColumnsShowFocusEb', enable,
    )

  @overload(bool)
  def setWordWrap(self, on: bool) -> None:
    """
    Calls Qt's 'void QTreeView::setWordWrap(bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setWordWrap

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QTreeView::setWordWrap(bool on)
    self.uglySide.call('ritual_ZN9QTreeView11setWordWrapEb', on)

  @overload(int)
  def setTreePosition(self, logicalIndex: int) -> None:
    """
    Calls Qt's 'void QTreeView::setTreePosition(int logicalIndex)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setTreePosition

    Parameters
    ----------

    logicalIndex : int
      Passed on as it is.
    """
    #  void QTreeView::setTreePosition(int logicalIndex)
    self.uglySide.call(
        'ritual_ZN9QTreeView15setTreePositionEi', logicalIndex,
    )

  @overload(QRect, QItemSelectionModel.SelectionFlags)
  def setSelection(
      self,
      rect: QRect,
      command: QItemSelectionModel.SelectionFlags,
  ) -> None:
    """
    Calls Qt's 'void QTreeView::setSelection(const QRect &rect,
    QItemSelectionModel::SelectionFlags command)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#setSelection

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    command : QItemSelectionModel.SelectionFlags
      Passed on as its number.
    """
    #  void QTreeView::setSelection(const QRect &rect,
    #      QItemSelectionModel::SelectionFlags command)
    ritual = (
        'ritual_ZN9QTreeView12setSelectionERK5QRect6QFlagsIN19QItemSelectio'
        'nModel13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QTreeView12setSelectionERK5QRect6QFlagsIN19QItemSe'
          'lectionModel13SelectionFlagEE')
    self.uglySide.call(ritual, self._valueOf(rect), command.value)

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
  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """
    Notes what was given, for Qt's 'QTreeView::QTreeView(QWidget *parent)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#QTreeView

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTreeView::QTreeView(QWidget *parent)
    self._noteCreation(QTreeView, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN9QTreeViewC1EP7QWidget',
        self._addressOf(parent),
    ))

  @overload(QTreeViewPrivate)
  @overload(QTreeViewPrivate, QWidget)
  @overload(QTreeViewPrivate, NoneType)
  def __init__(
      self,
      dd: QTreeViewPrivate,
      parent: Optional[QWidget] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QTreeView::QTreeView(QTreeViewPrivate
    &dd, QWidget *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#QTreeView

    Parameters
    ----------

    dd : QTreeViewPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTreeView::QTreeView(QTreeViewPrivate &dd, QWidget *parent)
    self._noteCreation(QTreeView, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN9QTreeViewC1ER16QTreeViewPrivateP7QWidget',
        self._addressOf(dd), self._addressOf(parent),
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

  def resetIndentation(self) -> None:
    """
    Calls Qt's 'void QTreeView::resetIndentation()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#resetIndentation
    """
    #  void QTreeView::resetIndentation()
    self.uglySide.call('ritual_ZN9QTreeView16resetIndentationEv')

  @overload(str)
  def keyboardSearch(self, search: str) -> None:
    """
    Calls Qt's 'void QTreeView::keyboardSearch(const QString &search)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#keyboardSearch

    Parameters
    ----------

    search : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTreeView::keyboardSearch(const QString &search)
    ritual = 'ritual_ZN9QTreeView14keyboardSearchERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView14keyboardSearchERK7QString'
    self.uglySide.call(ritual, search)

  @overload(QModelIndex)
  @overload(QModelIndex, QAbstractItemView.ScrollHint)
  def scrollTo(
      self,
      index: QModelIndex,
      hint: QAbstractItemView.ScrollHint = (
          QAbstractItemView.ScrollHint.EnsureVisible),
  ) -> None:
    """
    Calls Qt's 'void QTreeView::scrollTo(const QModelIndex &index, ScrollHint
    hint)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#scrollTo

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    hint : QAbstractItemView.ScrollHint
      Passed on as its number. May be left out, as in Qt: it is then
      QAbstractItemView.ScrollHint.EnsureVisible.
    """
    #  void QTreeView::scrollTo(const QModelIndex &index, ScrollHint hint)
    ritual = (
        'ritual_ZN9QTreeView8scrollToERK11QModelIndexN17QAbstractItemView10'
        'ScrollHintE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QTreeView8scrollToERK11QModelIndexN17QAbstractItem'
          'View10ScrollHintE')
    self.uglySide.call(ritual, self._valueOf(index), hint.value)

  def doItemsLayout(self) -> None:
    """
    Calls Qt's 'void QTreeView::doItemsLayout()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#doItemsLayout
    """
    #  void QTreeView::doItemsLayout()
    ritual = 'ritual_ZN9QTreeView13doItemsLayoutEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView13doItemsLayoutEv'
    self.uglySide.call(ritual)

  def reset(self) -> None:
    """
    Calls Qt's 'void QTreeView::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#reset
    """
    #  void QTreeView::reset()
    ritual = 'ritual_ZN9QTreeView5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView5resetEv'
    self.uglySide.call(ritual)

  @overload(QModelIndex, QModelIndex)
  @overload(QModelIndex, QModelIndex, QList[int])
  def dataChanged(
      self,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
      roles: Optional[QList[int]] = None,
  ) -> None:
    """
    Calls Qt's 'void QTreeView::dataChanged(const QModelIndex &topLeft, const
    QModelIndex &bottomRight, const QList<int> &roles)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#dataChanged

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roles : Optional[QList[int]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[int]()' is then passed on.
    """
    #  void QTreeView::dataChanged(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight, const QList<int> &roles)
    if roles is None:
      roles = QList[int]()
    ritual = 'ritual_ZN9QTreeView11dataChangedERK11QModelIndexS2_RK5QListIiE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QTreeView11dataChangedERK11QModelIndexS2_RK5QListI'
          'iE')
    self.uglySide.call(
        ritual,
        self._valueOf(topLeft), self._valueOf(bottomRight),
        self._valueOf(roles),
    )

  def selectAll(self) -> None:
    """
    Calls Qt's 'void QTreeView::selectAll()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#selectAll
    """
    #  void QTreeView::selectAll()
    ritual = 'ritual_ZN9QTreeView9selectAllEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView9selectAllEv'
    self.uglySide.call(ritual)

  @overload(QModelIndex)
  def expanded(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QTreeView::expanded(const QModelIndex &index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#expanded

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QTreeView::expanded(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN9QTreeView8expandedERK11QModelIndex', self._valueOf(index),
    )

  @overload(QModelIndex)
  def collapsed(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QTreeView::collapsed(const QModelIndex &index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#collapsed

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QTreeView::collapsed(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN9QTreeView9collapsedERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(int)
  def hideColumn(self, column: int) -> None:
    """
    Calls Qt's 'void QTreeView::hideColumn(int column)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#hideColumn

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  void QTreeView::hideColumn(int column)
    self.uglySide.call('ritual_ZN9QTreeView10hideColumnEi', column)

  @overload(int)
  def showColumn(self, column: int) -> None:
    """
    Calls Qt's 'void QTreeView::showColumn(int column)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#showColumn

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  void QTreeView::showColumn(int column)
    self.uglySide.call('ritual_ZN9QTreeView10showColumnEi', column)

  @overload(QModelIndex)
  def expand(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QTreeView::expand(const QModelIndex &index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#expand

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QTreeView::expand(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN9QTreeView6expandERK11QModelIndex', self._valueOf(index),
    )

  @overload(QModelIndex)
  def collapse(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QTreeView::collapse(const QModelIndex &index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#collapse

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QTreeView::collapse(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN9QTreeView8collapseERK11QModelIndex', self._valueOf(index),
    )

  @overload(int)
  def resizeColumnToContents(self, column: int) -> None:
    """
    Calls Qt's 'void QTreeView::resizeColumnToContents(int column)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#resizeColumnToContents

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  void QTreeView::resizeColumnToContents(int column)
    self.uglySide.call(
        'ritual_ZN9QTreeView22resizeColumnToContentsEi', column,
    )

  @overload(int, Qt.SortOrder)
  def sortByColumn(self, column: int, order: Qt.SortOrder) -> None:
    """
    Calls Qt's 'void QTreeView::sortByColumn(int column, Qt::SortOrder
    order)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#sortByColumn

    Parameters
    ----------

    column : int
      Passed on as it is.

    order : Qt.SortOrder
      Passed on as its number.
    """
    #  void QTreeView::sortByColumn(int column, Qt::SortOrder order)
    self.uglySide.call(
        'ritual_ZN9QTreeView12sortByColumnEiN2Qt9SortOrderE',
        column, order.value,
    )

  def expandAll(self) -> None:
    """
    Calls Qt's 'void QTreeView::expandAll()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#expandAll
    """
    #  void QTreeView::expandAll()
    self.uglySide.call('ritual_ZN9QTreeView9expandAllEv')

  @overload(QModelIndex)
  @overload(QModelIndex, int)
  def expandRecursively(self, index: QModelIndex, depth: int = -1) -> None:
    """
    Calls Qt's 'void QTreeView::expandRecursively(const QModelIndex &index,
    int depth)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#expandRecursively

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    depth : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QTreeView::expandRecursively(const QModelIndex &index, int depth)
    self.uglySide.call(
        'ritual_ZN9QTreeView17expandRecursivelyERK11QModelIndexi',
        self._valueOf(index), depth,
    )

  def collapseAll(self) -> None:
    """
    Calls Qt's 'void QTreeView::collapseAll()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#collapseAll
    """
    #  void QTreeView::collapseAll()
    self.uglySide.call('ritual_ZN9QTreeView11collapseAllEv')

  @overload(int)
  def expandToDepth(self, depth: int) -> None:
    """
    Calls Qt's 'void QTreeView::expandToDepth(int depth)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#expandToDepth

    Parameters
    ----------

    depth : int
      Passed on as it is.
    """
    #  void QTreeView::expandToDepth(int depth)
    self.uglySide.call('ritual_ZN9QTreeView13expandToDepthEi', depth)

  @overload(int, int, int)
  def columnResized(self, column: int, oldSize: int, newSize: int) -> None:
    """
    Calls Qt's 'void QTreeView::columnResized(int column, int oldSize, int
    newSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#columnResized

    Parameters
    ----------

    column : int
      Passed on as it is.

    oldSize : int
      Passed on as it is.

    newSize : int
      Passed on as it is.
    """
    #  void QTreeView::columnResized(int column, int oldSize, int newSize)
    self.uglySide.call(
        'ritual_ZN9QTreeView13columnResizedEiii', column, oldSize, newSize,
    )

  @overload(int, int)
  def columnCountChanged(self, oldCount: int, newCount: int) -> None:
    """
    Calls Qt's 'void QTreeView::columnCountChanged(int oldCount, int
    newCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#columnCountChanged

    Parameters
    ----------

    oldCount : int
      Passed on as it is.

    newCount : int
      Passed on as it is.
    """
    #  void QTreeView::columnCountChanged(int oldCount, int newCount)
    self.uglySide.call(
        'ritual_ZN9QTreeView18columnCountChangedEii', oldCount, newCount,
    )

  def columnMoved(self) -> None:
    """
    Calls Qt's 'void QTreeView::columnMoved()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#columnMoved
    """
    #  void QTreeView::columnMoved()
    self.uglySide.call('ritual_ZN9QTreeView11columnMovedEv')

  def reexpand(self) -> None:
    """
    Calls Qt's 'void QTreeView::reexpand()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#reexpand
    """
    #  void QTreeView::reexpand()
    self.uglySide.call('ritual_ZN9QTreeView8reexpandEv')

  @overload(QModelIndex, int, int)
  def rowsRemoved(self, parent: QModelIndex, first: int, last: int) -> None:
    """
    Calls Qt's 'void QTreeView::rowsRemoved(const QModelIndex &parent, int
    first, int last)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#rowsRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QTreeView::rowsRemoved(const QModelIndex &parent, int first, int
    #      last)
    self.uglySide.call(
        'ritual_ZN9QTreeView11rowsRemovedERK11QModelIndexii',
        self._valueOf(parent), first, last,
    )

  @overload(int)
  def verticalScrollbarValueChanged(self, value: int) -> None:
    """
    Calls Qt's 'void QTreeView::verticalScrollbarValueChanged(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#verticalScrollbarValueChanged

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QTreeView::verticalScrollbarValueChanged(int value)
    ritual = 'ritual_ZN9QTreeView29verticalScrollbarValueChangedEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView29verticalScrollbarValueChangedEi'
    self.uglySide.call(ritual, value)

  @overload(int, int)
  def scrollContentsBy(self, dx: int, dy: int) -> None:
    """
    Calls Qt's 'void QTreeView::scrollContentsBy(int dx, int dy)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#scrollContentsBy

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.
    """
    #  void QTreeView::scrollContentsBy(int dx, int dy)
    ritual = 'ritual_ZN9QTreeView16scrollContentsByEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView16scrollContentsByEii'
    self.uglySide.call(ritual, dx, dy)

  @overload(QModelIndex, int, int)
  def rowsInserted(self, parent: QModelIndex, start: int, end: int) -> None:
    """
    Calls Qt's 'void QTreeView::rowsInserted(const QModelIndex &parent, int
    start, int end)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#rowsInserted

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QTreeView::rowsInserted(const QModelIndex &parent, int start, int
    #      end)
    ritual = 'ritual_ZN9QTreeView12rowsInsertedERK11QModelIndexii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView12rowsInsertedERK11QModelIndexii'
    self.uglySide.call(ritual, self._valueOf(parent), start, end)

  @overload(QModelIndex, int, int)
  def rowsAboutToBeRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QTreeView::rowsAboutToBeRemoved(const QModelIndex
    &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#rowsAboutToBeRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QTreeView::rowsAboutToBeRemoved(const QModelIndex &parent, int
    #      start, int end)
    ritual = 'ritual_ZN9QTreeView20rowsAboutToBeRemovedERK11QModelIndexii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QTreeView20rowsAboutToBeRemovedERK11QModelIndexii')
    self.uglySide.call(ritual, self._valueOf(parent), start, end)

  @overload(QAbstractItemView.CursorAction, Qt.KeyboardModifiers)
  def moveCursor(
      self,
      cursorAction: QAbstractItemView.CursorAction,
      modifiers: Qt.KeyboardModifiers,
  ) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QTreeView::moveCursor(CursorAction cursorAction,
    Qt::KeyboardModifiers modifiers)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#moveCursor

    Parameters
    ----------

    cursorAction : QAbstractItemView.CursorAction
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QTreeView::moveCursor(CursorAction cursorAction,
    #      Qt::KeyboardModifiers modifiers)
    ritual = (
        'ritual_ZN9QTreeView10moveCursorEN17QAbstractItemView12CursorAction'
        'E6QFlagsIN2Qt16KeyboardModifierEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QTreeView10moveCursorEN17QAbstractItemView12Cursor'
          'ActionE6QFlagsIN2Qt16KeyboardModifierEE')
    address = self.uglySide.call(ritual, cursorAction.value, modifiers.value)
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QEvent)
  @overload(NoneType)
  def changeEvent(self, event: Optional[QEvent]) -> None:
    """
    Calls Qt's 'void QTreeView::changeEvent(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#changeEvent

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::changeEvent(QEvent *event)
    ritual = 'ritual_ZN9QTreeView11changeEventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView11changeEventEP6QEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QTreeView::timerEvent(QTimerEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::timerEvent(QTimerEvent *event)
    ritual = 'ritual_ZN9QTreeView10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView10timerEventEP11QTimerEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QPaintEvent)
  @overload(NoneType)
  def paintEvent(self, event: Optional[QPaintEvent]) -> None:
    """
    Calls Qt's 'void QTreeView::paintEvent(QPaintEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#paintEvent

    Parameters
    ----------

    event : Optional[QPaintEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::paintEvent(QPaintEvent *event)
    ritual = 'ritual_ZN9QTreeView10paintEventEP11QPaintEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView10paintEventEP11QPaintEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QPainter, QRegion)
  @overload(NoneType, QRegion)
  def drawTree(self, painter: Optional[QPainter], region: QRegion) -> None:
    """
    Calls Qt's 'void QTreeView::drawTree(QPainter *painter, const QRegion
    &region) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#drawTree

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QTreeView::drawTree(QPainter *painter, const QRegion &region)
    #      const
    self.uglySide.call(
        'ritual_ZNK9QTreeView8drawTreeEP8QPainterRK7QRegion',
        self._addressOf(painter), self._valueOf(region),
    )

  @overload(QPainter, QStyleOptionViewItem, QModelIndex)
  @overload(NoneType, QStyleOptionViewItem, QModelIndex)
  def drawRow(
      self,
      painter: Optional[QPainter],
      options: QStyleOptionViewItem,
      index: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void QTreeView::drawRow(QPainter *painter, const
    QStyleOptionViewItem &options, const QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#drawRow

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    options : QStyleOptionViewItem
      Passed on as a value: Qt reads the C++ QStyleOptionViewItem, which
      stays Python's own.

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QTreeView::drawRow(QPainter *painter, const QStyleOptionViewItem
    #      &options, const QModelIndex &index) const
    ritual = (
        'ritual_ZNK9QTreeView7drawRowEP8QPainterRK20QStyleOptionViewItemRK1'
        '1QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9QTreeView7drawRowEP8QPainterRK20QStyleOptionViewI'
          'temRK11QModelIndex')
    self.uglySide.call(
        ritual,
        self._addressOf(painter), self._valueOf(options),
        self._valueOf(index),
    )

  @overload(QPainter, QRect, QModelIndex)
  @overload(NoneType, QRect, QModelIndex)
  def drawBranches(
      self,
      painter: Optional[QPainter],
      rect: QRect,
      index: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void QTreeView::drawBranches(QPainter *painter, const QRect
    &rect, const QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#drawBranches

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QTreeView::drawBranches(QPainter *painter, const QRect &rect,
    #      const QModelIndex &index) const
    ritual = (
        'ritual_ZNK9QTreeView12drawBranchesEP8QPainterRK5QRectRK11QModelInd'
        'ex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9QTreeView12drawBranchesEP8QPainterRK5QRectRK11QMo'
          'delIndex')
    self.uglySide.call(
        ritual,
        self._addressOf(painter), self._valueOf(rect), self._valueOf(index),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QTreeView::mousePressEvent(QMouseEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::mousePressEvent(QMouseEvent *event)
    ritual = 'ritual_ZN9QTreeView15mousePressEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView15mousePressEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QTreeView::mouseReleaseEvent(QMouseEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#mouseReleaseEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::mouseReleaseEvent(QMouseEvent *event)
    ritual = 'ritual_ZN9QTreeView17mouseReleaseEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView17mouseReleaseEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseDoubleClickEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QTreeView::mouseDoubleClickEvent(QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#mouseDoubleClickEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::mouseDoubleClickEvent(QMouseEvent *event)
    ritual = 'ritual_ZN9QTreeView21mouseDoubleClickEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QTreeView21mouseDoubleClickEventEP11QMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseMoveEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QTreeView::mouseMoveEvent(QMouseEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#mouseMoveEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::mouseMoveEvent(QMouseEvent *event)
    ritual = 'ritual_ZN9QTreeView14mouseMoveEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView14mouseMoveEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyPressEvent(self, event: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QTreeView::keyPressEvent(QKeyEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#keyPressEvent

    Parameters
    ----------

    event : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::keyPressEvent(QKeyEvent *event)
    ritual = 'ritual_ZN9QTreeView13keyPressEventEP9QKeyEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView13keyPressEventEP9QKeyEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QDragMoveEvent)
  @overload(NoneType)
  def dragMoveEvent(self, event: Optional[QDragMoveEvent]) -> None:
    """
    Calls Qt's 'void QTreeView::dragMoveEvent(QDragMoveEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#dragMoveEvent

    Parameters
    ----------

    event : Optional[QDragMoveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTreeView::dragMoveEvent(QDragMoveEvent *event)
    ritual = 'ritual_ZN9QTreeView13dragMoveEventEP14QDragMoveEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView13dragMoveEventEP14QDragMoveEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QEvent)
  @overload(NoneType)
  def viewportEvent(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QTreeView::viewportEvent(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#viewportEvent

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QTreeView::viewportEvent(QEvent *event)
    ritual = 'ritual_ZN9QTreeView13viewportEventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView13viewportEventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  def updateGeometries(self) -> None:
    """
    Calls Qt's 'void QTreeView::updateGeometries()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#updateGeometries
    """
    #  void QTreeView::updateGeometries()
    ritual = 'ritual_ZN9QTreeView16updateGeometriesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView16updateGeometriesEv'
    self.uglySide.call(ritual)

  @overload(int)
  def horizontalScrollbarAction(self, action: int) -> None:
    """
    Calls Qt's 'void QTreeView::horizontalScrollbarAction(int action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreeview.html#horizontalScrollbarAction

    Parameters
    ----------

    action : int
      Passed on as it is.
    """
    #  void QTreeView::horizontalScrollbarAction(int action)
    ritual = 'ritual_ZN9QTreeView25horizontalScrollbarActionEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView25horizontalScrollbarActionEi'
    self.uglySide.call(ritual, action)

  @overload(QItemSelection, QItemSelection)
  def selectionChanged(
      self,
      selected: QItemSelection,
      deselected: QItemSelection,
  ) -> None:
    """
    Calls Qt's 'void QTreeView::selectionChanged(const QItemSelection
    &selected, const QItemSelection &deselected)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#selectionChanged

    Parameters
    ----------

    selected : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.

    deselected : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.
    """
    #  void QTreeView::selectionChanged(const QItemSelection &selected, const
    #      QItemSelection &deselected)
    ritual = 'ritual_ZN9QTreeView16selectionChangedERK14QItemSelectionS2_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QTreeView16selectionChangedERK14QItemSelectionS2_')
    self.uglySide.call(
        ritual, self._valueOf(selected), self._valueOf(deselected),
    )

  @overload(QModelIndex, QModelIndex)
  def currentChanged(
      self,
      current: QModelIndex,
      previous: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void QTreeView::currentChanged(const QModelIndex &current,
    const QModelIndex &previous)'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#currentChanged

    Parameters
    ----------

    current : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    previous : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QTreeView::currentChanged(const QModelIndex &current, const
    #      QModelIndex &previous)
    ritual = 'ritual_ZN9QTreeView14currentChangedERK11QModelIndexS2_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QTreeView14currentChangedERK11QModelIndexS2_'
    self.uglySide.call(
        ritual, self._valueOf(current), self._valueOf(previous),
    )

  def d_func(self) -> Optional[QTreeViewPrivate]:
    """
    Calls Qt's 'QTreeViewPrivate *QTreeView::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreeview.html#d_func

    Returns
    -------

    Optional[QTreeViewPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTreeViewPrivate *QTreeView::d_func()
    address = self.uglySide.call('ritual_ZN9QTreeView6d_funcEv')
    from . import QTreeViewPrivate
    return QTreeViewPrivate._cuteAt(address)
