"""
QCommonListViewBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlistview_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCommonListViewBase to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QAbstractItemView, QListView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QModelIndex, QPoint, QRect, QSize
  from ..QtGui import QDragLeaveEvent, QDragMoveEvent, QDropEvent, QPainter
  from . import QAbstractItemDelegate, QListViewItem, QListViewLayoutInfo
  from . import QListViewPrivate, QScrollBar, QStyleOptionViewItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDragLeaveEvent = WAIT['QDragLeaveEvent']
  QDragMoveEvent = WAIT['QDragMoveEvent']
  QDropEvent = WAIT['QDropEvent']
  QListViewItem = WAIT['QListViewItem']
  QListViewLayoutInfo = WAIT['QListViewLayoutInfo']
  QListViewPrivate = WAIT['QListViewPrivate']
  QModelIndex = WAIT['QModelIndex']
  QPainter = WAIT['QPainter']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']
  QStyleOptionViewItem = WAIT['QStyleOptionViewItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCommonListViewBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCommonListViewBase: a plain Python object standing
  in front of one C++ QCommonListViewBase.

  What exists
  -----------

  Every function of Qt's QCommonListViewBase that has a ritual and that
  Python can call so far, 48 names in all: 'itemIndex',
  'indexToListViewItem', 'doBatchedItemLayout', 'clear', 'setRowCount',
  'intersectingSet', 'dataChanged', 'horizontalScrollToValue',
  'verticalScrollToValue', 'scrollContentsBy', 'mapToViewport',
  'horizontalOffset', 'verticalOffset', 'updateHorizontalScrollBar',
  'updateVerticalScrollBar', 'appendHiddenRow', 'removeHiddenRow',
  'setPositionForIndex', 'paintDragDrop', 'filterDragMoveEvent',
  'filterDragLeaveEvent', 'filterDropEvent', 'filterStartDrag', 'spacing',
  'isWrapping', 'gridSize', 'flow', 'movement', 'offset', 'pressedPosition',
  'uniformItemSizes', 'column', 'verticalScrollBar', 'horizontalScrollBar',
  'verticalScrollMode', 'horizontalScrollMode', 'modelIndex', 'rowCount',
  'initViewItemOption', 'viewport', 'clipRect', 'cachedItemSize',
  'viewItemRect', 'itemSize', 'delegate', 'isHidden', 'hiddenCount',
  'isRightToLeft'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QCommonListViewBase that Python can read are
  attributes, 5 in all: 'dd', 'qq', 'contentsSize', 'batchStartRow',
  'batchSavedDeltaSeg'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCommonListViewBase::~QCommonListViewBase()': the destructor:
    Python never removes a C++ QCommonListViewBase.

  What to expect
  --------------

  - The C++ QCommonListViewBase is created at the first use, not by
    'QCommonListViewBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCommonListViewBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCommonListViewBase'

  #  A C++ QCommonListViewBase Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCommonListViewBase'

  #  The functions Qt calls itself that QCommonListViewBase is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'itemIndex': (
          ('_ZNK19QCommonListViewBase9itemIndexERK13QListViewItem',
           ('int', 'number', ''),
           (
               ('address', 'value', 'QtWidgets:QListViewItem'),
           )),
      ),
      'indexToListViewItem': (
          ('_ZNK19QCommonListViewBase19indexToListViewItemERK11QModelIndex',
           ('address', 'value', 'QtWidgets:QListViewItem'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'doBatchedItemLayout': (
          ('_ZN19QCommonListViewBase19doBatchedItemLayoutERK19QListViewLayo'
           'utInfoi',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtWidgets:QListViewLayoutInfo'),
               ('int', 'number', ''),
           )),
      ),
      'clear': (
          ('_ZN19QCommonListViewBase5clearEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'setRowCount': (
          ('_ZN19QCommonListViewBase11setRowCountEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'intersectingSet': (
          ('_ZNK19QCommonListViewBase15intersectingSetERK5QRect',
           ('address', 'list', 'QList|QtCore:QModelIndex'),
           (
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
      'dataChanged': (
          ('_ZN19QCommonListViewBase11dataChangedERK11QModelIndexS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'horizontalScrollToValue': (
          ('_ZNK19QCommonListViewBase23horizontalScrollToValueEiN17QAbstrac'
           'tItemView10ScrollHintEbbRK5QRectS4_',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'enum', 'QtWidgets:QListView.ScrollHint'),
               ('bool', 'number', ''),
               ('bool', 'number', ''),
               ('address', 'value', 'QtCore:QRect'),
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
      'verticalScrollToValue': (
          ('_ZNK19QCommonListViewBase21verticalScrollToValueEiN17QAbstractI'
           'temView10ScrollHintEbbRK5QRectS4_',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'enum', 'QtWidgets:QListView.ScrollHint'),
               ('bool', 'number', ''),
               ('bool', 'number', ''),
               ('address', 'value', 'QtCore:QRect'),
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
      'scrollContentsBy': (
          ('_ZN19QCommonListViewBase16scrollContentsByEiib',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('bool', 'number', ''),
           )),
      ),
      'mapToViewport': (
          ('_ZNK19QCommonListViewBase13mapToViewportERK5QRect',
           ('address', 'value', 'QtCore:QRect'),
           (
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
      'horizontalOffset': (
          ('_ZNK19QCommonListViewBase16horizontalOffsetEv',
           ('int', 'number', ''),
           ()),
      ),
      'verticalOffset': (
          ('_ZNK19QCommonListViewBase14verticalOffsetEv',
           ('int', 'number', ''),
           ()),
      ),
      'updateHorizontalScrollBar': (
          ('_ZN19QCommonListViewBase25updateHorizontalScrollBarERK5QSize',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QSize'),
           )),
      ),
      'updateVerticalScrollBar': (
          ('_ZN19QCommonListViewBase23updateVerticalScrollBarERK5QSize',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QSize'),
           )),
      ),
      'appendHiddenRow': (
          ('_ZN19QCommonListViewBase15appendHiddenRowEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'removeHiddenRow': (
          ('_ZN19QCommonListViewBase15removeHiddenRowEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setPositionForIndex': (
          ('_ZN19QCommonListViewBase19setPositionForIndexERK6QPointRK11QMod'
           'elIndex',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QPoint'),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'paintDragDrop': (
          ('_ZN19QCommonListViewBase13paintDragDropEP8QPainter',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
           )),
      ),
      'filterDragMoveEvent': (
          ('_ZN19QCommonListViewBase19filterDragMoveEventEP14QDragMoveEvent',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QDragMoveEvent'),
           )),
      ),
      'filterDragLeaveEvent': (
          ('_ZN19QCommonListViewBase20filterDragLeaveEventEP15QDragLeaveEve'
           'nt',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QDragLeaveEvent'),
           )),
      ),
      'filterDropEvent': (
          ('_ZN19QCommonListViewBase15filterDropEventEP10QDropEvent',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QDropEvent'),
           )),
      ),
      'filterStartDrag': (
          ('_ZN19QCommonListViewBase15filterStartDragE6QFlagsIN2Qt10DropAct'
           'ionEE',
           ('bool', 'number', ''),
           (
               ('int', 'flags', 'QtCore:Qt.DropAction'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCommonListViewBase, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  dd = Field()
  qq = Field()
  contentsSize = Field()
  batchStartRow = Field()
  batchSavedDeltaSeg = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dd.GET
  def _getDd(self) -> Optional[QListViewPrivate]:
    """
    Reads Qt's data member 'QListViewPrivate * QCommonListViewBase::dd'.
    """
    #  reads the data member QListViewPrivate * QCommonListViewBase::dd
    address = self.uglySide.call('ritual_get_19QCommonListViewBase2dd')
    from . import QListViewPrivate
    return QListViewPrivate._cuteAt(address)

  @qq.GET
  def _getQq(self) -> Optional[QListView]:
    """
    Reads Qt's data member 'QListView * QCommonListViewBase::qq'.
    """
    #  reads the data member QListView * QCommonListViewBase::qq
    address = self.uglySide.call('ritual_get_19QCommonListViewBase2qq')
    return QListView._cuteAt(address)

  @contentsSize.GET
  def _getContentsSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QCommonListViewBase::contentsSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCommonListViewBase. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QCommonListViewBase::contentsSize
    address = self.uglySide.call(
        'ritual_get_19QCommonListViewBase12contentsSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @batchStartRow.GET
  def _getBatchStartRow(self) -> int:
    """
    Reads Qt's data member 'int QCommonListViewBase::batchStartRow'.
    """
    #  reads the data member int QCommonListViewBase::batchStartRow
    return self.uglySide.call(
        'ritual_get_19QCommonListViewBase13batchStartRow',
    )

  @batchSavedDeltaSeg.GET
  def _getBatchSavedDeltaSeg(self) -> int:
    """
    Reads Qt's data member 'int QCommonListViewBase::batchSavedDeltaSeg'.
    """
    #  reads the data member int QCommonListViewBase::batchSavedDeltaSeg
    return self.uglySide.call(
        'ritual_get_19QCommonListViewBase18batchSavedDeltaSeg',
    )

  @overload(QListViewItem)
  @abstract
  def itemIndex(self, item: QListViewItem) -> int:
    """
    Qt's 'int QCommonListViewBase::itemIndex(const QListViewItem &item)
    const', an abstract method: a class built on QCommonListViewBase writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#itemIndex

    Parameters
    ----------

    item : QListViewItem
      Passed on as a value: Qt reads the C++ QListViewItem, which stays
      Python's own.
    """

  @overload(QModelIndex)
  @abstract
  def indexToListViewItem(self, index: QModelIndex) -> QListViewItem:
    """
    Qt's 'QListViewItem QCommonListViewBase::indexToListViewItem(const
    QModelIndex &index) const', an abstract method: a class built on
    QCommonListViewBase writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#indexToListViewItem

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

  @overload(QRect)
  @abstract
  def intersectingSet(self, area: QRect) -> QList[QModelIndex]:
    """
    Qt's 'QList<QModelIndex> QCommonListViewBase::intersectingSet(const QRect
    &area) const', an abstract method: a class built on QCommonListViewBase
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#intersectingSet

    Parameters
    ----------

    area : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @overload(int, QAbstractItemView.ScrollHint, bool, bool, QRect, QRect)
  def horizontalScrollToValue(
      self,
      index: int,
      hint: QAbstractItemView.ScrollHint,
      leftOf: bool,
      rightOf: bool,
      area: QRect,
      rect: QRect,
  ) -> int:
    """
    Calls Qt's 'int QCommonListViewBase::horizontalScrollToValue(int index,
    QListView::ScrollHint hint, bool leftOf, bool rightOf, const QRect &area,
    const QRect &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#horizontalScrollToValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    hint : QAbstractItemView.ScrollHint
      Passed on as its number.

    leftOf : bool
      Passed on as it is.

    rightOf : bool
      Passed on as it is.

    area : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  int QCommonListViewBase::horizontalScrollToValue(int index,
    #      QListView::ScrollHint hint, bool leftOf, bool rightOf, const QRect
    #      &area, const QRect &rect) const
    ritual = (
        'ritual_ZNK19QCommonListViewBase23horizontalScrollToValueEiN17QAbst'
        'ractItemView10ScrollHintEbbRK5QRectS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QCommonListViewBase23horizontalScrollToValueEiN1'
          '7QAbstractItemView10ScrollHintEbbRK5QRectS4_')
    return self.uglySide.call(
        ritual,
        index, hint.value, leftOf, rightOf, self._valueOf(area),
        self._valueOf(rect),
    )

  @overload(int, QAbstractItemView.ScrollHint, bool, bool, QRect, QRect)
  def verticalScrollToValue(
      self,
      index: int,
      hint: QAbstractItemView.ScrollHint,
      above: bool,
      below: bool,
      area: QRect,
      rect: QRect,
  ) -> int:
    """
    Calls Qt's 'int QCommonListViewBase::verticalScrollToValue(int index,
    QListView::ScrollHint hint, bool above, bool below, const QRect &area,
    const QRect &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#verticalScrollToValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    hint : QAbstractItemView.ScrollHint
      Passed on as its number.

    above : bool
      Passed on as it is.

    below : bool
      Passed on as it is.

    area : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  int QCommonListViewBase::verticalScrollToValue(int index,
    #      QListView::ScrollHint hint, bool above, bool below, const QRect
    #      &area, const QRect &rect) const
    ritual = (
        'ritual_ZNK19QCommonListViewBase21verticalScrollToValueEiN17QAbstra'
        'ctItemView10ScrollHintEbbRK5QRectS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QCommonListViewBase21verticalScrollToValueEiN17Q'
          'AbstractItemView10ScrollHintEbbRK5QRectS4_')
    return self.uglySide.call(
        ritual,
        index, hint.value, above, below, self._valueOf(area),
        self._valueOf(rect),
    )

  @overload(QRect)
  def mapToViewport(self, rect: QRect) -> QRect:
    """
    Calls Qt's 'QRect QCommonListViewBase::mapToViewport(const QRect &rect)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#mapToViewport

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QCommonListViewBase::mapToViewport(const QRect &rect) const
    ritual = 'ritual_ZNK19QCommonListViewBase13mapToViewportERK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QCommonListViewBase13mapToViewportERK5QRect'
    address = self.uglySide.call(ritual, self._valueOf(rect))
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def horizontalOffset(self) -> int:
    """
    Calls Qt's 'int QCommonListViewBase::horizontalOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#horizontalOffset
    """
    #  int QCommonListViewBase::horizontalOffset() const
    ritual = 'ritual_ZNK19QCommonListViewBase16horizontalOffsetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QCommonListViewBase16horizontalOffsetEv'
    return self.uglySide.call(ritual)

  def verticalOffset(self) -> int:
    """
    Calls Qt's 'int QCommonListViewBase::verticalOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#verticalOffset
    """
    #  int QCommonListViewBase::verticalOffset() const
    ritual = 'ritual_ZNK19QCommonListViewBase14verticalOffsetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QCommonListViewBase14verticalOffsetEv'
    return self.uglySide.call(ritual)

  def spacing(self) -> int:
    """
    Calls Qt's 'int QCommonListViewBase::spacing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#spacing
    """
    #  int QCommonListViewBase::spacing() const
    return self.uglySide.call('ritual_ZNK19QCommonListViewBase7spacingEv')

  def isWrapping(self) -> bool:
    """
    Calls Qt's 'bool QCommonListViewBase::isWrapping() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#isWrapping
    """
    #  bool QCommonListViewBase::isWrapping() const
    return self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase10isWrappingEv',
    )

  def gridSize(self) -> QSize:
    """
    Calls Qt's 'QSize QCommonListViewBase::gridSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#gridSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QCommonListViewBase::gridSize() const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase8gridSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def flow(self) -> QListView.Flow:
    """
    Calls Qt's 'QListView::Flow QCommonListViewBase::flow() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#flow

    Returns
    -------

    QListView.Flow
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QListView.Flow(number)'
      gives.
    """
    #  QListView::Flow QCommonListViewBase::flow() const
    return QListView.Flow(self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase4flowEv',
    ))

  def movement(self) -> QListView.Movement:
    """
    Calls Qt's 'QListView::Movement QCommonListViewBase::movement() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#movement

    Returns
    -------

    QListView.Movement
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QListView.Movement(number)' gives.
    """
    #  QListView::Movement QCommonListViewBase::movement() const
    return QListView.Movement(self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase8movementEv',
    ))

  def offset(self) -> QPoint:
    """
    Calls Qt's 'QPoint QCommonListViewBase::offset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#offset

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QCommonListViewBase::offset() const
    address = self.uglySide.call('ritual_ZNK19QCommonListViewBase6offsetEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def pressedPosition(self) -> QPoint:
    """
    Calls Qt's 'QPoint QCommonListViewBase::pressedPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#pressedPosition

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QCommonListViewBase::pressedPosition() const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase15pressedPositionEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def uniformItemSizes(self) -> bool:
    """
    Calls Qt's 'bool QCommonListViewBase::uniformItemSizes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#uniformItemSizes
    """
    #  bool QCommonListViewBase::uniformItemSizes() const
    return self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase16uniformItemSizesEv',
    )

  def column(self) -> int:
    """
    Calls Qt's 'int QCommonListViewBase::column() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#column
    """
    #  int QCommonListViewBase::column() const
    return self.uglySide.call('ritual_ZNK19QCommonListViewBase6columnEv')

  def verticalScrollBar(self) -> Optional[QScrollBar]:
    """
    Calls Qt's 'QScrollBar *QCommonListViewBase::verticalScrollBar() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#verticalScrollBar

    Returns
    -------

    Optional[QScrollBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScrollBar *QCommonListViewBase::verticalScrollBar() const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase17verticalScrollBarEv',
    )
    from . import QScrollBar
    return QScrollBar._cuteAt(address)

  def horizontalScrollBar(self) -> Optional[QScrollBar]:
    """
    Calls Qt's 'QScrollBar *QCommonListViewBase::horizontalScrollBar()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#horizontalScrollBar

    Returns
    -------

    Optional[QScrollBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScrollBar *QCommonListViewBase::horizontalScrollBar() const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase19horizontalScrollBarEv',
    )
    from . import QScrollBar
    return QScrollBar._cuteAt(address)

  def verticalScrollMode(self) -> QAbstractItemView.ScrollMode:
    """
    Calls Qt's 'QListView::ScrollMode
    QCommonListViewBase::verticalScrollMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#verticalScrollMode

    Returns
    -------

    QAbstractItemView.ScrollMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractItemView.ScrollMode(number)' gives.
    """
    #  QListView::ScrollMode QCommonListViewBase::verticalScrollMode() const
    return QAbstractItemView.ScrollMode(self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase18verticalScrollModeEv',
    ))

  def horizontalScrollMode(self) -> QAbstractItemView.ScrollMode:
    """
    Calls Qt's 'QListView::ScrollMode
    QCommonListViewBase::horizontalScrollMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#horizontalScrollMode

    Returns
    -------

    QAbstractItemView.ScrollMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractItemView.ScrollMode(number)' gives.
    """
    #  QListView::ScrollMode QCommonListViewBase::horizontalScrollMode()
    #      const
    return QAbstractItemView.ScrollMode(self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase20horizontalScrollModeEv',
    ))

  @overload(int)
  def modelIndex(self, row: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QCommonListViewBase::modelIndex(int row) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#modelIndex

    Parameters
    ----------

    row : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QCommonListViewBase::modelIndex(int row) const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase10modelIndexEi', row,
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  def rowCount(self) -> int:
    """
    Calls Qt's 'int QCommonListViewBase::rowCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#rowCount
    """
    #  int QCommonListViewBase::rowCount() const
    return self.uglySide.call('ritual_ZNK19QCommonListViewBase8rowCountEv')

  def viewport(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QCommonListViewBase::viewport() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#viewport

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QCommonListViewBase::viewport() const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase8viewportEv',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  def clipRect(self) -> QRect:
    """
    Calls Qt's 'QRect QCommonListViewBase::clipRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#clipRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QCommonListViewBase::clipRect() const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase8clipRectEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def cachedItemSize(self) -> QSize:
    """
    Calls Qt's 'QSize QCommonListViewBase::cachedItemSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#cachedItemSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QCommonListViewBase::cachedItemSize() const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase14cachedItemSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QListViewItem)
  def viewItemRect(self, item: QListViewItem) -> QRect:
    """
    Calls Qt's 'QRect QCommonListViewBase::viewItemRect(const QListViewItem
    &item) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#viewItemRect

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
    #  QRect QCommonListViewBase::viewItemRect(const QListViewItem &item)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase12viewItemRectERK13QListViewItem',
        self._valueOf(item),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QStyleOptionViewItem, QModelIndex)
  def itemSize(self, opt: QStyleOptionViewItem, idx: QModelIndex) -> QSize:
    """
    Calls Qt's 'QSize QCommonListViewBase::itemSize(const
    QStyleOptionViewItem &opt, const QModelIndex &idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#itemSize

    Parameters
    ----------

    opt : QStyleOptionViewItem
      Passed on as a value: Qt reads the C++ QStyleOptionViewItem, which
      stays Python's own.

    idx : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QCommonListViewBase::itemSize(const QStyleOptionViewItem &opt,
    #      const QModelIndex &idx) const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase8itemSizeERK20QStyleOptionViewItemR'
        'K11QModelIndex',
        self._valueOf(opt), self._valueOf(idx),
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QModelIndex)
  def delegate(self, idx: QModelIndex) -> Optional[QAbstractItemDelegate]:
    """
    Calls Qt's 'QAbstractItemDelegate *QCommonListViewBase::delegate(const
    QModelIndex &idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#delegate

    Parameters
    ----------

    idx : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Optional[QAbstractItemDelegate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemDelegate *QCommonListViewBase::delegate(const QModelIndex
    #      &idx) const
    address = self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase8delegateERK11QModelIndex',
        self._valueOf(idx),
    )
    from . import QAbstractItemDelegate
    return QAbstractItemDelegate._cuteAt(address)

  @overload(int)
  def isHidden(self, row: int) -> bool:
    """
    Calls Qt's 'bool QCommonListViewBase::isHidden(int row) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#isHidden

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  bool QCommonListViewBase::isHidden(int row) const
    return self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase8isHiddenEi', row,
    )

  def hiddenCount(self) -> int:
    """
    Calls Qt's 'int QCommonListViewBase::hiddenCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#hiddenCount
    """
    #  int QCommonListViewBase::hiddenCount() const
    return self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase11hiddenCountEv',
    )

  def isRightToLeft(self) -> bool:
    """
    Calls Qt's 'bool QCommonListViewBase::isRightToLeft() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#isRightToLeft
    """
    #  bool QCommonListViewBase::isRightToLeft() const
    return self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase13isRightToLeftEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dd.SET
  def _setDd(self, value: QListViewPrivate) -> None:
    """
    Writes Qt's data member 'QListViewPrivate * QCommonListViewBase::dd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QListViewPrivate
    if not isinstance(value, (QListViewPrivate, NoneType)):
      raise TypeException('dd', value, QListViewPrivate, NoneType)
    #  writes the data member QListViewPrivate * QCommonListViewBase::dd
    self.uglySide.call(
        'ritual_set_19QCommonListViewBase2dd', self._addressOf(value),
    )

  @qq.SET
  def _setQq(self, value: QListView) -> None:
    """
    Writes Qt's data member 'QListView * QCommonListViewBase::qq'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QListView, NoneType)):
      raise TypeException('qq', value, QListView, NoneType)
    #  writes the data member QListView * QCommonListViewBase::qq
    self.uglySide.call(
        'ritual_set_19QCommonListViewBase2qq', self._addressOf(value),
    )

  @contentsSize.SET
  def _setContentsSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QCommonListViewBase::contentsSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('contentsSize', value, QSize)
    #  writes the data member QSize QCommonListViewBase::contentsSize
    self.uglySide.call(
        'ritual_set_19QCommonListViewBase12contentsSize',
        self._valueOf(value),
    )

  @batchStartRow.SET
  def _setBatchStartRow(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCommonListViewBase::batchStartRow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('batchStartRow', value, int)
    #  writes the data member int QCommonListViewBase::batchStartRow
    self.uglySide.call(
        'ritual_set_19QCommonListViewBase13batchStartRow', value,
    )

  @batchSavedDeltaSeg.SET
  def _setBatchSavedDeltaSeg(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCommonListViewBase::batchSavedDeltaSeg'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('batchSavedDeltaSeg', value, int)
    #  writes the data member int QCommonListViewBase::batchSavedDeltaSeg
    self.uglySide.call(
        'ritual_set_19QCommonListViewBase18batchSavedDeltaSeg', value,
    )

  @overload(int)
  @abstract
  def setRowCount(self, a0: int) -> None:
    """
    Qt's 'void QCommonListViewBase::setRowCount(int a0)', an abstract method:
    a class built on QCommonListViewBase writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#setRowCount

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """

  @overload(QPoint, QModelIndex)
  def setPositionForIndex(
      self,
      position: QPoint,
      index: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void QCommonListViewBase::setPositionForIndex(const QPoint
    &a0, const QModelIndex &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#setPositionForIndex

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QCommonListViewBase::setPositionForIndex(const QPoint &a0, const
    #      QModelIndex &a1)
    ritual = (
        'ritual_ZN19QCommonListViewBase19setPositionForIndexERK6QPointRK11Q'
        'ModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QCommonListViewBase19setPositionForIndexERK6QPoin'
          'tRK11QModelIndex')
    self.uglySide.call(ritual, self._valueOf(position), self._valueOf(index))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QListView, QListViewPrivate)
  @overload(QListView, NoneType)
  @overload(NoneType, QListViewPrivate)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      q: Optional[QListView],
      d: Optional[QListViewPrivate],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCommonListViewBase::QCommonListViewBase(QListView *q, QListViewPrivate
    *d)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#QCommonListViewBase

    Parameters
    ----------

    q : Optional[QListView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    d : Optional[QListViewPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QCommonListViewBase::QCommonListViewBase(QListView *q,
    #      QListViewPrivate *d)
    self._noteCreation(QCommonListViewBase, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN19QCommonListViewBaseC1EP9QListViewP16QListViewPrivate',
        self._addressOf(q), self._addressOf(d),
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

  @overload(QListViewLayoutInfo, int)
  @abstract
  def doBatchedItemLayout(self, info: QListViewLayoutInfo, max: int) -> bool:
    """
    Qt's 'bool QCommonListViewBase::doBatchedItemLayout(const
    QListViewLayoutInfo &info, int max)', an abstract method: a class built
    on QCommonListViewBase writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#doBatchedItemLayout

    Parameters
    ----------

    info : QListViewLayoutInfo
      Passed on as a value: Qt reads the C++ QListViewLayoutInfo, which stays
      Python's own.

    max : int
      Passed on as it is.
    """

  @abstract
  def clear(self) -> None:
    """
    Qt's 'void QCommonListViewBase::clear()', an abstract method: a class
    built on QCommonListViewBase writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qcommonlistviewbase.html#clear
    """

  @overload(QModelIndex, QModelIndex)
  @abstract
  def dataChanged(
      self,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
  ) -> None:
    """
    Qt's 'void QCommonListViewBase::dataChanged(const QModelIndex &a0, const
    QModelIndex &a1)', an abstract method: a class built on
    QCommonListViewBase writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#dataChanged

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """

  @overload(int, int, bool)
  def scrollContentsBy(
      self,
      dx: int,
      dy: int,
      scrollElasticBand: bool,
  ) -> None:
    """
    Calls Qt's 'void QCommonListViewBase::scrollContentsBy(int dx, int dy,
    bool scrollElasticBand)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#scrollContentsBy

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.

    scrollElasticBand : bool
      Passed on as it is.
    """
    #  void QCommonListViewBase::scrollContentsBy(int dx, int dy, bool
    #      scrollElasticBand)
    ritual = 'ritual_ZN19QCommonListViewBase16scrollContentsByEiib'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QCommonListViewBase16scrollContentsByEiib'
    self.uglySide.call(ritual, dx, dy, scrollElasticBand)

  @overload(QSize)
  def updateHorizontalScrollBar(self, step: QSize) -> None:
    """
    Calls Qt's 'void QCommonListViewBase::updateHorizontalScrollBar(const
    QSize &step)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#updateHorizontalScrollBar

    Parameters
    ----------

    step : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QCommonListViewBase::updateHorizontalScrollBar(const QSize &step)
    ritual = (
        'ritual_ZN19QCommonListViewBase25updateHorizontalScrollBarERK5QSize')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QCommonListViewBase25updateHorizontalScrollBarERK'
          '5QSize')
    self.uglySide.call(ritual, self._valueOf(step))

  @overload(QSize)
  def updateVerticalScrollBar(self, step: QSize) -> None:
    """
    Calls Qt's 'void QCommonListViewBase::updateVerticalScrollBar(const QSize
    &step)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#updateVerticalScrollBar

    Parameters
    ----------

    step : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QCommonListViewBase::updateVerticalScrollBar(const QSize &step)
    ritual = (
        'ritual_ZN19QCommonListViewBase23updateVerticalScrollBarERK5QSize')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QCommonListViewBase23updateVerticalScrollBarERK5Q'
          'Size')
    self.uglySide.call(ritual, self._valueOf(step))

  @overload(int)
  def appendHiddenRow(self, row: int) -> None:
    """
    Calls Qt's 'void QCommonListViewBase::appendHiddenRow(int row)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#appendHiddenRow

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  void QCommonListViewBase::appendHiddenRow(int row)
    ritual = 'ritual_ZN19QCommonListViewBase15appendHiddenRowEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QCommonListViewBase15appendHiddenRowEi'
    self.uglySide.call(ritual, row)

  @overload(int)
  def removeHiddenRow(self, row: int) -> None:
    """
    Calls Qt's 'void QCommonListViewBase::removeHiddenRow(int row)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#removeHiddenRow

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  void QCommonListViewBase::removeHiddenRow(int row)
    ritual = 'ritual_ZN19QCommonListViewBase15removeHiddenRowEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QCommonListViewBase15removeHiddenRowEi'
    self.uglySide.call(ritual, row)

  @overload(QPainter)
  @overload(NoneType)
  def paintDragDrop(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QCommonListViewBase::paintDragDrop(QPainter *painter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#paintDragDrop

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCommonListViewBase::paintDragDrop(QPainter *painter)
    ritual = 'ritual_ZN19QCommonListViewBase13paintDragDropEP8QPainter'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QCommonListViewBase13paintDragDropEP8QPainter'
    self.uglySide.call(ritual, self._addressOf(painter))

  @overload(QDragMoveEvent)
  @overload(NoneType)
  def filterDragMoveEvent(self, e: Optional[QDragMoveEvent]) -> bool:
    """
    Calls Qt's 'bool QCommonListViewBase::filterDragMoveEvent(QDragMoveEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#filterDragMoveEvent

    Parameters
    ----------

    e : Optional[QDragMoveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCommonListViewBase::filterDragMoveEvent(QDragMoveEvent *a0)
    ritual = (
        'ritual_ZN19QCommonListViewBase19filterDragMoveEventEP14QDragMoveEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QCommonListViewBase19filterDragMoveEventEP14QDrag'
          'MoveEvent')
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(QDragLeaveEvent)
  @overload(NoneType)
  def filterDragLeaveEvent(self, e: Optional[QDragLeaveEvent]) -> bool:
    """
    Calls Qt's 'bool
    QCommonListViewBase::filterDragLeaveEvent(QDragLeaveEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#filterDragLeaveEvent

    Parameters
    ----------

    e : Optional[QDragLeaveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCommonListViewBase::filterDragLeaveEvent(QDragLeaveEvent *a0)
    ritual = (
        'ritual_ZN19QCommonListViewBase20filterDragLeaveEventEP15QDragLeave'
        'Event')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QCommonListViewBase20filterDragLeaveEventEP15QDra'
          'gLeaveEvent')
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(QDropEvent)
  @overload(NoneType)
  def filterDropEvent(self, e: Optional[QDropEvent]) -> bool:
    """
    Calls Qt's 'bool QCommonListViewBase::filterDropEvent(QDropEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#filterDropEvent

    Parameters
    ----------

    e : Optional[QDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCommonListViewBase::filterDropEvent(QDropEvent *a0)
    ritual = 'ritual_ZN19QCommonListViewBase15filterDropEventEP10QDropEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QCommonListViewBase15filterDropEventEP10QDropEven'
          't')
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(Qt.DropActions)
  def filterStartDrag(self, supportedActions: Qt.DropActions) -> bool:
    """
    Calls Qt's 'bool QCommonListViewBase::filterStartDrag(Qt::DropActions
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#filterStartDrag

    Parameters
    ----------

    supportedActions : Qt.DropActions
      Passed on as its number.
    """
    #  bool QCommonListViewBase::filterStartDrag(Qt::DropActions a0)
    ritual = (
        'ritual_ZN19QCommonListViewBase15filterStartDragE6QFlagsIN2Qt10Drop'
        'ActionEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QCommonListViewBase15filterStartDragE6QFlagsIN2Qt'
          '10DropActionEE')
    return self.uglySide.call(ritual, supportedActions.value)

  @overload(QStyleOptionViewItem)
  @overload(NoneType)
  def initViewItemOption(
      self,
      option: Optional[QStyleOptionViewItem],
  ) -> None:
    """
    Calls Qt's 'void
    QCommonListViewBase::initViewItemOption(QStyleOptionViewItem *option)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommonlistviewbase.html#initViewItemOption

    Parameters
    ----------

    option : Optional[QStyleOptionViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCommonListViewBase::initViewItemOption(QStyleOptionViewItem
    #      *option) const
    self.uglySide.call(
        'ritual_ZNK19QCommonListViewBase18initViewItemOptionEP20QStyleOptio'
        'nViewItem',
        self._addressOf(option),
    )
