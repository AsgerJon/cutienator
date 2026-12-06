"""
QComboBoxPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qcombobox_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QComboBoxPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QComboBox, QStyle, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QModelIndex, QPoint, QRect, QSize
  from ..QtGui import QIcon
  from . import QStyleOptionViewItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']
  QPoint = WAIT['QPoint']
  QSize = WAIT['QSize']
  QStyleOptionViewItem = WAIT['QStyleOptionViewItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QComboBoxPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QComboBoxPrivate: a plain Python object standing in
  front of one C++ QComboBoxPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QComboBoxPrivate is built
  on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QComboBoxPrivate that has a ritual and that Python
  can call so far, 33 names in all: 'q_func', 'init',
  'updateLineEditGeometry', 'matchFlags', 'editingFinished', 'returnPressed',
  'itemSelected', 'emitActivated', 'emitHighlighted',
  'emitCurrentIndexChanged', 'modelDestroyed', 'updateMicroFocus',
  'completerActivated', 'resetButton', 'updateIndexBeforeChange',
  'updateArrow', 'updateHoverControl', 'trySetValidIndex', 'popupGeometry',
  'newHoverControl', 'computeWidthHint', 'recomputeSizeHint', 'itemText',
  'itemIcon', 'itemRole', 'updateLayoutDirection', 'setCurrentIndex',
  'initViewItemOption', 'updateViewContainerPaletteAndOpacity',
  'updateFocusPolicy', 'doHidePopup', 'updateCurrentText', 'disconnectModel'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QComboBoxPrivate that Python can read are attributes, 27 in all:
  'model', 'lineEdit', 'container', 'currentIndex', 'root',
  'placeholderText', 'currentText', 'hoverRect', 'iconSize',
  'minimumSizeHint', 'sizeHint', 'insertPolicy', 'sizeAdjustPolicy',
  'arrowState', 'hoverControl', 'labelDrawingMode', 'minimumContentsLength',
  'indexBeforeChange', 'maxVisibleItems', 'maxCount', 'modelColumn',
  'placeholderIndex', 'shownOnce', 'duplicatesEnabled', 'frame', 'inserting',
  'hidingPopup'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QComboBox *QComboBoxPrivate::q_func() const': takes in Python
    what 'QComboBox *QComboBoxPrivate::q_func()' takes.
  - Qt's 'QComboBoxPrivate::~QComboBoxPrivate()': the destructor: Python
    never removes a C++ QComboBoxPrivate.
  - Qt's 'writes the data member QPointer<QComboBoxPrivateContainer>
    QComboBoxPrivate::container': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  13 of the 49 functions Qt declares: 11 leans on 'QComboBoxDelegate; 2
  cannot be called and cannot be called through the meta-object and cannot be
  copied.

  What to expect
  --------------

  - The C++ QComboBoxPrivate is created at the first use, not by
    'QComboBoxPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QComboBoxPrivate.
  - Each name of Qt's QComboBoxPrivate that has no cute function yet,
    'adjustComboBoxSize', 'complete', 'connectModel', 'contains',
    'dataChanged', 'keyboardSearchString', 'modelChanged', 'modelReset',
    'rowsInserted', 'rowsRemoved', 'showPopupFromMouseEvent',
    'updateDelegate', 'viewContainer', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QComboBoxPrivate'

  #  A C++ QComboBoxPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QComboBoxPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QComboBoxPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  model = Field()
  lineEdit = Field()
  container = Field()
  currentIndex = Field()
  root = Field()
  placeholderText = Field()
  currentText = Field()
  hoverRect = Field()
  iconSize = Field()
  minimumSizeHint = Field()
  sizeHint = Field()
  insertPolicy = Field()
  sizeAdjustPolicy = Field()
  arrowState = Field()
  hoverControl = Field()
  labelDrawingMode = Field()
  minimumContentsLength = Field()
  indexBeforeChange = Field()
  maxVisibleItems = Field()
  maxCount = Field()
  modelColumn = Field()
  placeholderIndex = Field()
  shownOnce = Field()
  duplicatesEnabled = Field()
  frame = Field()
  inserting = Field()
  hidingPopup = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.GET
  def _getModel(self) -> Optional[QAbstractItemModel]:
    """
    Reads Qt's data member 'QAbstractItemModel * QComboBoxPrivate::model'.
    """
    #  reads the data member QAbstractItemModel * QComboBoxPrivate::model
    address = self.uglySide.call('ritual_get_16QComboBoxPrivate5model')
    from ..QtCore import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  @lineEdit.GET
  def _getLineEdit(self) -> Optional[QLineEdit]:
    """
    Reads Qt's data member 'QLineEdit * QComboBoxPrivate::lineEdit'.
    """
    #  reads the data member QLineEdit * QComboBoxPrivate::lineEdit
    address = self.uglySide.call('ritual_get_16QComboBoxPrivate8lineEdit')
    from . import QLineEdit
    return QLineEdit._cuteAt(address)

  @container.GET
  def _getContainer(self) -> Optional[QComboBoxPrivateContainer]:
    """
    Reads Qt's data member 'QPointer<QComboBoxPrivateContainer>
    QComboBoxPrivate::container'.
    """
    #  reads the data member QPointer<QComboBoxPrivateContainer>
    #      QComboBoxPrivate::container
    address = self.uglySide.call('ritual_get_16QComboBoxPrivate9container')
    from . import QComboBoxPrivateContainer
    return QComboBoxPrivateContainer._cuteAt(address)

  @currentIndex.GET
  def _getCurrentIndex(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex
    QComboBoxPrivate::currentIndex' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QComboBoxPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPersistentModelIndex
    #      QComboBoxPrivate::currentIndex
    address = self.uglySide.call(
        'ritual_get_16QComboBoxPrivate12currentIndex',
    )
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  @root.GET
  def _getRoot(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex QComboBoxPrivate::root' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QComboBoxPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPersistentModelIndex QComboBoxPrivate::root
    address = self.uglySide.call('ritual_get_16QComboBoxPrivate4root')
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  @placeholderText.GET
  def _getPlaceholderText(self) -> str:
    """
    Reads Qt's data member 'QString QComboBoxPrivate::placeholderText'.
    """
    #  reads the data member QString QComboBoxPrivate::placeholderText
    return self.uglySide.call(
        'ritual_get_16QComboBoxPrivate15placeholderText',
    )

  @currentText.GET
  def _getCurrentText(self) -> str:
    """
    Reads Qt's data member 'QString QComboBoxPrivate::currentText'.
    """
    #  reads the data member QString QComboBoxPrivate::currentText
    return self.uglySide.call('ritual_get_16QComboBoxPrivate11currentText')

  @hoverRect.GET
  def _getHoverRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QComboBoxPrivate::hoverRect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QComboBoxPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QComboBoxPrivate::hoverRect
    address = self.uglySide.call('ritual_get_16QComboBoxPrivate9hoverRect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @iconSize.GET
  def _getIconSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QComboBoxPrivate::iconSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QComboBoxPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QComboBoxPrivate::iconSize
    address = self.uglySide.call('ritual_get_16QComboBoxPrivate8iconSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @minimumSizeHint.GET
  def _getMinimumSizeHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize QComboBoxPrivate::minimumSizeHint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QComboBoxPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QComboBoxPrivate::minimumSizeHint
    address = self.uglySide.call(
        'ritual_get_16QComboBoxPrivate15minimumSizeHint',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @sizeHint.GET
  def _getSizeHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize QComboBoxPrivate::sizeHint' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QComboBoxPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QComboBoxPrivate::sizeHint
    address = self.uglySide.call('ritual_get_16QComboBoxPrivate8sizeHint')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @insertPolicy.GET
  def _getInsertPolicy(self) -> QComboBox.InsertPolicy:
    """
    Reads Qt's data member 'QComboBox::InsertPolicy
    QComboBoxPrivate::insertPolicy'.
    """
    #  reads the data member QComboBox::InsertPolicy
    #      QComboBoxPrivate::insertPolicy
    return QComboBox.InsertPolicy(self.uglySide.call(
        'ritual_get_16QComboBoxPrivate12insertPolicy',
    ))

  @sizeAdjustPolicy.GET
  def _getSizeAdjustPolicy(self) -> QComboBox.SizeAdjustPolicy:
    """
    Reads Qt's data member 'QComboBox::SizeAdjustPolicy
    QComboBoxPrivate::sizeAdjustPolicy'.
    """
    #  reads the data member QComboBox::SizeAdjustPolicy
    #      QComboBoxPrivate::sizeAdjustPolicy
    return QComboBox.SizeAdjustPolicy(self.uglySide.call(
        'ritual_get_16QComboBoxPrivate16sizeAdjustPolicy',
    ))

  @arrowState.GET
  def _getArrowState(self) -> QStyle.StateFlag:
    """
    Reads Qt's data member 'QStyle::StateFlag QComboBoxPrivate::arrowState'.
    """
    #  reads the data member QStyle::StateFlag QComboBoxPrivate::arrowState
    return QStyle.StateFlag(self.uglySide.call(
        'ritual_get_16QComboBoxPrivate10arrowState',
    ))

  @hoverControl.GET
  def _getHoverControl(self) -> QStyle.SubControl:
    """
    Reads Qt's data member 'QStyle::SubControl
    QComboBoxPrivate::hoverControl'.
    """
    #  reads the data member QStyle::SubControl
    #      QComboBoxPrivate::hoverControl
    return QStyle.SubControl(self.uglySide.call(
        'ritual_get_16QComboBoxPrivate12hoverControl',
    ))

  @labelDrawingMode.GET
  def _getLabelDrawingMode(self) -> QComboBox.LabelDrawingMode:
    """
    Reads Qt's data member 'QComboBox::LabelDrawingMode
    QComboBoxPrivate::labelDrawingMode'.
    """
    #  reads the data member QComboBox::LabelDrawingMode
    #      QComboBoxPrivate::labelDrawingMode
    return QComboBox.LabelDrawingMode(self.uglySide.call(
        'ritual_get_16QComboBoxPrivate16labelDrawingMode',
    ))

  @minimumContentsLength.GET
  def _getMinimumContentsLength(self) -> int:
    """
    Reads Qt's data member 'int QComboBoxPrivate::minimumContentsLength'.
    """
    #  reads the data member int QComboBoxPrivate::minimumContentsLength
    return self.uglySide.call(
        'ritual_get_16QComboBoxPrivate21minimumContentsLength',
    )

  @indexBeforeChange.GET
  def _getIndexBeforeChange(self) -> int:
    """
    Reads Qt's data member 'int QComboBoxPrivate::indexBeforeChange'.
    """
    #  reads the data member int QComboBoxPrivate::indexBeforeChange
    return self.uglySide.call(
        'ritual_get_16QComboBoxPrivate17indexBeforeChange',
    )

  @maxVisibleItems.GET
  def _getMaxVisibleItems(self) -> int:
    """
    Reads Qt's data member 'int QComboBoxPrivate::maxVisibleItems'.
    """
    #  reads the data member int QComboBoxPrivate::maxVisibleItems
    return self.uglySide.call(
        'ritual_get_16QComboBoxPrivate15maxVisibleItems',
    )

  @maxCount.GET
  def _getMaxCount(self) -> int:
    """
    Reads Qt's data member 'int QComboBoxPrivate::maxCount'.
    """
    #  reads the data member int QComboBoxPrivate::maxCount
    return self.uglySide.call('ritual_get_16QComboBoxPrivate8maxCount')

  @modelColumn.GET
  def _getModelColumn(self) -> int:
    """
    Reads Qt's data member 'int QComboBoxPrivate::modelColumn'.
    """
    #  reads the data member int QComboBoxPrivate::modelColumn
    return self.uglySide.call('ritual_get_16QComboBoxPrivate11modelColumn')

  @placeholderIndex.GET
  def _getPlaceholderIndex(self) -> int:
    """
    Reads Qt's data member 'int QComboBoxPrivate::placeholderIndex'.
    """
    #  reads the data member int QComboBoxPrivate::placeholderIndex
    return self.uglySide.call(
        'ritual_get_16QComboBoxPrivate16placeholderIndex',
    )

  @shownOnce.GET
  def _getShownOnce(self) -> bool:
    """
    Reads Qt's data member 'bool QComboBoxPrivate::shownOnce'.
    """
    #  reads the data member bool QComboBoxPrivate::shownOnce
    return self.uglySide.call('ritual_get_16QComboBoxPrivate9shownOnce')

  @duplicatesEnabled.GET
  def _getDuplicatesEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QComboBoxPrivate::duplicatesEnabled'.
    """
    #  reads the data member bool QComboBoxPrivate::duplicatesEnabled
    return self.uglySide.call(
        'ritual_get_16QComboBoxPrivate17duplicatesEnabled',
    )

  @frame.GET
  def _getFrame(self) -> bool:
    """
    Reads Qt's data member 'bool QComboBoxPrivate::frame'.
    """
    #  reads the data member bool QComboBoxPrivate::frame
    return self.uglySide.call('ritual_get_16QComboBoxPrivate5frame')

  @inserting.GET
  def _getInserting(self) -> bool:
    """
    Reads Qt's data member 'bool QComboBoxPrivate::inserting'.
    """
    #  reads the data member bool QComboBoxPrivate::inserting
    return self.uglySide.call('ritual_get_16QComboBoxPrivate9inserting')

  @hidingPopup.GET
  def _getHidingPopup(self) -> bool:
    """
    Reads Qt's data member 'bool QComboBoxPrivate::hidingPopup'.
    """
    #  reads the data member bool QComboBoxPrivate::hidingPopup
    return self.uglySide.call('ritual_get_16QComboBoxPrivate11hidingPopup')

  def matchFlags(self) -> Qt.MatchFlags:
    """
    Calls Qt's 'Qt::MatchFlags QComboBoxPrivate::matchFlags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcomboboxprivate.html#matchFlags

    Returns
    -------

    Qt.MatchFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::MatchFlags QComboBoxPrivate::matchFlags() const
    return Qt.MatchFlags(self.uglySide.call(
        'ritual_ZNK16QComboBoxPrivate10matchFlagsEv',
    ))

  @overload(QPoint)
  def popupGeometry(self, globalPos: QPoint) -> QRect:
    """
    Calls Qt's 'QRect QComboBoxPrivate::popupGeometry(const QPoint
    &globalPos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#popupGeometry

    Parameters
    ----------

    globalPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QComboBoxPrivate::popupGeometry(const QPoint &globalPos) const
    address = self.uglySide.call(
        'ritual_ZNK16QComboBoxPrivate13popupGeometryERK6QPoint',
        self._valueOf(globalPos),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def computeWidthHint(self) -> int:
    """
    Calls Qt's 'int QComboBoxPrivate::computeWidthHint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#computeWidthHint
    """
    #  int QComboBoxPrivate::computeWidthHint() const
    return self.uglySide.call(
        'ritual_ZNK16QComboBoxPrivate16computeWidthHintEv',
    )

  @overload(QSize)
  def recomputeSizeHint(self, sh: QSize) -> QSize:
    """
    Calls Qt's 'QSize QComboBoxPrivate::recomputeSizeHint(QSize &sh) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#recomputeSizeHint

    Parameters
    ----------

    sh : QSize
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QComboBoxPrivate::recomputeSizeHint(QSize &sh) const
    address = self.uglySide.call(
        'ritual_ZNK16QComboBoxPrivate17recomputeSizeHintER5QSize',
        self._addressOf(sh),
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QModelIndex)
  def itemText(self, index: QModelIndex) -> str:
    """
    Calls Qt's 'QString QComboBoxPrivate::itemText(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcomboboxprivate.html#itemText

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QComboBoxPrivate::itemText(const QModelIndex &index) const
    return self.uglySide.call(
        'ritual_ZNK16QComboBoxPrivate8itemTextERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def itemIcon(self, index: QModelIndex) -> QIcon:
    """
    Calls Qt's 'QIcon QComboBoxPrivate::itemIcon(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcomboboxprivate.html#itemIcon

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QComboBoxPrivate::itemIcon(const QModelIndex &index) const
    address = self.uglySide.call(
        'ritual_ZNK16QComboBoxPrivate8itemIconERK11QModelIndex',
        self._valueOf(index),
    )
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  def itemRole(self) -> int:
    """
    Calls Qt's 'int QComboBoxPrivate::itemRole() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcomboboxprivate.html#itemRole
    """
    #  int QComboBoxPrivate::itemRole() const
    return self.uglySide.call('ritual_ZNK16QComboBoxPrivate8itemRoleEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.SET
  def _setModel(self, value: QAbstractItemModel) -> None:
    """
    Writes Qt's data member 'QAbstractItemModel * QComboBoxPrivate::model'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAbstractItemModel
    if not isinstance(value, (QAbstractItemModel, NoneType)):
      raise TypeException('model', value, QAbstractItemModel, NoneType)
    #  writes the data member QAbstractItemModel * QComboBoxPrivate::model
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate5model', self._addressOf(value),
    )

  @lineEdit.SET
  def _setLineEdit(self, value: QLineEdit) -> None:
    """
    Writes Qt's data member 'QLineEdit * QComboBoxPrivate::lineEdit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLineEdit
    if not isinstance(value, (QLineEdit, NoneType)):
      raise TypeException('lineEdit', value, QLineEdit, NoneType)
    #  writes the data member QLineEdit * QComboBoxPrivate::lineEdit
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate8lineEdit', self._addressOf(value),
    )

  @currentIndex.SET
  def _setCurrentIndex(self, value: QPersistentModelIndex) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex
    QComboBoxPrivate::currentIndex'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException('currentIndex', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex
    #      QComboBoxPrivate::currentIndex
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate12currentIndex', self._valueOf(value),
    )

  @root.SET
  def _setRoot(self, value: QPersistentModelIndex) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex QComboBoxPrivate::root'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException('root', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex QComboBoxPrivate::root
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate4root', self._valueOf(value),
    )

  @placeholderText.SET
  def _setPlaceholderText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QComboBoxPrivate::placeholderText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('placeholderText', value, str)
    #  writes the data member QString QComboBoxPrivate::placeholderText
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate15placeholderText', value,
    )

  @currentText.SET
  def _setCurrentText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QComboBoxPrivate::currentText'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('currentText', value, str)
    #  writes the data member QString QComboBoxPrivate::currentText
    self.uglySide.call('ritual_set_16QComboBoxPrivate11currentText', value)

  @hoverRect.SET
  def _setHoverRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QComboBoxPrivate::hoverRect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('hoverRect', value, QRect)
    #  writes the data member QRect QComboBoxPrivate::hoverRect
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate9hoverRect', self._valueOf(value),
    )

  @iconSize.SET
  def _setIconSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QComboBoxPrivate::iconSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('iconSize', value, QSize)
    #  writes the data member QSize QComboBoxPrivate::iconSize
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate8iconSize', self._valueOf(value),
    )

  @minimumSizeHint.SET
  def _setMinimumSizeHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QComboBoxPrivate::minimumSizeHint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('minimumSizeHint', value, QSize)
    #  writes the data member QSize QComboBoxPrivate::minimumSizeHint
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate15minimumSizeHint',
        self._valueOf(value),
    )

  @sizeHint.SET
  def _setSizeHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QComboBoxPrivate::sizeHint'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('sizeHint', value, QSize)
    #  writes the data member QSize QComboBoxPrivate::sizeHint
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate8sizeHint', self._valueOf(value),
    )

  @insertPolicy.SET
  def _setInsertPolicy(self, value: QComboBox.InsertPolicy) -> None:
    """
    Writes Qt's data member 'QComboBox::InsertPolicy
    QComboBoxPrivate::insertPolicy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QComboBox.InsertPolicy):
      raise TypeException('insertPolicy', value, QComboBox.InsertPolicy)
    #  writes the data member QComboBox::InsertPolicy
    #      QComboBoxPrivate::insertPolicy
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate12insertPolicy', value.value,
    )

  @sizeAdjustPolicy.SET
  def _setSizeAdjustPolicy(self, value: QComboBox.SizeAdjustPolicy) -> None:
    """
    Writes Qt's data member 'QComboBox::SizeAdjustPolicy
    QComboBoxPrivate::sizeAdjustPolicy'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QComboBox.SizeAdjustPolicy):
      raise TypeException(
          'sizeAdjustPolicy', value, QComboBox.SizeAdjustPolicy)
    #  writes the data member QComboBox::SizeAdjustPolicy
    #      QComboBoxPrivate::sizeAdjustPolicy
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate16sizeAdjustPolicy', value.value,
    )

  @arrowState.SET
  def _setArrowState(self, value: QStyle.StateFlag) -> None:
    """
    Writes Qt's data member 'QStyle::StateFlag QComboBoxPrivate::arrowState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyle.StateFlag):
      raise TypeException('arrowState', value, QStyle.StateFlag)
    #  writes the data member QStyle::StateFlag QComboBoxPrivate::arrowState
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate10arrowState', value.value,
    )

  @hoverControl.SET
  def _setHoverControl(self, value: QStyle.SubControl) -> None:
    """
    Writes Qt's data member 'QStyle::SubControl
    QComboBoxPrivate::hoverControl'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyle.SubControl):
      raise TypeException('hoverControl', value, QStyle.SubControl)
    #  writes the data member QStyle::SubControl
    #      QComboBoxPrivate::hoverControl
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate12hoverControl', value.value,
    )

  @labelDrawingMode.SET
  def _setLabelDrawingMode(self, value: QComboBox.LabelDrawingMode) -> None:
    """
    Writes Qt's data member 'QComboBox::LabelDrawingMode
    QComboBoxPrivate::labelDrawingMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QComboBox.LabelDrawingMode):
      raise TypeException(
          'labelDrawingMode', value, QComboBox.LabelDrawingMode)
    #  writes the data member QComboBox::LabelDrawingMode
    #      QComboBoxPrivate::labelDrawingMode
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate16labelDrawingMode', value.value,
    )

  @minimumContentsLength.SET
  def _setMinimumContentsLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int QComboBoxPrivate::minimumContentsLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minimumContentsLength', value, int)
    #  writes the data member int QComboBoxPrivate::minimumContentsLength
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate21minimumContentsLength', value,
    )

  @indexBeforeChange.SET
  def _setIndexBeforeChange(self, value: int) -> None:
    """
    Writes Qt's data member 'int QComboBoxPrivate::indexBeforeChange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexBeforeChange', value, int)
    #  writes the data member int QComboBoxPrivate::indexBeforeChange
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate17indexBeforeChange', value,
    )

  @maxVisibleItems.SET
  def _setMaxVisibleItems(self, value: int) -> None:
    """
    Writes Qt's data member 'int QComboBoxPrivate::maxVisibleItems'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxVisibleItems', value, int)
    #  writes the data member int QComboBoxPrivate::maxVisibleItems
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate15maxVisibleItems', value,
    )

  @maxCount.SET
  def _setMaxCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QComboBoxPrivate::maxCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxCount', value, int)
    #  writes the data member int QComboBoxPrivate::maxCount
    self.uglySide.call('ritual_set_16QComboBoxPrivate8maxCount', value)

  @modelColumn.SET
  def _setModelColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QComboBoxPrivate::modelColumn'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('modelColumn', value, int)
    #  writes the data member int QComboBoxPrivate::modelColumn
    self.uglySide.call('ritual_set_16QComboBoxPrivate11modelColumn', value)

  @placeholderIndex.SET
  def _setPlaceholderIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QComboBoxPrivate::placeholderIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('placeholderIndex', value, int)
    #  writes the data member int QComboBoxPrivate::placeholderIndex
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate16placeholderIndex', value,
    )

  @shownOnce.SET
  def _setShownOnce(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QComboBoxPrivate::shownOnce'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shownOnce', value, bool)
    #  writes the data member bool QComboBoxPrivate::shownOnce
    self.uglySide.call('ritual_set_16QComboBoxPrivate9shownOnce', value)

  @duplicatesEnabled.SET
  def _setDuplicatesEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QComboBoxPrivate::duplicatesEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('duplicatesEnabled', value, bool)
    #  writes the data member bool QComboBoxPrivate::duplicatesEnabled
    self.uglySide.call(
        'ritual_set_16QComboBoxPrivate17duplicatesEnabled', value,
    )

  @frame.SET
  def _setFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QComboBoxPrivate::frame'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('frame', value, bool)
    #  writes the data member bool QComboBoxPrivate::frame
    self.uglySide.call('ritual_set_16QComboBoxPrivate5frame', value)

  @inserting.SET
  def _setInserting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QComboBoxPrivate::inserting'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inserting', value, bool)
    #  writes the data member bool QComboBoxPrivate::inserting
    self.uglySide.call('ritual_set_16QComboBoxPrivate9inserting', value)

  @hidingPopup.SET
  def _setHidingPopup(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QComboBoxPrivate::hidingPopup'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hidingPopup', value, bool)
    #  writes the data member bool QComboBoxPrivate::hidingPopup
    self.uglySide.call('ritual_set_16QComboBoxPrivate11hidingPopup', value)

  @overload(QModelIndex)
  def setCurrentIndex(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::setCurrentIndex(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#setCurrentIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QComboBoxPrivate::setCurrentIndex(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate15setCurrentIndexERK11QModelIndex',
        self._valueOf(index),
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
    Notes what was given, for Qt's 'QComboBoxPrivate::QComboBoxPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#QComboBoxPrivate
    """
    #  QComboBoxPrivate::QComboBoxPrivate()
    self._noteCreation(QComboBoxPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QComboBoxPrivateC1Ev',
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

  def q_func(self) -> Optional[QComboBox]:
    """
    Calls Qt's 'QComboBox *QComboBoxPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcomboboxprivate.html#q_func

    Returns
    -------

    Optional[QComboBox]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QComboBox *QComboBoxPrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QComboBoxPrivate6q_funcEv')
    return QComboBox._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qcomboboxprivate.html#init
    """
    #  void QComboBoxPrivate::init()
    self.uglySide.call('ritual_ZN16QComboBoxPrivate4initEv')

  def updateLineEditGeometry(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::updateLineEditGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#updateLineEditGeometry
    """
    #  void QComboBoxPrivate::updateLineEditGeometry()
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate22updateLineEditGeometryEv',
    )

  def editingFinished(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::editingFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#editingFinished
    """
    #  void QComboBoxPrivate::editingFinished()
    self.uglySide.call('ritual_ZN16QComboBoxPrivate15editingFinishedEv')

  def returnPressed(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::returnPressed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#returnPressed
    """
    #  void QComboBoxPrivate::returnPressed()
    self.uglySide.call('ritual_ZN16QComboBoxPrivate13returnPressedEv')

  @overload(QModelIndex)
  def itemSelected(self, item: QModelIndex) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::itemSelected(const QModelIndex
    &item)'.

    Qt's own words: https://doc.qt.io/qt-6/qcomboboxprivate.html#itemSelected

    Parameters
    ----------

    item : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QComboBoxPrivate::itemSelected(const QModelIndex &item)
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate12itemSelectedERK11QModelIndex',
        self._valueOf(item),
    )

  @overload(QModelIndex)
  def emitActivated(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::emitActivated(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#emitActivated

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QComboBoxPrivate::emitActivated(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate13emitActivatedERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def emitHighlighted(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::emitHighlighted(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#emitHighlighted

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QComboBoxPrivate::emitHighlighted(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate15emitHighlightedERK11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def emitCurrentIndexChanged(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::emitCurrentIndexChanged(const
    QModelIndex &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#emitCurrentIndexChanged

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QComboBoxPrivate::emitCurrentIndexChanged(const QModelIndex
    #      &index)
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate23emitCurrentIndexChangedERK11QModelInd'
        'ex',
        self._valueOf(index),
    )

  def modelDestroyed(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::modelDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#modelDestroyed
    """
    #  void QComboBoxPrivate::modelDestroyed()
    self.uglySide.call('ritual_ZN16QComboBoxPrivate14modelDestroyedEv')

  def updateMicroFocus(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::updateMicroFocus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#updateMicroFocus
    """
    #  void QComboBoxPrivate::updateMicroFocus()
    self.uglySide.call('ritual_ZN16QComboBoxPrivate16updateMicroFocusEv')

  @overload(QModelIndex)
  def completerActivated(self, index: QModelIndex) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::completerActivated(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#completerActivated

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QComboBoxPrivate::completerActivated(const QModelIndex &index)
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate18completerActivatedERK11QModelIndex',
        self._valueOf(index),
    )

  def resetButton(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::resetButton()'.

    Qt's own words: https://doc.qt.io/qt-6/qcomboboxprivate.html#resetButton
    """
    #  void QComboBoxPrivate::resetButton()
    self.uglySide.call('ritual_ZN16QComboBoxPrivate11resetButtonEv')

  def updateIndexBeforeChange(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::updateIndexBeforeChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#updateIndexBeforeChange
    """
    #  void QComboBoxPrivate::updateIndexBeforeChange()
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate23updateIndexBeforeChangeEv',
    )

  @overload(QStyle.StateFlag)
  def updateArrow(self, state: QStyle.StateFlag) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::updateArrow(QStyle::StateFlag state)'.

    Qt's own words: https://doc.qt.io/qt-6/qcomboboxprivate.html#updateArrow

    Parameters
    ----------

    state : QStyle.StateFlag
      Passed on as its number.
    """
    #  void QComboBoxPrivate::updateArrow(QStyle::StateFlag state)
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate11updateArrowEN6QStyle9StateFlagE',
        state.value,
    )

  @overload(QPoint)
  def updateHoverControl(self, pos: QPoint) -> bool:
    """
    Calls Qt's 'bool QComboBoxPrivate::updateHoverControl(const QPoint
    &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#updateHoverControl

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool QComboBoxPrivate::updateHoverControl(const QPoint &pos)
    return self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate18updateHoverControlERK6QPoint',
        self._valueOf(pos),
    )

  def trySetValidIndex(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::trySetValidIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#trySetValidIndex
    """
    #  void QComboBoxPrivate::trySetValidIndex()
    self.uglySide.call('ritual_ZN16QComboBoxPrivate16trySetValidIndexEv')

  @overload(QPoint)
  def newHoverControl(self, pos: QPoint) -> QStyle.SubControl:
    """
    Calls Qt's 'QStyle::SubControl QComboBoxPrivate::newHoverControl(const
    QPoint &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#newHoverControl

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QStyle.SubControl
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QStyle.SubControl(number)' gives.
    """
    #  QStyle::SubControl QComboBoxPrivate::newHoverControl(const QPoint
    #      &pos)
    return QStyle.SubControl(self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate15newHoverControlERK6QPoint',
        self._valueOf(pos),
    ))

  def updateLayoutDirection(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::updateLayoutDirection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#updateLayoutDirection
    """
    #  void QComboBoxPrivate::updateLayoutDirection()
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate21updateLayoutDirectionEv',
    )

  @overload(QStyleOptionViewItem)
  @overload(NoneType)
  def initViewItemOption(
      self,
      option: Optional[QStyleOptionViewItem],
  ) -> None:
    """
    Calls Qt's 'void
    QComboBoxPrivate::initViewItemOption(QStyleOptionViewItem *option)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#initViewItemOption

    Parameters
    ----------

    option : Optional[QStyleOptionViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QComboBoxPrivate::initViewItemOption(QStyleOptionViewItem
    #      *option) const
    self.uglySide.call(
        'ritual_ZNK16QComboBoxPrivate18initViewItemOptionEP20QStyleOptionVi'
        'ewItem',
        self._addressOf(option),
    )

  def updateViewContainerPaletteAndOpacity(self) -> None:
    """
    Calls Qt's 'void
    QComboBoxPrivate::updateViewContainerPaletteAndOpacity()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html
    """
    #  void QComboBoxPrivate::updateViewContainerPaletteAndOpacity()
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate36updateViewContainerPaletteAndOpacityE'
        'v',
    )

  def updateFocusPolicy(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::updateFocusPolicy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#updateFocusPolicy
    """
    #  void QComboBoxPrivate::updateFocusPolicy()
    self.uglySide.call('ritual_ZN16QComboBoxPrivate17updateFocusPolicyEv')

  def doHidePopup(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::doHidePopup()'.

    Qt's own words: https://doc.qt.io/qt-6/qcomboboxprivate.html#doHidePopup
    """
    #  void QComboBoxPrivate::doHidePopup()
    self.uglySide.call('ritual_ZN16QComboBoxPrivate11doHidePopupEv')

  @overload(str)
  def updateCurrentText(self, text: str) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::updateCurrentText(const QString
    &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#updateCurrentText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QComboBoxPrivate::updateCurrentText(const QString &text)
    self.uglySide.call(
        'ritual_ZN16QComboBoxPrivate17updateCurrentTextERK7QString', text,
    )

  def disconnectModel(self) -> None:
    """
    Calls Qt's 'void QComboBoxPrivate::disconnectModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcomboboxprivate.html#disconnectModel
    """
    #  void QComboBoxPrivate::disconnectModel()
    self.uglySide.call('ritual_ZN16QComboBoxPrivate15disconnectModelEv')

  @staticmethod
  def adjustComboBoxSize(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::adjustComboBoxSize()': leans on
    'QComboBoxDelegate::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.adjustComboBoxSize' has no cute function yet. "
        "Qt's 'void QComboBoxPrivate::adjustComboBoxSize()': leans on "
        "'QComboBoxDelegate::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def complete(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::complete()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.complete' has no cute function yet. Qt's 'void "
        "QComboBoxPrivate::complete()': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def connectModel(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::connectModel()': leans on
    'QComboBoxDelegate::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.connectModel' has no cute function yet. Qt's "
        "'void QComboBoxPrivate::connectModel()': leans on "
        "'QComboBoxDelegate::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def contains(*__, **_) -> Never:
    """
    Qt's 'bool QComboBoxPrivate::contains(const QString &text, int role)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.contains' has no cute function yet. Qt's 'bool "
        "QComboBoxPrivate::contains(const QString &text, int role)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def dataChanged(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::dataChanged(const QModelIndex &topLeft,
    const QModelIndex &bottomRight)': leans on
    'QComboBoxDelegate::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.dataChanged' has no cute function yet. Qt's "
        "'void QComboBoxPrivate::dataChanged(const QModelIndex &topLeft, "
        "const QModelIndex &bottomRight)': leans on "
        "'QComboBoxDelegate::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def keyboardSearchString(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::keyboardSearchString(const QString &text)':
    leans on 'QComboBoxDelegate::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.keyboardSearchString' has no cute function yet. "
        "Qt's 'void QComboBoxPrivate::keyboardSearchString(const QString "
        "&text)': leans on 'QComboBoxDelegate::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def modelChanged(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::modelChanged()': leans on
    'QComboBoxDelegate::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.modelChanged' has no cute function yet. Qt's "
        "'void QComboBoxPrivate::modelChanged()': leans on "
        "'QComboBoxDelegate::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def modelReset(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::modelReset()': leans on
    'QComboBoxDelegate::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.modelReset' has no cute function yet. Qt's 'void "
        "QComboBoxPrivate::modelReset()': leans on "
        "'QComboBoxDelegate::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def rowsInserted(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::rowsInserted(const QModelIndex &parent, int
    start, int end)': leans on 'QComboBoxDelegate::staticMetaObject', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.rowsInserted' has no cute function yet. Qt's "
        "'void QComboBoxPrivate::rowsInserted(const QModelIndex &parent, "
        "int start, int end)': leans on "
        "'QComboBoxDelegate::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def rowsRemoved(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::rowsRemoved(const QModelIndex &parent, int
    start, int end)': leans on 'QComboBoxDelegate::staticMetaObject', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.rowsRemoved' has no cute function yet. Qt's "
        "'void QComboBoxPrivate::rowsRemoved(const QModelIndex &parent, int "
        "start, int end)': leans on 'QComboBoxDelegate::staticMetaObject', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def showPopupFromMouseEvent(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::showPopupFromMouseEvent(QMouseEvent *e)':
    leans on 'QComboBoxDelegate::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.showPopupFromMouseEvent' has no cute function "
        "yet. Qt's 'void "
        "QComboBoxPrivate::showPopupFromMouseEvent(QMouseEvent *e)': leans "
        "on 'QComboBoxDelegate::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def updateDelegate(*__, **_) -> Never:
    """
    Qt's 'void QComboBoxPrivate::updateDelegate(bool force)': leans on
    'QComboBoxDelegate::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.updateDelegate' has no cute function yet. Qt's "
        "'void QComboBoxPrivate::updateDelegate(bool force)': leans on "
        "'QComboBoxDelegate::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def viewContainer(*__, **_) -> Never:
    """
    Qt's 'QComboBoxPrivateContainer *QComboBoxPrivate::viewContainer()':
    leans on 'QComboBoxDelegate::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QComboBoxPrivate.viewContainer' has no cute function yet. Qt's "
        "'QComboBoxPrivateContainer *QComboBoxPrivate::viewContainer()': "
        "leans on 'QComboBoxDelegate::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
