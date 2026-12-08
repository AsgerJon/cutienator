"""
QGraphicsSceneBspTreeIndexPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsscenebsptreeindex_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QGraphicsSceneBspTreeIndexPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QSet
from . import QGraphicsSceneIndexPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QGraphicsItem, QGraphicsScene, QGraphicsSceneBspTreeIndex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsItem = WAIT['QGraphicsItem']
  QGraphicsScene = WAIT['QGraphicsScene']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsSceneBspTreeIndexPrivate(QGraphicsSceneIndexPrivate):
  """
  The cute side of Qt's QGraphicsSceneBspTreeIndexPrivate: a plain Python
  object standing in front of one C++ QGraphicsSceneBspTreeIndexPrivate.

  It is built on the cute 'QGraphicsSceneIndexPrivate', as Qt's
  QGraphicsSceneBspTreeIndexPrivate is built on Qt's
  QGraphicsSceneIndexPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsSceneBspTreeIndexPrivate that has a ritual
  and that Python can call so far, 7 names in all: 'q_func',
  'purgeRemovedItems', 'invalidateSortCache', 'climbTree',
  'closestItemFirst_withCache', 'closestItemLast_withCache', 'sortItems'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphicsSceneBspTreeIndexPrivate that Python can read are attributes, 14
  in all: 'bsp', 'sceneRect', 'bspTreeDepth', 'restartIndexTimer',
  'regenerateIndex', 'lastItemCount', 'indexedItems', 'unindexedItems',
  'untransformableItems', 'freeItemIndexes', 'purgePending', 'removedItems',
  'sortCacheEnabled', 'updatingSortCache'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsSceneBspTreeIndex
    *QGraphicsSceneBspTreeIndexPrivate::q_func() const': takes in Python what
    'QGraphicsSceneBspTreeIndex *QGraphicsSceneBspTreeIndexPrivate::q_func()'
    takes.

  What has no ritual
  ------------------

  7 of the 16 functions Qt declares: 3 leans on 'void QGraphicsSceneBspTree;
  3 leans on 'QGraphicsSceneBspTreeIndexPrivate; 1 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QGraphicsSceneBspTreeIndexPrivate is created at the first use,
    not by 'QGraphicsSceneBspTreeIndexPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsSceneBspTreeIndexPrivate.
  - Each name of Qt's QGraphicsSceneBspTreeIndexPrivate that has no cute
    function yet, '_q_updateIndex', '_q_updateSortCache', 'addItem',
    'estimateItems', 'removeItem', 'resetIndex', 'startIndexTimer', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGraphicsItem)
  @overload(NoneType)
  def climbTree(item: Optional[QGraphicsItem]) -> int:
    """
    Calls Qt's 'void
    QGraphicsSceneBspTreeIndexPrivate::climbTree(QGraphicsItem *item, int
    *stackingOrder)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptreeindexprivate.html#climbTree

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    int
      What Qt left in 'stackingOrder', in that order.
    """
    #  void QGraphicsSceneBspTreeIndexPrivate::climbTree(QGraphicsItem *item,
    #      int *stackingOrder)
    stackingOrder = ctypes.c_int()
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN33QGraphicsSceneBspTreeIndexPrivate9climbTreeEP13QGraphic'
        'sItemPi',
        CuteMixin._addressOf(item, 'QGraphicsItem'),
        ctypes.addressof(stackingOrder),
    )
    return stackingOrder.value

  @staticmethod
  @overload(QGraphicsItem, QGraphicsItem)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def closestItemFirst_withCache(
      item1: Optional[QGraphicsItem],
      item2: Optional[QGraphicsItem],
  ) -> bool:
    """
    Calls Qt's 'bool
    QGraphicsSceneBspTreeIndexPrivate::closestItemFirst_withCache(const
    QGraphicsItem *item1, const QGraphicsItem *item2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptreeindexprivate.html

    Parameters
    ----------

    item1 : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item2 : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsSceneBspTreeIndexPrivate::closestItemFirst_withCache(
    #      const QGraphicsItem *item1, const QGraphicsItem *item2)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN33QGraphicsSceneBspTreeIndexPrivate26closestItemFirst_wit'
        'hCacheEPK13QGraphicsItemS2_',
        CuteMixin._addressOf(item1, 'QGraphicsItem'),
        CuteMixin._addressOf(item2, 'QGraphicsItem'),
    )

  @staticmethod
  @overload(QGraphicsItem, QGraphicsItem)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def closestItemLast_withCache(
      item1: Optional[QGraphicsItem],
      item2: Optional[QGraphicsItem],
  ) -> bool:
    """
    Calls Qt's 'bool
    QGraphicsSceneBspTreeIndexPrivate::closestItemLast_withCache(const
    QGraphicsItem *item1, const QGraphicsItem *item2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptreeindexprivate.html

    Parameters
    ----------

    item1 : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item2 : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool
    #      QGraphicsSceneBspTreeIndexPrivate::closestItemLast_withCache(const
    #      QGraphicsItem *item1, const QGraphicsItem *item2)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN33QGraphicsSceneBspTreeIndexPrivate25closestItemLast_with'
        'CacheEPK13QGraphicsItemS2_',
        CuteMixin._addressOf(item1, 'QGraphicsItem'),
        CuteMixin._addressOf(item2, 'QGraphicsItem'),
    )

  @staticmethod
  @overload(object, Qt.SortOrder, bool)
  @overload(object, Qt.SortOrder, bool, bool)
  def sortItems(
      itemList: object,
      order: Qt.SortOrder,
      cached: bool,
      onlyTopLevelItems: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsSceneBspTreeIndexPrivate::sortItems(QList<QGraphicsItem *>
    *itemList, Qt::SortOrder order, bool cached, bool onlyTopLevelItems)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptreeindexprivate.html#sortItems

    Parameters
    ----------

    itemList : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    order : Qt.SortOrder
      Passed on as its number.

    cached : bool
      Passed on as it is.

    onlyTopLevelItems : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QGraphicsSceneBspTreeIndexPrivate::sortItems(QList<QGraphicsItem
    #      *> *itemList, Qt::SortOrder order, bool cached, bool
    #      onlyTopLevelItems)
    itemList = CuteMixin._memoryOf(itemList, ctypes.c_void_p, True)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN33QGraphicsSceneBspTreeIndexPrivate9sortItemsEP5QListIP13'
        'QGraphicsItemEN2Qt9SortOrderEbb',
        itemList[0], order.value, cached, onlyTopLevelItems,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsSceneBspTreeIndexPrivate'

  #  What C++ makes a QGraphicsSceneBspTreeIndexPrivate of, unasked, where a
  #  QGraphicsSceneBspTreeIndexPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QGraphicsSceneBspTreeIndexPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QGraphicsScene',)

  #  A C++ QGraphicsSceneBspTreeIndexPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsSceneBspTreeIndexPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsSceneBspTreeIndexPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  bsp = Field()
  sceneRect = Field()
  bspTreeDepth = Field()
  restartIndexTimer = Field()
  regenerateIndex = Field()
  lastItemCount = Field()
  indexedItems = Field()
  unindexedItems = Field()
  untransformableItems = Field()
  freeItemIndexes = Field()
  purgePending = Field()
  removedItems = Field()
  sortCacheEnabled = Field()
  updatingSortCache = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bsp.GET
  def _getBsp(self) -> QGraphicsSceneBspTree:
    """
    Reads Qt's data member 'QGraphicsSceneBspTree
    QGraphicsSceneBspTreeIndexPrivate::bsp' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGraphicsSceneBspTreeIndexPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QGraphicsSceneBspTree
    #      QGraphicsSceneBspTreeIndexPrivate::bsp
    address = self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate3bsp',
    )
    from . import QGraphicsSceneBspTree
    return QGraphicsSceneBspTree._cuteInside(address, self)

  @sceneRect.GET
  def _getSceneRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QGraphicsSceneBspTreeIndexPrivate::sceneRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsSceneBspTreeIndexPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF
    #      QGraphicsSceneBspTreeIndexPrivate::sceneRect
    address = self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate9sceneRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @bspTreeDepth.GET
  def _getBspTreeDepth(self) -> int:
    """
    Reads Qt's data member 'int
    QGraphicsSceneBspTreeIndexPrivate::bspTreeDepth'.
    """
    #  reads the data member int
    #      QGraphicsSceneBspTreeIndexPrivate::bspTreeDepth
    return self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate12bspTreeDepth',
    )

  @restartIndexTimer.GET
  def _getRestartIndexTimer(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphicsSceneBspTreeIndexPrivate::restartIndexTimer'.
    """
    #  reads the data member bool
    #      QGraphicsSceneBspTreeIndexPrivate::restartIndexTimer
    return self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate17restartIndexTimer',
    )

  @regenerateIndex.GET
  def _getRegenerateIndex(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphicsSceneBspTreeIndexPrivate::regenerateIndex'.
    """
    #  reads the data member bool
    #      QGraphicsSceneBspTreeIndexPrivate::regenerateIndex
    return self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate15regenerateIndex',
    )

  @lastItemCount.GET
  def _getLastItemCount(self) -> int:
    """
    Reads Qt's data member 'int
    QGraphicsSceneBspTreeIndexPrivate::lastItemCount'.
    """
    #  reads the data member int
    #      QGraphicsSceneBspTreeIndexPrivate::lastItemCount
    return self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate13lastItemCount',
    )

  @indexedItems.GET
  def _getIndexedItems(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsSceneBspTreeIndexPrivate::indexedItems' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsSceneBspTreeIndexPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsSceneBspTreeIndexPrivate::indexedItems
    address = self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate12indexedItems',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteInside(address, self)

  @unindexedItems.GET
  def _getUnindexedItems(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsSceneBspTreeIndexPrivate::unindexedItems' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGraphicsSceneBspTreeIndexPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsSceneBspTreeIndexPrivate::unindexedItems
    address = self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate14unindexedItems',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteInside(address, self)

  @untransformableItems.GET
  def _getUntransformableItems(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsSceneBspTreeIndexPrivate::untransformableItems' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QGraphicsSceneBspTreeIndexPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsSceneBspTreeIndexPrivate::untransformableItems
    address = self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate20untransformableIte'
        'ms',
    )
    from . import QGraphicsItem
    return QList[QGraphicsItem]._cuteInside(address, self)

  @freeItemIndexes.GET
  def _getFreeItemIndexes(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QGraphicsSceneBspTreeIndexPrivate::freeItemIndexes' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGraphicsSceneBspTreeIndexPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<int>
    #      QGraphicsSceneBspTreeIndexPrivate::freeItemIndexes
    address = self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate15freeItemIndexes',
    )
    return QList[int]._cuteInside(address, self)

  @purgePending.GET
  def _getPurgePending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphicsSceneBspTreeIndexPrivate::purgePending'.
    """
    #  reads the data member bool
    #      QGraphicsSceneBspTreeIndexPrivate::purgePending
    return self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate12purgePending',
    )

  @removedItems.GET
  def _getRemovedItems(self) -> QSet[QGraphicsItem]:
    """
    Reads Qt's data member 'QSet<QGraphicsItem *>
    QGraphicsSceneBspTreeIndexPrivate::removedItems' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsSceneBspTreeIndexPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<QGraphicsItem *>
    #      QGraphicsSceneBspTreeIndexPrivate::removedItems
    address = self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate12removedItems',
    )
    from . import QGraphicsItem
    return QSet[QGraphicsItem]._cuteInside(address, self)

  @sortCacheEnabled.GET
  def _getSortCacheEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphicsSceneBspTreeIndexPrivate::sortCacheEnabled'.
    """
    #  reads the data member bool
    #      QGraphicsSceneBspTreeIndexPrivate::sortCacheEnabled
    return self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate16sortCacheEnabled',
    )

  @updatingSortCache.GET
  def _getUpdatingSortCache(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphicsSceneBspTreeIndexPrivate::updatingSortCache'.
    """
    #  reads the data member bool
    #      QGraphicsSceneBspTreeIndexPrivate::updatingSortCache
    return self.uglySide.call(
        'ritual_get_33QGraphicsSceneBspTreeIndexPrivate17updatingSortCache',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bsp.SET
  def _setBsp(self, value: QGraphicsSceneBspTree) -> None:
    """
    Writes Qt's data member 'QGraphicsSceneBspTree
    QGraphicsSceneBspTreeIndexPrivate::bsp'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsSceneBspTree
    if not isinstance(value, QGraphicsSceneBspTree):
      raise TypeException('bsp', value, QGraphicsSceneBspTree)
    #  writes the data member QGraphicsSceneBspTree
    #      QGraphicsSceneBspTreeIndexPrivate::bsp
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate3bsp',
        self._valueOf(value),
    )

  @sceneRect.SET
  def _setSceneRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QGraphicsSceneBspTreeIndexPrivate::sceneRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('sceneRect', value, QRectF)
    #  writes the data member QRectF
    #      QGraphicsSceneBspTreeIndexPrivate::sceneRect
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate9sceneRect',
        self._valueOf(value),
    )

  @bspTreeDepth.SET
  def _setBspTreeDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGraphicsSceneBspTreeIndexPrivate::bspTreeDepth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bspTreeDepth', value, int)
    #  writes the data member int
    #      QGraphicsSceneBspTreeIndexPrivate::bspTreeDepth
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate12bspTreeDepth',
        value,
    )

  @restartIndexTimer.SET
  def _setRestartIndexTimer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphicsSceneBspTreeIndexPrivate::restartIndexTimer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('restartIndexTimer', value, bool)
    #  writes the data member bool
    #      QGraphicsSceneBspTreeIndexPrivate::restartIndexTimer
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate17restartIndexTimer',
        value,
    )

  @regenerateIndex.SET
  def _setRegenerateIndex(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphicsSceneBspTreeIndexPrivate::regenerateIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('regenerateIndex', value, bool)
    #  writes the data member bool
    #      QGraphicsSceneBspTreeIndexPrivate::regenerateIndex
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate15regenerateIndex',
        value,
    )

  @lastItemCount.SET
  def _setLastItemCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGraphicsSceneBspTreeIndexPrivate::lastItemCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastItemCount', value, int)
    #  writes the data member int
    #      QGraphicsSceneBspTreeIndexPrivate::lastItemCount
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate13lastItemCount',
        value,
    )

  @indexedItems.SET
  def _setIndexedItems(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsSceneBspTreeIndexPrivate::indexedItems'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException('indexedItems', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsSceneBspTreeIndexPrivate::indexedItems
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate12indexedItems',
        self._valueOf(value),
    )

  @unindexedItems.SET
  def _setUnindexedItems(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsSceneBspTreeIndexPrivate::unindexedItems'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException('unindexedItems', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsSceneBspTreeIndexPrivate::unindexedItems
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate14unindexedItems',
        self._valueOf(value),
    )

  @untransformableItems.SET
  def _setUntransformableItems(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsSceneBspTreeIndexPrivate::untransformableItems'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException(
          'untransformableItems', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsSceneBspTreeIndexPrivate::untransformableItems
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate20untransformableIte'
        'ms',
        self._valueOf(value),
    )

  @freeItemIndexes.SET
  def _setFreeItemIndexes(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QGraphicsSceneBspTreeIndexPrivate::freeItemIndexes'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('freeItemIndexes', value, QList[int])
    #  writes the data member QList<int>
    #      QGraphicsSceneBspTreeIndexPrivate::freeItemIndexes
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate15freeItemIndexes',
        self._valueOf(value),
    )

  @purgePending.SET
  def _setPurgePending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphicsSceneBspTreeIndexPrivate::purgePending'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('purgePending', value, bool)
    #  writes the data member bool
    #      QGraphicsSceneBspTreeIndexPrivate::purgePending
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate12purgePending',
        value,
    )

  @removedItems.SET
  def _setRemovedItems(self, value: QSet[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QSet<QGraphicsItem *>
    QGraphicsSceneBspTreeIndexPrivate::removedItems'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QSet[QGraphicsItem](value)
    if not isinstance(value, QSet[QGraphicsItem]):
      raise TypeException('removedItems', value, QSet[QGraphicsItem])
    #  writes the data member QSet<QGraphicsItem *>
    #      QGraphicsSceneBspTreeIndexPrivate::removedItems
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate12removedItems',
        self._valueOf(value),
    )

  @sortCacheEnabled.SET
  def _setSortCacheEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphicsSceneBspTreeIndexPrivate::sortCacheEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sortCacheEnabled', value, bool)
    #  writes the data member bool
    #      QGraphicsSceneBspTreeIndexPrivate::sortCacheEnabled
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate16sortCacheEnabled',
        value,
    )

  @updatingSortCache.SET
  def _setUpdatingSortCache(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphicsSceneBspTreeIndexPrivate::updatingSortCache'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updatingSortCache', value, bool)
    #  writes the data member bool
    #      QGraphicsSceneBspTreeIndexPrivate::updatingSortCache
    self.uglySide.call(
        'ritual_set_33QGraphicsSceneBspTreeIndexPrivate17updatingSortCache',
        value,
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

  @overload(QGraphicsScene)
  @overload(NoneType)
  def __init__(self, scene: Optional[QGraphicsScene]) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsSceneBspTreeIndexPrivate::QGraphicsSceneBspTreeIndexPrivate(
    QGraphicsScene *scene)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptreeindexprivate.html

    Parameters
    ----------

    scene : Optional[QGraphicsScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGraphicsSceneBspTreeIndexPrivate::
    #      QGraphicsSceneBspTreeIndexPrivate(QGraphicsScene *scene)
    self._noteCreation(
        QGraphicsSceneBspTreeIndexPrivate, lambda: Rituals.callFrom(
            'QtWidgets',
            'ritual_ZN33QGraphicsSceneBspTreeIndexPrivateC1EP14QGraphicsSce'
            'ne',
            self._addressOf(scene),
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

  def q_func(self) -> Optional[QGraphicsSceneBspTreeIndex]:
    """
    Calls Qt's 'QGraphicsSceneBspTreeIndex
    *QGraphicsSceneBspTreeIndexPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptreeindexprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsSceneBspTreeIndex]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsSceneBspTreeIndex
    #      *QGraphicsSceneBspTreeIndexPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN33QGraphicsSceneBspTreeIndexPrivate6q_funcEv',
    )
    from . import QGraphicsSceneBspTreeIndex
    return QGraphicsSceneBspTreeIndex._cuteAt(address)

  def purgeRemovedItems(self) -> None:
    """
    Calls Qt's 'void QGraphicsSceneBspTreeIndexPrivate::purgeRemovedItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptreeindexprivate.html
    """
    #  void QGraphicsSceneBspTreeIndexPrivate::purgeRemovedItems()
    self.uglySide.call(
        'ritual_ZN33QGraphicsSceneBspTreeIndexPrivate17purgeRemovedItemsEv',
    )

  def invalidateSortCache(self) -> None:
    """
    Calls Qt's 'void
    QGraphicsSceneBspTreeIndexPrivate::invalidateSortCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptreeindexprivate.html
    """
    #  void QGraphicsSceneBspTreeIndexPrivate::invalidateSortCache()
    self.uglySide.call(
        'ritual_ZN33QGraphicsSceneBspTreeIndexPrivate19invalidateSortCacheE'
        'v',
    )

  @staticmethod
  def _q_updateIndex(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsSceneBspTreeIndexPrivate::_q_updateIndex()': leans on
    'void QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::insertItem(
    QGraphicsItem*, QRectF
    const&)::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree::
    insertItem(QGraphicsItem*, QRectF
    const&)::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF const&, int)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTreeIndexPrivate._q_updateIndex' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsSceneBspTreeIndexPrivate::_q_updateIndex()': leans on "
        "'void "
        "QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::insertItem("
        "QGraphicsItem*, QRectF "
        "const&)::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree:"
        ":insertItem(QGraphicsItem*, QRectF "
        "const&)::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF const&, int) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def _q_updateSortCache(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsSceneBspTreeIndexPrivate::_q_updateSortCache()':
    leans on 'void
    QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::insertItem(
    QGraphicsItem*, QRectF
    const&)::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree::
    insertItem(QGraphicsItem*, QRectF
    const&)::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF const&, int)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTreeIndexPrivate._q_updateSortCache' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsSceneBspTreeIndexPrivate::_q_updateSortCache()': leans on "
        "'void "
        "QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::insertItem("
        "QGraphicsItem*, QRectF "
        "const&)::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree:"
        ":insertItem(QGraphicsItem*, QRectF "
        "const&)::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF const&, int) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def addItem(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsSceneBspTreeIndexPrivate::addItem(QGraphicsItem
    *item, bool recursive)': leans on
    'QGraphicsSceneBspTreeIndexPrivate::startIndexTimer(int)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTreeIndexPrivate.addItem' has no cute function "
        "yet. Qt's 'void "
        "QGraphicsSceneBspTreeIndexPrivate::addItem(QGraphicsItem *item, "
        "bool recursive)': leans on "
        "'QGraphicsSceneBspTreeIndexPrivate::startIndexTimer(int)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def estimateItems(*__, **_) -> Never:
    """
    Qt's 'QList<QGraphicsItem *>
    QGraphicsSceneBspTreeIndexPrivate::estimateItems(const QRectF &a0,
    Qt::SortOrder a1, bool b)': leans on 'void
    QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::items(QRectF
    const&, bool)
    const::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree::items(
    QRectF const&, bool) const::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF
    const&, int) const', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTreeIndexPrivate.estimateItems' has no cute "
        "function yet. Qt's 'QList<QGraphicsItem *> "
        "QGraphicsSceneBspTreeIndexPrivate::estimateItems(const QRectF &a0, "
        "Qt::SortOrder a1, bool b)': leans on 'void "
        "QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::items(QRect"
        "F const&, bool) "
        "const::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree::i"
        "tems(QRectF const&, bool) "
        "const::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF const&, int) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def removeItem(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsSceneBspTreeIndexPrivate::removeItem(QGraphicsItem
    *item, bool recursive, bool moveToUnindexedItems)': leans on
    'QGraphicsSceneBspTreeIndexPrivate::startIndexTimer(int)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTreeIndexPrivate.removeItem' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsSceneBspTreeIndexPrivate::removeItem(QGraphicsItem *item, "
        "bool recursive, bool moveToUnindexedItems)': leans on "
        "'QGraphicsSceneBspTreeIndexPrivate::startIndexTimer(int)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def resetIndex(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsSceneBspTreeIndexPrivate::resetIndex()': leans on
    'QGraphicsSceneBspTreeIndexPrivate::startIndexTimer(int)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTreeIndexPrivate.resetIndex' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsSceneBspTreeIndexPrivate::resetIndex()': leans on "
        "'QGraphicsSceneBspTreeIndexPrivate::startIndexTimer(int)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def startIndexTimer(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsSceneBspTreeIndexPrivate::startIndexTimer(int
    interval)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: no matching literal operator for
    call to 'operator""ms' with argument of type 'unsigned long long' or
    'const char *', and no matching literal operator template.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTreeIndexPrivate.startIndexTimer' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsSceneBspTreeIndexPrivate::startIndexTimer(int interval)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: no matching literal operator for "
        "call to 'operator\"\"ms' with argument of type 'unsigned long "
        "long' or 'const char *', and no matching literal operator template."
    )
