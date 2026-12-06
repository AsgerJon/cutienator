"""
QMainWindowLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qmainwindowlayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QMainWindowLayout to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QSet
from . import QLayout, QLayoutItem, QMainWindow, QTabWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QPoint, QRect, QSize, QTimerEvent
  from . import QDockAreaLayout, QDockWidget, QStatusBar, QStyleOptionToolBar
  from . import QTabBar, QToolBar, QToolBarAreaLayout, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDockWidget = WAIT['QDockWidget']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QStatusBar = WAIT['QStatusBar']
  QStyleOptionToolBar = WAIT['QStyleOptionToolBar']
  QTabBar = WAIT['QTabBar']
  QTimerEvent = WAIT['QTimerEvent']
  QToolBar = WAIT['QToolBar']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMainWindowLayout(QLayout):
  """
  The cute side of Qt's QMainWindowLayout: a plain Python object standing in
  front of one C++ QMainWindowLayout.

  It is built on the cute 'QLayout', as Qt's QMainWindowLayout is built on
  Qt's QLayout, and has everything that class has. Qt's QMainWindowLayout is
  built on Qt's QMainWindowLayoutSeparatorHelper<QMainWindowLayout> as well,
  which is not reflected.

  What exists
  -----------

  Every function of Qt's QMainWindowLayout that has a ritual and that Python
  can call so far, 42 names in all: 'metaObject', 'statusBar',
  'setStatusBar', 'centralWidget', 'setCentralWidget', 'addToolBarBreak',
  'insertToolBarBreak', 'removeToolBarBreak', 'addToolBar', 'toolBarArea',
  'toolBarBreak', 'getStyleOptionInfo', 'removeToolBar',
  'toggleToolBarsVisible', 'toolBarAreaLayout', 'setCorner', 'corner',
  'dockWidgetArea', 'documentMode', 'setDocumentMode', 'unuseTabBar',
  'getSeparatorWidget', 'tabShape', 'dockAreaLayoutInfo', 'keepSize',
  'addItem', 'setGeometry', 'itemAt', 'takeAt', 'count', 'sizeHint',
  'minimumSize', 'invalidate', 'applyRestoredState', 'needsPlatformDrag',
  'performPlatformWidgetDrag', 'timerEvent', 'updateGapIndicator',
  'tabChanged', 'tabMoved', 'tabifyWhileFloating', 'showTabBars'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QMainWindowLayout that Python can read
  are attributes, 20 in all: 'layoutState', 'savedState', 'dockOptions',
  'statusbar', '_documentMode', 'usedTabBars', 'verticalTabsEnabled',
  'usedSeparatorWidgets', 'sep', '_tabShape', 'szHint', 'minSize',
  'currentGapPos', 'currentGapRect', 'pluggingWidget', 'gapIndicator',
  'currentHoveredFloat', 'isInApplyState', 'draggingWidget',
  'isInRestoreState'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QMainWindowLayout::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QMainWindowLayout::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QMainWindowLayout::~QMainWindowLayout()': the destructor: Python
    never removes a C++ QMainWindowLayout.
  - Qt's 'writes the data member QPointer<QRubberBand>
    QMainWindowLayout::gapIndicator': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QDockWidgetGroupWindow>
    QMainWindowLayout::currentHoveredFloat': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  34 of the 79 functions Qt declares: 12 leans on 'QDockWidgetGroupWindow; 6
  leans on 'QMainWindowLayout; 6 leans on 'lcQpaDockWidgets()', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken; 2 not a gap; 2 Qt's library has no name for it, and its code in
  Qt's source does not compile apart from its file; 2 leans on
  'QToolBarLayout; 2 leans on 'QMainWindowTabBar; 1 leans on 'vtable for
  QMainWindowTabBar', which Qt's source does not mark for use from outside Qt
  and has no code for that could be taken; 1 leans on 'vtable for
  QDockWidgetGroupWindow', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QMainWindowLayout is created at the first use, not by
    'QMainWindowLayout(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMainWindowLayout.
  - Qt tells when it has removed the C++ QMainWindowLayout. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QMainWindowLayout that has no cute function yet,
    '__init__', 'addDockWidget', 'animationFinished', 'applyState',
    'createTabbedDockWindow', 'dockInfo', 'dockWidgetAreaRect', 'findTabBar',
    'getTabBar', 'hover', 'insertToolBar', 'isDockWidgetTabbed',
    'moveToolBar', 'plug', 'raise_', 'restore', 'restoreDockWidget',
    'restoreState', 'revert', 'saveState', 'setCurrentHoveredFloat',
    'setDockOptions', 'setTabPosition', 'setTabShape',
    'setVerticalTabsEnabled', 'splitDockWidget', 'tabPosition',
    'tabifiedDockWidgets', 'tabifyDockWidget', 'unplug',
    'updateTabBarShapes', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QMainWindowLayout, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DockWidgetAreaSize(CuteNum):
    """
    The enum 'QMainWindowLayout::DockWidgetAreaSize' of Qt, with the 2 names
    Qt gives in it.
    """

    Visible = Kee[int](0)
    Maximum = Kee[int](1)

  class VersionMarkers(CuteNum):
    """
    The enum 'QMainWindowLayout::VersionMarkers' of Qt, with the 1 names Qt
    gives in it.
    """

    VersionMarker = Kee[int](255)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def needsPlatformDrag() -> bool:
    """
    Calls Qt's 'bool QMainWindowLayout::needsPlatformDrag()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#needsPlatformDrag
    """
    #  bool QMainWindowLayout::needsPlatformDrag()
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QMainWindowLayout17needsPlatformDragEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMainWindowLayout'

  #  A C++ QMainWindowLayout Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMainWindowLayout'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMainWindowLayout, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  layoutState = Field()
  savedState = Field()
  dockOptions = Field()
  statusbar = Field()
  _documentMode = Field()
  usedTabBars = Field()
  verticalTabsEnabled = Field()
  usedSeparatorWidgets = Field()
  sep = Field()
  _tabShape = Field()
  szHint = Field()
  minSize = Field()
  currentGapPos = Field()
  currentGapRect = Field()
  pluggingWidget = Field()
  gapIndicator = Field()
  currentHoveredFloat = Field()
  isInApplyState = Field()
  draggingWidget = Field()
  isInRestoreState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layoutState.GET
  def _getLayoutState(self) -> QMainWindowLayoutState:
    """
    Reads Qt's data member 'QMainWindowLayoutState
    QMainWindowLayout::layoutState' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QMainWindowLayout. It keeps this object alive while it is held.
    """
    #  reads the data member QMainWindowLayoutState
    #      QMainWindowLayout::layoutState
    address = self.uglySide.call(
        'ritual_get_17QMainWindowLayout11layoutState',
    )
    from . import QMainWindowLayoutState
    return QMainWindowLayoutState._cuteInside(address, self)

  @savedState.GET
  def _getSavedState(self) -> QMainWindowLayoutState:
    """
    Reads Qt's data member 'QMainWindowLayoutState
    QMainWindowLayout::savedState' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QMainWindowLayout. It keeps this object alive while it is held.
    """
    #  reads the data member QMainWindowLayoutState
    #      QMainWindowLayout::savedState
    address = self.uglySide.call(
        'ritual_get_17QMainWindowLayout10savedState',
    )
    from . import QMainWindowLayoutState
    return QMainWindowLayoutState._cuteInside(address, self)

  @dockOptions.GET
  def _getDockOptions(self) -> QMainWindow.DockOptions:
    """
    Reads Qt's data member 'QMainWindow::DockOptions
    QMainWindowLayout::dockOptions'.
    """
    #  reads the data member QMainWindow::DockOptions
    #      QMainWindowLayout::dockOptions
    return QMainWindow.DockOptions(self.uglySide.call(
        'ritual_get_17QMainWindowLayout11dockOptions',
    ))

  @statusbar.GET
  def _getStatusbar(self) -> Optional[QLayoutItem]:
    """
    Reads Qt's data member 'QLayoutItem * QMainWindowLayout::statusbar'.
    """
    #  reads the data member QLayoutItem * QMainWindowLayout::statusbar
    address = self.uglySide.call('ritual_get_17QMainWindowLayout9statusbar')
    return QLayoutItem._cuteAt(address)

  @_documentMode.GET
  def _getDocumentMode(self) -> bool:
    """
    Reads Qt's data member 'bool QMainWindowLayout::_documentMode'.
    """
    #  reads the data member bool QMainWindowLayout::_documentMode
    return self.uglySide.call(
        'ritual_get_17QMainWindowLayout13_documentMode',
    )

  @usedTabBars.GET
  def _getUsedTabBars(self) -> QSet[QTabBar]:
    """
    Reads Qt's data member 'QSet<QTabBar *> QMainWindowLayout::usedTabBars'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QMainWindowLayout. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSet<QTabBar *> QMainWindowLayout::usedTabBars
    address = self.uglySide.call(
        'ritual_get_17QMainWindowLayout11usedTabBars',
    )
    from . import QTabBar
    return QSet[QTabBar]._cuteInside(address, self)

  @verticalTabsEnabled.GET
  def _getVerticalTabsEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QMainWindowLayout::verticalTabsEnabled'.
    """
    #  reads the data member bool QMainWindowLayout::verticalTabsEnabled
    return self.uglySide.call(
        'ritual_get_17QMainWindowLayout19verticalTabsEnabled',
    )

  @usedSeparatorWidgets.GET
  def _getUsedSeparatorWidgets(self) -> QSet[QWidget]:
    """
    Reads Qt's data member 'QSet<QWidget *>
    QMainWindowLayout::usedSeparatorWidgets' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMainWindowLayout. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QWidget *>
    #      QMainWindowLayout::usedSeparatorWidgets
    address = self.uglySide.call(
        'ritual_get_17QMainWindowLayout20usedSeparatorWidgets',
    )
    from . import QWidget
    return QSet[QWidget]._cuteInside(address, self)

  @sep.GET
  def _getSep(self) -> int:
    """
    Reads Qt's data member 'int QMainWindowLayout::sep'.
    """
    #  reads the data member int QMainWindowLayout::sep
    return self.uglySide.call('ritual_get_17QMainWindowLayout3sep')

  @_tabShape.GET
  def _getTabShape(self) -> QTabWidget.TabShape:
    """
    Reads Qt's data member 'QTabWidget::TabShape
    QMainWindowLayout::_tabShape'.
    """
    #  reads the data member QTabWidget::TabShape
    #      QMainWindowLayout::_tabShape
    return QTabWidget.TabShape(self.uglySide.call(
        'ritual_get_17QMainWindowLayout9_tabShape',
    ))

  @szHint.GET
  def _getSzHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize QMainWindowLayout::szHint' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QMainWindowLayout. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QMainWindowLayout::szHint
    address = self.uglySide.call('ritual_get_17QMainWindowLayout6szHint')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @minSize.GET
  def _getMinSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QMainWindowLayout::minSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QMainWindowLayout. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QMainWindowLayout::minSize
    address = self.uglySide.call('ritual_get_17QMainWindowLayout7minSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @currentGapPos.GET
  def _getCurrentGapPos(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QMainWindowLayout::currentGapPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMainWindowLayout. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QMainWindowLayout::currentGapPos
    address = self.uglySide.call(
        'ritual_get_17QMainWindowLayout13currentGapPos',
    )
    return QList[int]._cuteInside(address, self)

  @currentGapRect.GET
  def _getCurrentGapRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QMainWindowLayout::currentGapRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMainWindowLayout. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect QMainWindowLayout::currentGapRect
    address = self.uglySide.call(
        'ritual_get_17QMainWindowLayout14currentGapRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @pluggingWidget.GET
  def _getPluggingWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QMainWindowLayout::pluggingWidget'.
    """
    #  reads the data member QWidget * QMainWindowLayout::pluggingWidget
    address = self.uglySide.call(
        'ritual_get_17QMainWindowLayout14pluggingWidget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @gapIndicator.GET
  def _getGapIndicator(self) -> Optional[QRubberBand]:
    """
    Reads Qt's data member 'QPointer<QRubberBand>
    QMainWindowLayout::gapIndicator'.
    """
    #  reads the data member QPointer<QRubberBand>
    #      QMainWindowLayout::gapIndicator
    address = self.uglySide.call(
        'ritual_get_17QMainWindowLayout12gapIndicator',
    )
    from . import QRubberBand
    return QRubberBand._cuteAt(address)

  @currentHoveredFloat.GET
  def _getCurrentHoveredFloat(self) -> Optional[QDockWidgetGroupWindow]:
    """
    Reads Qt's data member 'QPointer<QDockWidgetGroupWindow>
    QMainWindowLayout::currentHoveredFloat'.
    """
    #  reads the data member QPointer<QDockWidgetGroupWindow>
    #      QMainWindowLayout::currentHoveredFloat
    address = self.uglySide.call(
        'ritual_get_17QMainWindowLayout19currentHoveredFloat',
    )
    from . import QDockWidgetGroupWindow
    return QDockWidgetGroupWindow._cuteAt(address)

  @isInApplyState.GET
  def _getIsInApplyState(self) -> bool:
    """
    Reads Qt's data member 'bool QMainWindowLayout::isInApplyState'.
    """
    #  reads the data member bool QMainWindowLayout::isInApplyState
    return self.uglySide.call(
        'ritual_get_17QMainWindowLayout14isInApplyState',
    )

  @draggingWidget.GET
  def _getDraggingWidget(self) -> Optional[QLayoutItem]:
    """
    Reads Qt's data member 'QLayoutItem * QMainWindowLayout::draggingWidget'.
    """
    #  reads the data member QLayoutItem * QMainWindowLayout::draggingWidget
    address = self.uglySide.call(
        'ritual_get_17QMainWindowLayout14draggingWidget',
    )
    return QLayoutItem._cuteAt(address)

  @isInRestoreState.GET
  def _getIsInRestoreState(self) -> bool:
    """
    Reads Qt's data member 'bool QMainWindowLayout::isInRestoreState'.
    """
    #  reads the data member bool QMainWindowLayout::isInRestoreState
    return self.uglySide.call(
        'ritual_get_17QMainWindowLayout16isInRestoreState',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMainWindowLayout::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMainWindowLayout::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QMainWindowLayout10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def statusBar(self) -> Optional[QStatusBar]:
    """
    Calls Qt's 'QStatusBar *QMainWindowLayout::statusBar() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#statusBar

    Returns
    -------

    Optional[QStatusBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStatusBar *QMainWindowLayout::statusBar() const
    address = self.uglySide.call('ritual_ZNK17QMainWindowLayout9statusBarEv')
    from . import QStatusBar
    return QStatusBar._cuteAt(address)

  def centralWidget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QMainWindowLayout::centralWidget() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#centralWidget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QMainWindowLayout::centralWidget() const
    address = self.uglySide.call(
        'ritual_ZNK17QMainWindowLayout13centralWidgetEv',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @overload(QToolBar)
  @overload(NoneType)
  def toolBarArea(self, toolbar: Optional[QToolBar]) -> Qt.ToolBarArea:
    """
    Calls Qt's 'Qt::ToolBarArea QMainWindowLayout::toolBarArea(const QToolBar
    *toolbar) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#toolBarArea

    Parameters
    ----------

    toolbar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.ToolBarArea
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.ToolBarArea(number)'
      gives.
    """
    #  Qt::ToolBarArea QMainWindowLayout::toolBarArea(const QToolBar
    #      *toolbar) const
    return Qt.ToolBarArea(self.uglySide.call(
        'ritual_ZNK17QMainWindowLayout11toolBarAreaEPK8QToolBar',
        self._addressOf(toolbar),
    ))

  @overload(QToolBar)
  @overload(NoneType)
  def toolBarBreak(self, toolBar: Optional[QToolBar]) -> bool:
    """
    Calls Qt's 'bool QMainWindowLayout::toolBarBreak(QToolBar *toolBar)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#toolBarBreak

    Parameters
    ----------

    toolBar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMainWindowLayout::toolBarBreak(QToolBar *toolBar) const
    return self.uglySide.call(
        'ritual_ZNK17QMainWindowLayout12toolBarBreakEP8QToolBar',
        self._addressOf(toolBar),
    )

  @overload(Qt.Corner)
  def corner(self, corner: Qt.Corner) -> Qt.DockWidgetArea:
    """
    Calls Qt's 'Qt::DockWidgetArea QMainWindowLayout::corner(Qt::Corner
    corner) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#corner

    Parameters
    ----------

    corner : Qt.Corner
      Passed on as its number.

    Returns
    -------

    Qt.DockWidgetArea
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.DockWidgetArea(number)' gives.
    """
    #  Qt::DockWidgetArea QMainWindowLayout::corner(Qt::Corner corner) const
    return Qt.DockWidgetArea(self.uglySide.call(
        'ritual_ZNK17QMainWindowLayout6cornerEN2Qt6CornerE', corner.value,
    ))

  @overload(QWidget)
  @overload(NoneType)
  def dockWidgetArea(self, widget: Optional[QWidget]) -> Qt.DockWidgetArea:
    """
    Calls Qt's 'Qt::DockWidgetArea QMainWindowLayout::dockWidgetArea(const
    QWidget *widget) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#dockWidgetArea

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.DockWidgetArea
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.DockWidgetArea(number)' gives.
    """
    #  Qt::DockWidgetArea QMainWindowLayout::dockWidgetArea(const QWidget
    #      *widget) const
    return Qt.DockWidgetArea(self.uglySide.call(
        'ritual_ZNK17QMainWindowLayout14dockWidgetAreaEPK7QWidget',
        self._addressOf(widget),
    ))

  def documentMode(self) -> bool:
    """
    Calls Qt's 'bool QMainWindowLayout::documentMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#documentMode
    """
    #  bool QMainWindowLayout::documentMode() const
    return self.uglySide.call(
        'ritual_ZNK17QMainWindowLayout12documentModeEv',
    )

  def tabShape(self) -> QTabWidget.TabShape:
    """
    Calls Qt's 'QTabWidget::TabShape QMainWindowLayout::tabShape() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#tabShape

    Returns
    -------

    QTabWidget.TabShape
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QTabWidget.TabShape(number)' gives.
    """
    #  QTabWidget::TabShape QMainWindowLayout::tabShape() const
    return QTabWidget.TabShape(self.uglySide.call(
        'ritual_ZNK17QMainWindowLayout8tabShapeEv',
    ))

  @overload(int)
  def itemAt(self, index: int) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QMainWindowLayout::itemAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#itemAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QMainWindowLayout::itemAt(int index) const
    ritual = 'ritual_ZNK17QMainWindowLayout6itemAtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QMainWindowLayout6itemAtEi'
    address = self.uglySide.call(ritual, index)
    return QLayoutItem._cuteAt(address)

  def count(self) -> int:
    """
    Calls Qt's 'int QMainWindowLayout::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#count
    """
    #  int QMainWindowLayout::count() const
    ritual = 'ritual_ZNK17QMainWindowLayout5countEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QMainWindowLayout5countEv'
    return self.uglySide.call(ritual)

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QMainWindowLayout::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QMainWindowLayout::sizeHint() const
    address = self.uglySide.call('ritual_ZNK17QMainWindowLayout8sizeHintEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def minimumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QMainWindowLayout::minimumSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#minimumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QMainWindowLayout::minimumSize() const
    address = self.uglySide.call(
        'ritual_ZNK17QMainWindowLayout11minimumSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layoutState.SET
  def _setLayoutState(self, value: QMainWindowLayoutState) -> None:
    """
    Writes Qt's data member 'QMainWindowLayoutState
    QMainWindowLayout::layoutState'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMainWindowLayoutState
    if not isinstance(value, QMainWindowLayoutState):
      raise TypeException('layoutState', value, QMainWindowLayoutState)
    #  writes the data member QMainWindowLayoutState
    #      QMainWindowLayout::layoutState
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout11layoutState', self._valueOf(value),
    )

  @savedState.SET
  def _setSavedState(self, value: QMainWindowLayoutState) -> None:
    """
    Writes Qt's data member 'QMainWindowLayoutState
    QMainWindowLayout::savedState'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMainWindowLayoutState
    if not isinstance(value, QMainWindowLayoutState):
      raise TypeException('savedState', value, QMainWindowLayoutState)
    #  writes the data member QMainWindowLayoutState
    #      QMainWindowLayout::savedState
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout10savedState', self._valueOf(value),
    )

  @dockOptions.SET
  def _setDockOptions(self, value: QMainWindow.DockOptions) -> None:
    """
    Writes Qt's data member 'QMainWindow::DockOptions
    QMainWindowLayout::dockOptions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMainWindow.DockOptions):
      raise TypeException('dockOptions', value, QMainWindow.DockOptions)
    #  writes the data member QMainWindow::DockOptions
    #      QMainWindowLayout::dockOptions
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout11dockOptions', value.value,
    )

  @statusbar.SET
  def _setStatusbar(self, value: QLayoutItem) -> None:
    """
    Writes Qt's data member 'QLayoutItem * QMainWindowLayout::statusbar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QLayoutItem, NoneType)):
      raise TypeException('statusbar', value, QLayoutItem, NoneType)
    #  writes the data member QLayoutItem * QMainWindowLayout::statusbar
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout9statusbar',
        self._addressOf(value, 'QLayoutItem'),
    )

  @_documentMode.SET
  def _setDocumentMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMainWindowLayout::_documentMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_documentMode', value, bool)
    #  writes the data member bool QMainWindowLayout::_documentMode
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout13_documentMode', value,
    )

  @usedTabBars.SET
  def _setUsedTabBars(self, value: QSet[QTabBar]) -> None:
    """
    Writes Qt's data member 'QSet<QTabBar *> QMainWindowLayout::usedTabBars'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTabBar
    if isinstance(value, (list, tuple)):
      value = QSet[QTabBar](value)
    if not isinstance(value, QSet[QTabBar]):
      raise TypeException('usedTabBars', value, QSet[QTabBar])
    #  writes the data member QSet<QTabBar *> QMainWindowLayout::usedTabBars
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout11usedTabBars', self._valueOf(value),
    )

  @verticalTabsEnabled.SET
  def _setVerticalTabsEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMainWindowLayout::verticalTabsEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('verticalTabsEnabled', value, bool)
    #  writes the data member bool QMainWindowLayout::verticalTabsEnabled
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout19verticalTabsEnabled', value,
    )

  @usedSeparatorWidgets.SET
  def _setUsedSeparatorWidgets(self, value: QSet[QWidget]) -> None:
    """
    Writes Qt's data member 'QSet<QWidget *>
    QMainWindowLayout::usedSeparatorWidgets'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWidget
    if isinstance(value, (list, tuple)):
      value = QSet[QWidget](value)
    if not isinstance(value, QSet[QWidget]):
      raise TypeException('usedSeparatorWidgets', value, QSet[QWidget])
    #  writes the data member QSet<QWidget *>
    #      QMainWindowLayout::usedSeparatorWidgets
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout20usedSeparatorWidgets',
        self._valueOf(value),
    )

  @sep.SET
  def _setSep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMainWindowLayout::sep'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sep', value, int)
    #  writes the data member int QMainWindowLayout::sep
    self.uglySide.call('ritual_set_17QMainWindowLayout3sep', value)

  @_tabShape.SET
  def _setTabShape(self, value: QTabWidget.TabShape) -> None:
    """
    Writes Qt's data member 'QTabWidget::TabShape
    QMainWindowLayout::_tabShape'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTabWidget.TabShape):
      raise TypeException('_tabShape', value, QTabWidget.TabShape)
    #  writes the data member QTabWidget::TabShape
    #      QMainWindowLayout::_tabShape
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout9_tabShape', value.value,
    )

  @szHint.SET
  def _setSzHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QMainWindowLayout::szHint'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('szHint', value, QSize)
    #  writes the data member QSize QMainWindowLayout::szHint
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout6szHint', self._valueOf(value),
    )

  @minSize.SET
  def _setMinSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QMainWindowLayout::minSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('minSize', value, QSize)
    #  writes the data member QSize QMainWindowLayout::minSize
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout7minSize', self._valueOf(value),
    )

  @currentGapPos.SET
  def _setCurrentGapPos(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QMainWindowLayout::currentGapPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('currentGapPos', value, QList[int])
    #  writes the data member QList<int> QMainWindowLayout::currentGapPos
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout13currentGapPos',
        self._valueOf(value),
    )

  @currentGapRect.SET
  def _setCurrentGapRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QMainWindowLayout::currentGapRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('currentGapRect', value, QRect)
    #  writes the data member QRect QMainWindowLayout::currentGapRect
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout14currentGapRect',
        self._valueOf(value),
    )

  @pluggingWidget.SET
  def _setPluggingWidget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QMainWindowLayout::pluggingWidget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('pluggingWidget', value, QWidget, NoneType)
    #  writes the data member QWidget * QMainWindowLayout::pluggingWidget
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout14pluggingWidget',
        self._addressOf(value),
    )

  @isInApplyState.SET
  def _setIsInApplyState(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMainWindowLayout::isInApplyState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isInApplyState', value, bool)
    #  writes the data member bool QMainWindowLayout::isInApplyState
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout14isInApplyState', value,
    )

  @draggingWidget.SET
  def _setDraggingWidget(self, value: QLayoutItem) -> None:
    """
    Writes Qt's data member 'QLayoutItem *
    QMainWindowLayout::draggingWidget'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QLayoutItem, NoneType)):
      raise TypeException('draggingWidget', value, QLayoutItem, NoneType)
    #  writes the data member QLayoutItem * QMainWindowLayout::draggingWidget
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout14draggingWidget',
        self._addressOf(value, 'QLayoutItem'),
    )

  @isInRestoreState.SET
  def _setIsInRestoreState(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMainWindowLayout::isInRestoreState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isInRestoreState', value, bool)
    #  writes the data member bool QMainWindowLayout::isInRestoreState
    self.uglySide.call(
        'ritual_set_17QMainWindowLayout16isInRestoreState', value,
    )

  @overload(QStatusBar)
  @overload(NoneType)
  def setStatusBar(self, sb: Optional[QStatusBar]) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::setStatusBar(QStatusBar *sb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#setStatusBar

    Parameters
    ----------

    sb : Optional[QStatusBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::setStatusBar(QStatusBar *sb)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout12setStatusBarEP10QStatusBar',
        self._addressOf(sb),
    )

  @overload(QWidget)
  @overload(NoneType)
  def setCentralWidget(self, cw: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::setCentralWidget(QWidget *cw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#setCentralWidget

    Parameters
    ----------

    cw : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::setCentralWidget(QWidget *cw)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout16setCentralWidgetEP7QWidget',
        self._addressOf(cw),
    )

  @overload(Qt.Corner, Qt.DockWidgetArea)
  def setCorner(self, corner: Qt.Corner, area: Qt.DockWidgetArea) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::setCorner(Qt::Corner corner,
    Qt::DockWidgetArea area)'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#setCorner

    Parameters
    ----------

    corner : Qt.Corner
      Passed on as its number.

    area : Qt.DockWidgetArea
      Passed on as its number.
    """
    #  void QMainWindowLayout::setCorner(Qt::Corner corner,
    #      Qt::DockWidgetArea area)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout9setCornerEN2Qt6CornerENS0_14DockWidge'
        'tAreaE',
        corner.value, area.value,
    )

  @overload(bool)
  def setDocumentMode(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::setDocumentMode(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#setDocumentMode

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QMainWindowLayout::setDocumentMode(bool enabled)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout15setDocumentModeEb', enabled,
    )

  @overload(QRect)
  def setGeometry(self, r: QRect) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::setGeometry(const QRect &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#setGeometry

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QMainWindowLayout::setGeometry(const QRect &r)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout11setGeometryERK5QRect',
        self._valueOf(r),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QMainWindowLayout::QMainWindowLayout(QMainWindow *mainwindow,
    QLayout *parentLayout)': leans on
    'QMainWindowLayout::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.__init__' has no cute function yet. Qt's "
        "'QMainWindowLayout::QMainWindowLayout(QMainWindow *mainwindow, "
        "QLayout *parentLayout)': leans on "
        "'QMainWindowLayout::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  @overload(Qt.ToolBarArea)
  def addToolBarBreak(self, area: Qt.ToolBarArea) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::addToolBarBreak(Qt::ToolBarArea
    area)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#addToolBarBreak

    Parameters
    ----------

    area : Qt.ToolBarArea
      Passed on as its number.
    """
    #  void QMainWindowLayout::addToolBarBreak(Qt::ToolBarArea area)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout15addToolBarBreakEN2Qt11ToolBarAreaE',
        area.value,
    )

  @overload(QToolBar)
  @overload(NoneType)
  def insertToolBarBreak(self, before: Optional[QToolBar]) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::insertToolBarBreak(QToolBar
    *before)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#insertToolBarBreak

    Parameters
    ----------

    before : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::insertToolBarBreak(QToolBar *before)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout18insertToolBarBreakEP8QToolBar',
        self._addressOf(before),
    )

  @overload(QToolBar)
  @overload(NoneType)
  def removeToolBarBreak(self, before: Optional[QToolBar]) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::removeToolBarBreak(QToolBar
    *before)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#removeToolBarBreak

    Parameters
    ----------

    before : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::removeToolBarBreak(QToolBar *before)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout18removeToolBarBreakEP8QToolBar',
        self._addressOf(before),
    )

  @overload(Qt.ToolBarArea, QToolBar)
  @overload(Qt.ToolBarArea, NoneType)
  @overload(Qt.ToolBarArea, QToolBar, bool)
  @overload(Qt.ToolBarArea, NoneType, bool)
  def addToolBar(
      self,
      area: Qt.ToolBarArea,
      toolbar: Optional[QToolBar],
      needAddChildWidget: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::addToolBar(Qt::ToolBarArea area,
    QToolBar *toolbar, bool needAddChildWidget)'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#addToolBar

    Parameters
    ----------

    area : Qt.ToolBarArea
      Passed on as its number.

    toolbar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    needAddChildWidget : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QMainWindowLayout::addToolBar(Qt::ToolBarArea area, QToolBar
    #      *toolbar, bool needAddChildWidget)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout10addToolBarEN2Qt11ToolBarAreaEP8QTool'
        'Barb',
        area.value, self._addressOf(toolbar), needAddChildWidget,
    )

  @overload(QStyleOptionToolBar, QToolBar)
  @overload(QStyleOptionToolBar, NoneType)
  @overload(NoneType, QToolBar)
  @overload(NoneType, NoneType)
  def getStyleOptionInfo(
      self,
      option: Optional[QStyleOptionToolBar],
      toolBar: Optional[QToolBar],
  ) -> None:
    """
    Calls Qt's 'void
    QMainWindowLayout::getStyleOptionInfo(QStyleOptionToolBar *option,
    QToolBar *toolBar) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#getStyleOptionInfo

    Parameters
    ----------

    option : Optional[QStyleOptionToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    toolBar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::getStyleOptionInfo(QStyleOptionToolBar
    #      *option, QToolBar *toolBar) const
    self.uglySide.call(
        'ritual_ZNK17QMainWindowLayout18getStyleOptionInfoEP19QStyleOptionT'
        'oolBarP8QToolBar',
        self._addressOf(option), self._addressOf(toolBar),
    )

  @overload(QToolBar)
  @overload(NoneType)
  def removeToolBar(self, toolbar: Optional[QToolBar]) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::removeToolBar(QToolBar *toolbar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#removeToolBar

    Parameters
    ----------

    toolbar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::removeToolBar(QToolBar *toolbar)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout13removeToolBarEP8QToolBar',
        self._addressOf(toolbar),
    )

  def toggleToolBarsVisible(self) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::toggleToolBarsVisible()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#toggleToolBarsVisible
    """
    #  void QMainWindowLayout::toggleToolBarsVisible()
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout21toggleToolBarsVisibleEv',
    )

  def toolBarAreaLayout(self) -> Optional[QToolBarAreaLayout]:
    """
    Calls Qt's 'QToolBarAreaLayout *QMainWindowLayout::toolBarAreaLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#toolBarAreaLayout

    Returns
    -------

    Optional[QToolBarAreaLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QToolBarAreaLayout *QMainWindowLayout::toolBarAreaLayout()
    address = self.uglySide.call(
        'ritual_ZN17QMainWindowLayout17toolBarAreaLayoutEv',
    )
    from . import QToolBarAreaLayout
    return QToolBarAreaLayout._cuteAt(address)

  @overload(QTabBar)
  @overload(NoneType)
  def unuseTabBar(self, bar: Optional[QTabBar]) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::unuseTabBar(QTabBar *bar)'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#unuseTabBar

    Parameters
    ----------

    bar : Optional[QTabBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::unuseTabBar(QTabBar *bar)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout11unuseTabBarEP7QTabBar',
        self._addressOf(bar),
    )

  def getSeparatorWidget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QMainWindowLayout::getSeparatorWidget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#getSeparatorWidget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QMainWindowLayout::getSeparatorWidget()
    address = self.uglySide.call(
        'ritual_ZN17QMainWindowLayout18getSeparatorWidgetEv',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  def dockAreaLayoutInfo(self) -> Optional[QDockAreaLayout]:
    """
    Calls Qt's 'QDockAreaLayout *QMainWindowLayout::dockAreaLayoutInfo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#dockAreaLayoutInfo

    Returns
    -------

    Optional[QDockAreaLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDockAreaLayout *QMainWindowLayout::dockAreaLayoutInfo()
    address = self.uglySide.call(
        'ritual_ZN17QMainWindowLayout18dockAreaLayoutInfoEv',
    )
    from . import QDockAreaLayout
    return QDockAreaLayout._cuteAt(address)

  @overload(QDockWidget)
  @overload(NoneType)
  def keepSize(self, w: Optional[QDockWidget]) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::keepSize(QDockWidget *w)'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#keepSize

    Parameters
    ----------

    w : Optional[QDockWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::keepSize(QDockWidget *w)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout8keepSizeEP11QDockWidget',
        self._addressOf(w),
    )

  @overload(QLayoutItem)
  @overload(NoneType)
  def addItem(self, item: Optional[QLayoutItem]) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::addItem(QLayoutItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#addItem

    Parameters
    ----------

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::addItem(QLayoutItem *item)
    ritual = 'ritual_ZN17QMainWindowLayout7addItemEP11QLayoutItem'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QMainWindowLayout7addItemEP11QLayoutItem'
    self.uglySide.call(ritual, self._addressOf(item, 'QLayoutItem'))

  @overload(int)
  def takeAt(self, index: int) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QMainWindowLayout::takeAt(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#takeAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QMainWindowLayout::takeAt(int index)
    address = self.uglySide.call(
        'ritual_ZN17QMainWindowLayout6takeAtEi', index,
    )
    return QLayoutItem._cuteAt(address)

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#invalidate
    """
    #  void QMainWindowLayout::invalidate()
    ritual = 'ritual_ZN17QMainWindowLayout10invalidateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QMainWindowLayout10invalidateEv'
    self.uglySide.call(ritual)

  def applyRestoredState(self) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::applyRestoredState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#applyRestoredState
    """
    #  void QMainWindowLayout::applyRestoredState()
    self.uglySide.call('ritual_ZN17QMainWindowLayout18applyRestoredStateEv')

  @overload(QLayoutItem, QPoint)
  @overload(NoneType, QPoint)
  def performPlatformWidgetDrag(
      self,
      widgetItem: Optional[QLayoutItem],
      pressPosition: QPoint,
  ) -> Qt.DropAction:
    """
    Calls Qt's 'Qt::DropAction
    QMainWindowLayout::performPlatformWidgetDrag(QLayoutItem *widgetItem,
    const QPoint &pressPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#performPlatformWidgetDrag

    Parameters
    ----------

    widgetItem : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pressPosition : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    Qt.DropAction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.DropAction(number)'
      gives.
    """
    #  Qt::DropAction
    #      QMainWindowLayout::performPlatformWidgetDrag(QLayoutItem
    #      *widgetItem, const QPoint &pressPosition)
    return Qt.DropAction(self.uglySide.call(
        'ritual_ZN17QMainWindowLayout25performPlatformWidgetDragEP11QLayout'
        'ItemRK6QPoint',
        self._addressOf(widgetItem, 'QLayoutItem'),
        self._valueOf(pressPosition),
    ))

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, e: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::timerEvent(QTimerEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#timerEvent

    Parameters
    ----------

    e : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::timerEvent(QTimerEvent *e)
    ritual = 'ritual_ZN17QMainWindowLayout10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QMainWindowLayout10timerEventEP11QTimerEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  def updateGapIndicator(self) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::updateGapIndicator()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#updateGapIndicator
    """
    #  void QMainWindowLayout::updateGapIndicator()
    self.uglySide.call('ritual_ZN17QMainWindowLayout18updateGapIndicatorEv')

  def tabChanged(self) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::tabChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#tabChanged
    """
    #  void QMainWindowLayout::tabChanged()
    self.uglySide.call('ritual_ZN17QMainWindowLayout10tabChangedEv')

  @overload(int, int)
  def tabMoved(self, from_: int, to: int) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::tabMoved(int from, int to)'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#tabMoved

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.
    """
    #  void QMainWindowLayout::tabMoved(int from, int to)
    self.uglySide.call('ritual_ZN17QMainWindowLayout8tabMovedEii', from_, to)

  @overload(QDockWidget, QDockWidget)
  @overload(QDockWidget, NoneType)
  @overload(NoneType, QDockWidget)
  @overload(NoneType, NoneType)
  def tabifyWhileFloating(
      self,
      first: Optional[QDockWidget],
      second: Optional[QDockWidget],
  ) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::tabifyWhileFloating(QDockWidget
    *first, QDockWidget *second)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayout.html#tabifyWhileFloating

    Parameters
    ----------

    first : Optional[QDockWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    second : Optional[QDockWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayout::tabifyWhileFloating(QDockWidget *first,
    #      QDockWidget *second)
    self.uglySide.call(
        'ritual_ZN17QMainWindowLayout19tabifyWhileFloatingEP11QDockWidgetS1'
        '_',
        self._addressOf(first), self._addressOf(second),
    )

  def showTabBars(self) -> None:
    """
    Calls Qt's 'void QMainWindowLayout::showTabBars()'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayout.html#showTabBars
    """
    #  void QMainWindowLayout::showTabBars()
    self.uglySide.call('ritual_ZN17QMainWindowLayout11showTabBarsEv')

  @staticmethod
  def addDockWidget(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::addDockWidget(Qt::DockWidgetArea area,
    QDockWidget *dockwidget, Qt::Orientation orientation)': leans on
    'lcQpaDockWidgets()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.addDockWidget' has no cute function yet. Qt's "
        "'void QMainWindowLayout::addDockWidget(Qt::DockWidgetArea area, "
        "QDockWidget *dockwidget, Qt::Orientation orientation)': leans on "
        "'lcQpaDockWidgets()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def animationFinished(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::animationFinished(QWidget *widget)': leans
    on 'QToolBarLayout::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.animationFinished' has no cute function yet. "
        "Qt's 'void QMainWindowLayout::animationFinished(QWidget *widget)': "
        "leans on 'QToolBarLayout::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def applyState(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::applyState(QMainWindowLayoutState
    &newState, bool animate)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.applyState' has no cute function yet. Qt's "
        "'void QMainWindowLayout::applyState(QMainWindowLayoutState "
        "&newState, bool animate)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def createTabbedDockWindow(*__, **_) -> Never:
    """
    Qt's 'QDockWidgetGroupWindow
    *QMainWindowLayout::createTabbedDockWindow()': leans on 'vtable for
    QDockWidgetGroupWindow', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.createTabbedDockWindow' has no cute function "
        "yet. Qt's 'QDockWidgetGroupWindow "
        "*QMainWindowLayout::createTabbedDockWindow()': leans on 'vtable "
        "for QDockWidgetGroupWindow', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def dockInfo(*__, **_) -> Never:
    """
    Qt's 'QDockAreaLayoutInfo *QMainWindowLayout::dockInfo(QWidget *w)':
    leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.dockInfo' has no cute function yet. Qt's "
        "'QDockAreaLayoutInfo *QMainWindowLayout::dockInfo(QWidget *w)': "
        "leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def dockWidgetAreaRect(*__, **_) -> Never:
    """
    Qt's 'QRect QMainWindowLayout::dockWidgetAreaRect(Qt::DockWidgetArea
    area, DockWidgetAreaSize size) const': leans on 'lcQpaDockWidgets()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.dockWidgetAreaRect' has no cute function yet. "
        "Qt's 'QRect "
        "QMainWindowLayout::dockWidgetAreaRect(Qt::DockWidgetArea area, "
        "DockWidgetAreaSize size) const': leans on 'lcQpaDockWidgets()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def findTabBar(*__, **_) -> Never:
    """
    Qt's 'QMainWindowTabBar *QMainWindowLayout::findTabBar(const QDockWidget
    *dockWidget) const': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: static_cast from
    'QTabBar *' to 'QMainWindowTabBar *', which are not related by
    inheritance, is not allowed.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.findTabBar' has no cute function yet. Qt's "
        "'QMainWindowTabBar *QMainWindowLayout::findTabBar(const "
        "QDockWidget *dockWidget) const': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "static_cast from 'QTabBar *' to 'QMainWindowTabBar *', which are "
        "not related by inheritance, is not allowed.")

  @staticmethod
  def getTabBar(*__, **_) -> Never:
    """
    Qt's 'QTabBar *QMainWindowLayout::getTabBar()': leans on 'vtable for
    QMainWindowTabBar', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.getTabBar' has no cute function yet. Qt's "
        "'QTabBar *QMainWindowLayout::getTabBar()': leans on 'vtable for "
        "QMainWindowTabBar', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def hover(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::hover(QLayoutItem *hoverTarget, const
    QPoint &mousePos)': leans on 'lcQpaDockWidgets()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.hover' has no cute function yet. Qt's 'void "
        "QMainWindowLayout::hover(QLayoutItem *hoverTarget, const QPoint "
        "&mousePos)': leans on 'lcQpaDockWidgets()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def insertToolBar(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::insertToolBar(QToolBar *before, QToolBar
    *toolbar)': leans on 'QDockWidgetGroupWindow::staticMetaObject', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.insertToolBar' has no cute function yet. Qt's "
        "'void QMainWindowLayout::insertToolBar(QToolBar *before, QToolBar "
        "*toolbar)': leans on 'QDockWidgetGroupWindow::staticMetaObject', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def isDockWidgetTabbed(*__, **_) -> Never:
    """
    Qt's 'bool QMainWindowLayout::isDockWidgetTabbed(const QDockWidget
    *dockWidget) const': leans on 'QMainWindowTabBar::dockAt(int) const',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.isDockWidgetTabbed' has no cute function yet. "
        "Qt's 'bool QMainWindowLayout::isDockWidgetTabbed(const QDockWidget "
        "*dockWidget) const': leans on 'QMainWindowTabBar::dockAt(int) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def moveToolBar(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::moveToolBar(QToolBar *toolbar, int pos)':
    leans on 'QToolBarLayout::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.moveToolBar' has no cute function yet. Qt's "
        "'void QMainWindowLayout::moveToolBar(QToolBar *toolbar, int pos)': "
        "leans on 'QToolBarLayout::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def plug(*__, **_) -> Never:
    """
    Qt's 'bool QMainWindowLayout::plug(QLayoutItem *widgetItem)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.plug' has no cute function yet. Qt's 'bool "
        "QMainWindowLayout::plug(QLayoutItem *widgetItem)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def raise_(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::raise(QDockWidget *widget)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.raise_' has no cute function yet. Qt's 'void "
        "QMainWindowLayout::raise(QDockWidget *widget)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def restore(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::restore(QInternal::SaveStateRule rule)':
    leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.restore' has no cute function yet. Qt's 'void "
        "QMainWindowLayout::restore(QInternal::SaveStateRule rule)': leans "
        "on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def restoreDockWidget(*__, **_) -> Never:
    """
    Qt's 'bool QMainWindowLayout::restoreDockWidget(QDockWidget
    *dockwidget)': leans on 'QDockWidgetGroupWindow::staticMetaObject', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.restoreDockWidget' has no cute function yet. "
        "Qt's 'bool QMainWindowLayout::restoreDockWidget(QDockWidget "
        "*dockwidget)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def restoreState(*__, **_) -> Never:
    """
    Qt's 'bool QMainWindowLayout::restoreState(QDataStream &stream)': leans
    on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.restoreState' has no cute function yet. Qt's "
        "'bool QMainWindowLayout::restoreState(QDataStream &stream)': leans "
        "on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def revert(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::revert(QLayoutItem *widgetItem)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.revert' has no cute function yet. Qt's 'void "
        "QMainWindowLayout::revert(QLayoutItem *widgetItem)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def saveState(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::saveState(QDataStream &stream) const':
    leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.saveState' has no cute function yet. Qt's 'void "
        "QMainWindowLayout::saveState(QDataStream &stream) const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setCurrentHoveredFloat(*__, **_) -> Never:
    """
    Qt's 'void
    QMainWindowLayout::setCurrentHoveredFloat(QDockWidgetGroupWindow *w)':
    leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.setCurrentHoveredFloat' has no cute function "
        "yet. Qt's 'void "
        "QMainWindowLayout::setCurrentHoveredFloat(QDockWidgetGroupWindow "
        "*w)': leans on 'QDockWidgetGroupWindow::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setDockOptions(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::setDockOptions(QMainWindow::DockOptions
    opts)': leans on 'QMainWindowLayout::updateTabBarShapes()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.setDockOptions' has no cute function yet. Qt's "
        "'void QMainWindowLayout::setDockOptions(QMainWindow::DockOptions "
        "opts)': leans on 'QMainWindowLayout::updateTabBarShapes()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setTabPosition(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::setTabPosition(Qt::DockWidgetAreas areas,
    QTabWidget::TabPosition tabPosition)': leans on
    'QMainWindowLayout::updateTabBarShapes()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.setTabPosition' has no cute function yet. Qt's "
        "'void QMainWindowLayout::setTabPosition(Qt::DockWidgetAreas areas, "
        "QTabWidget::TabPosition tabPosition)': leans on "
        "'QMainWindowLayout::updateTabBarShapes()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setTabShape(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::setTabShape(QTabWidget::TabShape
    tabShape)': leans on 'QMainWindowLayout::updateTabBarShapes()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.setTabShape' has no cute function yet. Qt's "
        "'void QMainWindowLayout::setTabShape(QTabWidget::TabShape "
        "tabShape)': leans on 'QMainWindowLayout::updateTabBarShapes()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setVerticalTabsEnabled(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::setVerticalTabsEnabled(bool enabled)':
    leans on 'QMainWindowLayout::updateTabBarShapes()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.setVerticalTabsEnabled' has no cute function "
        "yet. Qt's 'void QMainWindowLayout::setVerticalTabsEnabled(bool "
        "enabled)': leans on 'QMainWindowLayout::updateTabBarShapes()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def splitDockWidget(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::splitDockWidget(QDockWidget *after,
    QDockWidget *dockwidget, Qt::Orientation orientation)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.splitDockWidget' has no cute function yet. Qt's "
        "'void QMainWindowLayout::splitDockWidget(QDockWidget *after, "
        "QDockWidget *dockwidget, Qt::Orientation orientation)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def tabPosition(*__, **_) -> Never:
    """
    Qt's 'QTabWidget::TabPosition
    QMainWindowLayout::tabPosition(Qt::DockWidgetArea area) const': leans on
    'lcQpaDockWidgets()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.tabPosition' has no cute function yet. Qt's "
        "'QTabWidget::TabPosition "
        "QMainWindowLayout::tabPosition(Qt::DockWidgetArea area) const': "
        "leans on 'lcQpaDockWidgets()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def tabifiedDockWidgets(*__, **_) -> Never:
    """
    Qt's 'QList<QDockWidget *> QMainWindowLayout::tabifiedDockWidgets(const
    QDockWidget *dockWidget) const': leans on 'QMainWindowTabBar::dockAt(int)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.tabifiedDockWidgets' has no cute function yet. "
        "Qt's 'QList<QDockWidget *> "
        "QMainWindowLayout::tabifiedDockWidgets(const QDockWidget "
        "*dockWidget) const': leans on 'QMainWindowTabBar::dockAt(int) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def tabifyDockWidget(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::tabifyDockWidget(QDockWidget *first,
    QDockWidget *second)': leans on 'lcQpaDockWidgets()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.tabifyDockWidget' has no cute function yet. "
        "Qt's 'void QMainWindowLayout::tabifyDockWidget(QDockWidget *first, "
        "QDockWidget *second)': leans on 'lcQpaDockWidgets()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def unplug(*__, **_) -> Never:
    """
    Qt's 'QLayoutItem *QMainWindowLayout::unplug(QWidget *widget,
    QDockWidgetPrivate::DragScope scope)': leans on 'lcQpaDockWidgets()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.unplug' has no cute function yet. Qt's "
        "'QLayoutItem *QMainWindowLayout::unplug(QWidget *widget, "
        "QDockWidgetPrivate::DragScope scope)': leans on "
        "'lcQpaDockWidgets()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateTabBarShapes(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayout::updateTabBarShapes()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier '_q_tb_tabBarShapeFrom'.
    """
    raise NotImplementedError(
        "'QMainWindowLayout.updateTabBarShapes' has no cute function yet. "
        "Qt's 'void QMainWindowLayout::updateTabBarShapes()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'_q_tb_tabBarShapeFrom'.")
