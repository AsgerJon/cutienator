"""
QListModeViewBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlistview_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QListModeViewBase to be private: it declares the class in a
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
from . import QAbstractItemView, QCommonListViewBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QModelIndex, QPoint, QRect, QSize
  from ..QtGui import QDragMoveEvent, QDropEvent
  from . import QListView, QListViewItem, QListViewLayoutInfo
  from . import QListViewPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDragMoveEvent = WAIT['QDragMoveEvent']
  QDropEvent = WAIT['QDropEvent']
  QListView = WAIT['QListView']
  QListViewItem = WAIT['QListViewItem']
  QListViewLayoutInfo = WAIT['QListViewLayoutInfo']
  QListViewPrivate = WAIT['QListViewPrivate']
  QModelIndex = WAIT['QModelIndex']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QListModeViewBase(QCommonListViewBase):
  """
  The cute side of Qt's QListModeViewBase: a plain Python object standing in
  front of one C++ QListModeViewBase.

  It is built on the cute 'QCommonListViewBase', as Qt's QListModeViewBase is
  built on Qt's QCommonListViewBase, and has everything that class has.

  C++ hands a QListModeViewBase around as a copy, so every C++
  QListModeViewBase behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QListModeViewBase that has a ritual and that Python
  can call so far, 23 names in all: 'itemIndex', 'indexToListViewItem',
  'doBatchedItemLayout', 'clear', 'setRowCount', 'intersectingSet',
  'dataChanged', 'horizontalScrollToValue', 'verticalScrollToValue',
  'scrollContentsBy', 'mapToViewport', 'horizontalOffset', 'verticalOffset',
  'viewportSize', 'updateHorizontalScrollBar', 'updateVerticalScrollBar',
  'position', 'dragMoveEvent', 'dropOn', 'initStaticLayout',
  'doStaticLayout', 'perItemScrollToValue', 'perItemScrollingPageSteps'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QListModeViewBase that Python can read are attributes, 6 in all:
  'flowPositions', 'segmentPositions', 'segmentStartRows', 'segmentExtents',
  'scrollValueMap', 'batchSavedPosition'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QListModeViewBase::~QListModeViewBase()': the destructor: Python
    removes its C++ QListModeViewBase by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QListModeViewBase is created at the first use, not by
    'QListModeViewBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QListModeViewBase back gives a copy the ritual made
    for Python, in a new cute QListModeViewBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QAbstractItemView)
  @overload(NoneType)
  def viewportSize(v: Optional[QAbstractItemView]) -> QSize:
    """
    Calls Qt's 'QSize QListModeViewBase::viewportSize(const QAbstractItemView
    *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#viewportSize

    Parameters
    ----------

    v : Optional[QAbstractItemView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QListModeViewBase::viewportSize(const QAbstractItemView *v)
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN17QListModeViewBase12viewportSizeEPK17QAbstractItemView',
        CuteMixin._addressOf(v),
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QListModeViewBase'

  #  Qt's '~QListModeViewBase()'. Naming it makes this a value class: Python
  #  owns every C++ QListModeViewBase behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QListModeViewBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QListModeViewBase, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  flowPositions = Field()
  segmentPositions = Field()
  segmentStartRows = Field()
  segmentExtents = Field()
  scrollValueMap = Field()
  batchSavedPosition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flowPositions.GET
  def _getFlowPositions(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QListModeViewBase::flowPositions' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QListModeViewBase. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QListModeViewBase::flowPositions
    address = self.uglySide.call(
        'ritual_get_17QListModeViewBase13flowPositions',
    )
    return QList[int]._cuteInside(address, self)

  @segmentPositions.GET
  def _getSegmentPositions(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QListModeViewBase::segmentPositions'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QListModeViewBase. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QListModeViewBase::segmentPositions
    address = self.uglySide.call(
        'ritual_get_17QListModeViewBase16segmentPositions',
    )
    return QList[int]._cuteInside(address, self)

  @segmentStartRows.GET
  def _getSegmentStartRows(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QListModeViewBase::segmentStartRows'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QListModeViewBase. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QListModeViewBase::segmentStartRows
    address = self.uglySide.call(
        'ritual_get_17QListModeViewBase16segmentStartRows',
    )
    return QList[int]._cuteInside(address, self)

  @segmentExtents.GET
  def _getSegmentExtents(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QListModeViewBase::segmentExtents' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QListModeViewBase. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QListModeViewBase::segmentExtents
    address = self.uglySide.call(
        'ritual_get_17QListModeViewBase14segmentExtents',
    )
    return QList[int]._cuteInside(address, self)

  @scrollValueMap.GET
  def _getScrollValueMap(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QListModeViewBase::scrollValueMap' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QListModeViewBase. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QListModeViewBase::scrollValueMap
    address = self.uglySide.call(
        'ritual_get_17QListModeViewBase14scrollValueMap',
    )
    return QList[int]._cuteInside(address, self)

  @batchSavedPosition.GET
  def _getBatchSavedPosition(self) -> int:
    """
    Reads Qt's data member 'int QListModeViewBase::batchSavedPosition'.
    """
    #  reads the data member int QListModeViewBase::batchSavedPosition
    return self.uglySide.call(
        'ritual_get_17QListModeViewBase18batchSavedPosition',
    )

  @overload(QListViewItem)
  def itemIndex(self, item: QListViewItem) -> int:
    """
    Calls Qt's 'int QListModeViewBase::itemIndex(const QListViewItem &item)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistmodeviewbase.html#itemIndex

    Parameters
    ----------

    item : QListViewItem
      Passed on as a value: Qt reads the C++ QListViewItem, which stays
      Python's own.
    """
    #  int QListModeViewBase::itemIndex(const QListViewItem &item) const
    ritual = 'ritual_ZNK17QListModeViewBase9itemIndexERK13QListViewItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK17QListModeViewBase9itemIndexERK13QListViewItem')
    return self.uglySide.call(ritual, self._valueOf(item))

  @overload(QModelIndex)
  def indexToListViewItem(self, index: QModelIndex) -> QListViewItem:
    """
    Calls Qt's 'QListViewItem QListModeViewBase::indexToListViewItem(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#indexToListViewItem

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
    #  QListViewItem QListModeViewBase::indexToListViewItem(const QModelIndex
    #      &index) const
    ritual = (
        'ritual_ZNK17QListModeViewBase19indexToListViewItemERK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK17QListModeViewBase19indexToListViewItemERK11QMode'
          'lIndex')
    address = self.uglySide.call(ritual, self._valueOf(index))
    from . import QListViewItem
    return QListViewItem._cuteOwning(address)

  @overload(QRect)
  def intersectingSet(self, area: QRect) -> QList[QModelIndex]:
    """
    Calls Qt's 'QList<QModelIndex> QListModeViewBase::intersectingSet(const
    QRect &area) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#intersectingSet

    Parameters
    ----------

    area : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QModelIndex> QListModeViewBase::intersectingSet(const QRect
    #      &area) const
    ritual = 'ritual_ZNK17QListModeViewBase15intersectingSetERK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QListModeViewBase15intersectingSetERK5QRect'
    address = self.uglySide.call(ritual, self._valueOf(area))
    from ..QtCore import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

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
    Calls Qt's 'int QListModeViewBase::horizontalScrollToValue(int index,
    QListView::ScrollHint hint, bool leftOf, bool rightOf, const QRect &area,
    const QRect &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#horizontalScrollToValue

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
    #  int QListModeViewBase::horizontalScrollToValue(int index,
    #      QListView::ScrollHint hint, bool leftOf, bool rightOf, const QRect
    #      &area, const QRect &rect) const
    ritual = (
        'ritual_ZNK17QListModeViewBase23horizontalScrollToValueEiN17QAbstra'
        'ctItemView10ScrollHintEbbRK5QRectS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK17QListModeViewBase23horizontalScrollToValueEiN17Q'
          'AbstractItemView10ScrollHintEbbRK5QRectS4_')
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
    Calls Qt's 'int QListModeViewBase::verticalScrollToValue(int index,
    QListView::ScrollHint hint, bool above, bool below, const QRect &area,
    const QRect &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#verticalScrollToValue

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
    #  int QListModeViewBase::verticalScrollToValue(int index,
    #      QListView::ScrollHint hint, bool above, bool below, const QRect
    #      &area, const QRect &rect) const
    ritual = (
        'ritual_ZNK17QListModeViewBase21verticalScrollToValueEiN17QAbstract'
        'ItemView10ScrollHintEbbRK5QRectS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK17QListModeViewBase21verticalScrollToValueEiN17QAb'
          'stractItemView10ScrollHintEbbRK5QRectS4_')
    return self.uglySide.call(
        ritual,
        index, hint.value, above, below, self._valueOf(area),
        self._valueOf(rect),
    )

  @overload(QRect)
  def mapToViewport(self, rect: QRect) -> QRect:
    """
    Calls Qt's 'QRect QListModeViewBase::mapToViewport(const QRect &rect)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#mapToViewport

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QListModeViewBase::mapToViewport(const QRect &rect) const
    ritual = 'ritual_ZNK17QListModeViewBase13mapToViewportERK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QListModeViewBase13mapToViewportERK5QRect'
    address = self.uglySide.call(ritual, self._valueOf(rect))
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def horizontalOffset(self) -> int:
    """
    Calls Qt's 'int QListModeViewBase::horizontalOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#horizontalOffset
    """
    #  int QListModeViewBase::horizontalOffset() const
    ritual = 'ritual_ZNK17QListModeViewBase16horizontalOffsetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QListModeViewBase16horizontalOffsetEv'
    return self.uglySide.call(ritual)

  def verticalOffset(self) -> int:
    """
    Calls Qt's 'int QListModeViewBase::verticalOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#verticalOffset
    """
    #  int QListModeViewBase::verticalOffset() const
    ritual = 'ritual_ZNK17QListModeViewBase14verticalOffsetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QListModeViewBase14verticalOffsetEv'
    return self.uglySide.call(ritual)

  @overload(QPoint, QRect, QModelIndex)
  def position(
      self,
      pos: QPoint,
      rect: QRect,
      idx: QModelIndex,
  ) -> QAbstractItemView.DropIndicatorPosition:
    """
    Calls Qt's 'QAbstractItemView::DropIndicatorPosition
    QListModeViewBase::position(const QPoint &pos, const QRect &rect, const
    QModelIndex &idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistmodeviewbase.html#position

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
    #      QListModeViewBase::position(const QPoint &pos, const QRect &rect,
    #      const QModelIndex &idx) const
    return QAbstractItemView.DropIndicatorPosition(self.uglySide.call(
        'ritual_ZNK17QListModeViewBase8positionERK6QPointRK5QRectRK11QModel'
        'Index',
        self._valueOf(pos), self._valueOf(rect), self._valueOf(idx),
    ))

  @overload(
      int, int, int, QAbstractItemView.ScrollHint, Qt.Orientation, bool, int,
  )
  def perItemScrollToValue(
      self,
      index: int,
      value: int,
      height: int,
      hint: QAbstractItemView.ScrollHint,
      orientation: Qt.Orientation,
      wrap: bool,
      extent: int,
  ) -> int:
    """
    Calls Qt's 'int QListModeViewBase::perItemScrollToValue(int index, int
    value, int height, QAbstractItemView::ScrollHint hint, Qt::Orientation
    orientation, bool wrap, int extent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#perItemScrollToValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : int
      Passed on as it is.

    height : int
      Passed on as it is.

    hint : QAbstractItemView.ScrollHint
      Passed on as its number.

    orientation : Qt.Orientation
      Passed on as its number.

    wrap : bool
      Passed on as it is.

    extent : int
      Passed on as it is.
    """
    #  int QListModeViewBase::perItemScrollToValue(int index, int value, int
    #      height, QAbstractItemView::ScrollHint hint, Qt::Orientation
    #      orientation, bool wrap, int extent) const
    return self.uglySide.call(
        'ritual_ZNK17QListModeViewBase20perItemScrollToValueEiiiN17QAbstrac'
        'tItemView10ScrollHintEN2Qt11OrientationEbi',
        index, value, height, hint.value, orientation.value, wrap, extent,
    )

  @overload(int, int, bool)
  def perItemScrollingPageSteps(
      self,
      length: int,
      bounds: int,
      wrap: bool,
  ) -> int:
    """
    Calls Qt's 'int QListModeViewBase::perItemScrollingPageSteps(int length,
    int bounds, bool wrap) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#perItemScrollingPageSteps

    Parameters
    ----------

    length : int
      Passed on as it is.

    bounds : int
      Passed on as it is.

    wrap : bool
      Passed on as it is.
    """
    #  int QListModeViewBase::perItemScrollingPageSteps(int length, int
    #      bounds, bool wrap) const
    return self.uglySide.call(
        'ritual_ZNK17QListModeViewBase25perItemScrollingPageStepsEiib',
        length, bounds, wrap,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flowPositions.SET
  def _setFlowPositions(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QListModeViewBase::flowPositions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('flowPositions', value, QList[int])
    #  writes the data member QList<int> QListModeViewBase::flowPositions
    self.uglySide.call(
        'ritual_set_17QListModeViewBase13flowPositions',
        self._valueOf(value),
    )

  @segmentPositions.SET
  def _setSegmentPositions(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QListModeViewBase::segmentPositions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('segmentPositions', value, QList[int])
    #  writes the data member QList<int> QListModeViewBase::segmentPositions
    self.uglySide.call(
        'ritual_set_17QListModeViewBase16segmentPositions',
        self._valueOf(value),
    )

  @segmentStartRows.SET
  def _setSegmentStartRows(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QListModeViewBase::segmentStartRows'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('segmentStartRows', value, QList[int])
    #  writes the data member QList<int> QListModeViewBase::segmentStartRows
    self.uglySide.call(
        'ritual_set_17QListModeViewBase16segmentStartRows',
        self._valueOf(value),
    )

  @segmentExtents.SET
  def _setSegmentExtents(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QListModeViewBase::segmentExtents'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('segmentExtents', value, QList[int])
    #  writes the data member QList<int> QListModeViewBase::segmentExtents
    self.uglySide.call(
        'ritual_set_17QListModeViewBase14segmentExtents',
        self._valueOf(value),
    )

  @scrollValueMap.SET
  def _setScrollValueMap(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QListModeViewBase::scrollValueMap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('scrollValueMap', value, QList[int])
    #  writes the data member QList<int> QListModeViewBase::scrollValueMap
    self.uglySide.call(
        'ritual_set_17QListModeViewBase14scrollValueMap',
        self._valueOf(value),
    )

  @batchSavedPosition.SET
  def _setBatchSavedPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListModeViewBase::batchSavedPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('batchSavedPosition', value, int)
    #  writes the data member int QListModeViewBase::batchSavedPosition
    self.uglySide.call(
        'ritual_set_17QListModeViewBase18batchSavedPosition', value,
    )

  @overload(int)
  def setRowCount(self, rowCount: int) -> None:
    """
    Calls Qt's 'void QListModeViewBase::setRowCount(int rowCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistmodeviewbase.html#setRowCount

    Parameters
    ----------

    rowCount : int
      Passed on as it is.
    """
    #  void QListModeViewBase::setRowCount(int rowCount)
    ritual = 'ritual_ZN17QListModeViewBase11setRowCountEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QListModeViewBase11setRowCountEi'
    self.uglySide.call(ritual, rowCount)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QListModeViewBase:
    """
    Gives a new QListModeViewBase made by Qt's copy constructor: a C++
    QListModeViewBase of its own, which Python owns, holding what this one
    holds.
    """
    return QListModeViewBase(self)

  def __deepcopy__(self, memo: dict) -> QListModeViewBase:
    """As '__copy__': C++ copies a QListModeViewBase whole."""
    return QListModeViewBase(self)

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
    'QListModeViewBase::QListModeViewBase(QListView *q, QListViewPrivate
    *d)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#QListModeViewBase

    Parameters
    ----------

    q : Optional[QListView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    d : Optional[QListViewPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QListModeViewBase::QListModeViewBase(QListView *q, QListViewPrivate
    #      *d)
    self._noteCreation(QListModeViewBase, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN17QListModeViewBaseC1EP9QListViewP16QListViewPrivate',
        self._addressOf(q), self._addressOf(d),
    ))

  @overload(THIS)
  def __init__(self, other: QListModeViewBase) -> None:
    """
    Notes what was given, for Qt's
    'QListModeViewBase::QListModeViewBase(const QListModeViewBase &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#QListModeViewBase

    Parameters
    ----------

    other : QListModeViewBase
      Passed on as a value: Qt reads the C++ QListModeViewBase, which stays
      Python's own.
    """
    #  QListModeViewBase::QListModeViewBase(const QListModeViewBase &other)
    self._noteCreation(QListModeViewBase, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QListModeViewBaseC1ERKS_',
        self._valueOf(other),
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
  def doBatchedItemLayout(self, info: QListViewLayoutInfo, max: int) -> bool:
    """
    Calls Qt's 'bool QListModeViewBase::doBatchedItemLayout(const
    QListViewLayoutInfo &info, int max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#doBatchedItemLayout

    Parameters
    ----------

    info : QListViewLayoutInfo
      Passed on as a value: Qt reads the C++ QListViewLayoutInfo, which stays
      Python's own.

    max : int
      Passed on as it is.
    """
    #  bool QListModeViewBase::doBatchedItemLayout(const QListViewLayoutInfo
    #      &info, int max)
    ritual = (
        'ritual_ZN17QListModeViewBase19doBatchedItemLayoutERK19QListViewLay'
        'outInfoi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QListModeViewBase19doBatchedItemLayoutERK19QListV'
          'iewLayoutInfoi')
    return self.uglySide.call(ritual, self._valueOf(info), max)

  def clear(self) -> None:
    """
    Calls Qt's 'void QListModeViewBase::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qlistmodeviewbase.html#clear
    """
    #  void QListModeViewBase::clear()
    ritual = 'ritual_ZN17QListModeViewBase5clearEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QListModeViewBase5clearEv'
    self.uglySide.call(ritual)

  @overload(QModelIndex, QModelIndex)
  def dataChanged(self, a0: QModelIndex, a1: QModelIndex) -> None:
    """
    Calls Qt's 'void QListModeViewBase::dataChanged(const QModelIndex &a0,
    const QModelIndex &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistmodeviewbase.html#dataChanged

    Parameters
    ----------

    a0 : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    a1 : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QListModeViewBase::dataChanged(const QModelIndex &a0, const
    #      QModelIndex &a1)
    ritual = 'ritual_ZN17QListModeViewBase11dataChangedERK11QModelIndexS2_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QListModeViewBase11dataChangedERK11QModelIndexS2_')
    self.uglySide.call(ritual, self._valueOf(a0), self._valueOf(a1))

  @overload(int, int, bool)
  def scrollContentsBy(
      self,
      dx: int,
      dy: int,
      scrollElasticBand: bool,
  ) -> None:
    """
    Calls Qt's 'void QListModeViewBase::scrollContentsBy(int dx, int dy, bool
    scrollElasticBand)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#scrollContentsBy

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.

    scrollElasticBand : bool
      Passed on as it is.
    """
    #  void QListModeViewBase::scrollContentsBy(int dx, int dy, bool
    #      scrollElasticBand)
    ritual = 'ritual_ZN17QListModeViewBase16scrollContentsByEiib'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QListModeViewBase16scrollContentsByEiib'
    self.uglySide.call(ritual, dx, dy, scrollElasticBand)

  @overload(QSize)
  def updateHorizontalScrollBar(self, step: QSize) -> None:
    """
    Calls Qt's 'void QListModeViewBase::updateHorizontalScrollBar(const QSize
    &step)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#updateHorizontalScrollBar

    Parameters
    ----------

    step : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QListModeViewBase::updateHorizontalScrollBar(const QSize &step)
    ritual = (
        'ritual_ZN17QListModeViewBase25updateHorizontalScrollBarERK5QSize')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QListModeViewBase25updateHorizontalScrollBarERK5Q'
          'Size')
    self.uglySide.call(ritual, self._valueOf(step))

  @overload(QSize)
  def updateVerticalScrollBar(self, step: QSize) -> None:
    """
    Calls Qt's 'void QListModeViewBase::updateVerticalScrollBar(const QSize
    &step)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#updateVerticalScrollBar

    Parameters
    ----------

    step : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QListModeViewBase::updateVerticalScrollBar(const QSize &step)
    ritual = 'ritual_ZN17QListModeViewBase23updateVerticalScrollBarERK5QSize'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QListModeViewBase23updateVerticalScrollBarERK5QSi'
          'ze')
    self.uglySide.call(ritual, self._valueOf(step))

  @overload(QDragMoveEvent)
  @overload(NoneType)
  def dragMoveEvent(self, e: Optional[QDragMoveEvent]) -> None:
    """
    Calls Qt's 'void QListModeViewBase::dragMoveEvent(QDragMoveEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#dragMoveEvent

    Parameters
    ----------

    e : Optional[QDragMoveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QListModeViewBase::dragMoveEvent(QDragMoveEvent *e)
    self.uglySide.call(
        'ritual_ZN17QListModeViewBase13dragMoveEventEP14QDragMoveEvent',
        self._addressOf(e),
    )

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
    Calls Qt's 'bool QListModeViewBase::dropOn(QDropEvent *event, int *row,
    int *col, QModelIndex *index)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistmodeviewbase.html#dropOn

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
    #  bool QListModeViewBase::dropOn(QDropEvent *event, int *row, int *col,
    #      QModelIndex *index)
    row = ctypes.c_int()
    col = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN17QListModeViewBase6dropOnEP10QDropEventPiS2_P11QModelInd'
        'ex',
        self._addressOf(event), ctypes.addressof(row), ctypes.addressof(col),
        self._addressOf(index),
    )
    return given, row.value, col.value

  @overload(QListViewLayoutInfo)
  def initStaticLayout(self, info: QListViewLayoutInfo) -> QPoint:
    """
    Calls Qt's 'QPoint QListModeViewBase::initStaticLayout(const
    QListViewLayoutInfo &info)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#initStaticLayout

    Parameters
    ----------

    info : QListViewLayoutInfo
      Passed on as a value: Qt reads the C++ QListViewLayoutInfo, which stays
      Python's own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QListModeViewBase::initStaticLayout(const QListViewLayoutInfo
    #      &info)
    address = self.uglySide.call(
        'ritual_ZN17QListModeViewBase16initStaticLayoutERK19QListViewLayout'
        'Info',
        self._valueOf(info),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QListViewLayoutInfo)
  def doStaticLayout(self, info: QListViewLayoutInfo) -> None:
    """
    Calls Qt's 'void QListModeViewBase::doStaticLayout(const
    QListViewLayoutInfo &info)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodeviewbase.html#doStaticLayout

    Parameters
    ----------

    info : QListViewLayoutInfo
      Passed on as a value: Qt reads the C++ QListViewLayoutInfo, which stays
      Python's own.
    """
    #  void QListModeViewBase::doStaticLayout(const QListViewLayoutInfo
    #      &info)
    self.uglySide.call(
        'ritual_ZN17QListModeViewBase14doStaticLayoutERK19QListViewLayoutIn'
        'fo',
        self._valueOf(info),
    )
