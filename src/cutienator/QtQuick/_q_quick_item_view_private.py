"""
QQuickItemViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemview_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickItemViewPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QList
from ..QtQml import QAnimationJobChangeListener, QQmlIncubator
from . import QQuickFlickablePrivate, QQuickItemView
from . import QQuickItemViewTransitionChangeListener
from ..QtQmlModels import QQmlChangeSet, QQmlInstanceModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QObject, QRectF
  from ..QtQml import QAbstractAnimationJob, QQmlComponent
  from . import FxViewItem, QQuickGeometryChange, QQuickItem
  from . import QQuickItemViewAttached, QQuickItemViewTransitionableItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  FxViewItem = WAIT['FxViewItem']
  QAbstractAnimationJob = WAIT['QAbstractAnimationJob']
  QObject = WAIT['QObject']
  QQmlComponent = WAIT['QQmlComponent']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QQuickItemViewTransitionableItem = WAIT['QQuickItemViewTransitionableItem']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickItemViewPrivate(QQuickFlickablePrivate, QQuickItemViewTransitionChangeListener, QAnimationJobChangeListener):
  """
  The cute side of Qt's QQuickItemViewPrivate: a plain Python object standing
  in front of one C++ QQuickItemViewPrivate.

  It is built on the cute 'QQuickFlickablePrivate', as Qt's
  QQuickItemViewPrivate is built on Qt's QQuickFlickablePrivate, and has
  everything that class has. It is built on the cute
  'QQuickItemViewTransitionChangeListener' as well, as Qt's
  QQuickItemViewPrivate is built on Qt's
  QQuickItemViewTransitionChangeListener too, and has everything that class
  has. It is built on the cute 'QAnimationJobChangeListener' as well, as Qt's
  QQuickItemViewPrivate is built on Qt's QAnimationJobChangeListener too, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickItemViewPrivate that has a ritual and that
  Python can call so far, 90 names in all: 'q_func', 'get', 'isValid',
  'position', 'size', 'startPosition', 'endPosition', 'contentStartOffset',
  'findLastVisibleIndex', 'visibleItem', 'firstItemInView',
  'findLastIndexInView', 'mapFromModel', 'init', 'clear', 'updateViewport',
  'animationFinished', 'mirrorChange', 'createItem', 'releaseCurrentItem',
  'releaseItem', 'itemDestroyed', 'createHighlightItem',
  'createComponentItem', 'initializeComponentItem', 'updateTrackedItem',
  'updateUnrequestedIndexes', 'updateUnrequestedPositions',
  'updateVisibleIndex', 'minExtentForAxis', 'maxExtentForAxis',
  'calculatedMinExtent', 'calculatedMaxExtent',
  'applyDelegateModelAccessChange', 'applyRemovalChange', 'removeItem',
  'updateSizeChangesBeforeVisiblePos', 'repositionFirstItem',
  'createTransitioner', 'prepareVisibleItemTransitions',
  'prepareRemoveTransitions', 'prepareNonVisibleItemTransition',
  'viewItemTransitionFinished', 'findMoveKeyIndex', 'checkVisible',
  'showVisibleItems', 'markExtentsDirty', 'hasPendingChanges',
  'forceLayoutPolish', 'releaseVisibleItems', 'getAttachedObject',
  'storeFirstVisibleItemPosition', 'layoutOrientation',
  'isContentFlowReversed', 'positionAt', 'endPositionAt', 'originPosition',
  'lastPosition', 'headerSize', 'footerSize', 'showHeaderForIndex',
  'showFooterForIndex', 'updateHeader', 'updateFooter', 'hasStickyHeader',
  'hasStickyFooter', 'createHighlight', 'updateHighlight',
  'resetHighlightPosition', 'movingFromHighlight', 'setPosition',
  'fixupPosition', 'addVisibleItems', 'removeNonVisibleItems',
  'visibleItemsChanged', 'newViewItem', 'repositionItemAt',
  'repositionPackageItemAt', 'resetFirstItemPosition', 'adjustFirstItem',
  'layoutVisibleItems', 'changedVisibleIndex', 'applyInsertionChange',
  'needsRefillForAddedOrRemovedIndex', 'translateAndTransitionItemsAfter',
  'initializeViewItem', 'initializeCurrentItem', 'updateSectionCriteria',
  'updateSections', 'itemGeometryChanged'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QQuickItemViewPrivate that Python can read are attributes,
  52 in all: 'model', 'itemCount', 'buffer', 'bufferMode',
  'displayMarginBeginning', 'displayMarginEnd', 'layoutDirection',
  'verticalLayoutDirection', 'visibleItems', 'firstVisibleItemPosition',
  'visibleIndex', 'currentIndex', 'currentItem', 'trackedItem',
  'unrequestedItems', 'requestedIndex', 'currentChanges', 'bufferedChanges',
  'highlightComponent', 'highlightRange', 'highlightRangeStart',
  'highlightRangeEnd', 'highlightMoveDuration', 'headerComponent', 'header',
  'footerComponent', 'footer', 'reusableFlag', 'transitioner',
  'releasePendingTransition', 'minExtent', 'maxExtent', 'ownModel', 'wrap',
  'keyNavigationEnabled', 'explicitKeyNavigationEnabled', 'inLayout',
  'inViewportMoved', 'forceLayout', 'currentIndexCleared',
  'haveHighlightRange', 'autoHighlight', 'highlightRangeStartValid',
  'highlightRangeEndValid', 'fillCacheBuffer', 'inRequest',
  'runDelayedRemoveTransition', 'delegateValidated', 'isClearing',
  'explicitDelegate', 'explicitDelegateModelAccess', 'inRefill'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickItemView *QQuickItemViewPrivate::q_func() const': takes
    in Python what 'QQuickItemView *QQuickItemViewPrivate::q_func()' takes.
  - Qt's 'QQuickItemViewPrivate::~QQuickItemViewPrivate()': the destructor:
    Python never removes a C++ QQuickItemViewPrivate.
  - Qt's 'writes the data member QPointer<QQmlInstanceModel>
    QQuickItemViewPrivate::model': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  14 of the 106 functions Qt declares: 12 leans on 'QQuickItemViewPrivate; 1
  Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file; 1 leans on 'non-virtual thunk to
  QQuickItemViewPrivate.

  What to expect
  --------------

  - The C++ QQuickItemViewPrivate is created at the first use, not by
    'QQuickItemViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickItemViewPrivate.
  - Each name of Qt's QQuickItemViewPrivate that has no cute function yet,
    '__init__', 'applyDelegateChange', 'applyModelChanges',
    'applyPendingChanges', 'connectModel', 'disconnectModel',
    'emitCountChanged', 'layout', 'positionViewAtIndex', 'refill',
    'refillOrLayout', 'regenerate', 'updateCurrent', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickItemViewPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class BufferMode(CuteNum):
    """
    The enum 'QQuickItemViewPrivate::BufferMode' of Qt, with the 3 names Qt
    gives in it.
    """

    NoBuffer = Kee[int](0)
    BufferBefore = Kee[int](1)
    BufferAfter = Kee[int](2)

  #  The classes Qt writes inside QQuickItemViewPrivate, each a class in here
  #  as in C++.

  class ChangeResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickItemViewPrivate::ChangeResult: a plain Python
    object standing in front of one C++ QQuickItemViewPrivate::ChangeResult.

    C++ hands a QQuickItemViewPrivate::ChangeResult around as a copy, so
    every C++ QQuickItemViewPrivate::ChangeResult behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQuickItemViewPrivate::ChangeResult that has a
    ritual and that Python can call so far, 2 names in all: '__iadd__',
    'reset'. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QQuickItemViewPrivate::ChangeResult that Python can read
    are attributes, 5 in all: 'changedFirstItem',
    'sizeChangesBeforeVisiblePos', 'sizeChangesAfterVisiblePos',
    'countChangeBeforeVisible', 'countChangeAfterVisibleItems'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickItemViewPrivate::ChangeResult::ChangeResult(const
      QQmlNullableValue<qreal> &p)': names 'QQmlNullableValue<qreal>', which
      has no cute class yet.
    - Qt's 'QQuickItemViewPrivate::ChangeResult::~ChangeResult()': the
      destructor: Python removes its C++ QQuickItemViewPrivate::ChangeResult
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuickItemViewPrivate::ChangeResult is created at the first
      use, not by 'QQuickItemViewPrivate::ChangeResult(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickItemViewPrivate::ChangeResult back gives a
      copy the ritual made for Python, in a new cute
      QQuickItemViewPrivate::ChangeResult.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickItemViewPrivate::ChangeResult'

    #  Qt's '~QQuickItemViewPrivate::ChangeResult()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickItemViewPrivate::ChangeResult
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QQuickItemViewPrivate12ChangeResultD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickItemViewPrivate::ChangeResult, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    changedFirstItem = Field()
    sizeChangesBeforeVisiblePos = Field()
    sizeChangesAfterVisiblePos = Field()
    countChangeBeforeVisible = Field()
    countChangeAfterVisibleItems = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @changedFirstItem.GET
    def _getChangedFirstItem(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickItemViewPrivate::ChangeResult::changedFirstItem'.
      """
      #  reads the data member bool
      #      QQuickItemViewPrivate::ChangeResult::changedFirstItem
      return self.uglySide.call(
          'ritual_get_21QQuickItemViewPrivate12ChangeResult16changedFirstIt'
          'em',
      )

    @sizeChangesBeforeVisiblePos.GET
    def _getSizeChangesBeforeVisiblePos(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickItemViewPrivate::ChangeResult::sizeChangesBeforeVisiblePos'.
      """
      #  reads the data member qreal
      #      QQuickItemViewPrivate::ChangeResult::sizeChangesBeforeVisiblePos
      return self.uglySide.call(
          'ritual_get_21QQuickItemViewPrivate12ChangeResult27sizeChangesBef'
          'oreVisiblePos',
      )

    @sizeChangesAfterVisiblePos.GET
    def _getSizeChangesAfterVisiblePos(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickItemViewPrivate::ChangeResult::sizeChangesAfterVisiblePos'.
      """
      #  reads the data member qreal
      #      QQuickItemViewPrivate::ChangeResult::sizeChangesAfterVisiblePos
      return self.uglySide.call(
          'ritual_get_21QQuickItemViewPrivate12ChangeResult26sizeChangesAft'
          'erVisiblePos',
      )

    @countChangeBeforeVisible.GET
    def _getCountChangeBeforeVisible(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickItemViewPrivate::ChangeResult::countChangeBeforeVisible'.
      """
      #  reads the data member int
      #      QQuickItemViewPrivate::ChangeResult::countChangeBeforeVisible
      return self.uglySide.call(
          'ritual_get_21QQuickItemViewPrivate12ChangeResult24countChangeBef'
          'oreVisible',
      )

    @countChangeAfterVisibleItems.GET
    def _getCountChangeAfterVisibleItems(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickItemViewPrivate::ChangeResult::countChangeAfterVisibleItems'.
      """
      #  reads the data member int QQuickItemViewPrivate::ChangeResult::
      #      countChangeAfterVisibleItems
      return self.uglySide.call(
          'ritual_get_21QQuickItemViewPrivate12ChangeResult28countChangeAft'
          'erVisibleItems',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @changedFirstItem.SET
    def _setChangedFirstItem(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickItemViewPrivate::ChangeResult::changedFirstItem'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('changedFirstItem', value, bool)
      #  writes the data member bool
      #      QQuickItemViewPrivate::ChangeResult::changedFirstItem
      self.uglySide.call(
          'ritual_set_21QQuickItemViewPrivate12ChangeResult16changedFirstIt'
          'em',
          value,
      )

    @sizeChangesBeforeVisiblePos.SET
    def _setSizeChangesBeforeVisiblePos(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickItemViewPrivate::ChangeResult::sizeChangesBeforeVisiblePos'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('sizeChangesBeforeVisiblePos', value, int, float)
      #  writes the data member qreal
      #      QQuickItemViewPrivate::ChangeResult::sizeChangesBeforeVisiblePos
      self.uglySide.call(
          'ritual_set_21QQuickItemViewPrivate12ChangeResult27sizeChangesBef'
          'oreVisiblePos',
          value,
      )

    @sizeChangesAfterVisiblePos.SET
    def _setSizeChangesAfterVisiblePos(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickItemViewPrivate::ChangeResult::sizeChangesAfterVisiblePos'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('sizeChangesAfterVisiblePos', value, int, float)
      #  writes the data member qreal
      #      QQuickItemViewPrivate::ChangeResult::sizeChangesAfterVisiblePos
      self.uglySide.call(
          'ritual_set_21QQuickItemViewPrivate12ChangeResult26sizeChangesAft'
          'erVisiblePos',
          value,
      )

    @countChangeBeforeVisible.SET
    def _setCountChangeBeforeVisible(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickItemViewPrivate::ChangeResult::countChangeBeforeVisible'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('countChangeBeforeVisible', value, int)
      #  writes the data member int
      #      QQuickItemViewPrivate::ChangeResult::countChangeBeforeVisible
      self.uglySide.call(
          'ritual_set_21QQuickItemViewPrivate12ChangeResult24countChangeBef'
          'oreVisible',
          value,
      )

    @countChangeAfterVisibleItems.SET
    def _setCountChangeAfterVisibleItems(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickItemViewPrivate::ChangeResult::countChangeAfterVisibleItems'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('countChangeAfterVisibleItems', value, int)
      #  writes the data member int QQuickItemViewPrivate::ChangeResult::
      #      countChangeAfterVisibleItems
      self.uglySide.call(
          'ritual_set_21QQuickItemViewPrivate12ChangeResult28countChangeAft'
          'erVisibleItems',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeResult:
      """
      Gives a new QQuickItemViewPrivate::ChangeResult made by Qt's copy
      constructor: a C++ QQuickItemViewPrivate::ChangeResult of its own,
      which Python owns, holding what this one holds.
      """
      return QQuickItemViewPrivate.ChangeResult(self)

    def __deepcopy__(self, memo: dict) -> ChangeResult:
      """As '__copy__': C++ copies a QQuickItemViewPrivate::ChangeResult whole."""
      return QQuickItemViewPrivate.ChangeResult(self)

    @overload(THIS)
    def __iadd__(
        self,
        other: QQuickItemViewPrivate.ChangeResult,
    ) -> QQuickItemViewPrivate.ChangeResult:
      """
      Calls Qt's 'ChangeResult
      &QQuickItemViewPrivate::ChangeResult::operator+=(const ChangeResult
      &other)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemviewprivate-changeresult.html

      Parameters
      ----------

      other : QQuickItemViewPrivate.ChangeResult
        Passed on as a value: Qt reads the C++
        QQuickItemViewPrivate::ChangeResult, which stays Python's own.
      """
      #  ChangeResult &QQuickItemViewPrivate::ChangeResult::operator+=(const
      #      ChangeResult &other)
      self.uglySide.call(
          'ritual_ZN21QQuickItemViewPrivate12ChangeResultpLERKS0_',
          self._valueOf(other),
      )
      return self

    @overload.fallback
    def __iadd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickItemViewPrivate::ChangeResult::ChangeResult()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemviewprivate-changeresult.html
      """
      #  QQuickItemViewPrivate::ChangeResult::ChangeResult()
      self._noteCreation(
          QQuickItemViewPrivate.ChangeResult, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN21QQuickItemViewPrivate12ChangeResultC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickItemViewPrivate.ChangeResult) -> None:
      """
      Notes what was given, for Qt's
      'QQuickItemViewPrivate::ChangeResult::ChangeResult(const
      QQuickItemViewPrivate::ChangeResult &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemviewprivate-changeresult.html

      Parameters
      ----------

      other : QQuickItemViewPrivate.ChangeResult
        Passed on as a value: Qt reads the C++
        QQuickItemViewPrivate::ChangeResult, which stays Python's own.
      """
      #  QQuickItemViewPrivate::ChangeResult::ChangeResult(const
      #      QQuickItemViewPrivate::ChangeResult &other)
      self._noteCreation(
          QQuickItemViewPrivate.ChangeResult, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN21QQuickItemViewPrivate12ChangeResultC1ERKS0_',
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

    def reset(self) -> None:
      """
      Calls Qt's 'void QQuickItemViewPrivate::ChangeResult::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemviewprivate-changeresult.html#reset
      """
      #  void QQuickItemViewPrivate::ChangeResult::reset()
      self.uglySide.call(
          'ritual_ZN21QQuickItemViewPrivate12ChangeResult5resetEv',
      )

  class MovedItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickItemViewPrivate::MovedItem: a plain Python
    object standing in front of one C++ QQuickItemViewPrivate::MovedItem.

    C++ hands a QQuickItemViewPrivate::MovedItem around as a copy, so every
    C++ QQuickItemViewPrivate::MovedItem behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickItemViewPrivate::MovedItem yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickItemViewPrivate::MovedItem that Python can read are attributes, 2
    in all: 'item', 'moveKey'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickItemViewPrivate::MovedItem::~MovedItem()': the destructor:
      Python removes its C++ QQuickItemViewPrivate::MovedItem by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuickItemViewPrivate::MovedItem is created at the first use,
      not by 'QQuickItemViewPrivate::MovedItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickItemViewPrivate::MovedItem back gives a copy
      the ritual made for Python, in a new cute
      QQuickItemViewPrivate::MovedItem.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      FxViewItem = WAIT['FxViewItem']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickItemViewPrivate::MovedItem'

    #  Qt's '~QQuickItemViewPrivate::MovedItem()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickItemViewPrivate::MovedItem
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QQuickItemViewPrivate9MovedItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickItemViewPrivate::MovedItem, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    item = Field()
    moveKey = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.GET
    def _getItem(self) -> Optional[FxViewItem]:
      """
      Reads Qt's data member 'FxViewItem *
      QQuickItemViewPrivate::MovedItem::item'.
      """
      #  reads the data member FxViewItem *
      #      QQuickItemViewPrivate::MovedItem::item
      address = self.uglySide.call(
          'ritual_get_21QQuickItemViewPrivate9MovedItem4item',
      )
      from . import FxViewItem
      return FxViewItem._cuteAt(address)

    @moveKey.GET
    def _getMoveKey(self) -> QQmlChangeSet.MoveKey:
      """
      Reads Qt's data member 'QQmlChangeSet::MoveKey
      QQuickItemViewPrivate::MovedItem::moveKey' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickItemViewPrivate::MovedItem. It keeps this object alive while it
      is held.
      """
      #  reads the data member QQmlChangeSet::MoveKey
      #      QQuickItemViewPrivate::MovedItem::moveKey
      address = self.uglySide.call(
          'ritual_get_21QQuickItemViewPrivate9MovedItem7moveKey',
      )
      return QQmlChangeSet.MoveKey._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.SET
    def _setItem(self, value: FxViewItem) -> None:
      """
      Writes Qt's data member 'FxViewItem *
      QQuickItemViewPrivate::MovedItem::item'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import FxViewItem
      if not isinstance(value, (FxViewItem, NoneType)):
        raise TypeException('item', value, FxViewItem, NoneType)
      #  writes the data member FxViewItem *
      #      QQuickItemViewPrivate::MovedItem::item
      self.uglySide.call(
          'ritual_set_21QQuickItemViewPrivate9MovedItem4item',
          self._addressOf(value),
      )

    @moveKey.SET
    def _setMoveKey(self, value: QQmlChangeSet.MoveKey) -> None:
      """
      Writes Qt's data member 'QQmlChangeSet::MoveKey
      QQuickItemViewPrivate::MovedItem::moveKey'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlChangeSet.MoveKey):
        raise TypeException('moveKey', value, QQmlChangeSet.MoveKey)
      #  writes the data member QQmlChangeSet::MoveKey
      #      QQuickItemViewPrivate::MovedItem::moveKey
      self.uglySide.call(
          'ritual_set_21QQuickItemViewPrivate9MovedItem7moveKey',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MovedItem:
      """
      Gives a new QQuickItemViewPrivate::MovedItem made by Qt's copy
      constructor: a C++ QQuickItemViewPrivate::MovedItem of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickItemViewPrivate.MovedItem(self)

    def __deepcopy__(self, memo: dict) -> MovedItem:
      """As '__copy__': C++ copies a QQuickItemViewPrivate::MovedItem whole."""
      return QQuickItemViewPrivate.MovedItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(FxViewItem, QQmlChangeSet.MoveKey)
    @overload(NoneType, QQmlChangeSet.MoveKey)
    def __init__(
        self,
        i: Optional[FxViewItem],
        k: QQmlChangeSet.MoveKey,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickItemViewPrivate::MovedItem::MovedItem(FxViewItem *i,
      QQmlChangeSet::MoveKey k)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemviewprivate-moveditem.html#MovedItem

      Parameters
      ----------

      i : Optional[FxViewItem]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      k : QQmlChangeSet.MoveKey
        Passed on as a value: Qt reads the C++ QQmlChangeSet::MoveKey, which
        stays Python's own.
      """
      #  QQuickItemViewPrivate::MovedItem::MovedItem(FxViewItem *i,
      #      QQmlChangeSet::MoveKey k)
      self._noteCreation(
          QQuickItemViewPrivate.MovedItem, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN21QQuickItemViewPrivate9MovedItemC1EP10FxViewItemN1'
              '3QQmlChangeSet7MoveKeyE',
              self._addressOf(i), self._valueOf(k),
          ))

    @overload(THIS)
    def __init__(self, other: QQuickItemViewPrivate.MovedItem) -> None:
      """
      Notes what was given, for Qt's
      'QQuickItemViewPrivate::MovedItem::MovedItem(const
      QQuickItemViewPrivate::MovedItem &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemviewprivate-moveditem.html#MovedItem

      Parameters
      ----------

      other : QQuickItemViewPrivate.MovedItem
        Passed on as a value: Qt reads the C++
        QQuickItemViewPrivate::MovedItem, which stays Python's own.
      """
      #  QQuickItemViewPrivate::MovedItem::MovedItem(const
      #      QQuickItemViewPrivate::MovedItem &other)
      self._noteCreation(
          QQuickItemViewPrivate.MovedItem, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN21QQuickItemViewPrivate9MovedItemC1ERKS0_',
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
  @overload(QQuickItemView)
  @overload(NoneType)
  def get(o: Optional[QQuickItemView]) -> Optional[QQuickItemViewPrivate]:
    """
    Calls Qt's 'QQuickItemViewPrivate
    *QQuickItemViewPrivate::get(QQuickItemView *o)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewprivate.html#get

    Parameters
    ----------

    o : Optional[QQuickItemView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickItemViewPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItemViewPrivate *QQuickItemViewPrivate::get(QQuickItemView *o)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QQuickItemViewPrivate3getEP14QQuickItemView',
        CuteMixin._addressOf(o),
    )
    return QQuickItemViewPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickItemViewPrivate'

  #  Qt's QQuickItemViewPrivate is built on more than one class. The part of
  #  a C++ QQuickItemViewPrivate that belongs to a class after the first
  #  begins somewhere inside the object, and the ritual named for that class
  #  gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQuickItemViewTransitionChangeListener':
          'ritual_cast_QQuickItemViewPrivate_QQuickItemViewTransitionChangeListener',
      'QAnimationJobChangeListener':
          'ritual_cast_QQuickItemViewPrivate_QAnimationJobChangeListener',
  }

  #  A C++ QQuickItemViewPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickItemViewPrivate'

  #  The functions Qt calls itself that QQuickItemViewPrivate is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'applyInsertionChange': (
          'bool QQuickItemViewPrivate::applyInsertionChange(const '
          'QQmlChangeSet::Change &, ChangeResult *, QList<FxViewItem *> *, '
          'QList<MovedItem> *)',
      ),
  }

  #  The functions Qt calls itself that QQuickItemViewPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'clear': (
          ('_ZN21QQuickItemViewPrivate5clearEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'updateViewport': (
          ('_ZN21QQuickItemViewPrivate14updateViewportEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'releaseItem': (
          ('_ZN21QQuickItemViewPrivate11releaseItemEP10FxViewItemN17QQmlIns'
           'tanceModel12ReusableFlagE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQuick:FxViewItem'),
               ('int', 'enum', 'QtQmlModels:QQmlInstanceModel.ReusableFlag'),
           )),
      ),
      'itemDestroyed': (
          ('_ZN21QQuickItemViewPrivate13itemDestroyedEP10QQuickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'initializeComponentItem': (
          ('_ZNK21QQuickItemViewPrivate23initializeComponentItemEP10QQuickI'
           'tem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'updateSizeChangesBeforeVisiblePos': (
          ('_ZN21QQuickItemViewPrivate33updateSizeChangesBeforeVisiblePosEP'
           '10FxViewItemPNS_12ChangeResultE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:FxViewItem'),
               ('address', 'address',
                'QtQuick:QQuickItemViewPrivate.ChangeResult'),
           )),
      ),
      'getAttachedObject': (
          ('_ZNK21QQuickItemViewPrivate17getAttachedObjectEPK7QObject',
           ('address', 'address', 'QtQuick:QQuickItemViewAttached'),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'layoutOrientation': (
          ('_ZNK21QQuickItemViewPrivate17layoutOrientationEv',
           ('int', 'enum', 'QtCore:Qt.Orientation'),
           ()),
      ),
      'isContentFlowReversed': (
          ('_ZNK21QQuickItemViewPrivate21isContentFlowReversedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'positionAt': (
          ('_ZNK21QQuickItemViewPrivate10positionAtEi',
           ('double', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'endPositionAt': (
          ('_ZNK21QQuickItemViewPrivate13endPositionAtEi',
           ('double', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'originPosition': (
          ('_ZNK21QQuickItemViewPrivate14originPositionEv',
           ('double', 'number', ''),
           ()),
      ),
      'lastPosition': (
          ('_ZNK21QQuickItemViewPrivate12lastPositionEv',
           ('double', 'number', ''),
           ()),
      ),
      'headerSize': (
          ('_ZNK21QQuickItemViewPrivate10headerSizeEv',
           ('double', 'number', ''),
           ()),
      ),
      'footerSize': (
          ('_ZNK21QQuickItemViewPrivate10footerSizeEv',
           ('double', 'number', ''),
           ()),
      ),
      'showHeaderForIndex': (
          ('_ZNK21QQuickItemViewPrivate18showHeaderForIndexEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'showFooterForIndex': (
          ('_ZNK21QQuickItemViewPrivate18showFooterForIndexEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'updateHeader': (
          ('_ZN21QQuickItemViewPrivate12updateHeaderEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateFooter': (
          ('_ZN21QQuickItemViewPrivate12updateFooterEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'hasStickyHeader': (
          ('_ZNK21QQuickItemViewPrivate15hasStickyHeaderEv',
           ('bool', 'number', ''),
           ()),
      ),
      'hasStickyFooter': (
          ('_ZNK21QQuickItemViewPrivate15hasStickyFooterEv',
           ('bool', 'number', ''),
           ()),
      ),
      'createHighlight': (
          ('_ZN21QQuickItemViewPrivate15createHighlightEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'updateHighlight': (
          ('_ZN21QQuickItemViewPrivate15updateHighlightEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'resetHighlightPosition': (
          ('_ZN21QQuickItemViewPrivate22resetHighlightPositionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'movingFromHighlight': (
          ('_ZN21QQuickItemViewPrivate19movingFromHighlightEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setPosition': (
          ('_ZN21QQuickItemViewPrivate11setPositionEd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'fixupPosition': (
          ('_ZN21QQuickItemViewPrivate13fixupPositionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'addVisibleItems': (
          ('_ZN21QQuickItemViewPrivate15addVisibleItemsEddddb',
           ('bool', 'number', ''),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('bool', 'number', ''),
           )),
      ),
      'removeNonVisibleItems': (
          ('_ZN21QQuickItemViewPrivate21removeNonVisibleItemsEdd',
           ('bool', 'number', ''),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
      'visibleItemsChanged': (
          ('_ZN21QQuickItemViewPrivate19visibleItemsChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'newViewItem': (
          ('_ZN21QQuickItemViewPrivate11newViewItemEiP10QQuickItem',
           ('address', 'address', 'QtQuick:FxViewItem'),
           (
               ('int', 'number', ''),
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'repositionItemAt': (
          ('_ZN21QQuickItemViewPrivate16repositionItemAtEP10FxViewItemid',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:FxViewItem'),
               ('int', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
      'repositionPackageItemAt': (
          ('_ZN21QQuickItemViewPrivate23repositionPackageItemAtEP10QQuickIt'
           'emi',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('int', 'number', ''),
           )),
      ),
      'resetFirstItemPosition': (
          ('_ZN21QQuickItemViewPrivate22resetFirstItemPositionEd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'adjustFirstItem': (
          ('_ZN21QQuickItemViewPrivate15adjustFirstItemEddi',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'layoutVisibleItems': (
          ('_ZN21QQuickItemViewPrivate18layoutVisibleItemsEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'changedVisibleIndex': (
          ('_ZN21QQuickItemViewPrivate19changedVisibleIndexEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'needsRefillForAddedOrRemovedIndex': (
          ('_ZNK21QQuickItemViewPrivate33needsRefillForAddedOrRemovedIndexE'
           'i',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'translateAndTransitionItemsAfter': (
          ('_ZN21QQuickItemViewPrivate32translateAndTransitionItemsAfterEiR'
           'KNS_12ChangeResultES2_',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'value',
                'QtQuick:QQuickItemViewPrivate.ChangeResult'),
               ('address', 'value',
                'QtQuick:QQuickItemViewPrivate.ChangeResult'),
           )),
      ),
      'initializeViewItem': (
          ('_ZN21QQuickItemViewPrivate18initializeViewItemEP10FxViewItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:FxViewItem'),
           )),
      ),
      'initializeCurrentItem': (
          ('_ZN21QQuickItemViewPrivate21initializeCurrentItemEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateSectionCriteria': (
          ('_ZN21QQuickItemViewPrivate21updateSectionCriteriaEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateSections': (
          ('_ZN21QQuickItemViewPrivate14updateSectionsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickItemViewPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  model = Field()
  itemCount = Field()
  buffer = Field()
  bufferMode = Field()
  displayMarginBeginning = Field()
  displayMarginEnd = Field()
  layoutDirection = Field()
  verticalLayoutDirection = Field()
  visibleItems = Field()
  firstVisibleItemPosition = Field()
  visibleIndex = Field()
  currentIndex = Field()
  currentItem = Field()
  trackedItem = Field()
  unrequestedItems = Field()
  requestedIndex = Field()
  currentChanges = Field()
  bufferedChanges = Field()
  highlightComponent = Field()
  highlightRange = Field()
  highlightRangeStart = Field()
  highlightRangeEnd = Field()
  highlightMoveDuration = Field()
  headerComponent = Field()
  header = Field()
  footerComponent = Field()
  footer = Field()
  reusableFlag = Field()
  transitioner = Field()
  releasePendingTransition = Field()
  minExtent = Field()
  maxExtent = Field()
  ownModel = Field()
  wrap = Field()
  keyNavigationEnabled = Field()
  explicitKeyNavigationEnabled = Field()
  inLayout = Field()
  inViewportMoved = Field()
  forceLayout = Field()
  currentIndexCleared = Field()
  haveHighlightRange = Field()
  autoHighlight = Field()
  highlightRangeStartValid = Field()
  highlightRangeEndValid = Field()
  fillCacheBuffer = Field()
  inRequest = Field()
  runDelayedRemoveTransition = Field()
  delegateValidated = Field()
  isClearing = Field()
  explicitDelegate = Field()
  explicitDelegateModelAccess = Field()
  inRefill = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.GET
  def _getModel(self) -> Optional[QQmlInstanceModel]:
    """
    Reads Qt's data member 'QPointer<QQmlInstanceModel>
    QQuickItemViewPrivate::model'.
    """
    #  reads the data member QPointer<QQmlInstanceModel>
    #      QQuickItemViewPrivate::model
    address = self.uglySide.call('ritual_get_21QQuickItemViewPrivate5model')
    return QQmlInstanceModel._cuteAt(address)

  @itemCount.GET
  def _getItemCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewPrivate::itemCount'.
    """
    #  reads the data member int QQuickItemViewPrivate::itemCount
    return self.uglySide.call('ritual_get_21QQuickItemViewPrivate9itemCount')

  @buffer.GET
  def _getBuffer(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewPrivate::buffer'.
    """
    #  reads the data member int QQuickItemViewPrivate::buffer
    return self.uglySide.call('ritual_get_21QQuickItemViewPrivate6buffer')

  @bufferMode.GET
  def _getBufferMode(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewPrivate::bufferMode'.
    """
    #  reads the data member int QQuickItemViewPrivate::bufferMode
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate10bufferMode',
    )

  @displayMarginBeginning.GET
  def _getDisplayMarginBeginning(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickItemViewPrivate::displayMarginBeginning'.
    """
    #  reads the data member int
    #      QQuickItemViewPrivate::displayMarginBeginning
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate22displayMarginBeginning',
    )

  @displayMarginEnd.GET
  def _getDisplayMarginEnd(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewPrivate::displayMarginEnd'.
    """
    #  reads the data member int QQuickItemViewPrivate::displayMarginEnd
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate16displayMarginEnd',
    )

  @layoutDirection.GET
  def _getLayoutDirection(self) -> Qt.LayoutDirection:
    """
    Reads Qt's data member 'Qt::LayoutDirection
    QQuickItemViewPrivate::layoutDirection'.
    """
    #  reads the data member Qt::LayoutDirection
    #      QQuickItemViewPrivate::layoutDirection
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate15layoutDirection',
    ))

  @verticalLayoutDirection.GET
  def _getVerticalLayoutDirection(
      self,
  ) -> QQuickItemView.VerticalLayoutDirection:
    """
    Reads Qt's data member 'QQuickItemView::VerticalLayoutDirection
    QQuickItemViewPrivate::verticalLayoutDirection'.
    """
    #  reads the data member QQuickItemView::VerticalLayoutDirection
    #      QQuickItemViewPrivate::verticalLayoutDirection
    return QQuickItemView.VerticalLayoutDirection(self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate23verticalLayoutDirection',
    ))

  @visibleItems.GET
  def _getVisibleItems(self) -> QList[FxViewItem]:
    """
    Reads Qt's data member 'QList<FxViewItem *>
    QQuickItemViewPrivate::visibleItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<FxViewItem *>
    #      QQuickItemViewPrivate::visibleItems
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate12visibleItems',
    )
    from . import FxViewItem
    return QList[FxViewItem]._cuteInside(address, self)

  @firstVisibleItemPosition.GET
  def _getFirstVisibleItemPosition(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickItemViewPrivate::firstVisibleItemPosition'.
    """
    #  reads the data member qreal
    #      QQuickItemViewPrivate::firstVisibleItemPosition
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate24firstVisibleItemPosition',
    )

  @visibleIndex.GET
  def _getVisibleIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewPrivate::visibleIndex'.
    """
    #  reads the data member int QQuickItemViewPrivate::visibleIndex
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate12visibleIndex',
    )

  @currentIndex.GET
  def _getCurrentIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewPrivate::currentIndex'.
    """
    #  reads the data member int QQuickItemViewPrivate::currentIndex
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate12currentIndex',
    )

  @currentItem.GET
  def _getCurrentItem(self) -> Optional[FxViewItem]:
    """
    Reads Qt's data member 'FxViewItem * QQuickItemViewPrivate::currentItem'.
    """
    #  reads the data member FxViewItem * QQuickItemViewPrivate::currentItem
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate11currentItem',
    )
    from . import FxViewItem
    return FxViewItem._cuteAt(address)

  @trackedItem.GET
  def _getTrackedItem(self) -> Optional[FxViewItem]:
    """
    Reads Qt's data member 'FxViewItem * QQuickItemViewPrivate::trackedItem'.
    """
    #  reads the data member FxViewItem * QQuickItemViewPrivate::trackedItem
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate11trackedItem',
    )
    from . import FxViewItem
    return FxViewItem._cuteAt(address)

  @unrequestedItems.GET
  def _getUnrequestedItems(self) -> QHash[QQuickItem, int]:
    """
    Reads Qt's data member 'QHash<QQuickItem *, int>
    QQuickItemViewPrivate::unrequestedItems' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QQuickItem *, int>
    #      QQuickItemViewPrivate::unrequestedItems
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate16unrequestedItems',
    )
    from . import QQuickItem
    return QHash[QQuickItem, int]._cuteInside(address, self)

  @requestedIndex.GET
  def _getRequestedIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewPrivate::requestedIndex'.
    """
    #  reads the data member int QQuickItemViewPrivate::requestedIndex
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate14requestedIndex',
    )

  @currentChanges.GET
  def _getCurrentChanges(self) -> QQuickItemViewChangeSet:
    """
    Reads Qt's data member 'QQuickItemViewChangeSet
    QQuickItemViewPrivate::currentChanges' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickItemViewChangeSet
    #      QQuickItemViewPrivate::currentChanges
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate14currentChanges',
    )
    from . import QQuickItemViewChangeSet
    return QQuickItemViewChangeSet._cuteInside(address, self)

  @bufferedChanges.GET
  def _getBufferedChanges(self) -> QQuickItemViewChangeSet:
    """
    Reads Qt's data member 'QQuickItemViewChangeSet
    QQuickItemViewPrivate::bufferedChanges' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickItemViewChangeSet
    #      QQuickItemViewPrivate::bufferedChanges
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate15bufferedChanges',
    )
    from . import QQuickItemViewChangeSet
    return QQuickItemViewChangeSet._cuteInside(address, self)

  @highlightComponent.GET
  def _getHighlightComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuickItemViewPrivate::highlightComponent'.
    """
    #  reads the data member QQmlComponent *
    #      QQuickItemViewPrivate::highlightComponent
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate18highlightComponent',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @highlightRange.GET
  def _getHighlightRange(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewPrivate::highlightRange'.
    """
    #  reads the data member int QQuickItemViewPrivate::highlightRange
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate14highlightRange',
    )

  @highlightRangeStart.GET
  def _getHighlightRangeStart(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickItemViewPrivate::highlightRangeStart'.
    """
    #  reads the data member qreal QQuickItemViewPrivate::highlightRangeStart
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate19highlightRangeStart',
    )

  @highlightRangeEnd.GET
  def _getHighlightRangeEnd(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickItemViewPrivate::highlightRangeEnd'.
    """
    #  reads the data member qreal QQuickItemViewPrivate::highlightRangeEnd
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate17highlightRangeEnd',
    )

  @highlightMoveDuration.GET
  def _getHighlightMoveDuration(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickItemViewPrivate::highlightMoveDuration'.
    """
    #  reads the data member int QQuickItemViewPrivate::highlightMoveDuration
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate21highlightMoveDuration',
    )

  @headerComponent.GET
  def _getHeaderComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuickItemViewPrivate::headerComponent'.
    """
    #  reads the data member QQmlComponent *
    #      QQuickItemViewPrivate::headerComponent
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate15headerComponent',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @header.GET
  def _getHeader(self) -> Optional[FxViewItem]:
    """
    Reads Qt's data member 'FxViewItem * QQuickItemViewPrivate::header'.
    """
    #  reads the data member FxViewItem * QQuickItemViewPrivate::header
    address = self.uglySide.call('ritual_get_21QQuickItemViewPrivate6header')
    from . import FxViewItem
    return FxViewItem._cuteAt(address)

  @footerComponent.GET
  def _getFooterComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuickItemViewPrivate::footerComponent'.
    """
    #  reads the data member QQmlComponent *
    #      QQuickItemViewPrivate::footerComponent
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate15footerComponent',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @footer.GET
  def _getFooter(self) -> Optional[FxViewItem]:
    """
    Reads Qt's data member 'FxViewItem * QQuickItemViewPrivate::footer'.
    """
    #  reads the data member FxViewItem * QQuickItemViewPrivate::footer
    address = self.uglySide.call('ritual_get_21QQuickItemViewPrivate6footer')
    from . import FxViewItem
    return FxViewItem._cuteAt(address)

  @reusableFlag.GET
  def _getReusableFlag(self) -> QQmlInstanceModel.ReusableFlag:
    """
    Reads Qt's data member 'QQmlInstanceModel::ReusableFlag
    QQuickItemViewPrivate::reusableFlag'.
    """
    #  reads the data member QQmlInstanceModel::ReusableFlag
    #      QQuickItemViewPrivate::reusableFlag
    return QQmlInstanceModel.ReusableFlag(self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate12reusableFlag',
    ))

  @transitioner.GET
  def _getTransitioner(self) -> Optional[QQuickItemViewTransitioner]:
    """
    Reads Qt's data member 'QQuickItemViewTransitioner *
    QQuickItemViewPrivate::transitioner'.
    """
    #  reads the data member QQuickItemViewTransitioner *
    #      QQuickItemViewPrivate::transitioner
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate12transitioner',
    )
    from . import QQuickItemViewTransitioner
    return QQuickItemViewTransitioner._cuteAt(address)

  @releasePendingTransition.GET
  def _getReleasePendingTransition(self) -> QList[FxViewItem]:
    """
    Reads Qt's data member 'QList<FxViewItem *>
    QQuickItemViewPrivate::releasePendingTransition' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<FxViewItem *>
    #      QQuickItemViewPrivate::releasePendingTransition
    address = self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate24releasePendingTransition',
    )
    from . import FxViewItem
    return QList[FxViewItem]._cuteInside(address, self)

  @minExtent.GET
  def _getMinExtent(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickItemViewPrivate::minExtent'.
    """
    #  reads the data member qreal QQuickItemViewPrivate::minExtent
    return self.uglySide.call('ritual_get_21QQuickItemViewPrivate9minExtent')

  @maxExtent.GET
  def _getMaxExtent(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickItemViewPrivate::maxExtent'.
    """
    #  reads the data member qreal QQuickItemViewPrivate::maxExtent
    return self.uglySide.call('ritual_get_21QQuickItemViewPrivate9maxExtent')

  @ownModel.GET
  def _getOwnModel(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::ownModel'.
    """
    #  reads the data member bool QQuickItemViewPrivate::ownModel
    return self.uglySide.call('ritual_get_21QQuickItemViewPrivate8ownModel')

  @wrap.GET
  def _getWrap(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::wrap'.
    """
    #  reads the data member bool QQuickItemViewPrivate::wrap
    return self.uglySide.call('ritual_get_21QQuickItemViewPrivate4wrap')

  @keyNavigationEnabled.GET
  def _getKeyNavigationEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewPrivate::keyNavigationEnabled'.
    """
    #  reads the data member bool QQuickItemViewPrivate::keyNavigationEnabled
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate20keyNavigationEnabled',
    )

  @explicitKeyNavigationEnabled.GET
  def _getExplicitKeyNavigationEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewPrivate::explicitKeyNavigationEnabled'.
    """
    #  reads the data member bool
    #      QQuickItemViewPrivate::explicitKeyNavigationEnabled
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate28explicitKeyNavigationEnabled',
    )

  @inLayout.GET
  def _getInLayout(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::inLayout'.
    """
    #  reads the data member bool QQuickItemViewPrivate::inLayout
    return self.uglySide.call('ritual_get_21QQuickItemViewPrivate8inLayout')

  @inViewportMoved.GET
  def _getInViewportMoved(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::inViewportMoved'.
    """
    #  reads the data member bool QQuickItemViewPrivate::inViewportMoved
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate15inViewportMoved',
    )

  @forceLayout.GET
  def _getForceLayout(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::forceLayout'.
    """
    #  reads the data member bool QQuickItemViewPrivate::forceLayout
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate11forceLayout',
    )

  @currentIndexCleared.GET
  def _getCurrentIndexCleared(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::currentIndexCleared'.
    """
    #  reads the data member bool QQuickItemViewPrivate::currentIndexCleared
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate19currentIndexCleared',
    )

  @haveHighlightRange.GET
  def _getHaveHighlightRange(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::haveHighlightRange'.
    """
    #  reads the data member bool QQuickItemViewPrivate::haveHighlightRange
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate18haveHighlightRange',
    )

  @autoHighlight.GET
  def _getAutoHighlight(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::autoHighlight'.
    """
    #  reads the data member bool QQuickItemViewPrivate::autoHighlight
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate13autoHighlight',
    )

  @highlightRangeStartValid.GET
  def _getHighlightRangeStartValid(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewPrivate::highlightRangeStartValid'.
    """
    #  reads the data member bool
    #      QQuickItemViewPrivate::highlightRangeStartValid
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate24highlightRangeStartValid',
    )

  @highlightRangeEndValid.GET
  def _getHighlightRangeEndValid(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewPrivate::highlightRangeEndValid'.
    """
    #  reads the data member bool
    #      QQuickItemViewPrivate::highlightRangeEndValid
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate22highlightRangeEndValid',
    )

  @fillCacheBuffer.GET
  def _getFillCacheBuffer(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::fillCacheBuffer'.
    """
    #  reads the data member bool QQuickItemViewPrivate::fillCacheBuffer
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate15fillCacheBuffer',
    )

  @inRequest.GET
  def _getInRequest(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::inRequest'.
    """
    #  reads the data member bool QQuickItemViewPrivate::inRequest
    return self.uglySide.call('ritual_get_21QQuickItemViewPrivate9inRequest')

  @runDelayedRemoveTransition.GET
  def _getRunDelayedRemoveTransition(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewPrivate::runDelayedRemoveTransition'.
    """
    #  reads the data member bool
    #      QQuickItemViewPrivate::runDelayedRemoveTransition
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate26runDelayedRemoveTransition',
    )

  @delegateValidated.GET
  def _getDelegateValidated(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::delegateValidated'.
    """
    #  reads the data member bool QQuickItemViewPrivate::delegateValidated
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate17delegateValidated',
    )

  @isClearing.GET
  def _getIsClearing(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::isClearing'.
    """
    #  reads the data member bool QQuickItemViewPrivate::isClearing
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate10isClearing',
    )

  @explicitDelegate.GET
  def _getExplicitDelegate(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::explicitDelegate'.
    """
    #  reads the data member bool QQuickItemViewPrivate::explicitDelegate
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate16explicitDelegate',
    )

  @explicitDelegateModelAccess.GET
  def _getExplicitDelegateModelAccess(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewPrivate::explicitDelegateModelAccess'.
    """
    #  reads the data member bool
    #      QQuickItemViewPrivate::explicitDelegateModelAccess
    return self.uglySide.call(
        'ritual_get_21QQuickItemViewPrivate27explicitDelegateModelAccess',
    )

  @inRefill.GET
  def _getInRefill(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewPrivate::inRefill'.
    """
    #  reads the data member bool QQuickItemViewPrivate::inRefill
    return self.uglySide.call('ritual_get_21QQuickItemViewPrivate8inRefill')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewPrivate::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewprivate.html#isValid
    """
    #  bool QQuickItemViewPrivate::isValid() const
    return self.uglySide.call('ritual_ZNK21QQuickItemViewPrivate7isValidEv')

  def position(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewPrivate::position() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#position
    """
    #  qreal QQuickItemViewPrivate::position() const
    return self.uglySide.call('ritual_ZNK21QQuickItemViewPrivate8positionEv')

  def size(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewPrivate::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewprivate.html#size
    """
    #  qreal QQuickItemViewPrivate::size() const
    return self.uglySide.call('ritual_ZNK21QQuickItemViewPrivate4sizeEv')

  def startPosition(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewPrivate::startPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#startPosition
    """
    #  qreal QQuickItemViewPrivate::startPosition() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate13startPositionEv',
    )

  def endPosition(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewPrivate::endPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#endPosition
    """
    #  qreal QQuickItemViewPrivate::endPosition() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate11endPositionEv',
    )

  def contentStartOffset(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewPrivate::contentStartOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#contentStartOffset
    """
    #  qreal QQuickItemViewPrivate::contentStartOffset() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate18contentStartOffsetEv',
    )

  @overload()
  @overload(int)
  def findLastVisibleIndex(self, defaultValue: int = -1) -> int:
    """
    Calls Qt's 'int QQuickItemViewPrivate::findLastVisibleIndex(int
    defaultValue) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#findLastVisibleIndex

    Parameters
    ----------

    defaultValue : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QQuickItemViewPrivate::findLastVisibleIndex(int defaultValue)
    #      const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate20findLastVisibleIndexEi',
        defaultValue,
    )

  @overload(int)
  def visibleItem(self, modelIndex: int) -> Optional[FxViewItem]:
    """
    Calls Qt's 'FxViewItem *QQuickItemViewPrivate::visibleItem(int
    modelIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#visibleItem

    Parameters
    ----------

    modelIndex : int
      Passed on as it is.

    Returns
    -------

    Optional[FxViewItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  FxViewItem *QQuickItemViewPrivate::visibleItem(int modelIndex) const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate11visibleItemEi', modelIndex,
    )
    from . import FxViewItem
    return FxViewItem._cuteAt(address)

  def firstItemInView(self) -> Optional[FxViewItem]:
    """
    Calls Qt's 'FxViewItem *QQuickItemViewPrivate::firstItemInView() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#firstItemInView

    Returns
    -------

    Optional[FxViewItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  FxViewItem *QQuickItemViewPrivate::firstItemInView() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate15firstItemInViewEv',
    )
    from . import FxViewItem
    return FxViewItem._cuteAt(address)

  def findLastIndexInView(self) -> int:
    """
    Calls Qt's 'int QQuickItemViewPrivate::findLastIndexInView() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#findLastIndexInView
    """
    #  int QQuickItemViewPrivate::findLastIndexInView() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate19findLastIndexInViewEv',
    )

  @overload(int)
  def mapFromModel(self, modelIndex: int) -> int:
    """
    Calls Qt's 'int QQuickItemViewPrivate::mapFromModel(int modelIndex)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#mapFromModel

    Parameters
    ----------

    modelIndex : int
      Passed on as it is.
    """
    #  int QQuickItemViewPrivate::mapFromModel(int modelIndex) const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate12mapFromModelEi', modelIndex,
    )

  @overload(QQmlComponent, float)
  @overload(NoneType, float)
  @overload(QQmlComponent, float, bool)
  @overload(NoneType, float, bool)
  def createComponentItem(
      self,
      component: Optional[QQmlComponent],
      zValue: float,
      createDefault: bool = False,
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuickItemViewPrivate::createComponentItem(QQmlComponent *component,
    qreal zValue, bool createDefault) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#createComponentItem

    Parameters
    ----------

    component : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    zValue : float
      Passed on as it is.

    createDefault : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickItemViewPrivate::createComponentItem(QQmlComponent
    #      *component, qreal zValue, bool createDefault) const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate19createComponentItemEP13QQmlComp'
        'onentdb',
        self._addressOf(component), zValue, createDefault,
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @overload(QQuickFlickablePrivate.AxisData, bool)
  def minExtentForAxis(
      self,
      axisData: QQuickFlickablePrivate.AxisData,
      forXAxis: bool,
  ) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewPrivate::minExtentForAxis(const AxisData
    &axisData, bool forXAxis) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#minExtentForAxis

    Parameters
    ----------

    axisData : QQuickFlickablePrivate.AxisData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    forXAxis : bool
      Passed on as it is.
    """
    #  qreal QQuickItemViewPrivate::minExtentForAxis(const AxisData
    #      &axisData, bool forXAxis) const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate16minExtentForAxisERKN22QQuickFli'
        'ckablePrivate8AxisDataEb',
        self._addressOf(axisData), forXAxis,
    )

  @overload(QQuickFlickablePrivate.AxisData, bool)
  def maxExtentForAxis(
      self,
      axisData: QQuickFlickablePrivate.AxisData,
      forXAxis: bool,
  ) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewPrivate::maxExtentForAxis(const AxisData
    &axisData, bool forXAxis) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#maxExtentForAxis

    Parameters
    ----------

    axisData : QQuickFlickablePrivate.AxisData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    forXAxis : bool
      Passed on as it is.
    """
    #  qreal QQuickItemViewPrivate::maxExtentForAxis(const AxisData
    #      &axisData, bool forXAxis) const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate16maxExtentForAxisERKN22QQuickFli'
        'ckablePrivate8AxisDataEb',
        self._addressOf(axisData), forXAxis,
    )

  def calculatedMinExtent(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewPrivate::calculatedMinExtent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#calculatedMinExtent
    """
    #  qreal QQuickItemViewPrivate::calculatedMinExtent() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate19calculatedMinExtentEv',
    )

  def calculatedMaxExtent(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewPrivate::calculatedMaxExtent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#calculatedMaxExtent
    """
    #  qreal QQuickItemViewPrivate::calculatedMaxExtent() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate19calculatedMaxExtentEv',
    )

  @overload(QQmlChangeSet.MoveKey, QList[QQmlChangeSet.Change])
  def findMoveKeyIndex(
      self,
      key: QQmlChangeSet.MoveKey,
      changes: QList[QQmlChangeSet.Change],
  ) -> int:
    """
    Calls Qt's 'int
    QQuickItemViewPrivate::findMoveKeyIndex(QQmlChangeSet::MoveKey key, const
    QList<QQmlChangeSet::Change> &changes) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#findMoveKeyIndex

    Parameters
    ----------

    key : QQmlChangeSet.MoveKey
      Passed on as a value: Qt reads the C++ QQmlChangeSet::MoveKey, which
      stays Python's own.

    changes : QList[QQmlChangeSet.Change]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  int QQuickItemViewPrivate::findMoveKeyIndex(QQmlChangeSet::MoveKey
    #      key, const QList<QQmlChangeSet::Change> &changes) const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate16findMoveKeyIndexEN13QQmlChangeS'
        'et7MoveKeyERK5QListINS0_6ChangeEE',
        self._valueOf(key), self._valueOf(changes),
    )

  def hasPendingChanges(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewPrivate::hasPendingChanges() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#hasPendingChanges
    """
    #  bool QQuickItemViewPrivate::hasPendingChanges() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate17hasPendingChangesEv',
    )

  @overload(QObject)
  @overload(NoneType)
  def getAttachedObject(
      self,
      object: Optional[QObject],
  ) -> Optional[QQuickItemViewAttached]:
    """
    Calls Qt's 'QQuickItemViewAttached
    *QQuickItemViewPrivate::getAttachedObject(const QObject *a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#getAttachedObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickItemViewAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItemViewAttached *QQuickItemViewPrivate::getAttachedObject(const
    #      QObject *a0) const
    ritual = (
        'ritual_ZNK21QQuickItemViewPrivate17getAttachedObjectEPK7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QQuickItemViewPrivate17getAttachedObjectEPK7QObj'
          'ect')
    address = self.uglySide.call(ritual, self._addressOf(object, 'QObject'))
    from . import QQuickItemViewAttached
    return QQuickItemViewAttached._cuteAt(address)

  @abstract
  def layoutOrientation(self) -> Qt.Orientation:
    """
    Qt's 'Qt::Orientation QQuickItemViewPrivate::layoutOrientation() const',
    an abstract method: a class built on QQuickItemViewPrivate writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#layoutOrientation

    Returns
    -------

    Qt.Orientation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.Orientation(number)'
      gives.
    """

  @abstract
  def isContentFlowReversed(self) -> bool:
    """
    Qt's 'bool QQuickItemViewPrivate::isContentFlowReversed() const', an
    abstract method: a class built on QQuickItemViewPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#isContentFlowReversed
    """

  @overload(int)
  @abstract
  def positionAt(self, index: int) -> float:
    """
    Qt's 'qreal QQuickItemViewPrivate::positionAt(int index) const', an
    abstract method: a class built on QQuickItemViewPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#positionAt

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def endPositionAt(self, index: int) -> float:
    """
    Qt's 'qreal QQuickItemViewPrivate::endPositionAt(int index) const', an
    abstract method: a class built on QQuickItemViewPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#endPositionAt

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

  @abstract
  def originPosition(self) -> float:
    """
    Qt's 'qreal QQuickItemViewPrivate::originPosition() const', an abstract
    method: a class built on QQuickItemViewPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#originPosition
    """

  @abstract
  def lastPosition(self) -> float:
    """
    Qt's 'qreal QQuickItemViewPrivate::lastPosition() const', an abstract
    method: a class built on QQuickItemViewPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#lastPosition
    """

  @abstract
  def headerSize(self) -> float:
    """
    Qt's 'qreal QQuickItemViewPrivate::headerSize() const', an abstract
    method: a class built on QQuickItemViewPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#headerSize
    """

  @abstract
  def footerSize(self) -> float:
    """
    Qt's 'qreal QQuickItemViewPrivate::footerSize() const', an abstract
    method: a class built on QQuickItemViewPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#footerSize
    """

  @overload(int)
  @abstract
  def showHeaderForIndex(self, index: int) -> bool:
    """
    Qt's 'bool QQuickItemViewPrivate::showHeaderForIndex(int index) const',
    an abstract method: a class built on QQuickItemViewPrivate writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#showHeaderForIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def showFooterForIndex(self, index: int) -> bool:
    """
    Qt's 'bool QQuickItemViewPrivate::showFooterForIndex(int index) const',
    an abstract method: a class built on QQuickItemViewPrivate writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#showFooterForIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """

  def hasStickyHeader(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewPrivate::hasStickyHeader() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#hasStickyHeader
    """
    #  bool QQuickItemViewPrivate::hasStickyHeader() const
    ritual = 'ritual_ZNK21QQuickItemViewPrivate15hasStickyHeaderEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QQuickItemViewPrivate15hasStickyHeaderEv'
    return self.uglySide.call(ritual)

  def hasStickyFooter(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewPrivate::hasStickyFooter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#hasStickyFooter
    """
    #  bool QQuickItemViewPrivate::hasStickyFooter() const
    ritual = 'ritual_ZNK21QQuickItemViewPrivate15hasStickyFooterEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QQuickItemViewPrivate15hasStickyFooterEv'
    return self.uglySide.call(ritual)

  @overload(int)
  def needsRefillForAddedOrRemovedIndex(self, modelIndex: int) -> bool:
    """
    Calls Qt's 'bool
    QQuickItemViewPrivate::needsRefillForAddedOrRemovedIndex(int a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html

    Parameters
    ----------

    modelIndex : int
      Passed on as it is.
    """
    #  bool QQuickItemViewPrivate::needsRefillForAddedOrRemovedIndex(int a0)
    #      const
    ritual = (
        'ritual_ZNK21QQuickItemViewPrivate33needsRefillForAddedOrRemovedInd'
        'exEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QQuickItemViewPrivate33needsRefillForAddedOrRemo'
          'vedIndexEi')
    return self.uglySide.call(ritual, modelIndex)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @itemCount.SET
  def _setItemCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewPrivate::itemCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('itemCount', value, int)
    #  writes the data member int QQuickItemViewPrivate::itemCount
    self.uglySide.call('ritual_set_21QQuickItemViewPrivate9itemCount', value)

  @buffer.SET
  def _setBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewPrivate::buffer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('buffer', value, int)
    #  writes the data member int QQuickItemViewPrivate::buffer
    self.uglySide.call('ritual_set_21QQuickItemViewPrivate6buffer', value)

  @bufferMode.SET
  def _setBufferMode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewPrivate::bufferMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bufferMode', value, int)
    #  writes the data member int QQuickItemViewPrivate::bufferMode
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate10bufferMode', value,
    )

  @displayMarginBeginning.SET
  def _setDisplayMarginBeginning(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickItemViewPrivate::displayMarginBeginning'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('displayMarginBeginning', value, int)
    #  writes the data member int
    #      QQuickItemViewPrivate::displayMarginBeginning
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate22displayMarginBeginning', value,
    )

  @displayMarginEnd.SET
  def _setDisplayMarginEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewPrivate::displayMarginEnd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('displayMarginEnd', value, int)
    #  writes the data member int QQuickItemViewPrivate::displayMarginEnd
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate16displayMarginEnd', value,
    )

  @layoutDirection.SET
  def _setLayoutDirection(self, value: Qt.LayoutDirection) -> None:
    """
    Writes Qt's data member 'Qt::LayoutDirection
    QQuickItemViewPrivate::layoutDirection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.LayoutDirection):
      raise TypeException('layoutDirection', value, Qt.LayoutDirection)
    #  writes the data member Qt::LayoutDirection
    #      QQuickItemViewPrivate::layoutDirection
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate15layoutDirection', value.value,
    )

  @verticalLayoutDirection.SET
  def _setVerticalLayoutDirection(
      self,
      value: QQuickItemView.VerticalLayoutDirection,
  ) -> None:
    """
    Writes Qt's data member 'QQuickItemView::VerticalLayoutDirection
    QQuickItemViewPrivate::verticalLayoutDirection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickItemView.VerticalLayoutDirection):
      raise TypeException(
          'verticalLayoutDirection', value, QQuickItemView.VerticalLayoutDirection)
    #  writes the data member QQuickItemView::VerticalLayoutDirection
    #      QQuickItemViewPrivate::verticalLayoutDirection
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate23verticalLayoutDirection',
        value.value,
    )

  @visibleItems.SET
  def _setVisibleItems(self, value: QList[FxViewItem]) -> None:
    """
    Writes Qt's data member 'QList<FxViewItem *>
    QQuickItemViewPrivate::visibleItems'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import FxViewItem
    if isinstance(value, (list, tuple)):
      value = QList[FxViewItem](value)
    if not isinstance(value, QList[FxViewItem]):
      raise TypeException('visibleItems', value, QList[FxViewItem])
    #  writes the data member QList<FxViewItem *>
    #      QQuickItemViewPrivate::visibleItems
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate12visibleItems',
        self._valueOf(value),
    )

  @firstVisibleItemPosition.SET
  def _setFirstVisibleItemPosition(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickItemViewPrivate::firstVisibleItemPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('firstVisibleItemPosition', value, int, float)
    #  writes the data member qreal
    #      QQuickItemViewPrivate::firstVisibleItemPosition
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate24firstVisibleItemPosition',
        value,
    )

  @visibleIndex.SET
  def _setVisibleIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewPrivate::visibleIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('visibleIndex', value, int)
    #  writes the data member int QQuickItemViewPrivate::visibleIndex
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate12visibleIndex', value,
    )

  @currentIndex.SET
  def _setCurrentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewPrivate::currentIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentIndex', value, int)
    #  writes the data member int QQuickItemViewPrivate::currentIndex
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate12currentIndex', value,
    )

  @currentItem.SET
  def _setCurrentItem(self, value: FxViewItem) -> None:
    """
    Writes Qt's data member 'FxViewItem *
    QQuickItemViewPrivate::currentItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import FxViewItem
    if not isinstance(value, (FxViewItem, NoneType)):
      raise TypeException('currentItem', value, FxViewItem, NoneType)
    #  writes the data member FxViewItem * QQuickItemViewPrivate::currentItem
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate11currentItem',
        self._addressOf(value),
    )

  @trackedItem.SET
  def _setTrackedItem(self, value: FxViewItem) -> None:
    """
    Writes Qt's data member 'FxViewItem *
    QQuickItemViewPrivate::trackedItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import FxViewItem
    if not isinstance(value, (FxViewItem, NoneType)):
      raise TypeException('trackedItem', value, FxViewItem, NoneType)
    #  writes the data member FxViewItem * QQuickItemViewPrivate::trackedItem
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate11trackedItem',
        self._addressOf(value),
    )

  @unrequestedItems.SET
  def _setUnrequestedItems(self, value: QHash[QQuickItem, int]) -> None:
    """
    Writes Qt's data member 'QHash<QQuickItem *, int>
    QQuickItemViewPrivate::unrequestedItems'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if isinstance(value, (list, tuple)):
      value = QHash[QQuickItem, int](value)
    if not isinstance(value, QHash[QQuickItem, int]):
      raise TypeException('unrequestedItems', value, QHash[QQuickItem, int])
    #  writes the data member QHash<QQuickItem *, int>
    #      QQuickItemViewPrivate::unrequestedItems
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate16unrequestedItems',
        self._valueOf(value),
    )

  @requestedIndex.SET
  def _setRequestedIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewPrivate::requestedIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('requestedIndex', value, int)
    #  writes the data member int QQuickItemViewPrivate::requestedIndex
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate14requestedIndex', value,
    )

  @currentChanges.SET
  def _setCurrentChanges(self, value: QQuickItemViewChangeSet) -> None:
    """
    Writes Qt's data member 'QQuickItemViewChangeSet
    QQuickItemViewPrivate::currentChanges'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItemViewChangeSet
    if not isinstance(value, QQuickItemViewChangeSet):
      raise TypeException('currentChanges', value, QQuickItemViewChangeSet)
    #  writes the data member QQuickItemViewChangeSet
    #      QQuickItemViewPrivate::currentChanges
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate14currentChanges',
        self._valueOf(value),
    )

  @bufferedChanges.SET
  def _setBufferedChanges(self, value: QQuickItemViewChangeSet) -> None:
    """
    Writes Qt's data member 'QQuickItemViewChangeSet
    QQuickItemViewPrivate::bufferedChanges'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItemViewChangeSet
    if not isinstance(value, QQuickItemViewChangeSet):
      raise TypeException('bufferedChanges', value, QQuickItemViewChangeSet)
    #  writes the data member QQuickItemViewChangeSet
    #      QQuickItemViewPrivate::bufferedChanges
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate15bufferedChanges',
        self._valueOf(value),
    )

  @highlightComponent.SET
  def _setHighlightComponent(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuickItemViewPrivate::highlightComponent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException(
          'highlightComponent', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuickItemViewPrivate::highlightComponent
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate18highlightComponent',
        self._addressOf(value),
    )

  @highlightRange.SET
  def _setHighlightRange(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewPrivate::highlightRange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('highlightRange', value, int)
    #  writes the data member int QQuickItemViewPrivate::highlightRange
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate14highlightRange', value,
    )

  @highlightRangeStart.SET
  def _setHighlightRangeStart(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickItemViewPrivate::highlightRangeStart'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('highlightRangeStart', value, int, float)
    #  writes the data member qreal
    #      QQuickItemViewPrivate::highlightRangeStart
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate19highlightRangeStart', value,
    )

  @highlightRangeEnd.SET
  def _setHighlightRangeEnd(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickItemViewPrivate::highlightRangeEnd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('highlightRangeEnd', value, int, float)
    #  writes the data member qreal QQuickItemViewPrivate::highlightRangeEnd
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate17highlightRangeEnd', value,
    )

  @highlightMoveDuration.SET
  def _setHighlightMoveDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickItemViewPrivate::highlightMoveDuration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('highlightMoveDuration', value, int)
    #  writes the data member int
    #      QQuickItemViewPrivate::highlightMoveDuration
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate21highlightMoveDuration', value,
    )

  @headerComponent.SET
  def _setHeaderComponent(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuickItemViewPrivate::headerComponent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('headerComponent', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuickItemViewPrivate::headerComponent
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate15headerComponent',
        self._addressOf(value),
    )

  @header.SET
  def _setHeader(self, value: FxViewItem) -> None:
    """
    Writes Qt's data member 'FxViewItem * QQuickItemViewPrivate::header'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import FxViewItem
    if not isinstance(value, (FxViewItem, NoneType)):
      raise TypeException('header', value, FxViewItem, NoneType)
    #  writes the data member FxViewItem * QQuickItemViewPrivate::header
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate6header', self._addressOf(value),
    )

  @footerComponent.SET
  def _setFooterComponent(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuickItemViewPrivate::footerComponent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('footerComponent', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuickItemViewPrivate::footerComponent
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate15footerComponent',
        self._addressOf(value),
    )

  @footer.SET
  def _setFooter(self, value: FxViewItem) -> None:
    """
    Writes Qt's data member 'FxViewItem * QQuickItemViewPrivate::footer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import FxViewItem
    if not isinstance(value, (FxViewItem, NoneType)):
      raise TypeException('footer', value, FxViewItem, NoneType)
    #  writes the data member FxViewItem * QQuickItemViewPrivate::footer
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate6footer', self._addressOf(value),
    )

  @reusableFlag.SET
  def _setReusableFlag(self, value: QQmlInstanceModel.ReusableFlag) -> None:
    """
    Writes Qt's data member 'QQmlInstanceModel::ReusableFlag
    QQuickItemViewPrivate::reusableFlag'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlInstanceModel.ReusableFlag):
      raise TypeException(
          'reusableFlag', value, QQmlInstanceModel.ReusableFlag)
    #  writes the data member QQmlInstanceModel::ReusableFlag
    #      QQuickItemViewPrivate::reusableFlag
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate12reusableFlag', value.value,
    )

  @transitioner.SET
  def _setTransitioner(self, value: QQuickItemViewTransitioner) -> None:
    """
    Writes Qt's data member 'QQuickItemViewTransitioner *
    QQuickItemViewPrivate::transitioner'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItemViewTransitioner
    if not isinstance(value, (QQuickItemViewTransitioner, NoneType)):
      raise TypeException(
          'transitioner', value, QQuickItemViewTransitioner, NoneType)
    #  writes the data member QQuickItemViewTransitioner *
    #      QQuickItemViewPrivate::transitioner
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate12transitioner',
        self._addressOf(value),
    )

  @releasePendingTransition.SET
  def _setReleasePendingTransition(self, value: QList[FxViewItem]) -> None:
    """
    Writes Qt's data member 'QList<FxViewItem *>
    QQuickItemViewPrivate::releasePendingTransition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import FxViewItem
    if isinstance(value, (list, tuple)):
      value = QList[FxViewItem](value)
    if not isinstance(value, QList[FxViewItem]):
      raise TypeException(
          'releasePendingTransition', value, QList[FxViewItem])
    #  writes the data member QList<FxViewItem *>
    #      QQuickItemViewPrivate::releasePendingTransition
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate24releasePendingTransition',
        self._valueOf(value),
    )

  @minExtent.SET
  def _setMinExtent(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickItemViewPrivate::minExtent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minExtent', value, int, float)
    #  writes the data member qreal QQuickItemViewPrivate::minExtent
    self.uglySide.call('ritual_set_21QQuickItemViewPrivate9minExtent', value)

  @maxExtent.SET
  def _setMaxExtent(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickItemViewPrivate::maxExtent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maxExtent', value, int, float)
    #  writes the data member qreal QQuickItemViewPrivate::maxExtent
    self.uglySide.call('ritual_set_21QQuickItemViewPrivate9maxExtent', value)

  @ownModel.SET
  def _setOwnModel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::ownModel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownModel', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::ownModel
    self.uglySide.call('ritual_set_21QQuickItemViewPrivate8ownModel', value)

  @wrap.SET
  def _setWrap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::wrap'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wrap', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::wrap
    self.uglySide.call('ritual_set_21QQuickItemViewPrivate4wrap', value)

  @keyNavigationEnabled.SET
  def _setKeyNavigationEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewPrivate::keyNavigationEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('keyNavigationEnabled', value, bool)
    #  writes the data member bool
    #      QQuickItemViewPrivate::keyNavigationEnabled
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate20keyNavigationEnabled', value,
    )

  @explicitKeyNavigationEnabled.SET
  def _setExplicitKeyNavigationEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewPrivate::explicitKeyNavigationEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitKeyNavigationEnabled', value, bool)
    #  writes the data member bool
    #      QQuickItemViewPrivate::explicitKeyNavigationEnabled
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate28explicitKeyNavigationEnabled',
        value,
    )

  @inLayout.SET
  def _setInLayout(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::inLayout'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inLayout', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::inLayout
    self.uglySide.call('ritual_set_21QQuickItemViewPrivate8inLayout', value)

  @inViewportMoved.SET
  def _setInViewportMoved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::inViewportMoved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inViewportMoved', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::inViewportMoved
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate15inViewportMoved', value,
    )

  @forceLayout.SET
  def _setForceLayout(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::forceLayout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('forceLayout', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::forceLayout
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate11forceLayout', value,
    )

  @currentIndexCleared.SET
  def _setCurrentIndexCleared(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewPrivate::currentIndexCleared'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('currentIndexCleared', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::currentIndexCleared
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate19currentIndexCleared', value,
    )

  @haveHighlightRange.SET
  def _setHaveHighlightRange(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::haveHighlightRange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('haveHighlightRange', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::haveHighlightRange
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate18haveHighlightRange', value,
    )

  @autoHighlight.SET
  def _setAutoHighlight(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::autoHighlight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoHighlight', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::autoHighlight
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate13autoHighlight', value,
    )

  @highlightRangeStartValid.SET
  def _setHighlightRangeStartValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewPrivate::highlightRangeStartValid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('highlightRangeStartValid', value, bool)
    #  writes the data member bool
    #      QQuickItemViewPrivate::highlightRangeStartValid
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate24highlightRangeStartValid',
        value,
    )

  @highlightRangeEndValid.SET
  def _setHighlightRangeEndValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewPrivate::highlightRangeEndValid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('highlightRangeEndValid', value, bool)
    #  writes the data member bool
    #      QQuickItemViewPrivate::highlightRangeEndValid
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate22highlightRangeEndValid', value,
    )

  @fillCacheBuffer.SET
  def _setFillCacheBuffer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::fillCacheBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fillCacheBuffer', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::fillCacheBuffer
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate15fillCacheBuffer', value,
    )

  @inRequest.SET
  def _setInRequest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::inRequest'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inRequest', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::inRequest
    self.uglySide.call('ritual_set_21QQuickItemViewPrivate9inRequest', value)

  @runDelayedRemoveTransition.SET
  def _setRunDelayedRemoveTransition(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewPrivate::runDelayedRemoveTransition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('runDelayedRemoveTransition', value, bool)
    #  writes the data member bool
    #      QQuickItemViewPrivate::runDelayedRemoveTransition
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate26runDelayedRemoveTransition',
        value,
    )

  @delegateValidated.SET
  def _setDelegateValidated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::delegateValidated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('delegateValidated', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::delegateValidated
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate17delegateValidated', value,
    )

  @isClearing.SET
  def _setIsClearing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::isClearing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isClearing', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::isClearing
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate10isClearing', value,
    )

  @explicitDelegate.SET
  def _setExplicitDelegate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::explicitDelegate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitDelegate', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::explicitDelegate
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate16explicitDelegate', value,
    )

  @explicitDelegateModelAccess.SET
  def _setExplicitDelegateModelAccess(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewPrivate::explicitDelegateModelAccess'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitDelegateModelAccess', value, bool)
    #  writes the data member bool
    #      QQuickItemViewPrivate::explicitDelegateModelAccess
    self.uglySide.call(
        'ritual_set_21QQuickItemViewPrivate27explicitDelegateModelAccess',
        value,
    )

  @inRefill.SET
  def _setInRefill(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewPrivate::inRefill'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inRefill', value, bool)
    #  writes the data member bool QQuickItemViewPrivate::inRefill
    self.uglySide.call('ritual_set_21QQuickItemViewPrivate8inRefill', value)

  @overload(float)
  @abstract
  def setPosition(self, pos: float) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::setPosition(qreal pos)', an abstract
    method: a class built on QQuickItemViewPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#setPosition

    Parameters
    ----------

    pos : float
      Passed on as it is.
    """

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
    Qt's 'QQuickItemViewPrivate::QQuickItemViewPrivate()': leans on
    'non-virtual thunk to QQuickItemViewPrivate::viewItemTransitionFinished(
    QQuickItemViewTransitionableItem*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.__init__' has no cute function yet. Qt's "
        "'QQuickItemViewPrivate::QQuickItemViewPrivate()': leans on "
        "'non-virtual thunk to "
        "QQuickItemViewPrivate::viewItemTransitionFinished(QQuickItemViewTra"
        "nsitionableItem*)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  def q_func(self) -> Optional[QQuickItemView]:
    """
    Calls Qt's 'QQuickItemView *QQuickItemViewPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewprivate.html#q_func

    Returns
    -------

    Optional[QQuickItemView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItemView *QQuickItemViewPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QQuickItemViewPrivate6q_funcEv')
    return QQuickItemView._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewprivate.html#init
    """
    #  void QQuickItemViewPrivate::init()
    ritual = 'ritual_ZN21QQuickItemViewPrivate4initEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickItemViewPrivate4initEv'
    self.uglySide.call(ritual)

  @overload()
  @overload(bool)
  def clear(self, onDestruction: bool = False) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::clear(bool onDestruction)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewprivate.html#clear

    Parameters
    ----------

    onDestruction : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickItemViewPrivate::clear(bool onDestruction)
    ritual = 'ritual_ZN21QQuickItemViewPrivate5clearEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickItemViewPrivate5clearEb'
    self.uglySide.call(ritual, onDestruction)

  def updateViewport(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::updateViewport()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#updateViewport
    """
    #  void QQuickItemViewPrivate::updateViewport()
    ritual = 'ritual_ZN21QQuickItemViewPrivate14updateViewportEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickItemViewPrivate14updateViewportEv'
    self.uglySide.call(ritual)

  @overload(QAbstractAnimationJob)
  @overload(NoneType)
  def animationFinished(self, a0: Optional[QAbstractAnimationJob]) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewPrivate::animationFinished(QAbstractAnimationJob *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#animationFinished

    Parameters
    ----------

    a0 : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewPrivate::animationFinished(QAbstractAnimationJob
    #      *a0)
    ritual = (
        'ritual_ZN21QQuickItemViewPrivate17animationFinishedEP21QAbstractAn'
        'imationJob')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickItemViewPrivate17animationFinishedEP21QAbst'
          'ractAnimationJob')
    self.uglySide.call(ritual, self._addressOf(a0, 'QAbstractAnimationJob'))

  def mirrorChange(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::mirrorChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#mirrorChange
    """
    #  void QQuickItemViewPrivate::mirrorChange()
    self.uglySide.call('ritual_ZN21QQuickItemViewPrivate12mirrorChangeEv')

  @overload(int)
  @overload(int, QQmlIncubator.IncubationMode)
  def createItem(
      self,
      modelIndex: int,
      incubationMode: QQmlIncubator.IncubationMode = (
          QQmlIncubator.IncubationMode.AsynchronousIfNested),
  ) -> Optional[FxViewItem]:
    """
    Calls Qt's 'FxViewItem *QQuickItemViewPrivate::createItem(int modelIndex,
    QQmlIncubator::IncubationMode incubationMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#createItem

    Parameters
    ----------

    modelIndex : int
      Passed on as it is.

    incubationMode : QQmlIncubator.IncubationMode
      Passed on as its number. May be left out, as in Qt: it is then
      QQmlIncubator.IncubationMode.AsynchronousIfNested.

    Returns
    -------

    Optional[FxViewItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  FxViewItem *QQuickItemViewPrivate::createItem(int modelIndex,
    #      QQmlIncubator::IncubationMode incubationMode)
    address = self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate10createItemEiN13QQmlIncubator14In'
        'cubationModeE',
        modelIndex, incubationMode.value,
    )
    from . import FxViewItem
    return FxViewItem._cuteAt(address)

  @overload(QQmlInstanceModel.ReusableFlag)
  def releaseCurrentItem(
      self,
      reusableFlag: QQmlInstanceModel.ReusableFlag,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickItemViewPrivate::releaseCurrentItem(QQmlInstanceModel::ReusableFlag
    reusableFlag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#releaseCurrentItem

    Parameters
    ----------

    reusableFlag : QQmlInstanceModel.ReusableFlag
      Passed on as its number.
    """
    #  bool QQuickItemViewPrivate::releaseCurrentItem(QQmlInstanceModel::
    #      ReusableFlag reusableFlag)
    return self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate18releaseCurrentItemEN17QQmlInstan'
        'ceModel12ReusableFlagE',
        reusableFlag.value,
    )

  @overload(FxViewItem, QQmlInstanceModel.ReusableFlag)
  @overload(NoneType, QQmlInstanceModel.ReusableFlag)
  def releaseItem(
      self,
      item: Optional[FxViewItem],
      reusableFlag: QQmlInstanceModel.ReusableFlag,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewPrivate::releaseItem(FxViewItem *item,
    QQmlInstanceModel::ReusableFlag reusableFlag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#releaseItem

    Parameters
    ----------

    item : Optional[FxViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    reusableFlag : QQmlInstanceModel.ReusableFlag
      Passed on as its number.
    """
    #  bool QQuickItemViewPrivate::releaseItem(FxViewItem *item,
    #      QQmlInstanceModel::ReusableFlag reusableFlag)
    ritual = (
        'ritual_ZN21QQuickItemViewPrivate11releaseItemEP10FxViewItemN17QQml'
        'InstanceModel12ReusableFlagE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickItemViewPrivate11releaseItemEP10FxViewItemN'
          '17QQmlInstanceModel12ReusableFlagE')
    return self.uglySide.call(
        ritual, self._addressOf(item), reusableFlag.value,
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::itemDestroyed(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewPrivate::itemDestroyed(QQuickItem *item)
    ritual = 'ritual_ZN21QQuickItemViewPrivate13itemDestroyedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickItemViewPrivate13itemDestroyedEP10QQuickIte'
          'm')
    self.uglySide.call(ritual, self._addressOf(item))

  def createHighlightItem(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickItemViewPrivate::createHighlightItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#createHighlightItem

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickItemViewPrivate::createHighlightItem()
    address = self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate19createHighlightItemEv',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @overload(QQuickItem)
  @overload(NoneType)
  def initializeComponentItem(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewPrivate::initializeComponentItem(QQuickItem *a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#initializeComponentItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewPrivate::initializeComponentItem(QQuickItem *a0)
    #      const
    ritual = (
        'ritual_ZNK21QQuickItemViewPrivate23initializeComponentItemEP10QQui'
        'ckItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QQuickItemViewPrivate23initializeComponentItemEP'
          '10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  def updateTrackedItem(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::updateTrackedItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#updateTrackedItem
    """
    #  void QQuickItemViewPrivate::updateTrackedItem()
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate17updateTrackedItemEv',
    )

  def updateUnrequestedIndexes(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::updateUnrequestedIndexes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html
    """
    #  void QQuickItemViewPrivate::updateUnrequestedIndexes()
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate24updateUnrequestedIndexesEv',
    )

  def updateUnrequestedPositions(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::updateUnrequestedPositions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html
    """
    #  void QQuickItemViewPrivate::updateUnrequestedPositions()
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate26updateUnrequestedPositionsEv',
    )

  def updateVisibleIndex(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::updateVisibleIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#updateVisibleIndex
    """
    #  void QQuickItemViewPrivate::updateVisibleIndex()
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate18updateVisibleIndexEv',
    )

  def applyDelegateModelAccessChange(self) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewPrivate::applyDelegateModelAccessChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html
    """
    #  void QQuickItemViewPrivate::applyDelegateModelAccessChange()
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate30applyDelegateModelAccessChangeEv',
    )

  @overload(QQmlChangeSet.Change, ChangeResult)
  @overload(QQmlChangeSet.Change, NoneType)
  def applyRemovalChange(
      self,
      removal: QQmlChangeSet.Change,
      changeResult: Optional[ChangeResult],
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QQuickItemViewPrivate::applyRemovalChange(const
    QQmlChangeSet::Change &removal, ChangeResult *changeResult, int
    *removedCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#applyRemovalChange

    Parameters
    ----------

    removal : QQmlChangeSet.Change
      Passed on as a value: Qt reads the C++ QQmlChangeSet::Change, which
      stays Python's own.

    changeResult : Optional[ChangeResult]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'removedCount'.
    """
    #  bool QQuickItemViewPrivate::applyRemovalChange(const
    #      QQmlChangeSet::Change &removal, ChangeResult *changeResult, int
    #      *removedCount)
    removedCount = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate18applyRemovalChangeERKN13QQmlChan'
        'geSet6ChangeEPNS_12ChangeResultEPi',
        self._valueOf(removal), self._addressOf(changeResult),
        ctypes.addressof(removedCount),
    )
    return given, removedCount.value

  @overload(FxViewItem, QQmlChangeSet.Change, ChangeResult)
  @overload(FxViewItem, QQmlChangeSet.Change, NoneType)
  @overload(NoneType, QQmlChangeSet.Change, ChangeResult)
  @overload(NoneType, QQmlChangeSet.Change, NoneType)
  def removeItem(
      self,
      item: Optional[FxViewItem],
      removal: QQmlChangeSet.Change,
      removeResult: Optional[ChangeResult],
  ) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::removeItem(FxViewItem *item,
    const QQmlChangeSet::Change &removal, ChangeResult *removeResult)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#removeItem

    Parameters
    ----------

    item : Optional[FxViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    removal : QQmlChangeSet.Change
      Passed on as a value: Qt reads the C++ QQmlChangeSet::Change, which
      stays Python's own.

    removeResult : Optional[ChangeResult]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewPrivate::removeItem(FxViewItem *item, const
    #      QQmlChangeSet::Change &removal, ChangeResult *removeResult)
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate10removeItemEP10FxViewItemRKN13QQm'
        'lChangeSet6ChangeEPNS_12ChangeResultE',
        self._addressOf(item), self._valueOf(removal),
        self._addressOf(removeResult),
    )

  @overload(FxViewItem, ChangeResult)
  @overload(FxViewItem, NoneType)
  @overload(NoneType, ChangeResult)
  @overload(NoneType, NoneType)
  def updateSizeChangesBeforeVisiblePos(
      self,
      item: Optional[FxViewItem],
      removeResult: Optional[ChangeResult],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewPrivate::updateSizeChangesBeforeVisiblePos(FxViewItem
    *item, ChangeResult *removeResult)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html

    Parameters
    ----------

    item : Optional[FxViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    removeResult : Optional[ChangeResult]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewPrivate::updateSizeChangesBeforeVisiblePos(
    #      FxViewItem *item, ChangeResult *removeResult)
    ritual = (
        'ritual_ZN21QQuickItemViewPrivate33updateSizeChangesBeforeVisiblePo'
        'sEP10FxViewItemPNS_12ChangeResultE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickItemViewPrivate33updateSizeChangesBeforeVis'
          'iblePosEP10FxViewItemPNS_12ChangeResultE')
    self.uglySide.call(
        ritual, self._addressOf(item), self._addressOf(removeResult),
    )

  @overload(FxViewItem, float, FxViewItem, ChangeResult, ChangeResult)
  @overload(FxViewItem, float, FxViewItem, ChangeResult, NoneType)
  @overload(FxViewItem, float, FxViewItem, NoneType, ChangeResult)
  @overload(FxViewItem, float, FxViewItem, NoneType, NoneType)
  @overload(FxViewItem, float, NoneType, ChangeResult, ChangeResult)
  @overload(FxViewItem, float, NoneType, ChangeResult, NoneType)
  @overload(FxViewItem, float, NoneType, NoneType, ChangeResult)
  @overload(FxViewItem, float, NoneType, NoneType, NoneType)
  @overload(NoneType, float, FxViewItem, ChangeResult, ChangeResult)
  @overload(NoneType, float, FxViewItem, ChangeResult, NoneType)
  @overload(NoneType, float, FxViewItem, NoneType, ChangeResult)
  @overload(NoneType, float, FxViewItem, NoneType, NoneType)
  @overload(NoneType, float, NoneType, ChangeResult, ChangeResult)
  @overload(NoneType, float, NoneType, ChangeResult, NoneType)
  @overload(NoneType, float, NoneType, NoneType, ChangeResult)
  @overload(NoneType, float, NoneType, NoneType, NoneType)
  def repositionFirstItem(
      self,
      prevVisibleItemsFirst: Optional[FxViewItem],
      prevVisibleItemsFirstPos: float,
      prevFirstVisible: Optional[FxViewItem],
      insertionResult: Optional[ChangeResult],
      removalResult: Optional[ChangeResult],
  ) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::repositionFirstItem(FxViewItem
    *prevVisibleItemsFirst, qreal prevVisibleItemsFirstPos, FxViewItem
    *prevFirstVisible, ChangeResult *insertionResult, ChangeResult
    *removalResult)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#repositionFirstItem

    Parameters
    ----------

    prevVisibleItemsFirst : Optional[FxViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    prevVisibleItemsFirstPos : float
      Passed on as it is.

    prevFirstVisible : Optional[FxViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    insertionResult : Optional[ChangeResult]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    removalResult : Optional[ChangeResult]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewPrivate::repositionFirstItem(FxViewItem
    #      *prevVisibleItemsFirst, qreal prevVisibleItemsFirstPos, FxViewItem
    #      *prevFirstVisible, ChangeResult *insertionResult, ChangeResult
    #      *removalResult)
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate19repositionFirstItemEP10FxViewIte'
        'mdS1_PNS_12ChangeResultES3_',
        self._addressOf(prevVisibleItemsFirst), prevVisibleItemsFirstPos,
        self._addressOf(prevFirstVisible), self._addressOf(insertionResult),
        self._addressOf(removalResult),
    )

  def createTransitioner(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::createTransitioner()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#createTransitioner
    """
    #  void QQuickItemViewPrivate::createTransitioner()
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate18createTransitionerEv',
    )

  def prepareVisibleItemTransitions(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::prepareVisibleItemTransitions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html
    """
    #  void QQuickItemViewPrivate::prepareVisibleItemTransitions()
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate29prepareVisibleItemTransitionsEv',
    )

  @overload(object)
  def prepareRemoveTransitions(self, removedItems: object) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::prepareRemoveTransitions(
    QMultiHash<QQmlChangeSet::MoveKey, FxViewItem *> *removedItems)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html

    Parameters
    ----------

    removedItems : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickItemViewPrivate::prepareRemoveTransitions(
    #      QMultiHash<QQmlChangeSet::MoveKey, FxViewItem *> *removedItems)
    removedItems = self._memoryOf(removedItems, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate24prepareRemoveTransitionsEP10QMul'
        'tiHashIN13QQmlChangeSet7MoveKeyEP10FxViewItemE',
        removedItems[0],
    )

  @overload(FxViewItem, QRectF)
  @overload(NoneType, QRectF)
  def prepareNonVisibleItemTransition(
      self,
      item: Optional[FxViewItem],
      viewBounds: QRectF,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickItemViewPrivate::prepareNonVisibleItemTransition(FxViewItem *item,
    const QRectF &viewBounds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html

    Parameters
    ----------

    item : Optional[FxViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewBounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool QQuickItemViewPrivate::prepareNonVisibleItemTransition(FxViewItem
    #      *item, const QRectF &viewBounds)
    return self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate31prepareNonVisibleItemTransitionE'
        'P10FxViewItemRK6QRectF',
        self._addressOf(item), self._valueOf(viewBounds),
    )

  @overload(QQuickItemViewTransitionableItem)
  @overload(NoneType)
  def viewItemTransitionFinished(
      self,
      item: Optional[QQuickItemViewTransitionableItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::viewItemTransitionFinished(
    QQuickItemViewTransitionableItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html

    Parameters
    ----------

    item : Optional[QQuickItemViewTransitionableItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewPrivate::viewItemTransitionFinished(
    #      QQuickItemViewTransitionableItem *item)
    ritual = (
        'ritual_ZN21QQuickItemViewPrivate26viewItemTransitionFinishedEP32QQ'
        'uickItemViewTransitionableItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickItemViewPrivate26viewItemTransitionFinished'
          'EP32QQuickItemViewTransitionableItem')
    self.uglySide.call(ritual, self._addressOf(item))

  def checkVisible(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::checkVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#checkVisible
    """
    #  void QQuickItemViewPrivate::checkVisible() const
    self.uglySide.call('ritual_ZNK21QQuickItemViewPrivate12checkVisibleEv')

  def showVisibleItems(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::showVisibleItems() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#showVisibleItems
    """
    #  void QQuickItemViewPrivate::showVisibleItems() const
    self.uglySide.call(
        'ritual_ZNK21QQuickItemViewPrivate16showVisibleItemsEv',
    )

  def markExtentsDirty(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::markExtentsDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#markExtentsDirty
    """
    #  void QQuickItemViewPrivate::markExtentsDirty()
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate16markExtentsDirtyEv',
    )

  def forceLayoutPolish(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::forceLayoutPolish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#forceLayoutPolish
    """
    #  void QQuickItemViewPrivate::forceLayoutPolish()
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate17forceLayoutPolishEv',
    )

  @overload(QQmlInstanceModel.ReusableFlag)
  def releaseVisibleItems(
      self,
      reusableFlag: QQmlInstanceModel.ReusableFlag,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewPrivate::releaseVisibleItems(QQmlInstanceModel::
    ReusableFlag reusableFlag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#releaseVisibleItems

    Parameters
    ----------

    reusableFlag : QQmlInstanceModel.ReusableFlag
      Passed on as its number.
    """
    #  void QQuickItemViewPrivate::releaseVisibleItems(QQmlInstanceModel::
    #      ReusableFlag reusableFlag)
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate19releaseVisibleItemsEN17QQmlInsta'
        'nceModel12ReusableFlagE',
        reusableFlag.value,
    )

  def storeFirstVisibleItemPosition(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::storeFirstVisibleItemPosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html
    """
    #  void QQuickItemViewPrivate::storeFirstVisibleItemPosition()
    self.uglySide.call(
        'ritual_ZN21QQuickItemViewPrivate29storeFirstVisibleItemPositionEv',
    )

  @abstract
  def updateHeader(self) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::updateHeader()', an abstract method: a
    class built on QQuickItemViewPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#updateHeader
    """

  @abstract
  def updateFooter(self) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::updateFooter()', an abstract method: a
    class built on QQuickItemViewPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#updateFooter
    """

  @overload(bool)
  @abstract
  def createHighlight(self, onDestruction: bool) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::createHighlight(bool onDestruction)',
    an abstract method: a class built on QQuickItemViewPrivate writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#createHighlight

    Parameters
    ----------

    onDestruction : bool
      Passed on as it is.
    """

  @abstract
  def updateHighlight(self) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::updateHighlight()', an abstract method:
    a class built on QQuickItemViewPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#updateHighlight
    """

  @abstract
  def resetHighlightPosition(self) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::resetHighlightPosition()', an abstract
    method: a class built on QQuickItemViewPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#resetHighlightPosition
    """

  def movingFromHighlight(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewPrivate::movingFromHighlight()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#movingFromHighlight
    """
    #  bool QQuickItemViewPrivate::movingFromHighlight()
    ritual = 'ritual_ZN21QQuickItemViewPrivate19movingFromHighlightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickItemViewPrivate19movingFromHighlightEv'
    return self.uglySide.call(ritual)

  @abstract
  def fixupPosition(self) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::fixupPosition()', an abstract method: a
    class built on QQuickItemViewPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#fixupPosition
    """

  @overload(float, float, float, float, bool)
  @abstract
  def addVisibleItems(
      self,
      fillFrom: float,
      fillTo: float,
      bufferFrom: float,
      bufferTo: float,
      doBuffer: bool,
  ) -> bool:
    """
    Qt's 'bool QQuickItemViewPrivate::addVisibleItems(qreal fillFrom, qreal
    fillTo, qreal bufferFrom, qreal bufferTo, bool doBuffer)', an abstract
    method: a class built on QQuickItemViewPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#addVisibleItems

    Parameters
    ----------

    fillFrom : float
      Passed on as it is.

    fillTo : float
      Passed on as it is.

    bufferFrom : float
      Passed on as it is.

    bufferTo : float
      Passed on as it is.

    doBuffer : bool
      Passed on as it is.
    """

  @overload(float, float)
  @abstract
  def removeNonVisibleItems(
      self,
      bufferFrom: float,
      bufferTo: float,
  ) -> bool:
    """
    Qt's 'bool QQuickItemViewPrivate::removeNonVisibleItems(qreal bufferFrom,
    qreal bufferTo)', an abstract method: a class built on
    QQuickItemViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#removeNonVisibleItems

    Parameters
    ----------

    bufferFrom : float
      Passed on as it is.

    bufferTo : float
      Passed on as it is.
    """

  def visibleItemsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::visibleItemsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#visibleItemsChanged
    """
    #  void QQuickItemViewPrivate::visibleItemsChanged()
    ritual = 'ritual_ZN21QQuickItemViewPrivate19visibleItemsChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickItemViewPrivate19visibleItemsChangedEv'
    self.uglySide.call(ritual)

  @overload(int, QQuickItem)
  @overload(int, NoneType)
  @abstract
  def newViewItem(
      self,
      index: int,
      item: Optional[QQuickItem],
  ) -> Optional[FxViewItem]:
    """
    Qt's 'FxViewItem *QQuickItemViewPrivate::newViewItem(int index,
    QQuickItem *item)', an abstract method: a class built on
    QQuickItemViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#newViewItem

    Parameters
    ----------

    index : int
      Passed on as it is.

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[FxViewItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(FxViewItem, int, float)
  @overload(NoneType, int, float)
  @abstract
  def repositionItemAt(
      self,
      item: Optional[FxViewItem],
      index: int,
      sizeBuffer: float,
  ) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::repositionItemAt(FxViewItem *item, int
    index, qreal sizeBuffer)', an abstract method: a class built on
    QQuickItemViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#repositionItemAt

    Parameters
    ----------

    item : Optional[FxViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.

    sizeBuffer : float
      Passed on as it is.
    """

  @overload(QQuickItem, int)
  @overload(NoneType, int)
  @abstract
  def repositionPackageItemAt(
      self,
      item: Optional[QQuickItem],
      index: int,
  ) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::repositionPackageItemAt(QQuickItem
    *item, int index)', an abstract method: a class built on
    QQuickItemViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#repositionPackageItemAt

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """

  @overload(float)
  @abstract
  def resetFirstItemPosition(self, pos: float) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::resetFirstItemPosition(qreal pos)', an
    abstract method: a class built on QQuickItemViewPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#resetFirstItemPosition

    Parameters
    ----------

    pos : float
      Passed on as it is.
    """

  @overload(float, float, int)
  @abstract
  def adjustFirstItem(
      self,
      forwards: float,
      backwards: float,
      changeBeforeVisible: int,
  ) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::adjustFirstItem(qreal forwards, qreal
    backwards, int changeBeforeVisible)', an abstract method: a class built
    on QQuickItemViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#adjustFirstItem

    Parameters
    ----------

    forwards : float
      Passed on as it is.

    backwards : float
      Passed on as it is.

    changeBeforeVisible : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def layoutVisibleItems(self, fromModelIndex: int) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::layoutVisibleItems(int
    fromModelIndex)', an abstract method: a class built on
    QQuickItemViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#layoutVisibleItems

    Parameters
    ----------

    fromModelIndex : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def changedVisibleIndex(self, newIndex: int) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::changedVisibleIndex(int newIndex)', an
    abstract method: a class built on QQuickItemViewPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#changedVisibleIndex

    Parameters
    ----------

    newIndex : int
      Passed on as it is.
    """

  @overload(QQmlChangeSet.Change, ChangeResult, object, int)
  @overload(QQmlChangeSet.Change, ChangeResult, object, NoneType)
  @overload(QQmlChangeSet.Change, NoneType, object, int)
  @overload(QQmlChangeSet.Change, NoneType, object, NoneType)
  @abstract
  def applyInsertionChange(
      self,
      insert: QQmlChangeSet.Change,
      changeResult: Optional[ChangeResult],
      newItems: object,
      movingIntoView: Optional[int],
  ) -> bool:
    """
    Qt's 'bool QQuickItemViewPrivate::applyInsertionChange(const
    QQmlChangeSet::Change &insert, ChangeResult *changeResult,
    QList<FxViewItem *> *newItems, QList<MovedItem> *movingIntoView)', an
    abstract method: a class built on QQuickItemViewPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#applyInsertionChange

    Parameters
    ----------

    insert : QQmlChangeSet.Change
      Passed on as a value: Qt reads the C++ QQmlChangeSet::Change, which
      stays Python's own.

    changeResult : Optional[ChangeResult]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newItems : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    movingIntoView : Optional[int]
      The address of a 'QList<QQuickItemViewPrivate::MovedItem>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """

  @overload(int, ChangeResult, ChangeResult)
  @abstract
  def translateAndTransitionItemsAfter(
      self,
      afterIndex: int,
      insertionResult: ChangeResult,
      removalResult: ChangeResult,
  ) -> None:
    """
    Qt's 'void QQuickItemViewPrivate::translateAndTransitionItemsAfter(int
    afterIndex, const ChangeResult &insertionResult, const ChangeResult
    &removalResult)', an abstract method: a class built on
    QQuickItemViewPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html

    Parameters
    ----------

    afterIndex : int
      Passed on as it is.

    insertionResult : ChangeResult
      Passed on as a value: Qt reads the C++
      QQuickItemViewPrivate::ChangeResult, which stays Python's own.

    removalResult : ChangeResult
      Passed on as a value: Qt reads the C++
      QQuickItemViewPrivate::ChangeResult, which stays Python's own.
    """

  @overload(FxViewItem)
  @overload(NoneType)
  def initializeViewItem(self, item: Optional[FxViewItem]) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::initializeViewItem(FxViewItem
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#initializeViewItem

    Parameters
    ----------

    item : Optional[FxViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewPrivate::initializeViewItem(FxViewItem *a0)
    ritual = (
        'ritual_ZN21QQuickItemViewPrivate18initializeViewItemEP10FxViewItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickItemViewPrivate18initializeViewItemEP10FxVi'
          'ewItem')
    self.uglySide.call(ritual, self._addressOf(item))

  def initializeCurrentItem(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::initializeCurrentItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#initializeCurrentItem
    """
    #  void QQuickItemViewPrivate::initializeCurrentItem()
    ritual = 'ritual_ZN21QQuickItemViewPrivate21initializeCurrentItemEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickItemViewPrivate21initializeCurrentItemEv')
    self.uglySide.call(ritual)

  def updateSectionCriteria(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::updateSectionCriteria()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#updateSectionCriteria
    """
    #  void QQuickItemViewPrivate::updateSectionCriteria()
    ritual = 'ritual_ZN21QQuickItemViewPrivate21updateSectionCriteriaEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickItemViewPrivate21updateSectionCriteriaEv')
    self.uglySide.call(ritual)

  def updateSections(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::updateSections()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#updateSections
    """
    #  void QQuickItemViewPrivate::updateSections()
    ritual = 'ritual_ZN21QQuickItemViewPrivate14updateSectionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickItemViewPrivate14updateSectionsEv'
    self.uglySide.call(ritual)

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      item: Optional[QQuickItem],
      change: QQuickGeometryChange,
      oldGeometry: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemViewPrivate::itemGeometryChanged(QQuickItem
    *item, QQuickGeometryChange change, const QRectF &a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewprivate.html#itemGeometryChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickItemViewPrivate::itemGeometryChanged(QQuickItem *item,
    #      QQuickGeometryChange change, const QRectF &a2)
    ritual = (
        'ritual_ZN21QQuickItemViewPrivate19itemGeometryChangedEP10QQuickIte'
        'm20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickItemViewPrivate19itemGeometryChangedEP10QQu'
          'ickItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change),
        self._valueOf(oldGeometry),
    )

  @staticmethod
  def applyDelegateChange(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemViewPrivate::applyDelegateChange()': leans on
    'QQuickItemViewPrivate::emitCountChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.applyDelegateChange' has no cute function "
        "yet. Qt's 'void QQuickItemViewPrivate::applyDelegateChange()': "
        "leans on 'QQuickItemViewPrivate::emitCountChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def applyModelChanges(*__, **_) -> Never:
    """
    Qt's 'bool QQuickItemViewPrivate::applyModelChanges(ChangeResult
    *insertionResult, ChangeResult *removalResult)': leans on
    'QQuickItemViewPrivate::emitCountChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.applyModelChanges' has no cute function "
        "yet. Qt's 'bool "
        "QQuickItemViewPrivate::applyModelChanges(ChangeResult "
        "*insertionResult, ChangeResult *removalResult)': leans on "
        "'QQuickItemViewPrivate::emitCountChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def applyPendingChanges(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemViewPrivate::applyPendingChanges()': leans on
    'QQuickItemViewPrivate::emitCountChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.applyPendingChanges' has no cute function "
        "yet. Qt's 'void QQuickItemViewPrivate::applyPendingChanges()': "
        "leans on 'QQuickItemViewPrivate::emitCountChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def connectModel(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemViewPrivate::connectModel(QQuickItemView *q,
    QQmlDelegateModelPointer *model)': leans on
    'QQuickItemViewPrivate::emitCountChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.connectModel' has no cute function yet. "
        "Qt's 'void QQuickItemViewPrivate::connectModel(QQuickItemView *q, "
        "QQmlDelegateModelPointer *model)': leans on "
        "'QQuickItemViewPrivate::emitCountChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def disconnectModel(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemViewPrivate::disconnectModel(QQuickItemView *q,
    QQmlDelegateModelPointer *model)': leans on
    'QQuickItemViewPrivate::emitCountChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.disconnectModel' has no cute function yet. "
        "Qt's 'void QQuickItemViewPrivate::disconnectModel(QQuickItemView "
        "*q, QQmlDelegateModelPointer *model)': leans on "
        "'QQuickItemViewPrivate::emitCountChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def emitCountChanged(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemViewPrivate::emitCountChanged()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'lcCount'.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.emitCountChanged' has no cute function yet. "
        "Qt's 'void QQuickItemViewPrivate::emitCountChanged()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'lcCount'.")

  @staticmethod
  def layout(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemViewPrivate::layout()': leans on
    'QQuickItemViewPrivate::emitCountChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.layout' has no cute function yet. Qt's "
        "'void QQuickItemViewPrivate::layout()': leans on "
        "'QQuickItemViewPrivate::emitCountChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def positionViewAtIndex(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemViewPrivate::positionViewAtIndex(int index, int
    mode)': leans on 'QQuickItemViewPrivate::emitCountChanged()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.positionViewAtIndex' has no cute function "
        "yet. Qt's 'void QQuickItemViewPrivate::positionViewAtIndex(int "
        "index, int mode)': leans on "
        "'QQuickItemViewPrivate::emitCountChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def refill(*__, **_) -> Never:
    """
    - Qt's 'void QQuickItemViewPrivate::refill()': leans on
      'QQuickItemViewPrivate::emitCountChanged()', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    - Qt's 'void QQuickItemViewPrivate::refill(qreal from, qreal to)': leans
      on 'QQuickItemViewPrivate::emitCountChanged()', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.refill' has no cute function yet. Qt's "
        "'void QQuickItemViewPrivate::refill()': leans on "
        "'QQuickItemViewPrivate::emitCountChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken. Qt's 'void QQuickItemViewPrivate::refill(qreal "
        "from, qreal to)': leans on "
        "'QQuickItemViewPrivate::emitCountChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def refillOrLayout(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemViewPrivate::refillOrLayout()': leans on
    'QQuickItemViewPrivate::emitCountChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.refillOrLayout' has no cute function yet. "
        "Qt's 'void QQuickItemViewPrivate::refillOrLayout()': leans on "
        "'QQuickItemViewPrivate::emitCountChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def regenerate(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemViewPrivate::regenerate(bool orientationChanged)':
    leans on 'QQuickItemViewPrivate::emitCountChanged()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.regenerate' has no cute function yet. Qt's "
        "'void QQuickItemViewPrivate::regenerate(bool orientationChanged)': "
        "leans on 'QQuickItemViewPrivate::emitCountChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def updateCurrent(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemViewPrivate::updateCurrent(int modelIndex)': leans
    on 'QQuickItemViewPrivate::emitCountChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickItemViewPrivate.updateCurrent' has no cute function yet. "
        "Qt's 'void QQuickItemViewPrivate::updateCurrent(int modelIndex)': "
        "leans on 'QQuickItemViewPrivate::emitCountChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
