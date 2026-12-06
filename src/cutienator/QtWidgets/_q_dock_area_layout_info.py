"""
QDockAreaLayoutInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qdockarealayout_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDockAreaLayoutInfo to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QInternal, QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QRect, QSize
  from ..QtGui import QRegion
  from . import QDockAreaLayoutItem, QLayoutItem, QMainWindow, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLayoutItem = WAIT['QLayoutItem']
  QMainWindow = WAIT['QMainWindow']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDockAreaLayoutInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDockAreaLayoutInfo: a plain Python object standing
  in front of one C++ QDockAreaLayoutInfo.

  C++ hands a QDockAreaLayoutInfo around as a copy, so every C++
  QDockAreaLayoutInfo behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDockAreaLayoutInfo that has a ritual and that
  Python can call so far, 29 names in all: 'size', 'plug', 'unplug',
  'remove', 'unnest', 'split', 'item', 'info', 'expansive', 'separatorRect',
  'clear', 'isEmpty', 'hasGapItem', 'onlyHasPlaceholders', 'next', 'prev',
  'indexOf', 'indexOfPlaceHolder', 'takeWidgetItem', 'separatorRegion',
  'itemAt', 'deleteAllLayoutItems', 'usedSeparatorWidgets', 'currentTabId',
  'setCurrentTab', 'setCurrentTabId', 'setTabBarShape',
  'tabIndexToListIndex', 'moveTab'. It can be made from Python, in 3 ways;
  see '__init__'. The data members of Qt's QDockAreaLayoutInfo that Python
  can read are attributes, 10 in all: 'sep', 'separatorWidgets', 'dockPos',
  'o', 'rect', 'mainWindow', 'item_list', 'tabbed', 'tabBar', 'tabBarShape';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDockAreaLayoutInfo::~QDockAreaLayoutInfo()': the destructor:
    Python removes its C++ QDockAreaLayoutInfo by it, and has no other use
    for it.
  - Qt's 'writes the data member const int * QDockAreaLayoutInfo::sep': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  28 of the 64 functions Qt declares: 19 leans on 'QDockWidgetGroupWindow; 3
  Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file; 3 leans on 'QToolBarLayout; 2 leans on
  'lcQpaDockWidgets()', which Qt's source does not mark for use from outside
  Qt and has no code for that could be taken; 1 cannot be called and cannot
  be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QDockAreaLayoutInfo is created at the first use, not by
    'QDockAreaLayoutInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDockAreaLayoutInfo back gives a copy the ritual made
    for Python, in a new cute QDockAreaLayoutInfo.
  - Each name of Qt's QDockAreaLayoutInfo that has no cute function yet,
    'add', 'apply', 'changeSize', 'findSeparator', 'fitItems', 'gapIndex',
    'hasFixedSize', 'insertGap', 'itemRect', 'mainWindowLayout',
    'maximumSize', 'minimumSize', 'paintSeparators', 'reparentWidgets',
    'restoreState', 'saveState', 'separatorMove', 'sizeHint', 'tab',
    'tabBarMinimumSize', 'tabBarSizeHint', 'tabContentRect', 'takeAt',
    'updateSeparatorWidgets', 'updateTabBar', 'usedTabBars', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QDockAreaLayoutInfo, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class TabMode(CuteNum):
    """
    The enum 'QDockAreaLayoutInfo::TabMode' of Qt, with the 3 names Qt gives
    in it.
    """

    NoTabs = Kee[int](0)
    AllowTabs = Kee[int](1)
    ForceTabs = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDockAreaLayoutInfo'

  #  Qt's '~QDockAreaLayoutInfo()'. Naming it makes this a value class:
  #  Python owns every C++ QDockAreaLayoutInfo behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QDockAreaLayoutInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDockAreaLayoutInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sep = Field()
  separatorWidgets = Field()
  dockPos = Field()
  o = Field()
  rect = Field()
  mainWindow = Field()
  item_list = Field()
  tabbed = Field()
  tabBar = Field()
  tabBarShape = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sep.GET
  def _getSep(self) -> Optional[int]:
    """
    Reads Qt's data member 'const int * QDockAreaLayoutInfo::sep'.
    """
    #  reads the data member const int * QDockAreaLayoutInfo::sep
    return self.uglySide.call('ritual_get_19QDockAreaLayoutInfo3sep')

  @separatorWidgets.GET
  def _getSeparatorWidgets(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QList<QWidget *>
    QDockAreaLayoutInfo::separatorWidgets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QDockAreaLayoutInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWidget *>
    #      QDockAreaLayoutInfo::separatorWidgets
    address = self.uglySide.call(
        'ritual_get_19QDockAreaLayoutInfo16separatorWidgets',
    )
    from . import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @dockPos.GET
  def _getDockPos(self) -> QInternal.DockPosition:
    """
    Reads Qt's data member 'QInternal::DockPosition
    QDockAreaLayoutInfo::dockPos'.
    """
    #  reads the data member QInternal::DockPosition
    #      QDockAreaLayoutInfo::dockPos
    return QInternal.DockPosition(self.uglySide.call(
        'ritual_get_19QDockAreaLayoutInfo7dockPos',
    ))

  @o.GET
  def _getO(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation QDockAreaLayoutInfo::o'.
    """
    #  reads the data member Qt::Orientation QDockAreaLayoutInfo::o
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_19QDockAreaLayoutInfo1o',
    ))

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QDockAreaLayoutInfo::rect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QDockAreaLayoutInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QDockAreaLayoutInfo::rect
    address = self.uglySide.call('ritual_get_19QDockAreaLayoutInfo4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @mainWindow.GET
  def _getMainWindow(self) -> Optional[QMainWindow]:
    """
    Reads Qt's data member 'QMainWindow * QDockAreaLayoutInfo::mainWindow'.
    """
    #  reads the data member QMainWindow * QDockAreaLayoutInfo::mainWindow
    address = self.uglySide.call(
        'ritual_get_19QDockAreaLayoutInfo10mainWindow',
    )
    from . import QMainWindow
    return QMainWindow._cuteAt(address)

  @item_list.GET
  def _getItem_list(self) -> QList[QDockAreaLayoutItem]:
    """
    Reads Qt's data member 'QList<QDockAreaLayoutItem>
    QDockAreaLayoutInfo::item_list' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QDockAreaLayoutInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDockAreaLayoutItem>
    #      QDockAreaLayoutInfo::item_list
    address = self.uglySide.call(
        'ritual_get_19QDockAreaLayoutInfo9item_list',
    )
    from . import QDockAreaLayoutItem
    return QList[QDockAreaLayoutItem]._cuteInside(address, self)

  @tabbed.GET
  def _getTabbed(self) -> bool:
    """
    Reads Qt's data member 'bool QDockAreaLayoutInfo::tabbed'.
    """
    #  reads the data member bool QDockAreaLayoutInfo::tabbed
    return self.uglySide.call('ritual_get_19QDockAreaLayoutInfo6tabbed')

  @tabBar.GET
  def _getTabBar(self) -> Optional[QTabBar]:
    """
    Reads Qt's data member 'QTabBar * QDockAreaLayoutInfo::tabBar'.
    """
    #  reads the data member QTabBar * QDockAreaLayoutInfo::tabBar
    address = self.uglySide.call('ritual_get_19QDockAreaLayoutInfo6tabBar')
    from . import QTabBar
    return QTabBar._cuteAt(address)

  @tabBarShape.GET
  def _getTabBarShape(self) -> int:
    """
    Reads Qt's data member 'int QDockAreaLayoutInfo::tabBarShape'.
    """
    #  reads the data member int QDockAreaLayoutInfo::tabBarShape
    return self.uglySide.call(
        'ritual_get_19QDockAreaLayoutInfo11tabBarShape',
    )

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QDockAreaLayoutInfo::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QDockAreaLayoutInfo::size() const
    address = self.uglySide.call('ritual_ZNK19QDockAreaLayoutInfo4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(Qt.Orientation)
  def expansive(self, o: Qt.Orientation) -> bool:
    """
    Calls Qt's 'bool QDockAreaLayoutInfo::expansive(Qt::Orientation o)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#expansive

    Parameters
    ----------

    o : Qt.Orientation
      Passed on as its number.
    """
    #  bool QDockAreaLayoutInfo::expansive(Qt::Orientation o) const
    return self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo9expansiveEN2Qt11OrientationE',
        o.value,
    )

  @overload(int)
  def separatorRect(self, index: int) -> QRect:
    """
    Calls Qt's 'QRect QDockAreaLayoutInfo::separatorRect(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#separatorRect

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QDockAreaLayoutInfo::separatorRect(int index) const
    address = self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo13separatorRectEi', index,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QList[int])
  def separatorRect(self, path: QList[int]) -> QRect:
    """
    Calls Qt's 'QRect QDockAreaLayoutInfo::separatorRect(const QList<int>
    &path) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#separatorRect

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QDockAreaLayoutInfo::separatorRect(const QList<int> &path) const
    address = self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo13separatorRectERK5QListIiE',
        self._valueOf(path),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QDockAreaLayoutInfo::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#isEmpty
    """
    #  bool QDockAreaLayoutInfo::isEmpty() const
    return self.uglySide.call('ritual_ZNK19QDockAreaLayoutInfo7isEmptyEv')

  @overload(QList[int])
  def hasGapItem(self, path: QList[int]) -> bool:
    """
    Calls Qt's 'bool QDockAreaLayoutInfo::hasGapItem(const QList<int> &path)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#hasGapItem

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  bool QDockAreaLayoutInfo::hasGapItem(const QList<int> &path) const
    return self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo10hasGapItemERK5QListIiE',
        self._valueOf(path),
    )

  def onlyHasPlaceholders(self) -> bool:
    """
    Calls Qt's 'bool QDockAreaLayoutInfo::onlyHasPlaceholders() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#onlyHasPlaceholders
    """
    #  bool QDockAreaLayoutInfo::onlyHasPlaceholders() const
    return self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo19onlyHasPlaceholdersEv',
    )

  @overload(int)
  def next(self, idx: int) -> int:
    """
    Calls Qt's 'int QDockAreaLayoutInfo::next(int idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#next

    Parameters
    ----------

    idx : int
      Passed on as it is.
    """
    #  int QDockAreaLayoutInfo::next(int idx) const
    return self.uglySide.call('ritual_ZNK19QDockAreaLayoutInfo4nextEi', idx)

  @overload(int)
  def prev(self, idx: int) -> int:
    """
    Calls Qt's 'int QDockAreaLayoutInfo::prev(int idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#prev

    Parameters
    ----------

    idx : int
      Passed on as it is.
    """
    #  int QDockAreaLayoutInfo::prev(int idx) const
    return self.uglySide.call('ritual_ZNK19QDockAreaLayoutInfo4prevEi', idx)

  @overload(QWidget)
  @overload(NoneType)
  def indexOf(self, widget: Optional[QWidget]) -> QList[int]:
    """
    Calls Qt's 'QList<int> QDockAreaLayoutInfo::indexOf(const QWidget
    *widget) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#indexOf

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QDockAreaLayoutInfo::indexOf(const QWidget *widget) const
    address = self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo7indexOfEPK7QWidget',
        self._addressOf(widget),
    )
    return QList[int]._cuteOwning(address)

  @overload(str)
  def indexOfPlaceHolder(self, objectName: str) -> QList[int]:
    """
    Calls Qt's 'QList<int> QDockAreaLayoutInfo::indexOfPlaceHolder(const
    QString &objectName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#indexOfPlaceHolder

    Parameters
    ----------

    objectName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QDockAreaLayoutInfo::indexOfPlaceHolder(const QString
    #      &objectName) const
    address = self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo18indexOfPlaceHolderERK7QString',
        objectName,
    )
    return QList[int]._cuteOwning(address)

  def separatorRegion(self) -> QRegion:
    """
    Calls Qt's 'QRegion QDockAreaLayoutInfo::separatorRegion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#separatorRegion

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QDockAreaLayoutInfo::separatorRegion() const
    address = self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo15separatorRegionEv',
    )
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  @overload(int)
  def itemAt(self, index: int) -> Tuple[Optional[QLayoutItem], int]:
    """
    Calls Qt's 'QLayoutItem *QDockAreaLayoutInfo::itemAt(int *x, int index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#itemAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Tuple[Optional[QLayoutItem], int]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'x'.
    """
    #  QLayoutItem *QDockAreaLayoutInfo::itemAt(int *x, int index) const
    x = ctypes.c_int()
    address = self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo6itemAtEPii',
        ctypes.addressof(x), index,
    )
    from . import QLayoutItem
    given = QLayoutItem._cuteAt(address)
    return given, x.value

  def usedSeparatorWidgets(self) -> QSet[QWidget]:
    """
    Calls Qt's 'QSet<QWidget *> QDockAreaLayoutInfo::usedSeparatorWidgets()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#usedSeparatorWidgets

    Returns
    -------

    QSet[QWidget]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QWidget *> QDockAreaLayoutInfo::usedSeparatorWidgets() const
    address = self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo20usedSeparatorWidgetsEv',
    )
    from . import QWidget
    return QSet[QWidget]._cuteOwning(address)

  def currentTabId(self) -> int:
    """
    Calls Qt's 'quintptr QDockAreaLayoutInfo::currentTabId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#currentTabId
    """
    #  quintptr QDockAreaLayoutInfo::currentTabId() const
    return self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo12currentTabIdEv',
    )

  @overload(int)
  def tabIndexToListIndex(self, tabIndex: int) -> int:
    """
    Calls Qt's 'int QDockAreaLayoutInfo::tabIndexToListIndex(int a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#tabIndexToListIndex

    Parameters
    ----------

    tabIndex : int
      Passed on as it is.
    """
    #  int QDockAreaLayoutInfo::tabIndexToListIndex(int a0) const
    return self.uglySide.call(
        'ritual_ZNK19QDockAreaLayoutInfo19tabIndexToListIndexEi', tabIndex,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @separatorWidgets.SET
  def _setSeparatorWidgets(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QList<QWidget *>
    QDockAreaLayoutInfo::separatorWidgets'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('separatorWidgets', value, QList[QWidget])
    #  writes the data member QList<QWidget *>
    #      QDockAreaLayoutInfo::separatorWidgets
    self.uglySide.call(
        'ritual_set_19QDockAreaLayoutInfo16separatorWidgets',
        self._valueOf(value),
    )

  @dockPos.SET
  def _setDockPos(self, value: QInternal.DockPosition) -> None:
    """
    Writes Qt's data member 'QInternal::DockPosition
    QDockAreaLayoutInfo::dockPos'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QInternal.DockPosition):
      raise TypeException('dockPos', value, QInternal.DockPosition)
    #  writes the data member QInternal::DockPosition
    #      QDockAreaLayoutInfo::dockPos
    self.uglySide.call(
        'ritual_set_19QDockAreaLayoutInfo7dockPos', value.value,
    )

  @o.SET
  def _setO(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation QDockAreaLayoutInfo::o'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('o', value, Qt.Orientation)
    #  writes the data member Qt::Orientation QDockAreaLayoutInfo::o
    self.uglySide.call('ritual_set_19QDockAreaLayoutInfo1o', value.value)

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QDockAreaLayoutInfo::rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QDockAreaLayoutInfo::rect
    self.uglySide.call(
        'ritual_set_19QDockAreaLayoutInfo4rect', self._valueOf(value),
    )

  @mainWindow.SET
  def _setMainWindow(self, value: QMainWindow) -> None:
    """
    Writes Qt's data member 'QMainWindow * QDockAreaLayoutInfo::mainWindow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QMainWindow
    if not isinstance(value, (QMainWindow, NoneType)):
      raise TypeException('mainWindow', value, QMainWindow, NoneType)
    #  writes the data member QMainWindow * QDockAreaLayoutInfo::mainWindow
    self.uglySide.call(
        'ritual_set_19QDockAreaLayoutInfo10mainWindow',
        self._addressOf(value),
    )

  @item_list.SET
  def _setItem_list(self, value: QList[QDockAreaLayoutItem]) -> None:
    """
    Writes Qt's data member 'QList<QDockAreaLayoutItem>
    QDockAreaLayoutInfo::item_list'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDockAreaLayoutItem
    if isinstance(value, (list, tuple)):
      value = QList[QDockAreaLayoutItem](value)
    if not isinstance(value, QList[QDockAreaLayoutItem]):
      raise TypeException('item_list', value, QList[QDockAreaLayoutItem])
    #  writes the data member QList<QDockAreaLayoutItem>
    #      QDockAreaLayoutInfo::item_list
    self.uglySide.call(
        'ritual_set_19QDockAreaLayoutInfo9item_list', self._valueOf(value),
    )

  @tabbed.SET
  def _setTabbed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDockAreaLayoutInfo::tabbed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tabbed', value, bool)
    #  writes the data member bool QDockAreaLayoutInfo::tabbed
    self.uglySide.call('ritual_set_19QDockAreaLayoutInfo6tabbed', value)

  @tabBar.SET
  def _setTabBar(self, value: QTabBar) -> None:
    """
    Writes Qt's data member 'QTabBar * QDockAreaLayoutInfo::tabBar'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QTabBar
    if not isinstance(value, (QTabBar, NoneType)):
      raise TypeException('tabBar', value, QTabBar, NoneType)
    #  writes the data member QTabBar * QDockAreaLayoutInfo::tabBar
    self.uglySide.call(
        'ritual_set_19QDockAreaLayoutInfo6tabBar', self._addressOf(value),
    )

  @tabBarShape.SET
  def _setTabBarShape(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDockAreaLayoutInfo::tabBarShape'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tabBarShape', value, int)
    #  writes the data member int QDockAreaLayoutInfo::tabBarShape
    self.uglySide.call(
        'ritual_set_19QDockAreaLayoutInfo11tabBarShape', value,
    )

  @overload(QWidget)
  @overload(NoneType)
  def setCurrentTab(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QDockAreaLayoutInfo::setCurrentTab(QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#setCurrentTab

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDockAreaLayoutInfo::setCurrentTab(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo13setCurrentTabEP7QWidget',
        self._addressOf(widget),
    )

  @overload(int)
  def setCurrentTabId(self, id: int) -> None:
    """
    Calls Qt's 'void QDockAreaLayoutInfo::setCurrentTabId(quintptr id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#setCurrentTabId

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QDockAreaLayoutInfo::setCurrentTabId(quintptr id)
    self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo15setCurrentTabIdEy', id,
    )

  @overload(int)
  def setTabBarShape(self, shape: int) -> None:
    """
    Calls Qt's 'void QDockAreaLayoutInfo::setTabBarShape(int shape)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#setTabBarShape

    Parameters
    ----------

    shape : int
      Passed on as it is.
    """
    #  void QDockAreaLayoutInfo::setTabBarShape(int shape)
    self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo14setTabBarShapeEi', shape,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDockAreaLayoutInfo:
    """
    Gives a new QDockAreaLayoutInfo made by Qt's copy constructor: a C++
    QDockAreaLayoutInfo of its own, which Python owns, holding what this one
    holds.
    """
    return QDockAreaLayoutInfo(self)

  def __deepcopy__(self, memo: dict) -> QDockAreaLayoutInfo:
    """As '__copy__': C++ copies a QDockAreaLayoutInfo whole."""
    return QDockAreaLayoutInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDockAreaLayoutInfo::QDockAreaLayoutInfo()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#QDockAreaLayoutInfo
    """
    #  QDockAreaLayoutInfo::QDockAreaLayoutInfo()
    self._noteCreation(QDockAreaLayoutInfo, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QDockAreaLayoutInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDockAreaLayoutInfo) -> None:
    """
    Notes what was given, for Qt's
    'QDockAreaLayoutInfo::QDockAreaLayoutInfo(const QDockAreaLayoutInfo
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#QDockAreaLayoutInfo

    Parameters
    ----------

    other : QDockAreaLayoutInfo
      Passed on as a value: Qt reads the C++ QDockAreaLayoutInfo, which stays
      Python's own.
    """
    #  QDockAreaLayoutInfo::QDockAreaLayoutInfo(const QDockAreaLayoutInfo
    #      &other)
    self._noteCreation(QDockAreaLayoutInfo, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QDockAreaLayoutInfoC1ERKS_',
        self._valueOf(other),
    ))

  @overload(object, QInternal.DockPosition, Qt.Orientation, int, QMainWindow)
  @overload(object, QInternal.DockPosition, Qt.Orientation, int, NoneType)
  def __init__(
      self,
      _sep: object,
      _dockPos: QInternal.DockPosition,
      _o: Qt.Orientation,
      tbhape: int,
      window: Optional[QMainWindow],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDockAreaLayoutInfo::QDockAreaLayoutInfo(const int *_sep,
    QInternal::DockPosition _dockPos, Qt::Orientation _o, int tbhape,
    QMainWindow *window)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#QDockAreaLayoutInfo

    Parameters
    ----------

    _sep : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    _dockPos : QInternal.DockPosition
      Passed on as its number.

    _o : Qt.Orientation
      Passed on as its number.

    tbhape : int
      Passed on as it is.

    window : Optional[QMainWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDockAreaLayoutInfo::QDockAreaLayoutInfo(const int *_sep,
    #      QInternal::DockPosition _dockPos, Qt::Orientation _o, int tbhape,
    #      QMainWindow *window)
    _sep = self._memoryOf(_sep, ctypes.c_int, False)
    self._noteCreation(QDockAreaLayoutInfo, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN19QDockAreaLayoutInfoC1EPKiN9QInternal12DockPositionEN2Qt'
        '11OrientationEiP11QMainWindow',
        _sep[0], _dockPos.value, _o.value, tbhape, self._addressOf(window),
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

  @overload(QList[int])
  def plug(self, path: QList[int]) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QDockAreaLayoutInfo::plug(const QList<int>
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#plug

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QDockAreaLayoutInfo::plug(const QList<int> &path)
    address = self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo4plugERK5QListIiE',
        self._valueOf(path),
    )
    from . import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @overload(QList[int])
  def unplug(self, path: QList[int]) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QDockAreaLayoutInfo::unplug(const QList<int>
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#unplug

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QDockAreaLayoutInfo::unplug(const QList<int> &path)
    address = self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo6unplugERK5QListIiE',
        self._valueOf(path),
    )
    from . import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @overload(QList[int])
  def remove(self, path: QList[int]) -> None:
    """
    Calls Qt's 'void QDockAreaLayoutInfo::remove(const QList<int> &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#remove

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QDockAreaLayoutInfo::remove(const QList<int> &path)
    self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo6removeERK5QListIiE',
        self._valueOf(path),
    )

  @overload(QWidget)
  @overload(NoneType)
  def remove(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QDockAreaLayoutInfo::remove(QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#remove

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDockAreaLayoutInfo::remove(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo6removeEP7QWidget',
        self._addressOf(widget),
    )

  @overload(int)
  def unnest(self, index: int) -> None:
    """
    Calls Qt's 'void QDockAreaLayoutInfo::unnest(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#unnest

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QDockAreaLayoutInfo::unnest(int index)
    self.uglySide.call('ritual_ZN19QDockAreaLayoutInfo6unnestEi', index)

  @overload(int, Qt.Orientation, QLayoutItem)
  @overload(int, Qt.Orientation, NoneType)
  def split(
      self,
      index: int,
      orientation: Qt.Orientation,
      dockWidgetItem: Optional[QLayoutItem],
  ) -> None:
    """
    Calls Qt's 'void QDockAreaLayoutInfo::split(int index, Qt::Orientation
    orientation, QLayoutItem *dockWidgetItem)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#split

    Parameters
    ----------

    index : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number.

    dockWidgetItem : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDockAreaLayoutInfo::split(int index, Qt::Orientation
    #      orientation, QLayoutItem *dockWidgetItem)
    self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo5splitEiN2Qt11OrientationEP11QLayout'
        'Item',
        index, orientation.value, self._addressOf(dockWidgetItem,
        'QLayoutItem'),
    )

  @overload(QList[int])
  def item(self, path: QList[int]) -> Optional[QDockAreaLayoutItem]:
    """
    Calls Qt's 'QDockAreaLayoutItem &QDockAreaLayoutInfo::item(const
    QList<int> &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#item

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QDockAreaLayoutItem]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDockAreaLayoutItem &QDockAreaLayoutInfo::item(const QList<int> &path)
    address = self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo4itemERK5QListIiE',
        self._valueOf(path),
    )
    from . import QDockAreaLayoutItem
    return QDockAreaLayoutItem._cuteAt(address)

  @overload(QList[int])
  def info(self, path: QList[int]) -> Optional[QDockAreaLayoutInfo]:
    """
    Calls Qt's 'QDockAreaLayoutInfo *QDockAreaLayoutInfo::info(const
    QList<int> &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#info

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QDockAreaLayoutInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDockAreaLayoutInfo *QDockAreaLayoutInfo::info(const QList<int> &path)
    address = self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo4infoERK5QListIiE',
        self._valueOf(path),
    )
    return QDockAreaLayoutInfo._cuteAt(address)

  @overload(QWidget)
  @overload(NoneType)
  def info(self, widget: Optional[QWidget]) -> Optional[QDockAreaLayoutInfo]:
    """
    Calls Qt's 'QDockAreaLayoutInfo *QDockAreaLayoutInfo::info(QWidget
    *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#info

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDockAreaLayoutInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDockAreaLayoutInfo *QDockAreaLayoutInfo::info(QWidget *widget)
    address = self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo4infoEP7QWidget',
        self._addressOf(widget),
    )
    return QDockAreaLayoutInfo._cuteAt(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void QDockAreaLayoutInfo::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#clear
    """
    #  void QDockAreaLayoutInfo::clear()
    self.uglySide.call('ritual_ZN19QDockAreaLayoutInfo5clearEv')

  @overload(QWidget)
  @overload(NoneType)
  def takeWidgetItem(
      self,
      widget: Optional[QWidget],
  ) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'std::unique_ptr<QLayoutItem>
    QDockAreaLayoutInfo::takeWidgetItem(QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#takeWidgetItem

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QLayoutItem]
      The object Qt gave out of its std::unique_ptr<QLayoutItem>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QLayoutItem>
    #      QDockAreaLayoutInfo::takeWidgetItem(QWidget *widget)
    address = self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo14takeWidgetItemEP7QWidget',
        self._addressOf(widget),
    )
    from . import QLayoutItem
    return QLayoutItem._cuteTaken(address)

  def deleteAllLayoutItems(self) -> None:
    """
    Calls Qt's 'void QDockAreaLayoutInfo::deleteAllLayoutItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayoutinfo.html#deleteAllLayoutItems
    """
    #  void QDockAreaLayoutInfo::deleteAllLayoutItems()
    self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo20deleteAllLayoutItemsEv',
    )

  @overload(int, int)
  def moveTab(self, from_: int, to: int) -> None:
    """
    Calls Qt's 'void QDockAreaLayoutInfo::moveTab(int from, int to)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayoutinfo.html#moveTab

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.
    """
    #  void QDockAreaLayoutInfo::moveTab(int from, int to)
    self.uglySide.call(
        'ritual_ZN19QDockAreaLayoutInfo7moveTabEii', from_, to,
    )

  @staticmethod
  def add(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayoutInfo::add(QWidget *widget)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.add' has no cute function yet. Qt's 'void "
        "QDockAreaLayoutInfo::add(QWidget *widget)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def apply(*__, **_) -> Never:
    """
    Qt's 'QDockWidget
    *QDockAreaLayoutInfo::apply(QWidgetAnimator::AnimationRule rule)': leans
    on 'QToolBarLayout::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.apply' has no cute function yet. Qt's "
        "'QDockWidget "
        "*QDockAreaLayoutInfo::apply(QWidgetAnimator::AnimationRule rule)': "
        "leans on 'QToolBarLayout::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def changeSize(*__, **_) -> Never:
    """
    Qt's 'int QDockAreaLayoutInfo::changeSize(int index, int size, bool
    below)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.changeSize' has no cute function yet. Qt's "
        "'int QDockAreaLayoutInfo::changeSize(int index, int size, bool "
        "below)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def findSeparator(*__, **_) -> Never:
    """
    Qt's 'QList<int> QDockAreaLayoutInfo::findSeparator(const QPoint &pos)
    const': leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.findSeparator' has no cute function yet. Qt's "
        "'QList<int> QDockAreaLayoutInfo::findSeparator(const QPoint &pos) "
        "const': leans on 'QDockWidgetGroupWindow::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def fitItems(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayoutInfo::fitItems()': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.fitItems' has no cute function yet. Qt's "
        "'void QDockAreaLayoutInfo::fitItems()': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def gapIndex(*__, **_) -> Never:
    """
    Qt's 'QList<int> QDockAreaLayoutInfo::gapIndex(const QPoint &pos, bool
    nestingEnabled, TabMode tabMode) const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.gapIndex' has no cute function yet. Qt's "
        "'QList<int> QDockAreaLayoutInfo::gapIndex(const QPoint &pos, bool "
        "nestingEnabled, TabMode tabMode) const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def hasFixedSize(*__, **_) -> Never:
    """
    Qt's 'bool QDockAreaLayoutInfo::hasFixedSize() const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.hasFixedSize' has no cute function yet. Qt's "
        "'bool QDockAreaLayoutInfo::hasFixedSize() const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def insertGap(*__, **_) -> Never:
    """
    Qt's 'bool QDockAreaLayoutInfo::insertGap(const QList<int> &path,
    QLayoutItem *dockWidgetItem)': leans on 'lcQpaDockWidgets()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.insertGap' has no cute function yet. Qt's "
        "'bool QDockAreaLayoutInfo::insertGap(const QList<int> &path, "
        "QLayoutItem *dockWidgetItem)': leans on 'lcQpaDockWidgets()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def itemRect(*__, **_) -> Never:
    """
    - Qt's 'QRect QDockAreaLayoutInfo::itemRect(int index, bool isGap)
      const': leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    - Qt's 'QRect QDockAreaLayoutInfo::itemRect(const QList<int> &path)
      const': leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.itemRect' has no cute function yet. Qt's "
        "'QRect QDockAreaLayoutInfo::itemRect(int index, bool isGap) "
        "const': leans on 'QDockWidgetGroupWindow::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken. Qt's 'QRect "
        "QDockAreaLayoutInfo::itemRect(const QList<int> &path) const': "
        "leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def mainWindowLayout(*__, **_) -> Never:
    """
    Qt's 'QMainWindowLayout *QDockAreaLayoutInfo::mainWindowLayout() const':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'qt_mainwindow_layout'.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.mainWindowLayout' has no cute function yet. "
        "Qt's 'QMainWindowLayout *QDockAreaLayoutInfo::mainWindowLayout() "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'qt_mainwindow_layout'.")

  @staticmethod
  def maximumSize(*__, **_) -> Never:
    """
    Qt's 'QSize QDockAreaLayoutInfo::maximumSize() const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.maximumSize' has no cute function yet. Qt's "
        "'QSize QDockAreaLayoutInfo::maximumSize() const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def minimumSize(*__, **_) -> Never:
    """
    Qt's 'QSize QDockAreaLayoutInfo::minimumSize() const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.minimumSize' has no cute function yet. Qt's "
        "'QSize QDockAreaLayoutInfo::minimumSize() const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def paintSeparators(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayoutInfo::paintSeparators(QPainter *p, QWidget
    *widget, const QRegion &clip, const QPoint &mouse) const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.paintSeparators' has no cute function yet. "
        "Qt's 'void QDockAreaLayoutInfo::paintSeparators(QPainter *p, "
        "QWidget *widget, const QRegion &clip, const QPoint &mouse) const': "
        "leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def reparentWidgets(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayoutInfo::reparentWidgets(QWidget *p)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.reparentWidgets' has no cute function yet. "
        "Qt's 'void QDockAreaLayoutInfo::reparentWidgets(QWidget *p)': "
        "leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def restoreState(*__, **_) -> Never:
    """
    Qt's 'bool QDockAreaLayoutInfo::restoreState(QDataStream &stream,
    QList<QDockWidget *> &widgets, QInternal::CallMode a2)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: unknown type name 'StateFlags'; did you mean
    'QRhiShaderResourceBinding::StageFlags'?.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.restoreState' has no cute function yet. Qt's "
        "'bool QDockAreaLayoutInfo::restoreState(QDataStream &stream, "
        "QList<QDockWidget *> &widgets, QInternal::CallMode a2)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'StateFlags'; did "
        "you mean 'QRhiShaderResourceBinding::StageFlags'?.")

  @staticmethod
  def saveState(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayoutInfo::saveState(QDataStream &stream) const':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: unknown type name 'StateFlags'; did you mean
    'QRhiShaderResourceBinding::StageFlags'?.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.saveState' has no cute function yet. Qt's "
        "'void QDockAreaLayoutInfo::saveState(QDataStream &stream) const': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: unknown type name 'StateFlags'; "
        "did you mean 'QRhiShaderResourceBinding::StageFlags'?.")

  @staticmethod
  def separatorMove(*__, **_) -> Never:
    """
    - Qt's 'int QDockAreaLayoutInfo::separatorMove(int index, int delta)':
      leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'int QDockAreaLayoutInfo::separatorMove(const QList<int>
      &separator, const QPoint &origin, const QPoint &dest)': leans on
      'QToolBarLayout::staticMetaObject', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.separatorMove' has no cute function yet. Qt's "
        "'int QDockAreaLayoutInfo::separatorMove(int index, int delta)': "
        "leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken. Qt's 'int "
        "QDockAreaLayoutInfo::separatorMove(const QList<int> &separator, "
        "const QPoint &origin, const QPoint &dest)': leans on "
        "'QToolBarLayout::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def sizeHint(*__, **_) -> Never:
    """
    Qt's 'QSize QDockAreaLayoutInfo::sizeHint() const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.sizeHint' has no cute function yet. Qt's "
        "'QSize QDockAreaLayoutInfo::sizeHint() const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def tab(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayoutInfo::tab(int index, QLayoutItem
    *dockWidgetItem)': leans on 'QDockWidgetGroupWindow::staticMetaObject',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.tab' has no cute function yet. Qt's 'void "
        "QDockAreaLayoutInfo::tab(int index, QLayoutItem *dockWidgetItem)': "
        "leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def tabBarMinimumSize(*__, **_) -> Never:
    """
    Qt's 'QSize QDockAreaLayoutInfo::tabBarMinimumSize() const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.tabBarMinimumSize' has no cute function yet. "
        "Qt's 'QSize QDockAreaLayoutInfo::tabBarMinimumSize() const': leans "
        "on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def tabBarSizeHint(*__, **_) -> Never:
    """
    Qt's 'QSize QDockAreaLayoutInfo::tabBarSizeHint() const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.tabBarSizeHint' has no cute function yet. "
        "Qt's 'QSize QDockAreaLayoutInfo::tabBarSizeHint() const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def tabContentRect(*__, **_) -> Never:
    """
    Qt's 'QRect QDockAreaLayoutInfo::tabContentRect() const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.tabContentRect' has no cute function yet. "
        "Qt's 'QRect QDockAreaLayoutInfo::tabContentRect() const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def takeAt(*__, **_) -> Never:
    """
    Qt's 'QLayoutItem *QDockAreaLayoutInfo::takeAt(int *x, int index)': leans
    on 'lcQpaDockWidgets()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.takeAt' has no cute function yet. Qt's "
        "'QLayoutItem *QDockAreaLayoutInfo::takeAt(int *x, int index)': "
        "leans on 'lcQpaDockWidgets()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateSeparatorWidgets(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayoutInfo::updateSeparatorWidgets() const': leans on
    'QToolBarLayout::staticMetaObject', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.updateSeparatorWidgets' has no cute function "
        "yet. Qt's 'void QDockAreaLayoutInfo::updateSeparatorWidgets() "
        "const': leans on 'QToolBarLayout::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def updateTabBar(*__, **_) -> Never:
    """
    Qt's 'bool QDockAreaLayoutInfo::updateTabBar() const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.updateTabBar' has no cute function yet. Qt's "
        "'bool QDockAreaLayoutInfo::updateTabBar() const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def usedTabBars(*__, **_) -> Never:
    """
    Qt's 'QSet<QTabBar *> QDockAreaLayoutInfo::usedTabBars() const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayoutInfo.usedTabBars' has no cute function yet. Qt's "
        "'QSet<QTabBar *> QDockAreaLayoutInfo::usedTabBars() const': leans "
        "on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
