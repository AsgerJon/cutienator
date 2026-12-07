"""
QAbstractItemViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qabstractitemview_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAbstractItemViewPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QItemSelectionModel, QList, QMetaObject, QSet
from . import QAbstractItemView, QAbstractScrollAreaPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QEvent, QModelIndex, QPersistentModelIndex, QPoint
  from ..QtCore import QRect
  from ..QtGui import QDropEvent, QPainter, QPixmap, QRegion
  from . import QAbstractItemDelegate, QEditorInfo, QItemViewPaintPair
  from . import QStyleOptionViewItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractItemDelegate = WAIT['QAbstractItemDelegate']
  QDropEvent = WAIT['QDropEvent']
  QEvent = WAIT['QEvent']
  QModelIndex = WAIT['QModelIndex']
  QPainter = WAIT['QPainter']
  QPersistentModelIndex = WAIT['QPersistentModelIndex']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QRegion = WAIT['QRegion']
  QStyleOptionViewItem = WAIT['QStyleOptionViewItem']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractItemViewPrivate(QAbstractScrollAreaPrivate):
  """
  The cute side of Qt's QAbstractItemViewPrivate: a plain Python object
  standing in front of one C++ QAbstractItemViewPrivate.

  It is built on the cute 'QAbstractScrollAreaPrivate', as Qt's
  QAbstractItemViewPrivate is built on Qt's QAbstractScrollAreaPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractItemViewPrivate that has a ritual and that
  Python can call so far, 74 names in all: 'q_func', 'init', 'rowsRemoved',
  'rowsInserted', 'columnsAboutToBeRemoved', 'columnsRemoved',
  'columnsInserted', 'modelDestroyed', 'layoutChanged', 'rowsMoved',
  'columnsMoved', 'intersectedRect', 'headerDataChanged',
  'scrollerStateChanged', 'fetchMore', 'shouldEdit', 'shouldForwardEvent',
  'shouldAutoScroll', 'doDelayedItemsLayout', 'interruptDelayedItemsLayout',
  'updateGeometry', 'startAutoScroll', 'stopAutoScroll', 'dropOn',
  'droppingOnItself', 'editor', 'sendDelegateEvent', 'openEditor',
  'updateEditorData', 'selectAllInEditor', 'multiSelectionCommand',
  'extendedSelectionCommand', 'contiguousSelectionCommand', 'selectAll',
  'setHoverIndex', 'checkMouseMove', 'selectionBehaviorFlags', 'position',
  'canDrop', 'paintDropIndicator', 'draggablePaintPairs',
  'adjustViewOptionsForIndex', 'releaseEditor', 'executePostedLayout',
  'setDirtyRegion', 'scrollDirtyRegion', 'scrollContentsBy',
  'updateDirtyRegion', 'clearOrRemove', 'checkPersistentEditorFocus',
  'renderToPixmap', 'offset', 'editorForIndex', 'hasEditor',
  'indexForEditor', 'addEditor', 'removeEditor', 'isAnimating',
  'isIndexValid', 'isIndexSelectable', 'isIndexEnabled',
  'isIndexDropEnabled', 'isIndexDragEnabled', 'selectionAllowed',
  'accessibleChildIndex', 'updateItemAccessibility', 'contentsOffset',
  'delegateRefCount', 'isPersistent', 'selectedDraggableIndexes',
  'maybeStartDrag', 'doDelayedReset', 'visualRect', 'delegateForIndex'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractItemViewPrivate that Python can read are attributes, 63 in all:
  'model', 'itemDelegate', 'selectionModel', 'ctrlDragSelectionFlag',
  'noSelectionOnMousePress', 'selectionMode', 'selectionBehavior',
  'editorIndexHash', 'indexEditorHash', 'persistent',
  'currentlyCommittingEditor', 'lastEditedIndex', 'pressClosedEditor',
  'waitForIMCommit', 'enteredIndex', 'pressedIndex',
  'currentSelectionStartIndex', 'pressedModifiers', 'pressedPosition',
  'draggedPosition', 'pressedAlreadySelected', 'releaseFromDoubleClick',
  'viewportEnteredNeeded', 'state', 'stateBeforeAnimation', 'editTriggers',
  'lastTrigger', 'root', 'hover', 'tabKeyNavigation', 'showDropIndicator',
  'dropIndicatorRect', 'dragEnabled', 'dragDropMode', 'overwrite',
  'dropEventMoved', 'dropIndicatorPosition', 'defaultDropAction',
  'keyboardInput', 'keyboardInputTime', 'keyboardSearchFlags', 'autoScroll',
  'autoScrollMargin', 'autoScrollCount', 'shouldScrollToCurrentOnShow',
  'shouldClearStatusTip', 'alternatingColors', 'iconSize', 'textElideMode',
  'updateRegion', 'scrollDelayOffset', 'verticalScrollMode',
  'horizontalScrollMode', 'oldSelection', 'oldCurrent', 'currentIndexSet',
  'wrapItemText', 'delayedPendingLayout', 'moveCursorUpdatedView',
  'verticalScrollModeSet', 'horizontalScrollModeSet', 'updateThreshold',
  'scollerConnection'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractItemView *QAbstractItemViewPrivate::q_func() const':
    takes in Python what 'QAbstractItemView
    *QAbstractItemViewPrivate::q_func()' takes.
  - Qt's 'QAbstractItemViewPrivate::~QAbstractItemViewPrivate()': the
    destructor: Python never removes a C++ QAbstractItemViewPrivate.
  - Qt's 'writes the data member QPointer<QAbstractItemDelegate>
    QAbstractItemViewPrivate::itemDelegate': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QItemSelectionModel>
    QAbstractItemViewPrivate::selectionModel': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 82 functions Qt declares: 3 leans on 'QAbstractItemViewPrivate; 1
  Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file.

  What to expect
  --------------

  - The C++ QAbstractItemViewPrivate is created at the first use, not by
    'QAbstractItemViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractItemViewPrivate.
  - Each name of Qt's QAbstractItemViewPrivate that has no cute function yet,
    'connectDelegate', 'delegateSizeHintChanged', 'disconnectAll',
    'disconnectDelegate', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  - A class of a program built on QAbstractItemViewPrivate writes a function
    of '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractItemViewPrivate'

  #  A C++ QAbstractItemViewPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractItemViewPrivate'

  #  The functions Qt calls itself that QAbstractItemViewPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'rowsRemoved': (
          ('_ZN24QAbstractItemViewPrivate11rowsRemovedERK11QModelIndexii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'rowsInserted': (
          ('_ZN24QAbstractItemViewPrivate12rowsInsertedERK11QModelIndexii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'columnsAboutToBeRemoved': (
          ('_ZN24QAbstractItemViewPrivate23columnsAboutToBeRemovedERK11QMod'
           'elIndexii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'columnsRemoved': (
          ('_ZN24QAbstractItemViewPrivate14columnsRemovedERK11QModelIndexii',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'columnsInserted': (
          ('_ZN24QAbstractItemViewPrivate15columnsInsertedERK11QModelIndexi'
           'i',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'modelDestroyed': (
          ('_ZN24QAbstractItemViewPrivate14modelDestroyedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'layoutChanged': (
          ('_ZN24QAbstractItemViewPrivate13layoutChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'rowsMoved': (
          ('_ZN24QAbstractItemViewPrivate9rowsMovedERK11QModelIndexiiS2_i',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
           )),
      ),
      'columnsMoved': (
          ('_ZN24QAbstractItemViewPrivate12columnsMovedERK11QModelIndexiiS2'
           '_i',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QModelIndex'),
               ('int', 'number', ''),
           )),
      ),
      'intersectedRect': (
          ('_ZNK24QAbstractItemViewPrivate15intersectedRectE5QRectRK11QMode'
           'lIndexS3_',
           ('address', 'value', 'QtCore:QRect'),
           (
               ('address', 'value', 'QtCore:QRect'),
               ('address', 'value', 'QtCore:QModelIndex'),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'dropOn': (
          ('_ZN24QAbstractItemViewPrivate6dropOnEP10QDropEventPiS2_P11QMode'
           'lIndex',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QDropEvent'),
               ('address', 'number given back', 'int'),
               ('address', 'number given back', 'int'),
               ('address', 'address', 'QtCore:QModelIndex'),
           )),
      ),
      'selectAll': (
          ('_ZN24QAbstractItemViewPrivate9selectAllE6QFlagsIN19QItemSelecti'
           'onModel13SelectionFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags', 'QtCore:QItemSelectionModel.SelectionFlag'),
           )),
      ),
      'position': (
          ('_ZNK24QAbstractItemViewPrivate8positionERK6QPointRK5QRectRK11QM'
           'odelIndex',
           ('int', 'enum',
            'QtWidgets:QAbstractItemView.DropIndicatorPosition'),
           (
               ('address', 'value', 'QtCore:QPoint'),
               ('address', 'value', 'QtCore:QRect'),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'draggablePaintPairs': (
          ('_ZNK24QAbstractItemViewPrivate19draggablePaintPairsERK5QListI11'
           'QModelIndexEP5QRect',
           ('address', 'list', 'QList|QtWidgets:QItemViewPaintPair'),
           (
               ('address', 'list', 'QList|QtCore:QModelIndex'),
               ('address', 'address', 'QtCore:QRect'),
           )),
      ),
      'adjustViewOptionsForIndex': (
          ('_ZNK24QAbstractItemViewPrivate25adjustViewOptionsForIndexEP20QS'
           'tyleOptionViewItemRK11QModelIndex',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QStyleOptionViewItem'),
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'selectionAllowed': (
          ('_ZNK24QAbstractItemViewPrivate16selectionAllowedERK11QModelInde'
           'x',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'accessibleChildIndex': (
          ('_ZNK24QAbstractItemViewPrivate20accessibleChildIndexERK11QModel'
           'Index',
           ('int', 'number', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
      'visualRect': (
          ('_ZNK24QAbstractItemViewPrivate10visualRectERK11QModelIndex',
           ('address', 'value', 'QtCore:QRect'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractItemViewPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  model = Field()
  itemDelegate = Field()
  selectionModel = Field()
  ctrlDragSelectionFlag = Field()
  noSelectionOnMousePress = Field()
  selectionMode = Field()
  selectionBehavior = Field()
  editorIndexHash = Field()
  indexEditorHash = Field()
  persistent = Field()
  currentlyCommittingEditor = Field()
  lastEditedIndex = Field()
  pressClosedEditor = Field()
  waitForIMCommit = Field()
  enteredIndex = Field()
  pressedIndex = Field()
  currentSelectionStartIndex = Field()
  pressedModifiers = Field()
  pressedPosition = Field()
  draggedPosition = Field()
  pressedAlreadySelected = Field()
  releaseFromDoubleClick = Field()
  viewportEnteredNeeded = Field()
  state = Field()
  stateBeforeAnimation = Field()
  editTriggers = Field()
  lastTrigger = Field()
  root = Field()
  hover = Field()
  tabKeyNavigation = Field()
  showDropIndicator = Field()
  dropIndicatorRect = Field()
  dragEnabled = Field()
  dragDropMode = Field()
  overwrite = Field()
  dropEventMoved = Field()
  dropIndicatorPosition = Field()
  defaultDropAction = Field()
  keyboardInput = Field()
  keyboardInputTime = Field()
  keyboardSearchFlags = Field()
  autoScroll = Field()
  autoScrollMargin = Field()
  autoScrollCount = Field()
  shouldScrollToCurrentOnShow = Field()
  shouldClearStatusTip = Field()
  alternatingColors = Field()
  iconSize = Field()
  textElideMode = Field()
  updateRegion = Field()
  scrollDelayOffset = Field()
  verticalScrollMode = Field()
  horizontalScrollMode = Field()
  oldSelection = Field()
  oldCurrent = Field()
  currentIndexSet = Field()
  wrapItemText = Field()
  delayedPendingLayout = Field()
  moveCursorUpdatedView = Field()
  verticalScrollModeSet = Field()
  horizontalScrollModeSet = Field()
  updateThreshold = Field()
  scollerConnection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.GET
  def _getModel(self) -> Optional[QAbstractItemModel]:
    """
    Reads Qt's data member 'QAbstractItemModel *
    QAbstractItemViewPrivate::model'.
    """
    #  reads the data member QAbstractItemModel *
    #      QAbstractItemViewPrivate::model
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate5model',
    )
    from ..QtCore import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  @itemDelegate.GET
  def _getItemDelegate(self) -> Optional[QAbstractItemDelegate]:
    """
    Reads Qt's data member 'QPointer<QAbstractItemDelegate>
    QAbstractItemViewPrivate::itemDelegate'.
    """
    #  reads the data member QPointer<QAbstractItemDelegate>
    #      QAbstractItemViewPrivate::itemDelegate
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate12itemDelegate',
    )
    from . import QAbstractItemDelegate
    return QAbstractItemDelegate._cuteAt(address)

  @selectionModel.GET
  def _getSelectionModel(self) -> Optional[QItemSelectionModel]:
    """
    Reads Qt's data member 'QPointer<QItemSelectionModel>
    QAbstractItemViewPrivate::selectionModel'.
    """
    #  reads the data member QPointer<QItemSelectionModel>
    #      QAbstractItemViewPrivate::selectionModel
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate14selectionModel',
    )
    return QItemSelectionModel._cuteAt(address)

  @ctrlDragSelectionFlag.GET
  def _getCtrlDragSelectionFlag(self) -> QItemSelectionModel.SelectionFlag:
    """
    Reads Qt's data member 'QItemSelectionModel::SelectionFlag
    QAbstractItemViewPrivate::ctrlDragSelectionFlag'.
    """
    #  reads the data member QItemSelectionModel::SelectionFlag
    #      QAbstractItemViewPrivate::ctrlDragSelectionFlag
    return QItemSelectionModel.SelectionFlag(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate21ctrlDragSelectionFlag',
    ))

  @noSelectionOnMousePress.GET
  def _getNoSelectionOnMousePress(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::noSelectionOnMousePress'.
    """
    #  reads the data member bool
    #      QAbstractItemViewPrivate::noSelectionOnMousePress
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate23noSelectionOnMousePress',
    )

  @selectionMode.GET
  def _getSelectionMode(self) -> QAbstractItemView.SelectionMode:
    """
    Reads Qt's data member 'QAbstractItemView::SelectionMode
    QAbstractItemViewPrivate::selectionMode'.
    """
    #  reads the data member QAbstractItemView::SelectionMode
    #      QAbstractItemViewPrivate::selectionMode
    return QAbstractItemView.SelectionMode(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate13selectionMode',
    ))

  @selectionBehavior.GET
  def _getSelectionBehavior(self) -> QAbstractItemView.SelectionBehavior:
    """
    Reads Qt's data member 'QAbstractItemView::SelectionBehavior
    QAbstractItemViewPrivate::selectionBehavior'.
    """
    #  reads the data member QAbstractItemView::SelectionBehavior
    #      QAbstractItemViewPrivate::selectionBehavior
    return QAbstractItemView.SelectionBehavior(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate17selectionBehavior',
    ))

  @editorIndexHash.GET
  def _getEditorIndexHash(self) -> QHash[QWidget, QPersistentModelIndex]:
    """
    Reads Qt's data member 'QEditorIndexHash
    QAbstractItemViewPrivate::editorIndexHash' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QEditorIndexHash
    #      QAbstractItemViewPrivate::editorIndexHash
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate15editorIndexHash',
    )
    from ..QtCore import QPersistentModelIndex
    return QHash[QWidget, QPersistentModelIndex]._cuteInside(address, self)

  @indexEditorHash.GET
  def _getIndexEditorHash(self) -> QHash[QPersistentModelIndex, QEditorInfo]:
    """
    Reads Qt's data member 'QIndexEditorHash
    QAbstractItemViewPrivate::indexEditorHash' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QIndexEditorHash
    #      QAbstractItemViewPrivate::indexEditorHash
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate15indexEditorHash',
    )
    from . import QEditorInfo
    return QHash[QPersistentModelIndex, QEditorInfo]._cuteInside(address, self)

  @persistent.GET
  def _getPersistent(self) -> QSet[QWidget]:
    """
    Reads Qt's data member 'QSet<QWidget *>
    QAbstractItemViewPrivate::persistent' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QWidget *>
    #      QAbstractItemViewPrivate::persistent
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate10persistent',
    )
    from . import QWidget
    return QSet[QWidget]._cuteInside(address, self)

  @currentlyCommittingEditor.GET
  def _getCurrentlyCommittingEditor(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    QAbstractItemViewPrivate::currentlyCommittingEditor'.
    """
    #  reads the data member QWidget *
    #      QAbstractItemViewPrivate::currentlyCommittingEditor
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate25currentlyCommittingEditor',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @lastEditedIndex.GET
  def _getLastEditedIndex(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::lastEditedIndex' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::lastEditedIndex
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate15lastEditedIndex',
    )
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  @pressClosedEditor.GET
  def _getPressClosedEditor(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::pressClosedEditor'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::pressClosedEditor
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate17pressClosedEditor',
    )

  @waitForIMCommit.GET
  def _getWaitForIMCommit(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractItemViewPrivate::waitForIMCommit'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::waitForIMCommit
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate15waitForIMCommit',
    )

  @enteredIndex.GET
  def _getEnteredIndex(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::enteredIndex' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::enteredIndex
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate12enteredIndex',
    )
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  @pressedIndex.GET
  def _getPressedIndex(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::pressedIndex' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::pressedIndex
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate12pressedIndex',
    )
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  @currentSelectionStartIndex.GET
  def _getCurrentSelectionStartIndex(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::currentSelectionStartIndex' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QAbstractItemViewPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::currentSelectionStartIndex
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate26currentSelectionStartIndex',
    )
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  @pressedModifiers.GET
  def _getPressedModifiers(self) -> Qt.KeyboardModifiers:
    """
    Reads Qt's data member 'Qt::KeyboardModifiers
    QAbstractItemViewPrivate::pressedModifiers'.
    """
    #  reads the data member Qt::KeyboardModifiers
    #      QAbstractItemViewPrivate::pressedModifiers
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate16pressedModifiers',
    ))

  @pressedPosition.GET
  def _getPressedPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QAbstractItemViewPrivate::pressedPosition'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractItemViewPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPoint QAbstractItemViewPrivate::pressedPosition
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate15pressedPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @draggedPosition.GET
  def _getDraggedPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QAbstractItemViewPrivate::draggedPosition'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractItemViewPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPoint QAbstractItemViewPrivate::draggedPosition
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate15draggedPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @pressedAlreadySelected.GET
  def _getPressedAlreadySelected(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::pressedAlreadySelected'.
    """
    #  reads the data member bool
    #      QAbstractItemViewPrivate::pressedAlreadySelected
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate22pressedAlreadySelected',
    )

  @releaseFromDoubleClick.GET
  def _getReleaseFromDoubleClick(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::releaseFromDoubleClick'.
    """
    #  reads the data member bool
    #      QAbstractItemViewPrivate::releaseFromDoubleClick
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate22releaseFromDoubleClick',
    )

  @viewportEnteredNeeded.GET
  def _getViewportEnteredNeeded(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::viewportEnteredNeeded'.
    """
    #  reads the data member bool
    #      QAbstractItemViewPrivate::viewportEnteredNeeded
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate21viewportEnteredNeeded',
    )

  @state.GET
  def _getState(self) -> QAbstractItemView.State:
    """
    Reads Qt's data member 'QAbstractItemView::State
    QAbstractItemViewPrivate::state'.
    """
    #  reads the data member QAbstractItemView::State
    #      QAbstractItemViewPrivate::state
    return QAbstractItemView.State(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate5state',
    ))

  @stateBeforeAnimation.GET
  def _getStateBeforeAnimation(self) -> QAbstractItemView.State:
    """
    Reads Qt's data member 'QAbstractItemView::State
    QAbstractItemViewPrivate::stateBeforeAnimation'.
    """
    #  reads the data member QAbstractItemView::State
    #      QAbstractItemViewPrivate::stateBeforeAnimation
    return QAbstractItemView.State(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate20stateBeforeAnimation',
    ))

  @editTriggers.GET
  def _getEditTriggers(self) -> QAbstractItemView.EditTriggers:
    """
    Reads Qt's data member 'QAbstractItemView::EditTriggers
    QAbstractItemViewPrivate::editTriggers'.
    """
    #  reads the data member QAbstractItemView::EditTriggers
    #      QAbstractItemViewPrivate::editTriggers
    return QAbstractItemView.EditTriggers(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate12editTriggers',
    ))

  @lastTrigger.GET
  def _getLastTrigger(self) -> QAbstractItemView.EditTrigger:
    """
    Reads Qt's data member 'QAbstractItemView::EditTrigger
    QAbstractItemViewPrivate::lastTrigger'.
    """
    #  reads the data member QAbstractItemView::EditTrigger
    #      QAbstractItemViewPrivate::lastTrigger
    return QAbstractItemView.EditTrigger(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate11lastTrigger',
    ))

  @root.GET
  def _getRoot(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::root' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::root
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate4root',
    )
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  @hover.GET
  def _getHover(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::hover' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::hover
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate5hover',
    )
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  @tabKeyNavigation.GET
  def _getTabKeyNavigation(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractItemViewPrivate::tabKeyNavigation'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::tabKeyNavigation
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate16tabKeyNavigation',
    )

  @showDropIndicator.GET
  def _getShowDropIndicator(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::showDropIndicator'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::showDropIndicator
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate17showDropIndicator',
    )

  @dropIndicatorRect.GET
  def _getDropIndicatorRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QAbstractItemViewPrivate::dropIndicatorRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRect
    #      QAbstractItemViewPrivate::dropIndicatorRect
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate17dropIndicatorRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @dragEnabled.GET
  def _getDragEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractItemViewPrivate::dragEnabled'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::dragEnabled
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate11dragEnabled',
    )

  @dragDropMode.GET
  def _getDragDropMode(self) -> QAbstractItemView.DragDropMode:
    """
    Reads Qt's data member 'QAbstractItemView::DragDropMode
    QAbstractItemViewPrivate::dragDropMode'.
    """
    #  reads the data member QAbstractItemView::DragDropMode
    #      QAbstractItemViewPrivate::dragDropMode
    return QAbstractItemView.DragDropMode(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate12dragDropMode',
    ))

  @overwrite.GET
  def _getOverwrite(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractItemViewPrivate::overwrite'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::overwrite
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate9overwrite',
    )

  @dropEventMoved.GET
  def _getDropEventMoved(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractItemViewPrivate::dropEventMoved'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::dropEventMoved
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate14dropEventMoved',
    )

  @dropIndicatorPosition.GET
  def _getDropIndicatorPosition(
      self,
  ) -> QAbstractItemView.DropIndicatorPosition:
    """
    Reads Qt's data member 'QAbstractItemView::DropIndicatorPosition
    QAbstractItemViewPrivate::dropIndicatorPosition'.
    """
    #  reads the data member QAbstractItemView::DropIndicatorPosition
    #      QAbstractItemViewPrivate::dropIndicatorPosition
    return QAbstractItemView.DropIndicatorPosition(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate21dropIndicatorPosition',
    ))

  @defaultDropAction.GET
  def _getDefaultDropAction(self) -> Qt.DropAction:
    """
    Reads Qt's data member 'Qt::DropAction
    QAbstractItemViewPrivate::defaultDropAction'.
    """
    #  reads the data member Qt::DropAction
    #      QAbstractItemViewPrivate::defaultDropAction
    return Qt.DropAction(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate17defaultDropAction',
    ))

  @keyboardInput.GET
  def _getKeyboardInput(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractItemViewPrivate::keyboardInput'.
    """
    #  reads the data member QString QAbstractItemViewPrivate::keyboardInput
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate13keyboardInput',
    )

  @keyboardInputTime.GET
  def _getKeyboardInputTime(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QAbstractItemViewPrivate::keyboardInputTime' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      QAbstractItemViewPrivate::keyboardInputTime
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate17keyboardInputTime',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @keyboardSearchFlags.GET
  def _getKeyboardSearchFlags(self) -> Qt.MatchFlags:
    """
    Reads Qt's data member 'Qt::MatchFlags
    QAbstractItemViewPrivate::keyboardSearchFlags'.
    """
    #  reads the data member Qt::MatchFlags
    #      QAbstractItemViewPrivate::keyboardSearchFlags
    return Qt.MatchFlags(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate19keyboardSearchFlags',
    ))

  @autoScroll.GET
  def _getAutoScroll(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractItemViewPrivate::autoScroll'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::autoScroll
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate10autoScroll',
    )

  @autoScrollMargin.GET
  def _getAutoScrollMargin(self) -> int:
    """
    Reads Qt's data member 'int QAbstractItemViewPrivate::autoScrollMargin'.
    """
    #  reads the data member int QAbstractItemViewPrivate::autoScrollMargin
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate16autoScrollMargin',
    )

  @autoScrollCount.GET
  def _getAutoScrollCount(self) -> int:
    """
    Reads Qt's data member 'int QAbstractItemViewPrivate::autoScrollCount'.
    """
    #  reads the data member int QAbstractItemViewPrivate::autoScrollCount
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate15autoScrollCount',
    )

  @shouldScrollToCurrentOnShow.GET
  def _getShouldScrollToCurrentOnShow(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::shouldScrollToCurrentOnShow'.
    """
    #  reads the data member bool
    #      QAbstractItemViewPrivate::shouldScrollToCurrentOnShow
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate27shouldScrollToCurrentOnShow',
    )

  @shouldClearStatusTip.GET
  def _getShouldClearStatusTip(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::shouldClearStatusTip'.
    """
    #  reads the data member bool
    #      QAbstractItemViewPrivate::shouldClearStatusTip
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate20shouldClearStatusTip',
    )

  @alternatingColors.GET
  def _getAlternatingColors(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::alternatingColors'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::alternatingColors
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate17alternatingColors',
    )

  @iconSize.GET
  def _getIconSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QAbstractItemViewPrivate::iconSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractItemViewPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QAbstractItemViewPrivate::iconSize
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate8iconSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @textElideMode.GET
  def _getTextElideMode(self) -> Qt.TextElideMode:
    """
    Reads Qt's data member 'Qt::TextElideMode
    QAbstractItemViewPrivate::textElideMode'.
    """
    #  reads the data member Qt::TextElideMode
    #      QAbstractItemViewPrivate::textElideMode
    return Qt.TextElideMode(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate13textElideMode',
    ))

  @updateRegion.GET
  def _getUpdateRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QAbstractItemViewPrivate::updateRegion'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractItemViewPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRegion QAbstractItemViewPrivate::updateRegion
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate12updateRegion',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @scrollDelayOffset.GET
  def _getScrollDelayOffset(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    QAbstractItemViewPrivate::scrollDelayOffset' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint
    #      QAbstractItemViewPrivate::scrollDelayOffset
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate17scrollDelayOffset',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @verticalScrollMode.GET
  def _getVerticalScrollMode(self) -> QAbstractItemView.ScrollMode:
    """
    Reads Qt's data member 'QAbstractItemView::ScrollMode
    QAbstractItemViewPrivate::verticalScrollMode'.
    """
    #  reads the data member QAbstractItemView::ScrollMode
    #      QAbstractItemViewPrivate::verticalScrollMode
    return QAbstractItemView.ScrollMode(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate18verticalScrollMode',
    ))

  @horizontalScrollMode.GET
  def _getHorizontalScrollMode(self) -> QAbstractItemView.ScrollMode:
    """
    Reads Qt's data member 'QAbstractItemView::ScrollMode
    QAbstractItemViewPrivate::horizontalScrollMode'.
    """
    #  reads the data member QAbstractItemView::ScrollMode
    #      QAbstractItemViewPrivate::horizontalScrollMode
    return QAbstractItemView.ScrollMode(self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate20horizontalScrollMode',
    ))

  @oldSelection.GET
  def _getOldSelection(self) -> QItemSelection:
    """
    Reads Qt's data member 'QItemSelection
    QAbstractItemViewPrivate::oldSelection' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QItemSelection
    #      QAbstractItemViewPrivate::oldSelection
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate12oldSelection',
    )
    from ..QtCore import QItemSelection
    return QItemSelection._cuteInside(address, self)

  @oldCurrent.GET
  def _getOldCurrent(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex QAbstractItemViewPrivate::oldCurrent'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractItemViewPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QModelIndex QAbstractItemViewPrivate::oldCurrent
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate10oldCurrent',
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteInside(address, self)

  @currentIndexSet.GET
  def _getCurrentIndexSet(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractItemViewPrivate::currentIndexSet'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::currentIndexSet
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate15currentIndexSet',
    )

  @wrapItemText.GET
  def _getWrapItemText(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractItemViewPrivate::wrapItemText'.
    """
    #  reads the data member bool QAbstractItemViewPrivate::wrapItemText
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate12wrapItemText',
    )

  @delayedPendingLayout.GET
  def _getDelayedPendingLayout(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::delayedPendingLayout'.
    """
    #  reads the data member bool
    #      QAbstractItemViewPrivate::delayedPendingLayout
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate20delayedPendingLayout',
    )

  @moveCursorUpdatedView.GET
  def _getMoveCursorUpdatedView(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::moveCursorUpdatedView'.
    """
    #  reads the data member bool
    #      QAbstractItemViewPrivate::moveCursorUpdatedView
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate21moveCursorUpdatedView',
    )

  @verticalScrollModeSet.GET
  def _getVerticalScrollModeSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::verticalScrollModeSet'.
    """
    #  reads the data member bool
    #      QAbstractItemViewPrivate::verticalScrollModeSet
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate21verticalScrollModeSet',
    )

  @horizontalScrollModeSet.GET
  def _getHorizontalScrollModeSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemViewPrivate::horizontalScrollModeSet'.
    """
    #  reads the data member bool
    #      QAbstractItemViewPrivate::horizontalScrollModeSet
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate23horizontalScrollModeSet',
    )

  @updateThreshold.GET
  def _getUpdateThreshold(self) -> int:
    """
    Reads Qt's data member 'int QAbstractItemViewPrivate::updateThreshold'.
    """
    #  reads the data member int QAbstractItemViewPrivate::updateThreshold
    return self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate15updateThreshold',
    )

  @scollerConnection.GET
  def _getScollerConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QAbstractItemViewPrivate::scollerConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractItemViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QAbstractItemViewPrivate::scollerConnection
    address = self.uglySide.call(
        'ritual_get_24QAbstractItemViewPrivate17scollerConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @overload(QRect, QModelIndex, QModelIndex)
  def intersectedRect(
      self,
      rect: QRect,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
  ) -> QRect:
    """
    Calls Qt's 'QRect QAbstractItemViewPrivate::intersectedRect(const QRect
    rect, const QModelIndex &topLeft, const QModelIndex &bottomRight) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#intersectedRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QAbstractItemViewPrivate::intersectedRect(const QRect rect,
    #      const QModelIndex &topLeft, const QModelIndex &bottomRight) const
    ritual = (
        'ritual_ZNK24QAbstractItemViewPrivate15intersectedRectE5QRectRK11QM'
        'odelIndexS3_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QAbstractItemViewPrivate15intersectedRectE5QRect'
          'RK11QModelIndexS3_')
    address = self.uglySide.call(
        ritual,
        self._valueOf(rect), self._valueOf(topLeft),
        self._valueOf(bottomRight),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QAbstractItemView.EditTrigger, QModelIndex)
  def shouldEdit(
      self,
      trigger: QAbstractItemView.EditTrigger,
      index: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool
    QAbstractItemViewPrivate::shouldEdit(QAbstractItemView::EditTrigger
    trigger, const QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#shouldEdit

    Parameters
    ----------

    trigger : QAbstractItemView.EditTrigger
      Passed on as its number.

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemViewPrivate::shouldEdit(QAbstractItemView::
    #      EditTrigger trigger, const QModelIndex &index) const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate10shouldEditEN17QAbstractItemV'
        'iew11EditTriggerERK11QModelIndex',
        trigger.value, self._valueOf(index),
    )

  @overload(QAbstractItemView.EditTrigger, QEvent)
  @overload(QAbstractItemView.EditTrigger, NoneType)
  def shouldForwardEvent(
      self,
      trigger: QAbstractItemView.EditTrigger,
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QAbstractItemViewPrivate::shouldForwardEvent(QAbstractItemView::
    EditTrigger trigger, const QEvent *event) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#shouldForwardEvent

    Parameters
    ----------

    trigger : QAbstractItemView.EditTrigger
      Passed on as its number.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractItemViewPrivate::shouldForwardEvent(QAbstractItemView::
    #      EditTrigger trigger, const QEvent *event) const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate18shouldForwardEventEN17QAbstr'
        'actItemView11EditTriggerEPK6QEvent',
        trigger.value, self._addressOf(event),
    )

  @overload(QPoint)
  def shouldAutoScroll(self, pos: QPoint) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::shouldAutoScroll(const QPoint
    &pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#shouldAutoScroll

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool QAbstractItemViewPrivate::shouldAutoScroll(const QPoint &pos)
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate16shouldAutoScrollERK6QPoint',
        self._valueOf(pos),
    )

  @overload(QModelIndex, QEvent)
  @overload(QModelIndex, NoneType)
  def sendDelegateEvent(
      self,
      index: QModelIndex,
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::sendDelegateEvent(const
    QModelIndex &index, QEvent *event) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#sendDelegateEvent

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractItemViewPrivate::sendDelegateEvent(const QModelIndex
    #      &index, QEvent *event) const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate17sendDelegateEventERK11QModel'
        'IndexP6QEvent',
        self._valueOf(index), self._addressOf(event),
    )

  @overload(QModelIndex, QEvent)
  @overload(QModelIndex, NoneType)
  def multiSelectionCommand(
      self,
      index: QModelIndex,
      event: Optional[QEvent],
  ) -> QItemSelectionModel.SelectionFlags:
    """
    Calls Qt's 'QItemSelectionModel::SelectionFlags
    QAbstractItemViewPrivate::multiSelectionCommand(const QModelIndex &index,
    const QEvent *event) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QItemSelectionModel.SelectionFlags
      The value standing for the combination Qt gave back.
    """
    #  QItemSelectionModel::SelectionFlags
    #      QAbstractItemViewPrivate::multiSelectionCommand(const QModelIndex
    #      &index, const QEvent *event) const
    return QItemSelectionModel.SelectionFlags(self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate21multiSelectionCommandERK11QM'
        'odelIndexPK6QEvent',
        self._valueOf(index), self._addressOf(event),
    ))

  @overload(QModelIndex, QEvent)
  @overload(QModelIndex, NoneType)
  def extendedSelectionCommand(
      self,
      index: QModelIndex,
      event: Optional[QEvent],
  ) -> QItemSelectionModel.SelectionFlags:
    """
    Calls Qt's 'QItemSelectionModel::SelectionFlags
    QAbstractItemViewPrivate::extendedSelectionCommand(const QModelIndex
    &index, const QEvent *event) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QItemSelectionModel.SelectionFlags
      The value standing for the combination Qt gave back.
    """
    #  QItemSelectionModel::SelectionFlags
    #      QAbstractItemViewPrivate::extendedSelectionCommand(const
    #      QModelIndex &index, const QEvent *event) const
    return QItemSelectionModel.SelectionFlags(self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate24extendedSelectionCommandERK1'
        '1QModelIndexPK6QEvent',
        self._valueOf(index), self._addressOf(event),
    ))

  @overload(QModelIndex, QEvent)
  @overload(QModelIndex, NoneType)
  def contiguousSelectionCommand(
      self,
      index: QModelIndex,
      event: Optional[QEvent],
  ) -> QItemSelectionModel.SelectionFlags:
    """
    Calls Qt's 'QItemSelectionModel::SelectionFlags
    QAbstractItemViewPrivate::contiguousSelectionCommand(const QModelIndex
    &index, const QEvent *event) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QItemSelectionModel.SelectionFlags
      The value standing for the combination Qt gave back.
    """
    #  QItemSelectionModel::SelectionFlags
    #      QAbstractItemViewPrivate::contiguousSelectionCommand(const
    #      QModelIndex &index, const QEvent *event) const
    return QItemSelectionModel.SelectionFlags(self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate26contiguousSelectionCommandER'
        'K11QModelIndexPK6QEvent',
        self._valueOf(index), self._addressOf(event),
    ))

  def selectionBehaviorFlags(self) -> QItemSelectionModel.SelectionFlags:
    """
    Calls Qt's 'QItemSelectionModel::SelectionFlags
    QAbstractItemViewPrivate::selectionBehaviorFlags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html

    Returns
    -------

    QItemSelectionModel.SelectionFlags
      The value standing for the combination Qt gave back.
    """
    #  QItemSelectionModel::SelectionFlags
    #      QAbstractItemViewPrivate::selectionBehaviorFlags() const
    return QItemSelectionModel.SelectionFlags(self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate22selectionBehaviorFlagsEv',
    ))

  @overload(QPoint, QRect, QModelIndex)
  def position(
      self,
      pos: QPoint,
      rect: QRect,
      idx: QModelIndex,
  ) -> QAbstractItemView.DropIndicatorPosition:
    """
    Calls Qt's 'QAbstractItemView::DropIndicatorPosition
    QAbstractItemViewPrivate::position(const QPoint &pos, const QRect &rect,
    const QModelIndex &idx) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#position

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
    #      QAbstractItemViewPrivate::position(const QPoint &pos, const QRect
    #      &rect, const QModelIndex &idx) const
    ritual = (
        'ritual_ZNK24QAbstractItemViewPrivate8positionERK6QPointRK5QRectRK1'
        '1QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QAbstractItemViewPrivate8positionERK6QPointRK5QR'
          'ectRK11QModelIndex')
    return QAbstractItemView.DropIndicatorPosition(self.uglySide.call(
        ritual, self._valueOf(pos), self._valueOf(rect), self._valueOf(idx),
    ))

  @overload(QList[QModelIndex], QRect)
  @overload(QList[QModelIndex], NoneType)
  def draggablePaintPairs(
      self,
      indexes: QList[QModelIndex],
      r: Optional[QRect],
  ) -> QList[QItemViewPaintPair]:
    """
    Calls Qt's 'QItemViewPaintPairs
    QAbstractItemViewPrivate::draggablePaintPairs(const QModelIndexList
    &indexes, QRect *r) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#draggablePaintPairs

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
    #  QItemViewPaintPairs
    #      QAbstractItemViewPrivate::draggablePaintPairs(const
    #      QModelIndexList &indexes, QRect *r) const
    ritual = (
        'ritual_ZNK24QAbstractItemViewPrivate19draggablePaintPairsERK5QList'
        'I11QModelIndexEP5QRect')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QAbstractItemViewPrivate19draggablePaintPairsERK'
          '5QListI11QModelIndexEP5QRect')
    address = self.uglySide.call(
        ritual, self._valueOf(indexes), self._addressOf(r),
    )
    from . import QItemViewPaintPair
    return QList[QItemViewPaintPair]._cuteOwning(address)

  @overload(QList[QModelIndex], QRect)
  @overload(QList[QModelIndex], NoneType)
  def renderToPixmap(
      self,
      indexes: QList[QModelIndex],
      r: Optional[QRect],
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QAbstractItemViewPrivate::renderToPixmap(const
    QModelIndexList &indexes, QRect *r) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#renderToPixmap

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

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QAbstractItemViewPrivate::renderToPixmap(const QModelIndexList
    #      &indexes, QRect *r) const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate14renderToPixmapERK5QListI11QM'
        'odelIndexEP5QRect',
        self._valueOf(indexes), self._addressOf(r),
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  def offset(self) -> QPoint:
    """
    Calls Qt's 'QPoint QAbstractItemViewPrivate::offset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#offset

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QAbstractItemViewPrivate::offset() const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate6offsetEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QModelIndex)
  def editorForIndex(self, index: QModelIndex) -> QEditorInfo:
    """
    Calls Qt's 'const QEditorInfo
    &QAbstractItemViewPrivate::editorForIndex(const QModelIndex &index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#editorForIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QEditorInfo
      A new cute QEditorInfo around the copy Qt gave back. Python owns it.
    """
    #  const QEditorInfo &QAbstractItemViewPrivate::editorForIndex(const
    #      QModelIndex &index) const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate14editorForIndexERK11QModelInd'
        'ex',
        self._valueOf(index),
    )
    from . import QEditorInfo
    return QEditorInfo._cuteOwning(address)

  @overload(QModelIndex)
  def hasEditor(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::hasEditor(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#hasEditor

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemViewPrivate::hasEditor(const QModelIndex &index)
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate9hasEditorERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QWidget)
  @overload(NoneType)
  def indexForEditor(self, editor: Optional[QWidget]) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QAbstractItemViewPrivate::indexForEditor(QWidget
    *editor) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#indexForEditor

    Parameters
    ----------

    editor : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QAbstractItemViewPrivate::indexForEditor(QWidget *editor)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate14indexForEditorEP7QWidget',
        self._addressOf(editor),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  def isAnimating(self) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::isAnimating() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#isAnimating
    """
    #  bool QAbstractItemViewPrivate::isAnimating() const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate11isAnimatingEv',
    )

  @overload(QModelIndex)
  def isIndexValid(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::isIndexValid(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#isIndexValid

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemViewPrivate::isIndexValid(const QModelIndex &index)
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate12isIndexValidERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def isIndexSelectable(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::isIndexSelectable(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#isIndexSelectable

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemViewPrivate::isIndexSelectable(const QModelIndex
    #      &index) const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate17isIndexSelectableERK11QModel'
        'Index',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def isIndexEnabled(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::isIndexEnabled(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#isIndexEnabled

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemViewPrivate::isIndexEnabled(const QModelIndex
    #      &index) const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate14isIndexEnabledERK11QModelInd'
        'ex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def isIndexDropEnabled(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::isIndexDropEnabled(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#isIndexDropEnabled

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemViewPrivate::isIndexDropEnabled(const QModelIndex
    #      &index) const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate18isIndexDropEnabledERK11QMode'
        'lIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def isIndexDragEnabled(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::isIndexDragEnabled(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#isIndexDragEnabled

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemViewPrivate::isIndexDragEnabled(const QModelIndex
    #      &index) const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate18isIndexDragEnabledERK11QMode'
        'lIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def selectionAllowed(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::selectionAllowed(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#selectionAllowed

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemViewPrivate::selectionAllowed(const QModelIndex
    #      &index) const
    ritual = (
        'ritual_ZNK24QAbstractItemViewPrivate16selectionAllowedERK11QModelI'
        'ndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QAbstractItemViewPrivate16selectionAllowedERK11Q'
          'ModelIndex')
    return self.uglySide.call(ritual, self._valueOf(index))

  @overload(QModelIndex)
  def accessibleChildIndex(self, index: QModelIndex) -> int:
    """
    Calls Qt's 'int QAbstractItemViewPrivate::accessibleChildIndex(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#accessibleChildIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  int QAbstractItemViewPrivate::accessibleChildIndex(const QModelIndex
    #      &index) const
    ritual = (
        'ritual_ZNK24QAbstractItemViewPrivate20accessibleChildIndexERK11QMo'
        'delIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QAbstractItemViewPrivate20accessibleChildIndexER'
          'K11QModelIndex')
    return self.uglySide.call(ritual, self._valueOf(index))

  def contentsOffset(self) -> QPoint:
    """
    Calls Qt's 'QPoint QAbstractItemViewPrivate::contentsOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#contentsOffset

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QAbstractItemViewPrivate::contentsOffset() const
    ritual = 'ritual_ZNK24QAbstractItemViewPrivate14contentsOffsetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QAbstractItemViewPrivate14contentsOffsetEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QAbstractItemDelegate)
  @overload(NoneType)
  def delegateRefCount(
      self,
      delegate: Optional[QAbstractItemDelegate],
  ) -> int:
    """
    Calls Qt's 'int QAbstractItemViewPrivate::delegateRefCount(const
    QAbstractItemDelegate *delegate) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#delegateRefCount

    Parameters
    ----------

    delegate : Optional[QAbstractItemDelegate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QAbstractItemViewPrivate::delegateRefCount(const
    #      QAbstractItemDelegate *delegate) const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate16delegateRefCountEPK21QAbstra'
        'ctItemDelegate',
        self._addressOf(delegate),
    )

  @overload(QModelIndex)
  def isPersistent(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::isPersistent(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#isPersistent

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemViewPrivate::isPersistent(const QModelIndex &index)
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate12isPersistentERK11QModelIndex',
        self._valueOf(index),
    )

  def selectedDraggableIndexes(self) -> QList[QModelIndex]:
    """
    Calls Qt's 'QModelIndexList
    QAbstractItemViewPrivate::selectedDraggableIndexes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QModelIndexList QAbstractItemViewPrivate::selectedDraggableIndexes()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate24selectedDraggableIndexesEv',
    )
    from ..QtCore import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

  @overload(QModelIndex)
  def visualRect(self, index: QModelIndex) -> QRect:
    """
    Calls Qt's 'QRect QAbstractItemViewPrivate::visualRect(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#visualRect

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
    #  QRect QAbstractItemViewPrivate::visualRect(const QModelIndex &index)
    #      const
    ritual = (
        'ritual_ZNK24QAbstractItemViewPrivate10visualRectERK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QAbstractItemViewPrivate10visualRectERK11QModelI'
          'ndex')
    address = self.uglySide.call(ritual, self._valueOf(index))
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QModelIndex)
  def delegateForIndex(
      self,
      index: QModelIndex,
  ) -> Optional[QAbstractItemDelegate]:
    """
    Calls Qt's 'QAbstractItemDelegate
    *QAbstractItemViewPrivate::delegateForIndex(const QModelIndex &index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#delegateForIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Optional[QAbstractItemDelegate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemDelegate
    #      *QAbstractItemViewPrivate::delegateForIndex(const QModelIndex
    #      &index) const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate16delegateForIndexERK11QModelI'
        'ndex',
        self._valueOf(index),
    )
    from . import QAbstractItemDelegate
    return QAbstractItemDelegate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.SET
  def _setModel(self, value: QAbstractItemModel) -> None:
    """
    Writes Qt's data member 'QAbstractItemModel *
    QAbstractItemViewPrivate::model'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QAbstractItemModel
    if not isinstance(value, (QAbstractItemModel, NoneType)):
      raise TypeException('model', value, QAbstractItemModel, NoneType)
    #  writes the data member QAbstractItemModel *
    #      QAbstractItemViewPrivate::model
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate5model',
        self._addressOf(value),
    )

  @ctrlDragSelectionFlag.SET
  def _setCtrlDragSelectionFlag(
      self,
      value: QItemSelectionModel.SelectionFlag,
  ) -> None:
    """
    Writes Qt's data member 'QItemSelectionModel::SelectionFlag
    QAbstractItemViewPrivate::ctrlDragSelectionFlag'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QItemSelectionModel.SelectionFlag):
      raise TypeException(
          'ctrlDragSelectionFlag', value, QItemSelectionModel.SelectionFlag)
    #  writes the data member QItemSelectionModel::SelectionFlag
    #      QAbstractItemViewPrivate::ctrlDragSelectionFlag
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate21ctrlDragSelectionFlag',
        value.value,
    )

  @noSelectionOnMousePress.SET
  def _setNoSelectionOnMousePress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::noSelectionOnMousePress'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('noSelectionOnMousePress', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::noSelectionOnMousePress
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate23noSelectionOnMousePress',
        value,
    )

  @selectionMode.SET
  def _setSelectionMode(
      self,
      value: QAbstractItemView.SelectionMode,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractItemView::SelectionMode
    QAbstractItemViewPrivate::selectionMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractItemView.SelectionMode):
      raise TypeException(
          'selectionMode', value, QAbstractItemView.SelectionMode)
    #  writes the data member QAbstractItemView::SelectionMode
    #      QAbstractItemViewPrivate::selectionMode
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate13selectionMode', value.value,
    )

  @selectionBehavior.SET
  def _setSelectionBehavior(
      self,
      value: QAbstractItemView.SelectionBehavior,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractItemView::SelectionBehavior
    QAbstractItemViewPrivate::selectionBehavior'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractItemView.SelectionBehavior):
      raise TypeException(
          'selectionBehavior', value, QAbstractItemView.SelectionBehavior)
    #  writes the data member QAbstractItemView::SelectionBehavior
    #      QAbstractItemViewPrivate::selectionBehavior
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate17selectionBehavior',
        value.value,
    )

  @editorIndexHash.SET
  def _setEditorIndexHash(
      self,
      value: QHash[QWidget, QPersistentModelIndex],
  ) -> None:
    """
    Writes Qt's data member 'QEditorIndexHash
    QAbstractItemViewPrivate::editorIndexHash'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if isinstance(value, (list, tuple)):
      value = QHash[QWidget, QPersistentModelIndex](value)
    if not isinstance(value, QHash[QWidget, QPersistentModelIndex]):
      raise TypeException(
          'editorIndexHash', value, QHash[QWidget, QPersistentModelIndex])
    #  writes the data member QEditorIndexHash
    #      QAbstractItemViewPrivate::editorIndexHash
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate15editorIndexHash',
        self._valueOf(value),
    )

  @indexEditorHash.SET
  def _setIndexEditorHash(
      self,
      value: QHash[QPersistentModelIndex, QEditorInfo],
  ) -> None:
    """
    Writes Qt's data member 'QIndexEditorHash
    QAbstractItemViewPrivate::indexEditorHash'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QEditorInfo
    if isinstance(value, (list, tuple)):
      value = QHash[QPersistentModelIndex, QEditorInfo](value)
    if not isinstance(value, QHash[QPersistentModelIndex, QEditorInfo]):
      raise TypeException(
          'indexEditorHash', value, QHash[QPersistentModelIndex, QEditorInfo])
    #  writes the data member QIndexEditorHash
    #      QAbstractItemViewPrivate::indexEditorHash
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate15indexEditorHash',
        self._valueOf(value),
    )

  @persistent.SET
  def _setPersistent(self, value: QSet[QWidget]) -> None:
    """
    Writes Qt's data member 'QSet<QWidget *>
    QAbstractItemViewPrivate::persistent'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QWidget
    if isinstance(value, (list, tuple)):
      value = QSet[QWidget](value)
    if not isinstance(value, QSet[QWidget]):
      raise TypeException('persistent', value, QSet[QWidget])
    #  writes the data member QSet<QWidget *>
    #      QAbstractItemViewPrivate::persistent
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate10persistent',
        self._valueOf(value),
    )

  @currentlyCommittingEditor.SET
  def _setCurrentlyCommittingEditor(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    QAbstractItemViewPrivate::currentlyCommittingEditor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException(
          'currentlyCommittingEditor', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      QAbstractItemViewPrivate::currentlyCommittingEditor
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate25currentlyCommittingEditor',
        self._addressOf(value),
    )

  @lastEditedIndex.SET
  def _setLastEditedIndex(self, value: QPersistentModelIndex) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::lastEditedIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException('lastEditedIndex', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::lastEditedIndex
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate15lastEditedIndex',
        self._valueOf(value),
    )

  @pressClosedEditor.SET
  def _setPressClosedEditor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::pressClosedEditor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pressClosedEditor', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::pressClosedEditor
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate17pressClosedEditor', value,
    )

  @waitForIMCommit.SET
  def _setWaitForIMCommit(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractItemViewPrivate::waitForIMCommit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('waitForIMCommit', value, bool)
    #  writes the data member bool QAbstractItemViewPrivate::waitForIMCommit
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate15waitForIMCommit', value,
    )

  @enteredIndex.SET
  def _setEnteredIndex(self, value: QPersistentModelIndex) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::enteredIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException('enteredIndex', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::enteredIndex
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate12enteredIndex',
        self._valueOf(value),
    )

  @pressedIndex.SET
  def _setPressedIndex(self, value: QPersistentModelIndex) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::pressedIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException('pressedIndex', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::pressedIndex
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate12pressedIndex',
        self._valueOf(value),
    )

  @currentSelectionStartIndex.SET
  def _setCurrentSelectionStartIndex(
      self,
      value: QPersistentModelIndex,
  ) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::currentSelectionStartIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException(
          'currentSelectionStartIndex', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::currentSelectionStartIndex
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate26currentSelectionStartIndex',
        self._valueOf(value),
    )

  @pressedModifiers.SET
  def _setPressedModifiers(self, value: Qt.KeyboardModifiers) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifiers
    QAbstractItemViewPrivate::pressedModifiers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifiers):
      raise TypeException('pressedModifiers', value, Qt.KeyboardModifiers)
    #  writes the data member Qt::KeyboardModifiers
    #      QAbstractItemViewPrivate::pressedModifiers
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate16pressedModifiers',
        value.value,
    )

  @pressedPosition.SET
  def _setPressedPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QAbstractItemViewPrivate::pressedPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('pressedPosition', value, QPoint)
    #  writes the data member QPoint
    #      QAbstractItemViewPrivate::pressedPosition
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate15pressedPosition',
        self._valueOf(value),
    )

  @draggedPosition.SET
  def _setDraggedPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QAbstractItemViewPrivate::draggedPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('draggedPosition', value, QPoint)
    #  writes the data member QPoint
    #      QAbstractItemViewPrivate::draggedPosition
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate15draggedPosition',
        self._valueOf(value),
    )

  @pressedAlreadySelected.SET
  def _setPressedAlreadySelected(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::pressedAlreadySelected'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pressedAlreadySelected', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::pressedAlreadySelected
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate22pressedAlreadySelected',
        value,
    )

  @releaseFromDoubleClick.SET
  def _setReleaseFromDoubleClick(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::releaseFromDoubleClick'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('releaseFromDoubleClick', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::releaseFromDoubleClick
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate22releaseFromDoubleClick',
        value,
    )

  @viewportEnteredNeeded.SET
  def _setViewportEnteredNeeded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::viewportEnteredNeeded'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('viewportEnteredNeeded', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::viewportEnteredNeeded
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate21viewportEnteredNeeded',
        value,
    )

  @state.SET
  def _setState(self, value: QAbstractItemView.State) -> None:
    """
    Writes Qt's data member 'QAbstractItemView::State
    QAbstractItemViewPrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractItemView.State):
      raise TypeException('state', value, QAbstractItemView.State)
    #  writes the data member QAbstractItemView::State
    #      QAbstractItemViewPrivate::state
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate5state', value.value,
    )

  @stateBeforeAnimation.SET
  def _setStateBeforeAnimation(self, value: QAbstractItemView.State) -> None:
    """
    Writes Qt's data member 'QAbstractItemView::State
    QAbstractItemViewPrivate::stateBeforeAnimation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractItemView.State):
      raise TypeException(
          'stateBeforeAnimation', value, QAbstractItemView.State)
    #  writes the data member QAbstractItemView::State
    #      QAbstractItemViewPrivate::stateBeforeAnimation
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate20stateBeforeAnimation',
        value.value,
    )

  @editTriggers.SET
  def _setEditTriggers(self, value: QAbstractItemView.EditTriggers) -> None:
    """
    Writes Qt's data member 'QAbstractItemView::EditTriggers
    QAbstractItemViewPrivate::editTriggers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractItemView.EditTriggers):
      raise TypeException(
          'editTriggers', value, QAbstractItemView.EditTriggers)
    #  writes the data member QAbstractItemView::EditTriggers
    #      QAbstractItemViewPrivate::editTriggers
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate12editTriggers', value.value,
    )

  @lastTrigger.SET
  def _setLastTrigger(self, value: QAbstractItemView.EditTrigger) -> None:
    """
    Writes Qt's data member 'QAbstractItemView::EditTrigger
    QAbstractItemViewPrivate::lastTrigger'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractItemView.EditTrigger):
      raise TypeException(
          'lastTrigger', value, QAbstractItemView.EditTrigger)
    #  writes the data member QAbstractItemView::EditTrigger
    #      QAbstractItemViewPrivate::lastTrigger
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate11lastTrigger', value.value,
    )

  @root.SET
  def _setRoot(self, value: QPersistentModelIndex) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::root'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException('root', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::root
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate4root', self._valueOf(value),
    )

  @hover.SET
  def _setHover(self, value: QPersistentModelIndex) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex
    QAbstractItemViewPrivate::hover'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException('hover', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex
    #      QAbstractItemViewPrivate::hover
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate5hover', self._valueOf(value),
    )

  @tabKeyNavigation.SET
  def _setTabKeyNavigation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::tabKeyNavigation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tabKeyNavigation', value, bool)
    #  writes the data member bool QAbstractItemViewPrivate::tabKeyNavigation
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate16tabKeyNavigation', value,
    )

  @showDropIndicator.SET
  def _setShowDropIndicator(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::showDropIndicator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showDropIndicator', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::showDropIndicator
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate17showDropIndicator', value,
    )

  @dropIndicatorRect.SET
  def _setDropIndicatorRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QAbstractItemViewPrivate::dropIndicatorRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('dropIndicatorRect', value, QRect)
    #  writes the data member QRect
    #      QAbstractItemViewPrivate::dropIndicatorRect
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate17dropIndicatorRect',
        self._valueOf(value),
    )

  @dragEnabled.SET
  def _setDragEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractItemViewPrivate::dragEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dragEnabled', value, bool)
    #  writes the data member bool QAbstractItemViewPrivate::dragEnabled
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate11dragEnabled', value,
    )

  @dragDropMode.SET
  def _setDragDropMode(self, value: QAbstractItemView.DragDropMode) -> None:
    """
    Writes Qt's data member 'QAbstractItemView::DragDropMode
    QAbstractItemViewPrivate::dragDropMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractItemView.DragDropMode):
      raise TypeException(
          'dragDropMode', value, QAbstractItemView.DragDropMode)
    #  writes the data member QAbstractItemView::DragDropMode
    #      QAbstractItemViewPrivate::dragDropMode
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate12dragDropMode', value.value,
    )

  @overwrite.SET
  def _setOverwrite(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractItemViewPrivate::overwrite'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('overwrite', value, bool)
    #  writes the data member bool QAbstractItemViewPrivate::overwrite
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate9overwrite', value,
    )

  @dropEventMoved.SET
  def _setDropEventMoved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractItemViewPrivate::dropEventMoved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dropEventMoved', value, bool)
    #  writes the data member bool QAbstractItemViewPrivate::dropEventMoved
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate14dropEventMoved', value,
    )

  @dropIndicatorPosition.SET
  def _setDropIndicatorPosition(
      self,
      value: QAbstractItemView.DropIndicatorPosition,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractItemView::DropIndicatorPosition
    QAbstractItemViewPrivate::dropIndicatorPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractItemView.DropIndicatorPosition):
      raise TypeException(
          'dropIndicatorPosition', value, QAbstractItemView.DropIndicatorPosition)
    #  writes the data member QAbstractItemView::DropIndicatorPosition
    #      QAbstractItemViewPrivate::dropIndicatorPosition
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate21dropIndicatorPosition',
        value.value,
    )

  @defaultDropAction.SET
  def _setDefaultDropAction(self, value: Qt.DropAction) -> None:
    """
    Writes Qt's data member 'Qt::DropAction
    QAbstractItemViewPrivate::defaultDropAction'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropAction):
      raise TypeException('defaultDropAction', value, Qt.DropAction)
    #  writes the data member Qt::DropAction
    #      QAbstractItemViewPrivate::defaultDropAction
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate17defaultDropAction',
        value.value,
    )

  @keyboardInput.SET
  def _setKeyboardInput(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAbstractItemViewPrivate::keyboardInput'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('keyboardInput', value, str)
    #  writes the data member QString QAbstractItemViewPrivate::keyboardInput
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate13keyboardInput', value,
    )

  @keyboardInputTime.SET
  def _setKeyboardInputTime(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QAbstractItemViewPrivate::keyboardInputTime'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('keyboardInputTime', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QAbstractItemViewPrivate::keyboardInputTime
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate17keyboardInputTime',
        self._valueOf(value),
    )

  @keyboardSearchFlags.SET
  def _setKeyboardSearchFlags(self, value: Qt.MatchFlags) -> None:
    """
    Writes Qt's data member 'Qt::MatchFlags
    QAbstractItemViewPrivate::keyboardSearchFlags'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MatchFlags):
      raise TypeException('keyboardSearchFlags', value, Qt.MatchFlags)
    #  writes the data member Qt::MatchFlags
    #      QAbstractItemViewPrivate::keyboardSearchFlags
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate19keyboardSearchFlags',
        value.value,
    )

  @autoScroll.SET
  def _setAutoScroll(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractItemViewPrivate::autoScroll'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoScroll', value, bool)
    #  writes the data member bool QAbstractItemViewPrivate::autoScroll
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate10autoScroll', value,
    )

  @autoScrollMargin.SET
  def _setAutoScrollMargin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractItemViewPrivate::autoScrollMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoScrollMargin', value, int)
    #  writes the data member int QAbstractItemViewPrivate::autoScrollMargin
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate16autoScrollMargin', value,
    )

  @autoScrollCount.SET
  def _setAutoScrollCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractItemViewPrivate::autoScrollCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoScrollCount', value, int)
    #  writes the data member int QAbstractItemViewPrivate::autoScrollCount
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate15autoScrollCount', value,
    )

  @shouldScrollToCurrentOnShow.SET
  def _setShouldScrollToCurrentOnShow(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::shouldScrollToCurrentOnShow'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shouldScrollToCurrentOnShow', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::shouldScrollToCurrentOnShow
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate27shouldScrollToCurrentOnShow',
        value,
    )

  @shouldClearStatusTip.SET
  def _setShouldClearStatusTip(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::shouldClearStatusTip'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shouldClearStatusTip', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::shouldClearStatusTip
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate20shouldClearStatusTip', value,
    )

  @alternatingColors.SET
  def _setAlternatingColors(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::alternatingColors'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('alternatingColors', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::alternatingColors
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate17alternatingColors', value,
    )

  @iconSize.SET
  def _setIconSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QAbstractItemViewPrivate::iconSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('iconSize', value, QSize)
    #  writes the data member QSize QAbstractItemViewPrivate::iconSize
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate8iconSize',
        self._valueOf(value),
    )

  @textElideMode.SET
  def _setTextElideMode(self, value: Qt.TextElideMode) -> None:
    """
    Writes Qt's data member 'Qt::TextElideMode
    QAbstractItemViewPrivate::textElideMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextElideMode):
      raise TypeException('textElideMode', value, Qt.TextElideMode)
    #  writes the data member Qt::TextElideMode
    #      QAbstractItemViewPrivate::textElideMode
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate13textElideMode', value.value,
    )

  @updateRegion.SET
  def _setUpdateRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QAbstractItemViewPrivate::updateRegion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('updateRegion', value, QRegion)
    #  writes the data member QRegion QAbstractItemViewPrivate::updateRegion
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate12updateRegion',
        self._valueOf(value),
    )

  @scrollDelayOffset.SET
  def _setScrollDelayOffset(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QAbstractItemViewPrivate::scrollDelayOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('scrollDelayOffset', value, QPoint)
    #  writes the data member QPoint
    #      QAbstractItemViewPrivate::scrollDelayOffset
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate17scrollDelayOffset',
        self._valueOf(value),
    )

  @verticalScrollMode.SET
  def _setVerticalScrollMode(
      self,
      value: QAbstractItemView.ScrollMode,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractItemView::ScrollMode
    QAbstractItemViewPrivate::verticalScrollMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractItemView.ScrollMode):
      raise TypeException(
          'verticalScrollMode', value, QAbstractItemView.ScrollMode)
    #  writes the data member QAbstractItemView::ScrollMode
    #      QAbstractItemViewPrivate::verticalScrollMode
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate18verticalScrollMode',
        value.value,
    )

  @horizontalScrollMode.SET
  def _setHorizontalScrollMode(
      self,
      value: QAbstractItemView.ScrollMode,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractItemView::ScrollMode
    QAbstractItemViewPrivate::horizontalScrollMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractItemView.ScrollMode):
      raise TypeException(
          'horizontalScrollMode', value, QAbstractItemView.ScrollMode)
    #  writes the data member QAbstractItemView::ScrollMode
    #      QAbstractItemViewPrivate::horizontalScrollMode
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate20horizontalScrollMode',
        value.value,
    )

  @oldSelection.SET
  def _setOldSelection(self, value: QItemSelection) -> None:
    """
    Writes Qt's data member 'QItemSelection
    QAbstractItemViewPrivate::oldSelection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QItemSelection
    if not isinstance(value, QItemSelection):
      raise TypeException('oldSelection', value, QItemSelection)
    #  writes the data member QItemSelection
    #      QAbstractItemViewPrivate::oldSelection
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate12oldSelection',
        self._valueOf(value),
    )

  @oldCurrent.SET
  def _setOldCurrent(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex
    QAbstractItemViewPrivate::oldCurrent'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('oldCurrent', value, QModelIndex)
    #  writes the data member QModelIndex
    #      QAbstractItemViewPrivate::oldCurrent
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate10oldCurrent',
        self._valueOf(value),
    )

  @currentIndexSet.SET
  def _setCurrentIndexSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractItemViewPrivate::currentIndexSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('currentIndexSet', value, bool)
    #  writes the data member bool QAbstractItemViewPrivate::currentIndexSet
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate15currentIndexSet', value,
    )

  @wrapItemText.SET
  def _setWrapItemText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractItemViewPrivate::wrapItemText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wrapItemText', value, bool)
    #  writes the data member bool QAbstractItemViewPrivate::wrapItemText
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate12wrapItemText', value,
    )

  @delayedPendingLayout.SET
  def _setDelayedPendingLayout(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::delayedPendingLayout'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('delayedPendingLayout', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::delayedPendingLayout
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate20delayedPendingLayout', value,
    )

  @moveCursorUpdatedView.SET
  def _setMoveCursorUpdatedView(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::moveCursorUpdatedView'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('moveCursorUpdatedView', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::moveCursorUpdatedView
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate21moveCursorUpdatedView',
        value,
    )

  @verticalScrollModeSet.SET
  def _setVerticalScrollModeSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::verticalScrollModeSet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('verticalScrollModeSet', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::verticalScrollModeSet
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate21verticalScrollModeSet',
        value,
    )

  @horizontalScrollModeSet.SET
  def _setHorizontalScrollModeSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemViewPrivate::horizontalScrollModeSet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('horizontalScrollModeSet', value, bool)
    #  writes the data member bool
    #      QAbstractItemViewPrivate::horizontalScrollModeSet
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate23horizontalScrollModeSet',
        value,
    )

  @updateThreshold.SET
  def _setUpdateThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractItemViewPrivate::updateThreshold'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updateThreshold', value, int)
    #  writes the data member int QAbstractItemViewPrivate::updateThreshold
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate15updateThreshold', value,
    )

  @scollerConnection.SET
  def _setScollerConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QAbstractItemViewPrivate::scollerConnection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException('scollerConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QAbstractItemViewPrivate::scollerConnection
    self.uglySide.call(
        'ritual_set_24QAbstractItemViewPrivate17scollerConnection',
        self._valueOf(value),
    )

  @overload(QPersistentModelIndex)
  def setHoverIndex(self, index: QPersistentModelIndex) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::setHoverIndex(const
    QPersistentModelIndex &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#setHoverIndex

    Parameters
    ----------

    index : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  void QAbstractItemViewPrivate::setHoverIndex(const
    #      QPersistentModelIndex &index)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate13setHoverIndexERK21QPersistent'
        'ModelIndex',
        self._valueOf(index),
    )

  @overload(QRegion)
  def setDirtyRegion(self, visualRegion: QRegion) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::setDirtyRegion(const QRegion
    &visualRegion)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#setDirtyRegion

    Parameters
    ----------

    visualRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QAbstractItemViewPrivate::setDirtyRegion(const QRegion
    #      &visualRegion)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate14setDirtyRegionERK7QRegion',
        self._valueOf(visualRegion),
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
    'QAbstractItemViewPrivate::QAbstractItemViewPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html
    """
    #  QAbstractItemViewPrivate::QAbstractItemViewPrivate()
    self._noteCreation(QAbstractItemViewPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN24QAbstractItemViewPrivateC1Ev',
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

  def q_func(self) -> Optional[QAbstractItemView]:
    """
    Calls Qt's 'QAbstractItemView *QAbstractItemViewPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#q_func

    Returns
    -------

    Optional[QAbstractItemView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemView *QAbstractItemViewPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate6q_funcEv',
    )
    return QAbstractItemView._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemviewprivate.html#init
    """
    #  void QAbstractItemViewPrivate::init()
    self.uglySide.call('ritual_ZN24QAbstractItemViewPrivate4initEv')

  @overload(QModelIndex, int, int)
  def rowsRemoved(self, parent: QModelIndex, start: int, end: int) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::rowsRemoved(const QModelIndex
    &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#rowsRemoved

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
    #  void QAbstractItemViewPrivate::rowsRemoved(const QModelIndex &parent,
    #      int start, int end)
    ritual = (
        'ritual_ZN24QAbstractItemViewPrivate11rowsRemovedERK11QModelIndexii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractItemViewPrivate11rowsRemovedERK11QModelI'
          'ndexii')
    self.uglySide.call(ritual, self._valueOf(parent), start, end)

  @overload(QModelIndex, int, int)
  def rowsInserted(self, parent: QModelIndex, start: int, end: int) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::rowsInserted(const QModelIndex
    &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#rowsInserted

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
    #  void QAbstractItemViewPrivate::rowsInserted(const QModelIndex &parent,
    #      int start, int end)
    ritual = (
        'ritual_ZN24QAbstractItemViewPrivate12rowsInsertedERK11QModelIndexi'
        'i')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractItemViewPrivate12rowsInsertedERK11QModel'
          'Indexii')
    self.uglySide.call(ritual, self._valueOf(parent), start, end)

  @overload(QModelIndex, int, int)
  def columnsAboutToBeRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::columnsAboutToBeRemoved(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html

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
    #  void QAbstractItemViewPrivate::columnsAboutToBeRemoved(const
    #      QModelIndex &parent, int start, int end)
    ritual = (
        'ritual_ZN24QAbstractItemViewPrivate23columnsAboutToBeRemovedERK11Q'
        'ModelIndexii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractItemViewPrivate23columnsAboutToBeRemoved'
          'ERK11QModelIndexii')
    self.uglySide.call(ritual, self._valueOf(parent), start, end)

  @overload(QModelIndex, int, int)
  def columnsRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::columnsRemoved(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#columnsRemoved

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
    #  void QAbstractItemViewPrivate::columnsRemoved(const QModelIndex
    #      &parent, int start, int end)
    ritual = (
        'ritual_ZN24QAbstractItemViewPrivate14columnsRemovedERK11QModelInde'
        'xii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractItemViewPrivate14columnsRemovedERK11QMod'
          'elIndexii')
    self.uglySide.call(ritual, self._valueOf(parent), start, end)

  @overload(QModelIndex, int, int)
  def columnsInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::columnsInserted(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#columnsInserted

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
    #  void QAbstractItemViewPrivate::columnsInserted(const QModelIndex
    #      &parent, int start, int end)
    ritual = (
        'ritual_ZN24QAbstractItemViewPrivate15columnsInsertedERK11QModelInd'
        'exii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractItemViewPrivate15columnsInsertedERK11QMo'
          'delIndexii')
    self.uglySide.call(ritual, self._valueOf(parent), start, end)

  def modelDestroyed(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::modelDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#modelDestroyed
    """
    #  void QAbstractItemViewPrivate::modelDestroyed()
    ritual = 'ritual_ZN24QAbstractItemViewPrivate14modelDestroyedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QAbstractItemViewPrivate14modelDestroyedEv'
    self.uglySide.call(ritual)

  def layoutChanged(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::layoutChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#layoutChanged
    """
    #  void QAbstractItemViewPrivate::layoutChanged()
    ritual = 'ritual_ZN24QAbstractItemViewPrivate13layoutChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QAbstractItemViewPrivate13layoutChangedEv'
    self.uglySide.call(ritual)

  @overload(QModelIndex, int, int, QModelIndex, int)
  def rowsMoved(
      self,
      source: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destination: QModelIndex,
      destinationStart: int,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::rowsMoved(const QModelIndex
    &source, int sourceStart, int sourceEnd, const QModelIndex &destination,
    int destinationStart)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#rowsMoved

    Parameters
    ----------

    source : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destination : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationStart : int
      Passed on as it is.
    """
    #  void QAbstractItemViewPrivate::rowsMoved(const QModelIndex &source,
    #      int sourceStart, int sourceEnd, const QModelIndex &destination,
    #      int destinationStart)
    ritual = (
        'ritual_ZN24QAbstractItemViewPrivate9rowsMovedERK11QModelIndexiiS2_'
        'i')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractItemViewPrivate9rowsMovedERK11QModelInde'
          'xiiS2_i')
    self.uglySide.call(
        ritual,
        self._valueOf(source), sourceStart, sourceEnd,
        self._valueOf(destination), destinationStart,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def columnsMoved(
      self,
      source: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destination: QModelIndex,
      destinationStart: int,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::columnsMoved(const QModelIndex
    &source, int sourceStart, int sourceEnd, const QModelIndex &destination,
    int destinationStart)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#columnsMoved

    Parameters
    ----------

    source : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destination : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationStart : int
      Passed on as it is.
    """
    #  void QAbstractItemViewPrivate::columnsMoved(const QModelIndex &source,
    #      int sourceStart, int sourceEnd, const QModelIndex &destination,
    #      int destinationStart)
    ritual = (
        'ritual_ZN24QAbstractItemViewPrivate12columnsMovedERK11QModelIndexi'
        'iS2_i')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractItemViewPrivate12columnsMovedERK11QModel'
          'IndexiiS2_i')
    self.uglySide.call(
        ritual,
        self._valueOf(source), sourceStart, sourceEnd,
        self._valueOf(destination), destinationStart,
    )

  def headerDataChanged(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::headerDataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#headerDataChanged
    """
    #  void QAbstractItemViewPrivate::headerDataChanged()
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate17headerDataChangedEv',
    )

  def scrollerStateChanged(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::scrollerStateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#scrollerStateChanged
    """
    #  void QAbstractItemViewPrivate::scrollerStateChanged()
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate20scrollerStateChangedEv',
    )

  def fetchMore(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::fetchMore()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#fetchMore
    """
    #  void QAbstractItemViewPrivate::fetchMore()
    self.uglySide.call('ritual_ZN24QAbstractItemViewPrivate9fetchMoreEv')

  @overload()
  @overload(int)
  def doDelayedItemsLayout(self, delay: int = 0) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::doDelayedItemsLayout(int
    delay)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#doDelayedItemsLayout

    Parameters
    ----------

    delay : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QAbstractItemViewPrivate::doDelayedItemsLayout(int delay)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate20doDelayedItemsLayoutEi', delay,
    )

  def interruptDelayedItemsLayout(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::interruptDelayedItemsLayout()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html
    """
    #  void QAbstractItemViewPrivate::interruptDelayedItemsLayout() const
    self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate27interruptDelayedItemsLayoutE'
        'v',
    )

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#updateGeometry
    """
    #  void QAbstractItemViewPrivate::updateGeometry()
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate14updateGeometryEv',
    )

  def startAutoScroll(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::startAutoScroll()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#startAutoScroll
    """
    #  void QAbstractItemViewPrivate::startAutoScroll()
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate15startAutoScrollEv',
    )

  def stopAutoScroll(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::stopAutoScroll()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#stopAutoScroll
    """
    #  void QAbstractItemViewPrivate::stopAutoScroll()
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate14stopAutoScrollEv',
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
    Calls Qt's 'bool QAbstractItemViewPrivate::dropOn(QDropEvent *event, int
    *row, int *col, QModelIndex *index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#dropOn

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
    #  bool QAbstractItemViewPrivate::dropOn(QDropEvent *event, int *row, int
    #      *col, QModelIndex *index)
    row = ctypes.c_int()
    col = ctypes.c_int()
    ritual = (
        'ritual_ZN24QAbstractItemViewPrivate6dropOnEP10QDropEventPiS2_P11QM'
        'odelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractItemViewPrivate6dropOnEP10QDropEventPiS2'
          '_P11QModelIndex')
    given = self.uglySide.call(
        ritual,
        self._addressOf(event), ctypes.addressof(row), ctypes.addressof(col),
        self._addressOf(index),
    )
    return given, row.value, col.value

  @overload(QDropEvent, QModelIndex)
  @overload(NoneType, QModelIndex)
  def droppingOnItself(
      self,
      event: Optional[QDropEvent],
      index: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::droppingOnItself(QDropEvent
    *event, const QModelIndex &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#droppingOnItself

    Parameters
    ----------

    event : Optional[QDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QAbstractItemViewPrivate::droppingOnItself(QDropEvent *event,
    #      const QModelIndex &index)
    return self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate16droppingOnItselfEP10QDropEven'
        'tRK11QModelIndex',
        self._addressOf(event), self._valueOf(index),
    )

  @overload(QModelIndex, QStyleOptionViewItem)
  def editor(
      self,
      index: QModelIndex,
      options: QStyleOptionViewItem,
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QAbstractItemViewPrivate::editor(const QModelIndex
    &index, const QStyleOptionViewItem &options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#editor

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    options : QStyleOptionViewItem
      Passed on as a value: Qt reads the C++ QStyleOptionViewItem, which
      stays Python's own.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QAbstractItemViewPrivate::editor(const QModelIndex &index,
    #      const QStyleOptionViewItem &options)
    address = self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate6editorERK11QModelIndexRK20QSty'
        'leOptionViewItem',
        self._valueOf(index), self._valueOf(options),
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @overload(QModelIndex, QEvent)
  @overload(QModelIndex, NoneType)
  def openEditor(self, index: QModelIndex, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::openEditor(const QModelIndex
    &index, QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#openEditor

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractItemViewPrivate::openEditor(const QModelIndex &index,
    #      QEvent *event)
    return self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate10openEditorERK11QModelIndexP6Q'
        'Event',
        self._valueOf(index), self._addressOf(event),
    )

  @overload(QModelIndex, QModelIndex)
  def updateEditorData(
      self,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::updateEditorData(const
    QModelIndex &topLeft, const QModelIndex &bottomRight)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#updateEditorData

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QAbstractItemViewPrivate::updateEditorData(const QModelIndex
    #      &topLeft, const QModelIndex &bottomRight)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate16updateEditorDataERK11QModelIn'
        'dexS2_',
        self._valueOf(topLeft), self._valueOf(bottomRight),
    )

  @overload(QWidget)
  @overload(NoneType)
  def selectAllInEditor(self, w: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::selectAllInEditor(QWidget
    *w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#selectAllInEditor

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractItemViewPrivate::selectAllInEditor(QWidget *w)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate17selectAllInEditorEP7QWidget',
        self._addressOf(w),
    )

  @overload(QItemSelectionModel.SelectionFlags)
  def selectAll(self, command: QItemSelectionModel.SelectionFlags) -> None:
    """
    Calls Qt's 'void
    QAbstractItemViewPrivate::selectAll(QItemSelectionModel::SelectionFlags
    command)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#selectAll

    Parameters
    ----------

    command : QItemSelectionModel.SelectionFlags
      Passed on as its number.
    """
    #  void QAbstractItemViewPrivate::selectAll(QItemSelectionModel::
    #      SelectionFlags command)
    ritual = (
        'ritual_ZN24QAbstractItemViewPrivate9selectAllE6QFlagsIN19QItemSele'
        'ctionModel13SelectionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractItemViewPrivate9selectAllE6QFlagsIN19QIt'
          'emSelectionModel13SelectionFlagEE')
    self.uglySide.call(ritual, command.value)

  @overload(QPersistentModelIndex)
  def checkMouseMove(self, index: QPersistentModelIndex) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::checkMouseMove(const
    QPersistentModelIndex &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#checkMouseMove

    Parameters
    ----------

    index : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  void QAbstractItemViewPrivate::checkMouseMove(const
    #      QPersistentModelIndex &index)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate14checkMouseMoveERK21QPersisten'
        'tModelIndex',
        self._valueOf(index),
    )

  @overload(QPoint)
  def checkMouseMove(self, pos: QPoint) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::checkMouseMove(const QPoint
    &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#checkMouseMove

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QAbstractItemViewPrivate::checkMouseMove(const QPoint &pos)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate14checkMouseMoveERK6QPoint',
        self._valueOf(pos),
    )

  @overload(QDropEvent)
  @overload(NoneType)
  def canDrop(self, event: Optional[QDropEvent]) -> bool:
    """
    Calls Qt's 'bool QAbstractItemViewPrivate::canDrop(QDropEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#canDrop

    Parameters
    ----------

    event : Optional[QDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractItemViewPrivate::canDrop(QDropEvent *event)
    return self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate7canDropEP10QDropEvent',
        self._addressOf(event),
    )

  @overload(QPainter)
  @overload(NoneType)
  def paintDropIndicator(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::paintDropIndicator(QPainter
    *painter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#paintDropIndicator

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractItemViewPrivate::paintDropIndicator(QPainter *painter)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate18paintDropIndicatorEP8QPainter',
        self._addressOf(painter),
    )

  @overload(QStyleOptionViewItem, QModelIndex)
  @overload(NoneType, QModelIndex)
  def adjustViewOptionsForIndex(
      self,
      option: Optional[QStyleOptionViewItem],
      current: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemViewPrivate::adjustViewOptionsForIndex(QStyleOptionViewItem
    *a0, const QModelIndex &a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html

    Parameters
    ----------

    option : Optional[QStyleOptionViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    current : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QAbstractItemViewPrivate::adjustViewOptionsForIndex(
    #      QStyleOptionViewItem *a0, const QModelIndex &a1) const
    ritual = (
        'ritual_ZNK24QAbstractItemViewPrivate25adjustViewOptionsForIndexEP2'
        '0QStyleOptionViewItemRK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QAbstractItemViewPrivate25adjustViewOptionsForIn'
          'dexEP20QStyleOptionViewItemRK11QModelIndex')
    self.uglySide.call(
        ritual, self._addressOf(option), self._valueOf(current),
    )

  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, QModelIndex)
  @overload(NoneType, QModelIndex)
  def releaseEditor(
      self,
      editor: Optional[QWidget],
      index: Optional[QModelIndex] = None,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::releaseEditor(QWidget *editor,
    const QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#releaseEditor

    Parameters
    ----------

    editor : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  void QAbstractItemViewPrivate::releaseEditor(QWidget *editor, const
    #      QModelIndex &index) const
    if index is None:
      from ..QtCore import QModelIndex
      index = QModelIndex()
    self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate13releaseEditorEP7QWidgetRK11Q'
        'ModelIndex',
        self._addressOf(editor), self._valueOf(index),
    )

  def executePostedLayout(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::executePostedLayout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#executePostedLayout
    """
    #  void QAbstractItemViewPrivate::executePostedLayout() const
    self.uglySide.call(
        'ritual_ZNK24QAbstractItemViewPrivate19executePostedLayoutEv',
    )

  @overload(int, int)
  def scrollDirtyRegion(self, dx: int, dy: int) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::scrollDirtyRegion(int dx, int
    dy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#scrollDirtyRegion

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.
    """
    #  void QAbstractItemViewPrivate::scrollDirtyRegion(int dx, int dy)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate17scrollDirtyRegionEii', dx, dy,
    )

  @overload(int, int)
  def scrollContentsBy(self, dx: int, dy: int) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::scrollContentsBy(int dx, int
    dy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#scrollContentsBy

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.
    """
    #  void QAbstractItemViewPrivate::scrollContentsBy(int dx, int dy)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate16scrollContentsByEii', dx, dy,
    )

  def updateDirtyRegion(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::updateDirtyRegion()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#updateDirtyRegion
    """
    #  void QAbstractItemViewPrivate::updateDirtyRegion()
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate17updateDirtyRegionEv',
    )

  def clearOrRemove(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::clearOrRemove()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#clearOrRemove
    """
    #  void QAbstractItemViewPrivate::clearOrRemove()
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate13clearOrRemoveEv',
    )

  def checkPersistentEditorFocus(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::checkPersistentEditorFocus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html
    """
    #  void QAbstractItemViewPrivate::checkPersistentEditorFocus()
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate26checkPersistentEditorFocusEv',
    )

  @overload(QModelIndex, QWidget, bool)
  @overload(QModelIndex, NoneType, bool)
  def addEditor(
      self,
      index: QModelIndex,
      editor: Optional[QWidget],
      isStatic: bool,
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::addEditor(const QModelIndex
    &index, QWidget *editor, bool isStatic)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#addEditor

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    editor : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isStatic : bool
      Passed on as it is.
    """
    #  void QAbstractItemViewPrivate::addEditor(const QModelIndex &index,
    #      QWidget *editor, bool isStatic)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate9addEditorERK11QModelIndexP7QWi'
        'dgetb',
        self._valueOf(index), self._addressOf(editor), isStatic,
    )

  @overload(QWidget)
  @overload(NoneType)
  def removeEditor(self, editor: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::removeEditor(QWidget
    *editor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#removeEditor

    Parameters
    ----------

    editor : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractItemViewPrivate::removeEditor(QWidget *editor)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate12removeEditorEP7QWidget',
        self._addressOf(editor),
    )

  @overload(QModelIndex, QList[int])
  def updateItemAccessibility(
      self,
      index: QModelIndex,
      roles: QList[int],
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::updateItemAccessibility(const
    QModelIndex &index, const QList<int> &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QAbstractItemViewPrivate::updateItemAccessibility(const
    #      QModelIndex &index, const QList<int> &roles)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate23updateItemAccessibilityERK11Q'
        'ModelIndexRK5QListIiE',
        self._valueOf(index), self._valueOf(roles),
    )

  @overload(QPoint)
  def maybeStartDrag(self, eventPoint: QPoint) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::maybeStartDrag(QPoint
    eventPoint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#maybeStartDrag

    Parameters
    ----------

    eventPoint : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QAbstractItemViewPrivate::maybeStartDrag(QPoint eventPoint)
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate14maybeStartDragE6QPoint',
        self._valueOf(eventPoint),
    )

  def doDelayedReset(self) -> None:
    """
    Calls Qt's 'void QAbstractItemViewPrivate::doDelayedReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemviewprivate.html#doDelayedReset
    """
    #  void QAbstractItemViewPrivate::doDelayedReset()
    self.uglySide.call(
        'ritual_ZN24QAbstractItemViewPrivate14doDelayedResetEv',
    )

  @staticmethod
  def connectDelegate(*__, **_) -> Never:
    """
    Qt's 'void
    QAbstractItemViewPrivate::connectDelegate(QAbstractItemDelegate
    *delegate)': leans on
    'QAbstractItemViewPrivate::delegateSizeHintChanged(QModelIndex const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemViewPrivate.connectDelegate' has no cute function "
        "yet. Qt's 'void "
        "QAbstractItemViewPrivate::connectDelegate(QAbstractItemDelegate "
        "*delegate)': leans on "
        "'QAbstractItemViewPrivate::delegateSizeHintChanged(QModelIndex "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def delegateSizeHintChanged(*__, **_) -> Never:
    """
    Qt's 'void QAbstractItemViewPrivate::delegateSizeHintChanged(const
    QModelIndex &index)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'lcAIV'.
    """
    raise NotImplementedError(
        "'QAbstractItemViewPrivate.delegateSizeHintChanged' has no cute "
        "function yet. Qt's 'void "
        "QAbstractItemViewPrivate::delegateSizeHintChanged(const "
        "QModelIndex &index)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'lcAIV'.")

  @staticmethod
  def disconnectAll(*__, **_) -> Never:
    """
    Qt's 'void QAbstractItemViewPrivate::disconnectAll()': leans on
    'QAbstractItemViewPrivate::delegateSizeHintChanged(QModelIndex const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemViewPrivate.disconnectAll' has no cute function yet. "
        "Qt's 'void QAbstractItemViewPrivate::disconnectAll()': leans on "
        "'QAbstractItemViewPrivate::delegateSizeHintChanged(QModelIndex "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def disconnectDelegate(*__, **_) -> Never:
    """
    Qt's 'void
    QAbstractItemViewPrivate::disconnectDelegate(QAbstractItemDelegate
    *delegate)': leans on
    'QAbstractItemViewPrivate::delegateSizeHintChanged(QModelIndex const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemViewPrivate.disconnectDelegate' has no cute function "
        "yet. Qt's 'void "
        "QAbstractItemViewPrivate::disconnectDelegate(QAbstractItemDelegate "
        "*delegate)': leans on "
        "'QAbstractItemViewPrivate::delegateSizeHintChanged(QModelIndex "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
