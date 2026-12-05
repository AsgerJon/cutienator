"""
QHeaderViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qheaderview_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QHeaderViewPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QAbstractItemModel, QHash, QList
from . import HeaderMode, QAbstractItemView, QAbstractItemViewPrivate
from . import QHeaderView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QBitArray, QDataStream, QModelIndex
  from ..QtCore import QPersistentModelIndex
  from . import QScrollBar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBitArray = WAIT['QBitArray']
  QModelIndex = WAIT['QModelIndex']
  QPersistentModelIndex = WAIT['QPersistentModelIndex']
  QScrollBar = WAIT['QScrollBar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHeaderViewPrivate(QAbstractItemViewPrivate):
  """
  The cute side of Qt's QHeaderViewPrivate: a plain Python object standing in
  front of one C++ QHeaderViewPrivate.

  It is built on the cute 'QAbstractItemViewPrivate', as Qt's
  QHeaderViewPrivate is built on Qt's QAbstractItemViewPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QHeaderViewPrivate that has a ritual and that Python
  can call so far, 68 names in all: 'q_func', 'lastVisibleVisualIndex',
  'restoreSizeOnPrevLastSection', 'setNewLastSection',
  'maybeRestorePrevLastSectionAndStretchLast', 'sectionHandleAt',
  'setupSectionIndicator', 'updateSectionIndicator', 'updateHiddenSections',
  'resizeSections', 'sectionsRemoved', 'sectionsAboutToBeMoved',
  'sectionsMoved', 'sectionsAboutToBeChanged', 'sectionsChanged',
  'isSectionSelected', 'isFirstVisibleSection', 'isLastVisibleSection',
  'rowIntersectsSelection', 'columnIntersectsSelection',
  'sectionIntersectsSelection', 'isRowSelected', 'isColumnSelected',
  'prepareSectionSelected', 'sectionCount', 'reverse', 'logicalIndex',
  'visualIndex', 'setDefaultValues', 'isVisualIndexHidden',
  'setVisualIndexHidden', 'hasAutoResizeSections',
  'invalidateCachedSizeHint', 'initializeIndexMapping',
  'clearCascadingSections', 'saveCascadingSectionSize',
  'sectionIsCascadable', 'modelSectionCount', 'doDelayedResizeSections',
  'executePostedResize', 'disconnectModel', 'clear', 'flipSortIndicator',
  'defaultSortOrderForSection', 'cascadingResize', 'noSectionMemoryUsage',
  'switchToFlexibleModeWithSectionMemoryUsage',
  'updateCountInNoSectionItemsMode', 'setHeaderMode', 'createSectionItems',
  'removeSectionsFromSectionItems', 'resizeSectionItem',
  'setDefaultSectionSize', 'updateDefaultSectionSizeFromStyle',
  'recalcSectionStartPos', 'headerLength', 'sectionsHiddenToBitVector',
  'setHiddenSectionsFromBitVector', 'headerSectionSize',
  'headerSectionPosition', 'headerVisualIndexAt',
  'setHeaderSectionResizeMode', 'headerSectionResizeMode',
  'setGlobalHeaderResizeMode', 'viewSectionSizeHint', 'adjustedVisualIndex',
  'setScrollOffset', 'updateSectionsBeforeAfter'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QHeaderViewPrivate that
  Python can read are attributes, 50 in all: 'headerOffset', 'orientation',
  'sortIndicatorOrder', 'sortIndicatorSection', 'sortIndicatorShown',
  'sortIndicatorClearable', 'visualIndices', 'logicalIndices',
  'sectionSelected', 'hiddenSectionSize', 'cascadingSectionSize',
  'cachedSizeHint', 'firstCascadingSection', 'lastCascadingSection',
  'lastPos', 'firstPos', 'originalSize', 'section', 'target', 'firstPressed',
  'pressed', 'hover', 'length', 'preventCursorChangeInSetOffset',
  'movableSections', 'clickableSections', 'highlightSelected',
  'stretchLastSection', 'cascadingResizing', 'resizeRecursionBlock',
  'allowUserMoveOfSection0', 'customDefaultSectionSize', 'stretchSections',
  'contentsSections', 'defaultSectionSize', 'oldDefaultSectionSize',
  'minimumSectionSize', 'maximumSectionSize', 'lastSectionSize',
  'lastSectionLogicalIdx', 'sectionIndicatorOffset', 'defaultAlignment',
  'sectionIndicator', 'globalResizeMode', 'sectionStartposRecalc',
  'resizeContentsPrecision', 'sectionItems', 'headerMode',
  'countInNoSectionItemsMode', 'layoutChangePersistentSections'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QHeaderView *QHeaderViewPrivate::q_func() const': takes in
    Python what 'QHeaderView *QHeaderViewPrivate::q_func()' takes.

  What has no ritual
  ------------------

  3 of the 73 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 cannot be
  called and cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QHeaderViewPrivate is created at the first use, not by
    'QHeaderViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHeaderViewPrivate.
  - Each name of Qt's QHeaderViewPrivate that has no cute function yet,
    'getStyleOption', 'read', 'write', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QHeaderViewPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class State(CuteNum):
    """
    The enum 'QHeaderViewPrivate::State' of Qt, with the 5 names Qt gives in
    it.
    """

    NoState = Kee[int](0)
    ResizeSection = Kee[int](1)
    MoveSection = Kee[int](2)
    SelectSections = Kee[int](3)
    NoClear = Kee[int](4)

  class StateVersion(CuteNum):
    """
    The enum 'QHeaderViewPrivate::StateVersion' of Qt, with the 1 names Qt
    gives in it.
    """

    VersionMarker = Kee[int](255)

  #  The classes Qt writes inside QHeaderViewPrivate, each a class in here as
  #  in C++.

  class LayoutChangeItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHeaderViewPrivate::LayoutChangeItem: a plain
    Python object standing in front of one C++
    QHeaderViewPrivate::LayoutChangeItem.

    C++ hands a QHeaderViewPrivate::LayoutChangeItem around as a copy, so
    every C++ QHeaderViewPrivate::LayoutChangeItem behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QHeaderViewPrivate::LayoutChangeItem yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QHeaderViewPrivate::LayoutChangeItem that Python can read are attributes,
    1 in all: 'index'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHeaderViewPrivate::LayoutChangeItem::~LayoutChangeItem()': the
      destructor: Python removes its C++ QHeaderViewPrivate::LayoutChangeItem
      by it, and has no other use for it.
    - Qt's 'reads the data member SectionItem
      QHeaderViewPrivate::LayoutChangeItem::section': names
      'QHeaderViewPrivate::SectionItem', which stands beside this class
      inside 'QHeaderViewPrivate' and cannot be named from here.

    What to expect
    --------------

    - The C++ QHeaderViewPrivate::LayoutChangeItem is created at the first
      use, not by 'QHeaderViewPrivate::LayoutChangeItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHeaderViewPrivate::LayoutChangeItem back gives a
      copy the ritual made for Python, in a new cute
      QHeaderViewPrivate::LayoutChangeItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHeaderViewPrivate::LayoutChangeItem'

    #  Qt's '~QHeaderViewPrivate::LayoutChangeItem()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QHeaderViewPrivate::LayoutChangeItem behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN18QHeaderViewPrivate16LayoutChangeItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHeaderViewPrivate::LayoutChangeItem, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    index = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.GET
    def _getIndex(self) -> QPersistentModelIndex:
      """
      Reads Qt's data member 'QPersistentModelIndex
      QHeaderViewPrivate::LayoutChangeItem::index' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QHeaderViewPrivate::LayoutChangeItem. It keeps this object alive while
      it is held.
      """
      #  reads the data member QPersistentModelIndex
      #      QHeaderViewPrivate::LayoutChangeItem::index
      address = self.uglySide.call(
          'ritual_get_18QHeaderViewPrivate16LayoutChangeItem5index',
      )
      from ..QtCore import QPersistentModelIndex
      return QPersistentModelIndex._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.SET
    def _setIndex(self, value: QPersistentModelIndex) -> None:
      """
      Writes Qt's data member 'QPersistentModelIndex
      QHeaderViewPrivate::LayoutChangeItem::index'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPersistentModelIndex
      if not isinstance(value, QPersistentModelIndex):
        raise TypeException('index', value, QPersistentModelIndex)
      #  writes the data member QPersistentModelIndex
      #      QHeaderViewPrivate::LayoutChangeItem::index
      self.uglySide.call(
          'ritual_set_18QHeaderViewPrivate16LayoutChangeItem5index',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LayoutChangeItem:
      """
      Gives a new QHeaderViewPrivate::LayoutChangeItem made by Qt's copy
      constructor: a C++ QHeaderViewPrivate::LayoutChangeItem of its own,
      which Python owns, holding what this one holds.
      """
      return QHeaderViewPrivate.LayoutChangeItem(self)

    def __deepcopy__(self, memo: dict) -> LayoutChangeItem:
      """As '__copy__': C++ copies a QHeaderViewPrivate::LayoutChangeItem whole."""
      return QHeaderViewPrivate.LayoutChangeItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QHeaderViewPrivate::LayoutChangeItem::LayoutChangeItem()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qheaderviewprivate-layoutchangeitem.html
      """
      #  QHeaderViewPrivate::LayoutChangeItem::LayoutChangeItem()
      self._noteCreation(
          QHeaderViewPrivate.LayoutChangeItem, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN18QHeaderViewPrivate16LayoutChangeItemC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QHeaderViewPrivate.LayoutChangeItem) -> None:
      """
      Notes what was given, for Qt's
      'QHeaderViewPrivate::LayoutChangeItem::LayoutChangeItem(const
      QHeaderViewPrivate::LayoutChangeItem &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qheaderviewprivate-layoutchangeitem.html

      Parameters
      ----------

      other : QHeaderViewPrivate.LayoutChangeItem
        Passed on as a value: Qt reads the C++
        QHeaderViewPrivate::LayoutChangeItem, which stays Python's own.
      """
      #  QHeaderViewPrivate::LayoutChangeItem::LayoutChangeItem(const
      #      QHeaderViewPrivate::LayoutChangeItem &other)
      self._noteCreation(
          QHeaderViewPrivate.LayoutChangeItem, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN18QHeaderViewPrivate16LayoutChangeItemC1ERKS0_',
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

  #  Qt's 'QList<QHeaderViewPrivate::LayoutChangeItem>': the list of
  #  QHeaderViewPrivate::LayoutChangeItem, which 'QList[LayoutChangeItem]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QHeaderViewPrivate::LayoutChangeItem.
  QList.createSpecialization(
      LayoutChangeItem, 'value',
      make='ritual_list_make_QHeaderViewPrivate__LayoutChangeItem',
      add='ritual_list_add_QHeaderViewPrivate__LayoutChangeItem',
      size='ritual_list_size_QHeaderViewPrivate__LayoutChangeItem',
      at='ritual_list_at_QHeaderViewPrivate__LayoutChangeItem',
      drop='ritual_list_drop_QHeaderViewPrivate__LayoutChangeItem',
  )

  class SectionItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHeaderViewPrivate::SectionItem: a plain Python
    object standing in front of one C++ QHeaderViewPrivate::SectionItem.

    C++ hands a QHeaderViewPrivate::SectionItem around as a copy, so every
    C++ QHeaderViewPrivate::SectionItem behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QHeaderViewPrivate::SectionItem that has a ritual
    and that Python can call so far, 4 names in all: 'sectionSize',
    'calculatedEndPos', 'write', 'read'. It can be made from Python, in 3
    ways; see '__init__'. The data members of Qt's
    QHeaderViewPrivate::SectionItem that Python can read are attributes, 4 in
    all: 'size', 'isHidden', 'resizeMode', 'currentlyUnusedPadding'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHeaderViewPrivate::SectionItem::~SectionItem()': the destructor:
      Python removes its C++ QHeaderViewPrivate::SectionItem by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QHeaderViewPrivate::SectionItem is created at the first use,
      not by 'QHeaderViewPrivate::SectionItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHeaderViewPrivate::SectionItem back gives a copy
      the ritual made for Python, in a new cute
      QHeaderViewPrivate::SectionItem.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QDataStream = WAIT['QDataStream']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHeaderViewPrivate::SectionItem'

    #  Qt's '~QHeaderViewPrivate::SectionItem()'. Naming it makes this a
    #  value class: Python owns every C++ QHeaderViewPrivate::SectionItem
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QHeaderViewPrivate11SectionItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHeaderViewPrivate::SectionItem, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    size = Field()
    isHidden = Field()
    resizeMode = Field()
    currentlyUnusedPadding = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'uint QHeaderViewPrivate::SectionItem::size'.
      """
      #  reads the data member uint QHeaderViewPrivate::SectionItem::size
      return self.uglySide.call(
          'ritual_get_18QHeaderViewPrivate11SectionItem4size',
      )

    @isHidden.GET
    def _getIsHidden(self) -> int:
      """
      Reads Qt's data member 'uint
      QHeaderViewPrivate::SectionItem::isHidden'.
      """
      #  reads the data member uint QHeaderViewPrivate::SectionItem::isHidden
      return self.uglySide.call(
          'ritual_get_18QHeaderViewPrivate11SectionItem8isHidden',
      )

    @resizeMode.GET
    def _getResizeMode(self) -> int:
      """
      Reads Qt's data member 'uint
      QHeaderViewPrivate::SectionItem::resizeMode'.
      """
      #  reads the data member uint
      #      QHeaderViewPrivate::SectionItem::resizeMode
      return self.uglySide.call(
          'ritual_get_18QHeaderViewPrivate11SectionItem10resizeMode',
      )

    @currentlyUnusedPadding.GET
    def _getCurrentlyUnusedPadding(self) -> int:
      """
      Reads Qt's data member 'uint
      QHeaderViewPrivate::SectionItem::currentlyUnusedPadding'.
      """
      #  reads the data member uint
      #      QHeaderViewPrivate::SectionItem::currentlyUnusedPadding
      return self.uglySide.call(
          'ritual_get_18QHeaderViewPrivate11SectionItem22currentlyUnusedPad'
          'ding',
      )

    def sectionSize(self) -> int:
      """
      Calls Qt's 'int QHeaderViewPrivate::SectionItem::sectionSize() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qheaderviewprivate-sectionitem.html#sectionSize
      """
      #  int QHeaderViewPrivate::SectionItem::sectionSize() const
      return self.uglySide.call(
          'ritual_ZNK18QHeaderViewPrivate11SectionItem11sectionSizeEv',
      )

    def calculatedEndPos(self) -> int:
      """
      Calls Qt's 'int QHeaderViewPrivate::SectionItem::calculatedEndPos()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qheaderviewprivate-sectionitem.html
      """
      #  int QHeaderViewPrivate::SectionItem::calculatedEndPos() const
      return self.uglySide.call(
          'ritual_ZNK18QHeaderViewPrivate11SectionItem16calculatedEndPosEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QHeaderViewPrivate::SectionItem::size'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member uint QHeaderViewPrivate::SectionItem::size
      self.uglySide.call(
          'ritual_set_18QHeaderViewPrivate11SectionItem4size', value,
      )

    @isHidden.SET
    def _setIsHidden(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QHeaderViewPrivate::SectionItem::isHidden'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isHidden', value, int)
      #  writes the data member uint
      #      QHeaderViewPrivate::SectionItem::isHidden
      self.uglySide.call(
          'ritual_set_18QHeaderViewPrivate11SectionItem8isHidden', value,
      )

    @resizeMode.SET
    def _setResizeMode(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QHeaderViewPrivate::SectionItem::resizeMode'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('resizeMode', value, int)
      #  writes the data member uint
      #      QHeaderViewPrivate::SectionItem::resizeMode
      self.uglySide.call(
          'ritual_set_18QHeaderViewPrivate11SectionItem10resizeMode', value,
      )

    @currentlyUnusedPadding.SET
    def _setCurrentlyUnusedPadding(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QHeaderViewPrivate::SectionItem::currentlyUnusedPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('currentlyUnusedPadding', value, int)
      #  writes the data member uint
      #      QHeaderViewPrivate::SectionItem::currentlyUnusedPadding
      self.uglySide.call(
          'ritual_set_18QHeaderViewPrivate11SectionItem22currentlyUnusedPad'
          'ding',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SectionItem:
      """
      Gives a new QHeaderViewPrivate::SectionItem made by Qt's copy
      constructor: a C++ QHeaderViewPrivate::SectionItem of its own, which
      Python owns, holding what this one holds.
      """
      return QHeaderViewPrivate.SectionItem(self)

    def __deepcopy__(self, memo: dict) -> SectionItem:
      """As '__copy__': C++ copies a QHeaderViewPrivate::SectionItem whole."""
      return QHeaderViewPrivate.SectionItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QHeaderViewPrivate::SectionItem::SectionItem()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qheaderviewprivate-sectionitem.html#SectionItem
      """
      #  QHeaderViewPrivate::SectionItem::SectionItem()
      self._noteCreation(
          QHeaderViewPrivate.SectionItem, lambda: Rituals.callFrom(
              'QtWidgets', 'ritual_ZN18QHeaderViewPrivate11SectionItemC1Ev',
          ))

    @overload(int, QHeaderView.ResizeMode)
    def __init__(self, length: int, mode: QHeaderView.ResizeMode) -> None:
      """
      Notes what was given, for Qt's
      'QHeaderViewPrivate::SectionItem::SectionItem(int length,
      QHeaderView::ResizeMode mode)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qheaderviewprivate-sectionitem.html#SectionItem

      Parameters
      ----------

      length : int
        Passed on as it is.

      mode : QHeaderView.ResizeMode
        Passed on as its number.
      """
      #  QHeaderViewPrivate::SectionItem::SectionItem(int length,
      #      QHeaderView::ResizeMode mode)
      self._noteCreation(
          QHeaderViewPrivate.SectionItem, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN18QHeaderViewPrivate11SectionItemC1EiN11QHeaderView'
              '10ResizeModeE',
              length, mode.value,
          ))

    @overload(THIS)
    def __init__(self, other: QHeaderViewPrivate.SectionItem) -> None:
      """
      Notes what was given, for Qt's
      'QHeaderViewPrivate::SectionItem::SectionItem(const
      QHeaderViewPrivate::SectionItem &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qheaderviewprivate-sectionitem.html#SectionItem

      Parameters
      ----------

      other : QHeaderViewPrivate.SectionItem
        Passed on as a value: Qt reads the C++
        QHeaderViewPrivate::SectionItem, which stays Python's own.
      """
      #  QHeaderViewPrivate::SectionItem::SectionItem(const
      #      QHeaderViewPrivate::SectionItem &other)
      self._noteCreation(
          QHeaderViewPrivate.SectionItem, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN18QHeaderViewPrivate11SectionItemC1ERKS0_',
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

    @overload(QDataStream)
    def write(self, out: QDataStream) -> None:
      """
      Calls Qt's 'void QHeaderViewPrivate::SectionItem::write(QDataStream
      &out) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qheaderviewprivate-sectionitem.html#write

      Parameters
      ----------

      out : QDataStream
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QHeaderViewPrivate::SectionItem::write(QDataStream &out) const
      self.uglySide.call(
          'ritual_ZNK18QHeaderViewPrivate11SectionItem5writeER11QDataStream',
          self._addressOf(out),
      )

    @overload(QDataStream)
    def read(self, in_: QDataStream) -> None:
      """
      Calls Qt's 'void QHeaderViewPrivate::SectionItem::read(QDataStream
      &in)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qheaderviewprivate-sectionitem.html#read

      Parameters
      ----------

      in_ : QDataStream
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QHeaderViewPrivate::SectionItem::read(QDataStream &in)
      self.uglySide.call(
          'ritual_ZN18QHeaderViewPrivate11SectionItem4readER11QDataStream',
          self._addressOf(in_),
      )

  #  Qt's 'QList<QHeaderViewPrivate::SectionItem>': the list of
  #  QHeaderViewPrivate::SectionItem, which 'QList[SectionItem]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QHeaderViewPrivate::SectionItem.
  QList.createSpecialization(
      SectionItem, 'value',
      make='ritual_list_make_QHeaderViewPrivate__SectionItem',
      add='ritual_list_add_QHeaderViewPrivate__SectionItem',
      size='ritual_list_size_QHeaderViewPrivate__SectionItem',
      at='ritual_list_at_QHeaderViewPrivate__SectionItem',
      drop='ritual_list_drop_QHeaderViewPrivate__SectionItem',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHeaderViewPrivate'

  #  A C++ QHeaderViewPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHeaderViewPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHeaderViewPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  headerOffset = Field()
  orientation = Field()
  sortIndicatorOrder = Field()
  sortIndicatorSection = Field()
  sortIndicatorShown = Field()
  sortIndicatorClearable = Field()
  visualIndices = Field()
  logicalIndices = Field()
  sectionSelected = Field()
  hiddenSectionSize = Field()
  cascadingSectionSize = Field()
  cachedSizeHint = Field()
  firstCascadingSection = Field()
  lastCascadingSection = Field()
  lastPos = Field()
  firstPos = Field()
  originalSize = Field()
  section = Field()
  target = Field()
  firstPressed = Field()
  pressed = Field()
  hover = Field()
  length = Field()
  preventCursorChangeInSetOffset = Field()
  movableSections = Field()
  clickableSections = Field()
  highlightSelected = Field()
  stretchLastSection = Field()
  cascadingResizing = Field()
  resizeRecursionBlock = Field()
  allowUserMoveOfSection0 = Field()
  customDefaultSectionSize = Field()
  stretchSections = Field()
  contentsSections = Field()
  defaultSectionSize = Field()
  oldDefaultSectionSize = Field()
  minimumSectionSize = Field()
  maximumSectionSize = Field()
  lastSectionSize = Field()
  lastSectionLogicalIdx = Field()
  sectionIndicatorOffset = Field()
  defaultAlignment = Field()
  sectionIndicator = Field()
  globalResizeMode = Field()
  sectionStartposRecalc = Field()
  resizeContentsPrecision = Field()
  sectionItems = Field()
  headerMode = Field()
  countInNoSectionItemsMode = Field()
  layoutChangePersistentSections = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @headerOffset.GET
  def _getHeaderOffset(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::headerOffset'.
    """
    #  reads the data member int QHeaderViewPrivate::headerOffset
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate12headerOffset',
    )

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation QHeaderViewPrivate::orientation'.
    """
    #  reads the data member Qt::Orientation QHeaderViewPrivate::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate11orientation',
    ))

  @sortIndicatorOrder.GET
  def _getSortIndicatorOrder(self) -> Qt.SortOrder:
    """
    Reads Qt's data member 'Qt::SortOrder
    QHeaderViewPrivate::sortIndicatorOrder'.
    """
    #  reads the data member Qt::SortOrder
    #      QHeaderViewPrivate::sortIndicatorOrder
    return Qt.SortOrder(self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate18sortIndicatorOrder',
    ))

  @sortIndicatorSection.GET
  def _getSortIndicatorSection(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::sortIndicatorSection'.
    """
    #  reads the data member int QHeaderViewPrivate::sortIndicatorSection
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate20sortIndicatorSection',
    )

  @sortIndicatorShown.GET
  def _getSortIndicatorShown(self) -> bool:
    """
    Reads Qt's data member 'bool QHeaderViewPrivate::sortIndicatorShown'.
    """
    #  reads the data member bool QHeaderViewPrivate::sortIndicatorShown
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate18sortIndicatorShown',
    )

  @sortIndicatorClearable.GET
  def _getSortIndicatorClearable(self) -> bool:
    """
    Reads Qt's data member 'bool QHeaderViewPrivate::sortIndicatorClearable'.
    """
    #  reads the data member bool QHeaderViewPrivate::sortIndicatorClearable
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate22sortIndicatorClearable',
    )

  @visualIndices.GET
  def _getVisualIndices(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QHeaderViewPrivate::visualIndices' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHeaderViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QHeaderViewPrivate::visualIndices
    address = self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate13visualIndices',
    )
    return QList[int]._cuteInside(address, self)

  @logicalIndices.GET
  def _getLogicalIndices(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QHeaderViewPrivate::logicalIndices' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHeaderViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QHeaderViewPrivate::logicalIndices
    address = self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate14logicalIndices',
    )
    return QList[int]._cuteInside(address, self)

  @sectionSelected.GET
  def _getSectionSelected(self) -> QBitArray:
    """
    Reads Qt's data member 'QBitArray QHeaderViewPrivate::sectionSelected' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHeaderViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBitArray QHeaderViewPrivate::sectionSelected
    address = self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate15sectionSelected',
    )
    from ..QtCore import QBitArray
    return QBitArray._cuteInside(address, self)

  @hiddenSectionSize.GET
  def _getHiddenSectionSize(self) -> QHash[int, int]:
    """
    Reads Qt's data member 'QHash<int, int>
    QHeaderViewPrivate::hiddenSectionSize' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QHeaderViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, int>
    #      QHeaderViewPrivate::hiddenSectionSize
    address = self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate17hiddenSectionSize',
    )
    return QHash[int, int]._cuteInside(address, self)

  @cascadingSectionSize.GET
  def _getCascadingSectionSize(self) -> QHash[int, int]:
    """
    Reads Qt's data member 'QHash<int, int>
    QHeaderViewPrivate::cascadingSectionSize' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHeaderViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, int>
    #      QHeaderViewPrivate::cascadingSectionSize
    address = self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate20cascadingSectionSize',
    )
    return QHash[int, int]._cuteInside(address, self)

  @cachedSizeHint.GET
  def _getCachedSizeHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize QHeaderViewPrivate::cachedSizeHint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHeaderViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QHeaderViewPrivate::cachedSizeHint
    address = self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate14cachedSizeHint',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @firstCascadingSection.GET
  def _getFirstCascadingSection(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::firstCascadingSection'.
    """
    #  reads the data member int QHeaderViewPrivate::firstCascadingSection
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate21firstCascadingSection',
    )

  @lastCascadingSection.GET
  def _getLastCascadingSection(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::lastCascadingSection'.
    """
    #  reads the data member int QHeaderViewPrivate::lastCascadingSection
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate20lastCascadingSection',
    )

  @lastPos.GET
  def _getLastPos(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::lastPos'.
    """
    #  reads the data member int QHeaderViewPrivate::lastPos
    return self.uglySide.call('ritual_get_18QHeaderViewPrivate7lastPos')

  @firstPos.GET
  def _getFirstPos(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::firstPos'.
    """
    #  reads the data member int QHeaderViewPrivate::firstPos
    return self.uglySide.call('ritual_get_18QHeaderViewPrivate8firstPos')

  @originalSize.GET
  def _getOriginalSize(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::originalSize'.
    """
    #  reads the data member int QHeaderViewPrivate::originalSize
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate12originalSize',
    )

  @section.GET
  def _getSection(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::section'.
    """
    #  reads the data member int QHeaderViewPrivate::section
    return self.uglySide.call('ritual_get_18QHeaderViewPrivate7section')

  @target.GET
  def _getTarget(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::target'.
    """
    #  reads the data member int QHeaderViewPrivate::target
    return self.uglySide.call('ritual_get_18QHeaderViewPrivate6target')

  @firstPressed.GET
  def _getFirstPressed(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::firstPressed'.
    """
    #  reads the data member int QHeaderViewPrivate::firstPressed
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate12firstPressed',
    )

  @pressed.GET
  def _getPressed(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::pressed'.
    """
    #  reads the data member int QHeaderViewPrivate::pressed
    return self.uglySide.call('ritual_get_18QHeaderViewPrivate7pressed')

  @hover.GET
  def _getHover(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::hover'.
    """
    #  reads the data member int QHeaderViewPrivate::hover
    return self.uglySide.call('ritual_get_18QHeaderViewPrivate5hover')

  @length.GET
  def _getLength(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::length'.
    """
    #  reads the data member int QHeaderViewPrivate::length
    return self.uglySide.call('ritual_get_18QHeaderViewPrivate6length')

  @preventCursorChangeInSetOffset.GET
  def _getPreventCursorChangeInSetOffset(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHeaderViewPrivate::preventCursorChangeInSetOffset'.
    """
    #  reads the data member bool
    #      QHeaderViewPrivate::preventCursorChangeInSetOffset
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate30preventCursorChangeInSetOffset',
    )

  @movableSections.GET
  def _getMovableSections(self) -> bool:
    """
    Reads Qt's data member 'bool QHeaderViewPrivate::movableSections'.
    """
    #  reads the data member bool QHeaderViewPrivate::movableSections
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate15movableSections',
    )

  @clickableSections.GET
  def _getClickableSections(self) -> bool:
    """
    Reads Qt's data member 'bool QHeaderViewPrivate::clickableSections'.
    """
    #  reads the data member bool QHeaderViewPrivate::clickableSections
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate17clickableSections',
    )

  @highlightSelected.GET
  def _getHighlightSelected(self) -> bool:
    """
    Reads Qt's data member 'bool QHeaderViewPrivate::highlightSelected'.
    """
    #  reads the data member bool QHeaderViewPrivate::highlightSelected
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate17highlightSelected',
    )

  @stretchLastSection.GET
  def _getStretchLastSection(self) -> bool:
    """
    Reads Qt's data member 'bool QHeaderViewPrivate::stretchLastSection'.
    """
    #  reads the data member bool QHeaderViewPrivate::stretchLastSection
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate18stretchLastSection',
    )

  @cascadingResizing.GET
  def _getCascadingResizing(self) -> bool:
    """
    Reads Qt's data member 'bool QHeaderViewPrivate::cascadingResizing'.
    """
    #  reads the data member bool QHeaderViewPrivate::cascadingResizing
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate17cascadingResizing',
    )

  @resizeRecursionBlock.GET
  def _getResizeRecursionBlock(self) -> bool:
    """
    Reads Qt's data member 'bool QHeaderViewPrivate::resizeRecursionBlock'.
    """
    #  reads the data member bool QHeaderViewPrivate::resizeRecursionBlock
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate20resizeRecursionBlock',
    )

  @allowUserMoveOfSection0.GET
  def _getAllowUserMoveOfSection0(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHeaderViewPrivate::allowUserMoveOfSection0'.
    """
    #  reads the data member bool QHeaderViewPrivate::allowUserMoveOfSection0
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate23allowUserMoveOfSection0',
    )

  @customDefaultSectionSize.GET
  def _getCustomDefaultSectionSize(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHeaderViewPrivate::customDefaultSectionSize'.
    """
    #  reads the data member bool
    #      QHeaderViewPrivate::customDefaultSectionSize
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate24customDefaultSectionSize',
    )

  @stretchSections.GET
  def _getStretchSections(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::stretchSections'.
    """
    #  reads the data member int QHeaderViewPrivate::stretchSections
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate15stretchSections',
    )

  @contentsSections.GET
  def _getContentsSections(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::contentsSections'.
    """
    #  reads the data member int QHeaderViewPrivate::contentsSections
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate16contentsSections',
    )

  @defaultSectionSize.GET
  def _getDefaultSectionSize(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::defaultSectionSize'.
    """
    #  reads the data member int QHeaderViewPrivate::defaultSectionSize
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate18defaultSectionSize',
    )

  @oldDefaultSectionSize.GET
  def _getOldDefaultSectionSize(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::oldDefaultSectionSize'.
    """
    #  reads the data member int QHeaderViewPrivate::oldDefaultSectionSize
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate21oldDefaultSectionSize',
    )

  @minimumSectionSize.GET
  def _getMinimumSectionSize(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::minimumSectionSize'.
    """
    #  reads the data member int QHeaderViewPrivate::minimumSectionSize
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate18minimumSectionSize',
    )

  @maximumSectionSize.GET
  def _getMaximumSectionSize(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::maximumSectionSize'.
    """
    #  reads the data member int QHeaderViewPrivate::maximumSectionSize
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate18maximumSectionSize',
    )

  @lastSectionSize.GET
  def _getLastSectionSize(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::lastSectionSize'.
    """
    #  reads the data member int QHeaderViewPrivate::lastSectionSize
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate15lastSectionSize',
    )

  @lastSectionLogicalIdx.GET
  def _getLastSectionLogicalIdx(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::lastSectionLogicalIdx'.
    """
    #  reads the data member int QHeaderViewPrivate::lastSectionLogicalIdx
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate21lastSectionLogicalIdx',
    )

  @sectionIndicatorOffset.GET
  def _getSectionIndicatorOffset(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::sectionIndicatorOffset'.
    """
    #  reads the data member int QHeaderViewPrivate::sectionIndicatorOffset
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate22sectionIndicatorOffset',
    )

  @defaultAlignment.GET
  def _getDefaultAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    QHeaderViewPrivate::defaultAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QHeaderViewPrivate::defaultAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate16defaultAlignment',
    ))

  @sectionIndicator.GET
  def _getSectionIndicator(self) -> Optional[QLabel]:
    """
    Reads Qt's data member 'QLabel * QHeaderViewPrivate::sectionIndicator'.
    """
    #  reads the data member QLabel * QHeaderViewPrivate::sectionIndicator
    address = self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate16sectionIndicator',
    )
    from . import QLabel
    return QLabel._cuteAt(address)

  @globalResizeMode.GET
  def _getGlobalResizeMode(self) -> QHeaderView.ResizeMode:
    """
    Reads Qt's data member 'QHeaderView::ResizeMode
    QHeaderViewPrivate::globalResizeMode'.
    """
    #  reads the data member QHeaderView::ResizeMode
    #      QHeaderViewPrivate::globalResizeMode
    return QHeaderView.ResizeMode(self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate16globalResizeMode',
    ))

  @sectionStartposRecalc.GET
  def _getSectionStartposRecalc(self) -> bool:
    """
    Reads Qt's data member 'bool QHeaderViewPrivate::sectionStartposRecalc'.
    """
    #  reads the data member bool QHeaderViewPrivate::sectionStartposRecalc
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate21sectionStartposRecalc',
    )

  @resizeContentsPrecision.GET
  def _getResizeContentsPrecision(self) -> int:
    """
    Reads Qt's data member 'int QHeaderViewPrivate::resizeContentsPrecision'.
    """
    #  reads the data member int QHeaderViewPrivate::resizeContentsPrecision
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate23resizeContentsPrecision',
    )

  @sectionItems.GET
  def _getSectionItems(self) -> QList[SectionItem]:
    """
    Reads Qt's data member 'QList<QHeaderViewPrivate::SectionItem>
    QHeaderViewPrivate::sectionItems' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QHeaderViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<SectionItem>
    #      QHeaderViewPrivate::sectionItems
    address = self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate12sectionItems',
    )
    return QList[QHeaderViewPrivate.SectionItem]._cuteInside(address, self)

  @headerMode.GET
  def _getHeaderMode(self) -> HeaderMode:
    """
    Reads Qt's data member 'HeaderMode QHeaderViewPrivate::headerMode'.
    """
    #  reads the data member HeaderMode QHeaderViewPrivate::headerMode
    return HeaderMode(self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate10headerMode',
    ))

  @countInNoSectionItemsMode.GET
  def _getCountInNoSectionItemsMode(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QHeaderViewPrivate::countInNoSectionItemsMode'.
    """
    #  reads the data member qsizetype
    #      QHeaderViewPrivate::countInNoSectionItemsMode
    return self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate25countInNoSectionItemsMode',
    )

  @layoutChangePersistentSections.GET
  def _getLayoutChangePersistentSections(self) -> QList[LayoutChangeItem]:
    """
    Reads Qt's data member 'QList<QHeaderViewPrivate::LayoutChangeItem>
    QHeaderViewPrivate::layoutChangePersistentSections' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QHeaderViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<LayoutChangeItem>
    #      QHeaderViewPrivate::layoutChangePersistentSections
    address = self.uglySide.call(
        'ritual_get_18QHeaderViewPrivate30layoutChangePersistentSections',
    )
    return QList[QHeaderViewPrivate.LayoutChangeItem]._cuteInside(address, self)

  def lastVisibleVisualIndex(self) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::lastVisibleVisualIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#lastVisibleVisualIndex
    """
    #  int QHeaderViewPrivate::lastVisibleVisualIndex() const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate22lastVisibleVisualIndexEv',
    )

  @overload(int)
  def isSectionSelected(self, section: int) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::isSectionSelected(int section)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#isSectionSelected

    Parameters
    ----------

    section : int
      Passed on as it is.
    """
    #  bool QHeaderViewPrivate::isSectionSelected(int section) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate17isSectionSelectedEi', section,
    )

  @overload(int)
  def isFirstVisibleSection(self, section: int) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::isFirstVisibleSection(int section)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#isFirstVisibleSection

    Parameters
    ----------

    section : int
      Passed on as it is.
    """
    #  bool QHeaderViewPrivate::isFirstVisibleSection(int section) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate21isFirstVisibleSectionEi', section,
    )

  @overload(int)
  def isLastVisibleSection(self, section: int) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::isLastVisibleSection(int section)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#isLastVisibleSection

    Parameters
    ----------

    section : int
      Passed on as it is.
    """
    #  bool QHeaderViewPrivate::isLastVisibleSection(int section) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate20isLastVisibleSectionEi', section,
    )

  @overload(int)
  def rowIntersectsSelection(self, row: int) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::rowIntersectsSelection(int row)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#rowIntersectsSelection

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  bool QHeaderViewPrivate::rowIntersectsSelection(int row) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate22rowIntersectsSelectionEi', row,
    )

  @overload(int)
  def columnIntersectsSelection(self, column: int) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::columnIntersectsSelection(int
    column) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#columnIntersectsSelection

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  bool QHeaderViewPrivate::columnIntersectsSelection(int column) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate25columnIntersectsSelectionEi',
        column,
    )

  @overload(int)
  def sectionIntersectsSelection(self, logical: int) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::sectionIntersectsSelection(int
    logical) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#sectionIntersectsSelection

    Parameters
    ----------

    logical : int
      Passed on as it is.
    """
    #  bool QHeaderViewPrivate::sectionIntersectsSelection(int logical) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate26sectionIntersectsSelectionEi',
        logical,
    )

  @overload(int)
  def isRowSelected(self, row: int) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::isRowSelected(int row) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#isRowSelected

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  bool QHeaderViewPrivate::isRowSelected(int row) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate13isRowSelectedEi', row,
    )

  @overload(int)
  def isColumnSelected(self, column: int) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::isColumnSelected(int column) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#isColumnSelected

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  bool QHeaderViewPrivate::isColumnSelected(int column) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate16isColumnSelectedEi', column,
    )

  def sectionCount(self) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::sectionCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#sectionCount
    """
    #  int QHeaderViewPrivate::sectionCount() const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate12sectionCountEv',
    )

  def reverse(self) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::reverse() const'.

    Qt's own words: https://doc.qt.io/qt-6/qheaderviewprivate.html#reverse
    """
    #  bool QHeaderViewPrivate::reverse() const
    return self.uglySide.call('ritual_ZNK18QHeaderViewPrivate7reverseEv')

  @overload(int)
  def logicalIndex(self, visualIndex: int) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::logicalIndex(int visualIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#logicalIndex

    Parameters
    ----------

    visualIndex : int
      Passed on as it is.
    """
    #  int QHeaderViewPrivate::logicalIndex(int visualIndex) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate12logicalIndexEi', visualIndex,
    )

  @overload(int)
  def visualIndex(self, logicalIndex: int) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::visualIndex(int logicalIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#visualIndex

    Parameters
    ----------

    logicalIndex : int
      Passed on as it is.
    """
    #  int QHeaderViewPrivate::visualIndex(int logicalIndex) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate11visualIndexEi', logicalIndex,
    )

  @overload(int)
  def isVisualIndexHidden(self, visual: int) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::isVisualIndexHidden(int visual)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#isVisualIndexHidden

    Parameters
    ----------

    visual : int
      Passed on as it is.
    """
    #  bool QHeaderViewPrivate::isVisualIndexHidden(int visual) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate19isVisualIndexHiddenEi', visual,
    )

  def hasAutoResizeSections(self) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::hasAutoResizeSections() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#hasAutoResizeSections
    """
    #  bool QHeaderViewPrivate::hasAutoResizeSections() const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate21hasAutoResizeSectionsEv',
    )

  @overload(int)
  def sectionIsCascadable(self, visual: int) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::sectionIsCascadable(int visual)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#sectionIsCascadable

    Parameters
    ----------

    visual : int
      Passed on as it is.
    """
    #  bool QHeaderViewPrivate::sectionIsCascadable(int visual) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate19sectionIsCascadableEi', visual,
    )

  def modelSectionCount(self) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::modelSectionCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#modelSectionCount
    """
    #  int QHeaderViewPrivate::modelSectionCount() const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate17modelSectionCountEv',
    )

  @overload(int)
  def defaultSortOrderForSection(self, section: int) -> Qt.SortOrder:
    """
    Calls Qt's 'Qt::SortOrder
    QHeaderViewPrivate::defaultSortOrderForSection(int section) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#defaultSortOrderForSection

    Parameters
    ----------

    section : int
      Passed on as it is.

    Returns
    -------

    Qt.SortOrder
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.SortOrder(number)'
      gives.
    """
    #  Qt::SortOrder QHeaderViewPrivate::defaultSortOrderForSection(int
    #      section) const
    return Qt.SortOrder(self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate26defaultSortOrderForSectionEi',
        section,
    ))

  def noSectionMemoryUsage(self) -> bool:
    """
    Calls Qt's 'bool QHeaderViewPrivate::noSectionMemoryUsage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#noSectionMemoryUsage
    """
    #  bool QHeaderViewPrivate::noSectionMemoryUsage() const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate20noSectionMemoryUsageEv',
    )

  def headerLength(self) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::headerLength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#headerLength
    """
    #  int QHeaderViewPrivate::headerLength() const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate12headerLengthEv',
    )

  def sectionsHiddenToBitVector(self) -> QBitArray:
    """
    Calls Qt's 'QBitArray QHeaderViewPrivate::sectionsHiddenToBitVector()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#sectionsHiddenToBitVector

    Returns
    -------

    QBitArray
      A new cute QBitArray around the copy Qt gave back. Python owns it.
    """
    #  QBitArray QHeaderViewPrivate::sectionsHiddenToBitVector() const
    address = self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate25sectionsHiddenToBitVectorEv',
    )
    from ..QtCore import QBitArray
    return QBitArray._cuteOwning(address)

  @overload(int)
  def headerSectionSize(self, visual: int) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::headerSectionSize(int visual) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#headerSectionSize

    Parameters
    ----------

    visual : int
      Passed on as it is.
    """
    #  int QHeaderViewPrivate::headerSectionSize(int visual) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate17headerSectionSizeEi', visual,
    )

  @overload(int)
  def headerSectionPosition(self, visual: int) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::headerSectionPosition(int visual)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#headerSectionPosition

    Parameters
    ----------

    visual : int
      Passed on as it is.
    """
    #  int QHeaderViewPrivate::headerSectionPosition(int visual) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate21headerSectionPositionEi', visual,
    )

  @overload(int)
  def headerVisualIndexAt(self, position: int) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::headerVisualIndexAt(int position)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#headerVisualIndexAt

    Parameters
    ----------

    position : int
      Passed on as it is.
    """
    #  int QHeaderViewPrivate::headerVisualIndexAt(int position) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate19headerVisualIndexAtEi', position,
    )

  @overload(int)
  def headerSectionResizeMode(self, visual: int) -> QHeaderView.ResizeMode:
    """
    Calls Qt's 'QHeaderView::ResizeMode
    QHeaderViewPrivate::headerSectionResizeMode(int visual) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#headerSectionResizeMode

    Parameters
    ----------

    visual : int
      Passed on as it is.

    Returns
    -------

    QHeaderView.ResizeMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QHeaderView.ResizeMode(number)' gives.
    """
    #  QHeaderView::ResizeMode
    #      QHeaderViewPrivate::headerSectionResizeMode(int visual) const
    return QHeaderView.ResizeMode(self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate23headerSectionResizeModeEi', visual,
    ))

  @overload(int)
  def viewSectionSizeHint(self, logical: int) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::viewSectionSizeHint(int logical)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#viewSectionSizeHint

    Parameters
    ----------

    logical : int
      Passed on as it is.
    """
    #  int QHeaderViewPrivate::viewSectionSizeHint(int logical) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate19viewSectionSizeHintEi', logical,
    )

  @overload(int)
  def adjustedVisualIndex(self, visualIndex: int) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::adjustedVisualIndex(int visualIndex)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#adjustedVisualIndex

    Parameters
    ----------

    visualIndex : int
      Passed on as it is.
    """
    #  int QHeaderViewPrivate::adjustedVisualIndex(int visualIndex) const
    return self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate19adjustedVisualIndexEi', visualIndex,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @headerOffset.SET
  def _setHeaderOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::headerOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('headerOffset', value, int)
    #  writes the data member int QHeaderViewPrivate::headerOffset
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate12headerOffset', value,
    )

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QHeaderViewPrivate::orientation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation QHeaderViewPrivate::orientation
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate11orientation', value.value,
    )

  @sortIndicatorOrder.SET
  def _setSortIndicatorOrder(self, value: Qt.SortOrder) -> None:
    """
    Writes Qt's data member 'Qt::SortOrder
    QHeaderViewPrivate::sortIndicatorOrder'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.SortOrder):
      raise TypeException('sortIndicatorOrder', value, Qt.SortOrder)
    #  writes the data member Qt::SortOrder
    #      QHeaderViewPrivate::sortIndicatorOrder
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate18sortIndicatorOrder', value.value,
    )

  @sortIndicatorSection.SET
  def _setSortIndicatorSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::sortIndicatorSection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sortIndicatorSection', value, int)
    #  writes the data member int QHeaderViewPrivate::sortIndicatorSection
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate20sortIndicatorSection', value,
    )

  @sortIndicatorShown.SET
  def _setSortIndicatorShown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHeaderViewPrivate::sortIndicatorShown'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sortIndicatorShown', value, bool)
    #  writes the data member bool QHeaderViewPrivate::sortIndicatorShown
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate18sortIndicatorShown', value,
    )

  @sortIndicatorClearable.SET
  def _setSortIndicatorClearable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHeaderViewPrivate::sortIndicatorClearable'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sortIndicatorClearable', value, bool)
    #  writes the data member bool QHeaderViewPrivate::sortIndicatorClearable
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate22sortIndicatorClearable', value,
    )

  @visualIndices.SET
  def _setVisualIndices(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QHeaderViewPrivate::visualIndices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('visualIndices', value, QList[int])
    #  writes the data member QList<int> QHeaderViewPrivate::visualIndices
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate13visualIndices',
        self._valueOf(value),
    )

  @logicalIndices.SET
  def _setLogicalIndices(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QHeaderViewPrivate::logicalIndices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('logicalIndices', value, QList[int])
    #  writes the data member QList<int> QHeaderViewPrivate::logicalIndices
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate14logicalIndices',
        self._valueOf(value),
    )

  @sectionSelected.SET
  def _setSectionSelected(self, value: QBitArray) -> None:
    """
    Writes Qt's data member 'QBitArray QHeaderViewPrivate::sectionSelected'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QBitArray
    if not isinstance(value, QBitArray):
      raise TypeException('sectionSelected', value, QBitArray)
    #  writes the data member QBitArray QHeaderViewPrivate::sectionSelected
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate15sectionSelected',
        self._valueOf(value),
    )

  @hiddenSectionSize.SET
  def _setHiddenSectionSize(self, value: QHash[int, int]) -> None:
    """
    Writes Qt's data member 'QHash<int, int>
    QHeaderViewPrivate::hiddenSectionSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[int, int](value)
    if not isinstance(value, QHash[int, int]):
      raise TypeException('hiddenSectionSize', value, QHash[int, int])
    #  writes the data member QHash<int, int>
    #      QHeaderViewPrivate::hiddenSectionSize
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate17hiddenSectionSize',
        self._valueOf(value),
    )

  @cascadingSectionSize.SET
  def _setCascadingSectionSize(self, value: QHash[int, int]) -> None:
    """
    Writes Qt's data member 'QHash<int, int>
    QHeaderViewPrivate::cascadingSectionSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[int, int](value)
    if not isinstance(value, QHash[int, int]):
      raise TypeException('cascadingSectionSize', value, QHash[int, int])
    #  writes the data member QHash<int, int>
    #      QHeaderViewPrivate::cascadingSectionSize
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate20cascadingSectionSize',
        self._valueOf(value),
    )

  @cachedSizeHint.SET
  def _setCachedSizeHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QHeaderViewPrivate::cachedSizeHint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('cachedSizeHint', value, QSize)
    #  writes the data member QSize QHeaderViewPrivate::cachedSizeHint
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate14cachedSizeHint',
        self._valueOf(value),
    )

  @firstCascadingSection.SET
  def _setFirstCascadingSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::firstCascadingSection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstCascadingSection', value, int)
    #  writes the data member int QHeaderViewPrivate::firstCascadingSection
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate21firstCascadingSection', value,
    )

  @lastCascadingSection.SET
  def _setLastCascadingSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::lastCascadingSection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastCascadingSection', value, int)
    #  writes the data member int QHeaderViewPrivate::lastCascadingSection
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate20lastCascadingSection', value,
    )

  @lastPos.SET
  def _setLastPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::lastPos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastPos', value, int)
    #  writes the data member int QHeaderViewPrivate::lastPos
    self.uglySide.call('ritual_set_18QHeaderViewPrivate7lastPos', value)

  @firstPos.SET
  def _setFirstPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::firstPos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstPos', value, int)
    #  writes the data member int QHeaderViewPrivate::firstPos
    self.uglySide.call('ritual_set_18QHeaderViewPrivate8firstPos', value)

  @originalSize.SET
  def _setOriginalSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::originalSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('originalSize', value, int)
    #  writes the data member int QHeaderViewPrivate::originalSize
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate12originalSize', value,
    )

  @section.SET
  def _setSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::section'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('section', value, int)
    #  writes the data member int QHeaderViewPrivate::section
    self.uglySide.call('ritual_set_18QHeaderViewPrivate7section', value)

  @target.SET
  def _setTarget(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::target'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('target', value, int)
    #  writes the data member int QHeaderViewPrivate::target
    self.uglySide.call('ritual_set_18QHeaderViewPrivate6target', value)

  @firstPressed.SET
  def _setFirstPressed(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::firstPressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstPressed', value, int)
    #  writes the data member int QHeaderViewPrivate::firstPressed
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate12firstPressed', value,
    )

  @pressed.SET
  def _setPressed(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::pressed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressed', value, int)
    #  writes the data member int QHeaderViewPrivate::pressed
    self.uglySide.call('ritual_set_18QHeaderViewPrivate7pressed', value)

  @hover.SET
  def _setHover(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::hover'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hover', value, int)
    #  writes the data member int QHeaderViewPrivate::hover
    self.uglySide.call('ritual_set_18QHeaderViewPrivate5hover', value)

  @length.SET
  def _setLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::length'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('length', value, int)
    #  writes the data member int QHeaderViewPrivate::length
    self.uglySide.call('ritual_set_18QHeaderViewPrivate6length', value)

  @preventCursorChangeInSetOffset.SET
  def _setPreventCursorChangeInSetOffset(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHeaderViewPrivate::preventCursorChangeInSetOffset'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('preventCursorChangeInSetOffset', value, bool)
    #  writes the data member bool
    #      QHeaderViewPrivate::preventCursorChangeInSetOffset
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate30preventCursorChangeInSetOffset',
        value,
    )

  @movableSections.SET
  def _setMovableSections(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHeaderViewPrivate::movableSections'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('movableSections', value, bool)
    #  writes the data member bool QHeaderViewPrivate::movableSections
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate15movableSections', value,
    )

  @clickableSections.SET
  def _setClickableSections(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHeaderViewPrivate::clickableSections'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('clickableSections', value, bool)
    #  writes the data member bool QHeaderViewPrivate::clickableSections
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate17clickableSections', value,
    )

  @highlightSelected.SET
  def _setHighlightSelected(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHeaderViewPrivate::highlightSelected'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('highlightSelected', value, bool)
    #  writes the data member bool QHeaderViewPrivate::highlightSelected
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate17highlightSelected', value,
    )

  @stretchLastSection.SET
  def _setStretchLastSection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHeaderViewPrivate::stretchLastSection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stretchLastSection', value, bool)
    #  writes the data member bool QHeaderViewPrivate::stretchLastSection
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate18stretchLastSection', value,
    )

  @cascadingResizing.SET
  def _setCascadingResizing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHeaderViewPrivate::cascadingResizing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cascadingResizing', value, bool)
    #  writes the data member bool QHeaderViewPrivate::cascadingResizing
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate17cascadingResizing', value,
    )

  @resizeRecursionBlock.SET
  def _setResizeRecursionBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHeaderViewPrivate::resizeRecursionBlock'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('resizeRecursionBlock', value, bool)
    #  writes the data member bool QHeaderViewPrivate::resizeRecursionBlock
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate20resizeRecursionBlock', value,
    )

  @allowUserMoveOfSection0.SET
  def _setAllowUserMoveOfSection0(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHeaderViewPrivate::allowUserMoveOfSection0'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowUserMoveOfSection0', value, bool)
    #  writes the data member bool
    #      QHeaderViewPrivate::allowUserMoveOfSection0
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate23allowUserMoveOfSection0', value,
    )

  @customDefaultSectionSize.SET
  def _setCustomDefaultSectionSize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHeaderViewPrivate::customDefaultSectionSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('customDefaultSectionSize', value, bool)
    #  writes the data member bool
    #      QHeaderViewPrivate::customDefaultSectionSize
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate24customDefaultSectionSize', value,
    )

  @stretchSections.SET
  def _setStretchSections(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::stretchSections'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stretchSections', value, int)
    #  writes the data member int QHeaderViewPrivate::stretchSections
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate15stretchSections', value,
    )

  @contentsSections.SET
  def _setContentsSections(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::contentsSections'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('contentsSections', value, int)
    #  writes the data member int QHeaderViewPrivate::contentsSections
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate16contentsSections', value,
    )

  @defaultSectionSize.SET
  def _setDefaultSectionSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::defaultSectionSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('defaultSectionSize', value, int)
    #  writes the data member int QHeaderViewPrivate::defaultSectionSize
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate18defaultSectionSize', value,
    )

  @oldDefaultSectionSize.SET
  def _setOldDefaultSectionSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::oldDefaultSectionSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('oldDefaultSectionSize', value, int)
    #  writes the data member int QHeaderViewPrivate::oldDefaultSectionSize
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate21oldDefaultSectionSize', value,
    )

  @minimumSectionSize.SET
  def _setMinimumSectionSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::minimumSectionSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minimumSectionSize', value, int)
    #  writes the data member int QHeaderViewPrivate::minimumSectionSize
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate18minimumSectionSize', value,
    )

  @maximumSectionSize.SET
  def _setMaximumSectionSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::maximumSectionSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumSectionSize', value, int)
    #  writes the data member int QHeaderViewPrivate::maximumSectionSize
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate18maximumSectionSize', value,
    )

  @lastSectionSize.SET
  def _setLastSectionSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::lastSectionSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastSectionSize', value, int)
    #  writes the data member int QHeaderViewPrivate::lastSectionSize
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate15lastSectionSize', value,
    )

  @lastSectionLogicalIdx.SET
  def _setLastSectionLogicalIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::lastSectionLogicalIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastSectionLogicalIdx', value, int)
    #  writes the data member int QHeaderViewPrivate::lastSectionLogicalIdx
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate21lastSectionLogicalIdx', value,
    )

  @sectionIndicatorOffset.SET
  def _setSectionIndicatorOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHeaderViewPrivate::sectionIndicatorOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sectionIndicatorOffset', value, int)
    #  writes the data member int QHeaderViewPrivate::sectionIndicatorOffset
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate22sectionIndicatorOffset', value,
    )

  @defaultAlignment.SET
  def _setDefaultAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QHeaderViewPrivate::defaultAlignment'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('defaultAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QHeaderViewPrivate::defaultAlignment
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate16defaultAlignment', value.value,
    )

  @sectionIndicator.SET
  def _setSectionIndicator(self, value: QLabel) -> None:
    """
    Writes Qt's data member 'QLabel * QHeaderViewPrivate::sectionIndicator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLabel
    if not isinstance(value, (QLabel, NoneType)):
      raise TypeException('sectionIndicator', value, QLabel, NoneType)
    #  writes the data member QLabel * QHeaderViewPrivate::sectionIndicator
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate16sectionIndicator',
        self._addressOf(value),
    )

  @globalResizeMode.SET
  def _setGlobalResizeMode(self, value: QHeaderView.ResizeMode) -> None:
    """
    Writes Qt's data member 'QHeaderView::ResizeMode
    QHeaderViewPrivate::globalResizeMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QHeaderView.ResizeMode):
      raise TypeException('globalResizeMode', value, QHeaderView.ResizeMode)
    #  writes the data member QHeaderView::ResizeMode
    #      QHeaderViewPrivate::globalResizeMode
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate16globalResizeMode', value.value,
    )

  @sectionStartposRecalc.SET
  def _setSectionStartposRecalc(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHeaderViewPrivate::sectionStartposRecalc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sectionStartposRecalc', value, bool)
    #  writes the data member bool QHeaderViewPrivate::sectionStartposRecalc
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate21sectionStartposRecalc', value,
    )

  @resizeContentsPrecision.SET
  def _setResizeContentsPrecision(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QHeaderViewPrivate::resizeContentsPrecision'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('resizeContentsPrecision', value, int)
    #  writes the data member int QHeaderViewPrivate::resizeContentsPrecision
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate23resizeContentsPrecision', value,
    )

  @sectionItems.SET
  def _setSectionItems(self, value: QList[SectionItem]) -> None:
    """
    Writes Qt's data member 'QList<QHeaderViewPrivate::SectionItem>
    QHeaderViewPrivate::sectionItems'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QHeaderViewPrivate.SectionItem](value)
    if not isinstance(value, QList[QHeaderViewPrivate.SectionItem]):
      raise TypeException(
          'sectionItems', value, QList[QHeaderViewPrivate.SectionItem])
    #  writes the data member QList<SectionItem>
    #      QHeaderViewPrivate::sectionItems
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate12sectionItems',
        self._valueOf(value),
    )

  @headerMode.SET
  def _setHeaderMode(self, value: HeaderMode) -> None:
    """
    Writes Qt's data member 'HeaderMode QHeaderViewPrivate::headerMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, HeaderMode):
      raise TypeException('headerMode', value, HeaderMode)
    #  writes the data member HeaderMode QHeaderViewPrivate::headerMode
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate10headerMode', value.value,
    )

  @countInNoSectionItemsMode.SET
  def _setCountInNoSectionItemsMode(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QHeaderViewPrivate::countInNoSectionItemsMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('countInNoSectionItemsMode', value, int)
    #  writes the data member qsizetype
    #      QHeaderViewPrivate::countInNoSectionItemsMode
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate25countInNoSectionItemsMode', value,
    )

  @layoutChangePersistentSections.SET
  def _setLayoutChangePersistentSections(
      self,
      value: QList[LayoutChangeItem],
  ) -> None:
    """
    Writes Qt's data member 'QList<QHeaderViewPrivate::LayoutChangeItem>
    QHeaderViewPrivate::layoutChangePersistentSections'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QHeaderViewPrivate.LayoutChangeItem](value)
    if not isinstance(value, QList[QHeaderViewPrivate.LayoutChangeItem]):
      raise TypeException(
          'layoutChangePersistentSections', value, QList[QHeaderViewPrivate.LayoutChangeItem])
    #  writes the data member QList<LayoutChangeItem>
    #      QHeaderViewPrivate::layoutChangePersistentSections
    self.uglySide.call(
        'ritual_set_18QHeaderViewPrivate30layoutChangePersistentSections',
        self._valueOf(value),
    )

  @overload(int)
  def setNewLastSection(self, visualIndexForLastSection: int) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::setNewLastSection(int
    visualIndexForLastSection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#setNewLastSection

    Parameters
    ----------

    visualIndexForLastSection : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::setNewLastSection(int
    #      visualIndexForLastSection)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate17setNewLastSectionEi',
        visualIndexForLastSection,
    )

  @overload(Qt.Orientation)
  def setDefaultValues(self, o: Qt.Orientation) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::setDefaultValues(Qt::Orientation
    o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#setDefaultValues

    Parameters
    ----------

    o : Qt.Orientation
      Passed on as its number.
    """
    #  void QHeaderViewPrivate::setDefaultValues(Qt::Orientation o)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate16setDefaultValuesEN2Qt11OrientationE',
        o.value,
    )

  @overload(int, bool)
  def setVisualIndexHidden(self, visual: int, hidden: bool) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::setVisualIndexHidden(int visual,
    bool hidden)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#setVisualIndexHidden

    Parameters
    ----------

    visual : int
      Passed on as it is.

    hidden : bool
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::setVisualIndexHidden(int visual, bool hidden)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate20setVisualIndexHiddenEib',
        visual, hidden,
    )

  @overload(HeaderMode)
  def setHeaderMode(self, mode: HeaderMode) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::setHeaderMode(HeaderMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#setHeaderMode

    Parameters
    ----------

    mode : HeaderMode
      Passed on as its number.
    """
    #  void QHeaderViewPrivate::setHeaderMode(HeaderMode mode)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate13setHeaderModeE10HeaderMode',
        mode.value,
    )

  @overload(int)
  def setDefaultSectionSize(self, size: int) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::setDefaultSectionSize(int size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#setDefaultSectionSize

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::setDefaultSectionSize(int size)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate21setDefaultSectionSizeEi', size,
    )

  @overload(QBitArray)
  def setHiddenSectionsFromBitVector(self, sectionHidden: QBitArray) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::setHiddenSectionsFromBitVector(const
    QBitArray &sectionHidden)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html

    Parameters
    ----------

    sectionHidden : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.
    """
    #  void QHeaderViewPrivate::setHiddenSectionsFromBitVector(const
    #      QBitArray &sectionHidden)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate30setHiddenSectionsFromBitVectorERK9Q'
        'BitArray',
        self._valueOf(sectionHidden),
    )

  @overload(int, QHeaderView.ResizeMode)
  def setHeaderSectionResizeMode(
      self,
      visual: int,
      mode: QHeaderView.ResizeMode,
  ) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::setHeaderSectionResizeMode(int
    visual, QHeaderView::ResizeMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#setHeaderSectionResizeMode

    Parameters
    ----------

    visual : int
      Passed on as it is.

    mode : QHeaderView.ResizeMode
      Passed on as its number.
    """
    #  void QHeaderViewPrivate::setHeaderSectionResizeMode(int visual,
    #      QHeaderView::ResizeMode mode)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate26setHeaderSectionResizeModeEiN11QHea'
        'derView10ResizeModeE',
        visual, mode.value,
    )

  @overload(QHeaderView.ResizeMode)
  def setGlobalHeaderResizeMode(self, mode: QHeaderView.ResizeMode) -> None:
    """
    Calls Qt's 'void
    QHeaderViewPrivate::setGlobalHeaderResizeMode(QHeaderView::ResizeMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#setGlobalHeaderResizeMode

    Parameters
    ----------

    mode : QHeaderView.ResizeMode
      Passed on as its number.
    """
    #  void QHeaderViewPrivate::setGlobalHeaderResizeMode(QHeaderView::
    #      ResizeMode mode)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate25setGlobalHeaderResizeModeEN11QHeade'
        'rView10ResizeModeE',
        mode.value,
    )

  @overload(QScrollBar, QAbstractItemView.ScrollMode)
  @overload(NoneType, QAbstractItemView.ScrollMode)
  def setScrollOffset(
      self,
      scrollBar: Optional[QScrollBar],
      scrollMode: QAbstractItemView.ScrollMode,
  ) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::setScrollOffset(const QScrollBar
    *scrollBar, QAbstractItemView::ScrollMode scrollMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#setScrollOffset

    Parameters
    ----------

    scrollBar : Optional[QScrollBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    scrollMode : QAbstractItemView.ScrollMode
      Passed on as its number.
    """
    #  void QHeaderViewPrivate::setScrollOffset(const QScrollBar *scrollBar,
    #      QAbstractItemView::ScrollMode scrollMode)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate15setScrollOffsetEPK10QScrollBarN17QA'
        'bstractItemView10ScrollModeE',
        self._addressOf(scrollBar), scrollMode.value,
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
    'QHeaderViewPrivate::QHeaderViewPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#QHeaderViewPrivate
    """
    #  QHeaderViewPrivate::QHeaderViewPrivate()
    self._noteCreation(QHeaderViewPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QHeaderViewPrivateC1Ev',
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

  def q_func(self) -> Optional[QHeaderView]:
    """
    Calls Qt's 'QHeaderView *QHeaderViewPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qheaderviewprivate.html#q_func

    Returns
    -------

    Optional[QHeaderView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHeaderView *QHeaderViewPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QHeaderViewPrivate6q_funcEv')
    return QHeaderView._cuteAt(address)

  def restoreSizeOnPrevLastSection(self) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::restoreSizeOnPrevLastSection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html
    """
    #  void QHeaderViewPrivate::restoreSizeOnPrevLastSection()
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate28restoreSizeOnPrevLastSectionEv',
    )

  def maybeRestorePrevLastSectionAndStretchLast(self) -> None:
    """
    Calls Qt's 'void
    QHeaderViewPrivate::maybeRestorePrevLastSectionAndStretchLast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html
    """
    #  void QHeaderViewPrivate::maybeRestorePrevLastSectionAndStretchLast()
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate41maybeRestorePrevLastSectionAndStret'
        'chLastEv',
    )

  @overload(int)
  def sectionHandleAt(self, position: int) -> int:
    """
    Calls Qt's 'int QHeaderViewPrivate::sectionHandleAt(int position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#sectionHandleAt

    Parameters
    ----------

    position : int
      Passed on as it is.
    """
    #  int QHeaderViewPrivate::sectionHandleAt(int position)
    return self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate15sectionHandleAtEi', position,
    )

  @overload(int, int)
  def setupSectionIndicator(self, section: int, position: int) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::setupSectionIndicator(int section,
    int position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#setupSectionIndicator

    Parameters
    ----------

    section : int
      Passed on as it is.

    position : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::setupSectionIndicator(int section, int
    #      position)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate21setupSectionIndicatorEii',
        section, position,
    )

  @overload(int, int)
  def updateSectionIndicator(self, section: int, position: int) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::updateSectionIndicator(int section,
    int position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#updateSectionIndicator

    Parameters
    ----------

    section : int
      Passed on as it is.

    position : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::updateSectionIndicator(int section, int
    #      position)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate22updateSectionIndicatorEii',
        section, position,
    )

  @overload(int, int)
  def updateHiddenSections(
      self,
      logicalFirst: int,
      logicalLast: int,
  ) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::updateHiddenSections(int
    logicalFirst, int logicalLast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#updateHiddenSections

    Parameters
    ----------

    logicalFirst : int
      Passed on as it is.

    logicalLast : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::updateHiddenSections(int logicalFirst, int
    #      logicalLast)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate20updateHiddenSectionsEii',
        logicalFirst, logicalLast,
    )

  @overload(QHeaderView.ResizeMode)
  @overload(QHeaderView.ResizeMode, bool)
  def resizeSections(
      self,
      globalMode: QHeaderView.ResizeMode,
      useGlobalMode: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QHeaderViewPrivate::resizeSections(QHeaderView::ResizeMode globalMode,
    bool useGlobalMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#resizeSections

    Parameters
    ----------

    globalMode : QHeaderView.ResizeMode
      Passed on as its number.

    useGlobalMode : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QHeaderViewPrivate::resizeSections(QHeaderView::ResizeMode
    #      globalMode, bool useGlobalMode)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate14resizeSectionsEN11QHeaderView10Resi'
        'zeModeEb',
        globalMode.value, useGlobalMode,
    )

  @overload(QModelIndex, int, int)
  def sectionsRemoved(
      self,
      parent: QModelIndex,
      logicalFirst: int,
      logicalLast: int,
  ) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::sectionsRemoved(const QModelIndex
    &a0, int a1, int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#sectionsRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    logicalFirst : int
      Passed on as it is.

    logicalLast : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::sectionsRemoved(const QModelIndex &a0, int
    #      a1, int a2)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate15sectionsRemovedERK11QModelIndexii',
        self._valueOf(parent), logicalFirst, logicalLast,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def sectionsAboutToBeMoved(
      self,
      sourceParent: QModelIndex,
      logicalStart: int,
      logicalEnd: int,
      destinationParent: QModelIndex,
      logicalDestination: int,
  ) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::sectionsAboutToBeMoved(const
    QModelIndex &sourceParent, int logicalStart, int logicalEnd, const
    QModelIndex &destinationParent, int logicalDestination)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#sectionsAboutToBeMoved

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    logicalStart : int
      Passed on as it is.

    logicalEnd : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    logicalDestination : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::sectionsAboutToBeMoved(const QModelIndex
    #      &sourceParent, int logicalStart, int logicalEnd, const QModelIndex
    #      &destinationParent, int logicalDestination)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate22sectionsAboutToBeMovedERK11QModelIn'
        'dexiiS2_i',
        self._valueOf(sourceParent), logicalStart, logicalEnd,
        self._valueOf(destinationParent), logicalDestination,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def sectionsMoved(
      self,
      sourceParent: QModelIndex,
      logicalStart: int,
      logicalEnd: int,
      destinationParent: QModelIndex,
      logicalDestination: int,
  ) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::sectionsMoved(const QModelIndex
    &sourceParent, int logicalStart, int logicalEnd, const QModelIndex
    &destinationParent, int logicalDestination)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#sectionsMoved

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    logicalStart : int
      Passed on as it is.

    logicalEnd : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    logicalDestination : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::sectionsMoved(const QModelIndex
    #      &sourceParent, int logicalStart, int logicalEnd, const QModelIndex
    #      &destinationParent, int logicalDestination)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate13sectionsMovedERK11QModelIndexiiS2_i',
        self._valueOf(sourceParent), logicalStart, logicalEnd,
        self._valueOf(destinationParent), logicalDestination,
    )

  @overload()
  @overload(QList[QPersistentModelIndex])
  @overload(
      QList[QPersistentModelIndex], QAbstractItemModel.LayoutChangeHint,
  )
  def sectionsAboutToBeChanged(
      self,
      parents: Optional[QList[QPersistentModelIndex]] = None,
      hint: QAbstractItemModel.LayoutChangeHint = (
          QAbstractItemModel.LayoutChangeHint.NoLayoutChangeHint),
  ) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::sectionsAboutToBeChanged(const
    QList<QPersistentModelIndex> &parents,
    QAbstractItemModel::LayoutChangeHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#sectionsAboutToBeChanged

    Parameters
    ----------

    parents : Optional[QList[QPersistentModelIndex]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[QPersistentModelIndex]()' is then passed on.

    hint : QAbstractItemModel.LayoutChangeHint
      Passed on as its number. May be left out, as in Qt: it is then
      QAbstractItemModel.LayoutChangeHint.NoLayoutChangeHint.
    """
    #  void QHeaderViewPrivate::sectionsAboutToBeChanged(const
    #      QList<QPersistentModelIndex> &parents,
    #      QAbstractItemModel::LayoutChangeHint hint)
    if parents is None:
      from ..QtCore import QPersistentModelIndex
      parents = QList[QPersistentModelIndex]()
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate24sectionsAboutToBeChangedERK5QListI2'
        '1QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE',
        self._valueOf(parents), hint.value,
    )

  @overload()
  @overload(QList[QPersistentModelIndex])
  @overload(
      QList[QPersistentModelIndex], QAbstractItemModel.LayoutChangeHint,
  )
  def sectionsChanged(
      self,
      parents: Optional[QList[QPersistentModelIndex]] = None,
      hint: QAbstractItemModel.LayoutChangeHint = (
          QAbstractItemModel.LayoutChangeHint.NoLayoutChangeHint),
  ) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::sectionsChanged(const
    QList<QPersistentModelIndex> &parents,
    QAbstractItemModel::LayoutChangeHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#sectionsChanged

    Parameters
    ----------

    parents : Optional[QList[QPersistentModelIndex]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[QPersistentModelIndex]()' is then passed on.

    hint : QAbstractItemModel.LayoutChangeHint
      Passed on as its number. May be left out, as in Qt: it is then
      QAbstractItemModel.LayoutChangeHint.NoLayoutChangeHint.
    """
    #  void QHeaderViewPrivate::sectionsChanged(const
    #      QList<QPersistentModelIndex> &parents,
    #      QAbstractItemModel::LayoutChangeHint hint)
    if parents is None:
      from ..QtCore import QPersistentModelIndex
      parents = QList[QPersistentModelIndex]()
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate15sectionsChangedERK5QListI21QPersist'
        'entModelIndexEN18QAbstractItemModel16LayoutChangeHintE',
        self._valueOf(parents), hint.value,
    )

  def prepareSectionSelected(self) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::prepareSectionSelected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#prepareSectionSelected
    """
    #  void QHeaderViewPrivate::prepareSectionSelected()
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate22prepareSectionSelectedEv',
    )

  def invalidateCachedSizeHint(self) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::invalidateCachedSizeHint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#invalidateCachedSizeHint
    """
    #  void QHeaderViewPrivate::invalidateCachedSizeHint() const
    self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate24invalidateCachedSizeHintEv',
    )

  def initializeIndexMapping(self) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::initializeIndexMapping() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#initializeIndexMapping
    """
    #  void QHeaderViewPrivate::initializeIndexMapping() const
    self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate22initializeIndexMappingEv',
    )

  def clearCascadingSections(self) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::clearCascadingSections()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#clearCascadingSections
    """
    #  void QHeaderViewPrivate::clearCascadingSections()
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate22clearCascadingSectionsEv',
    )

  @overload(int, int)
  def saveCascadingSectionSize(self, visual: int, size: int) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::saveCascadingSectionSize(int visual,
    int size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#saveCascadingSectionSize

    Parameters
    ----------

    visual : int
      Passed on as it is.

    size : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::saveCascadingSectionSize(int visual, int
    #      size)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate24saveCascadingSectionSizeEii',
        visual, size,
    )

  def doDelayedResizeSections(self) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::doDelayedResizeSections()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#doDelayedResizeSections
    """
    #  void QHeaderViewPrivate::doDelayedResizeSections()
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate23doDelayedResizeSectionsEv',
    )

  def executePostedResize(self) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::executePostedResize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#executePostedResize
    """
    #  void QHeaderViewPrivate::executePostedResize() const
    self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate19executePostedResizeEv',
    )

  def disconnectModel(self) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::disconnectModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#disconnectModel
    """
    #  void QHeaderViewPrivate::disconnectModel()
    self.uglySide.call('ritual_ZN18QHeaderViewPrivate15disconnectModelEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qheaderviewprivate.html#clear
    """
    #  void QHeaderViewPrivate::clear()
    self.uglySide.call('ritual_ZN18QHeaderViewPrivate5clearEv')

  @overload(int)
  def flipSortIndicator(self, section: int) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::flipSortIndicator(int section)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#flipSortIndicator

    Parameters
    ----------

    section : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::flipSortIndicator(int section)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate17flipSortIndicatorEi', section,
    )

  @overload(int, int)
  def cascadingResize(self, visual: int, newSize: int) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::cascadingResize(int visual, int
    newSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#cascadingResize

    Parameters
    ----------

    visual : int
      Passed on as it is.

    newSize : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::cascadingResize(int visual, int newSize)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate15cascadingResizeEii', visual, newSize,
    )

  def switchToFlexibleModeWithSectionMemoryUsage(self) -> None:
    """
    Calls Qt's 'void
    QHeaderViewPrivate::switchToFlexibleModeWithSectionMemoryUsage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html
    """
    #  void QHeaderViewPrivate::switchToFlexibleModeWithSectionMemoryUsage()
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate42switchToFlexibleModeWithSectionMemo'
        'ryUsageEv',
    )

  @overload(int)
  def updateCountInNoSectionItemsMode(self, newCount: int) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::updateCountInNoSectionItemsMode(int
    newCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html

    Parameters
    ----------

    newCount : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::updateCountInNoSectionItemsMode(int newCount)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate31updateCountInNoSectionItemsModeEi',
        newCount,
    )

  @overload(int, int, int, QHeaderView.ResizeMode)
  def createSectionItems(
      self,
      start: int,
      end: int,
      sectionSize: int,
      mode: QHeaderView.ResizeMode,
  ) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::createSectionItems(int start, int
    end, int sectionSize, QHeaderView::ResizeMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#createSectionItems

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    sectionSize : int
      Passed on as it is.

    mode : QHeaderView.ResizeMode
      Passed on as its number.
    """
    #  void QHeaderViewPrivate::createSectionItems(int start, int end, int
    #      sectionSize, QHeaderView::ResizeMode mode)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate18createSectionItemsEiiiN11QHeaderVie'
        'w10ResizeModeE',
        start, end, sectionSize, mode.value,
    )

  @overload(int, int)
  def removeSectionsFromSectionItems(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::removeSectionsFromSectionItems(int
    start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::removeSectionsFromSectionItems(int start, int
    #      end)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate30removeSectionsFromSectionItemsEii',
        start, end,
    )

  @overload(int, int, int)
  def resizeSectionItem(
      self,
      visualIndex: int,
      oldSize: int,
      newSize: int,
  ) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::resizeSectionItem(int visualIndex,
    int oldSize, int newSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#resizeSectionItem

    Parameters
    ----------

    visualIndex : int
      Passed on as it is.

    oldSize : int
      Passed on as it is.

    newSize : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::resizeSectionItem(int visualIndex, int
    #      oldSize, int newSize)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate17resizeSectionItemEiii',
        visualIndex, oldSize, newSize,
    )

  def updateDefaultSectionSizeFromStyle(self) -> None:
    """
    Calls Qt's 'void
    QHeaderViewPrivate::updateDefaultSectionSizeFromStyle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html
    """
    #  void QHeaderViewPrivate::updateDefaultSectionSizeFromStyle()
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate33updateDefaultSectionSizeFromStyleEv',
    )

  def recalcSectionStartPos(self) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::recalcSectionStartPos() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#recalcSectionStartPos
    """
    #  void QHeaderViewPrivate::recalcSectionStartPos() const
    self.uglySide.call(
        'ritual_ZNK18QHeaderViewPrivate21recalcSectionStartPosEv',
    )

  @overload(int)
  def updateSectionsBeforeAfter(self, logical: int) -> None:
    """
    Calls Qt's 'void QHeaderViewPrivate::updateSectionsBeforeAfter(int
    logical)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qheaderviewprivate.html#updateSectionsBeforeAfter

    Parameters
    ----------

    logical : int
      Passed on as it is.
    """
    #  void QHeaderViewPrivate::updateSectionsBeforeAfter(int logical)
    self.uglySide.call(
        'ritual_ZN18QHeaderViewPrivate25updateSectionsBeforeAfterEi',
        logical,
    )

  @staticmethod
  def getStyleOption(*__, **_) -> Never:
    """
    Qt's 'QStyleOptionHeader QHeaderViewPrivate::getStyleOption() const':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QHeaderViewPrivate.getStyleOption' has no cute function yet. Qt's "
        "'QStyleOptionHeader QHeaderViewPrivate::getStyleOption() const': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def read(*__, **_) -> Never:
    """
    Qt's 'bool QHeaderViewPrivate::read(QDataStream &in)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: invalid operands to binary expression ('QDataStream' and
    'QList<SectionItem>').
    """
    raise NotImplementedError(
        "'QHeaderViewPrivate.read' has no cute function yet. Qt's 'bool "
        "QHeaderViewPrivate::read(QDataStream &in)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: invalid operands to binary expression "
        "('QDataStream' and 'QList<SectionItem>').")

  @staticmethod
  def write(*__, **_) -> Never:
    """
    Qt's 'void QHeaderViewPrivate::write(QDataStream &out) const': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: invalid operands to binary expression ('QDataStream'
    and 'QList<SectionItem>').
    """
    raise NotImplementedError(
        "'QHeaderViewPrivate.write' has no cute function yet. Qt's 'void "
        "QHeaderViewPrivate::write(QDataStream &out) const': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: invalid operands to binary expression "
        "('QDataStream' and 'QList<SectionItem>').")
