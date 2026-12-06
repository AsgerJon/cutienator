"""
QMdiAreaPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qmdiarea_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMdiAreaPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QAbstractScrollAreaPrivate, QMdiArea, QTabWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QRect, QSize
  from . import QMdiSubWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMdiSubWindow = WAIT['QMdiSubWindow']
  QObject = WAIT['QObject']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMdiAreaPrivate(QAbstractScrollAreaPrivate):
  """
  The cute side of Qt's QMdiAreaPrivate: a plain Python object standing in
  front of one C++ QMdiAreaPrivate.

  It is built on the cute 'QAbstractScrollAreaPrivate', as Qt's
  QMdiAreaPrivate is built on Qt's QAbstractScrollAreaPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QMdiAreaPrivate that has a ritual and that Python
  can call so far, 21 names in all: 'q_func', '_q_closeTab', '_q_moveTab',
  'resetActiveWindow', 'updateScrollBars', 'internalRaise',
  'scrollBarsEnabled', 'lastWindowAboutToBeDestroyed',
  'setChildActivationEnabled', 'resizeToMinimumTileSize',
  'scrollBarPolicyChanged', 'nextVisibleSubWindow', 'highlightNextSubWindow',
  'subWindowList', 'disconnectSubWindow', 'startResizeTimer',
  'startTabToPreviousTimer', 'windowStaysOnTop', 'isExplicitlyDeactivated',
  'showRubberBandFor', 'hideRubberBand'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QMdiAreaPrivate that Python
  can read are attributes, 31 in all: 'cascader', 'regularTiler',
  'iconTiler', 'placer', 'rubberBand', 'tabBar', 'pendingRearrangements',
  'indicesToActivatedChildren', 'active', 'aboutToBecomeActive',
  'background', 'activationOrder', 'options', 'viewMode', 'documentMode',
  'tabsClosable', 'tabsMovable', 'tabShape', 'tabPosition',
  'ignoreGeometryChange', 'ignoreWindowStateChange', 'isActivated',
  'isSubWindowsTiled', 'showActiveWindowMaximized',
  'tileCalledFromResizeEvent', 'updatesDisabledByUs', 'inViewModeChange',
  'indexToNextWindow', 'indexToPreviousWindow', 'indexToHighlighted',
  'indexToLastActiveTab'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMdiArea *QMdiAreaPrivate::q_func() const': takes in Python
    what 'QMdiArea *QMdiAreaPrivate::q_func()' takes.
  - Qt's 'writes the data member QMdiAreaTabBar * QMdiAreaPrivate::tabBar': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QMdiSubWindow>
    QMdiAreaPrivate::active': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QMdiSubWindow>
    QMdiAreaPrivate::aboutToBecomeActive': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  16 of the 39 functions Qt declares: 8 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 7 leans on
  'QMdiSubWindowPrivate; 1 leans on 'QMdiAreaPrivate.

  What to expect
  --------------

  - The C++ QMdiAreaPrivate is created at the first use, not by
    'QMdiAreaPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMdiAreaPrivate.
  - Each name of Qt's QMdiAreaPrivate that has no cute function yet,
    '_q_currentTabChanged', '_q_deactivateAllWindows',
    '_q_processWindowStateChanged', 'activateCurrentWindow',
    'activateHighlightedWindow', 'activateWindow', 'appendChild',
    'arrangeMinimizedSubWindows', 'emitWindowActivated', 'place',
    'rearrange', 'refreshTabBar', 'setActive', 'setViewMode',
    'updateActiveWindow', 'updateTabBarGeometry', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMdiAreaPrivate'

  #  A C++ QMdiAreaPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMdiAreaPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMdiAreaPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  cascader = Field()
  regularTiler = Field()
  iconTiler = Field()
  placer = Field()
  rubberBand = Field()
  tabBar = Field()
  pendingRearrangements = Field()
  indicesToActivatedChildren = Field()
  active = Field()
  aboutToBecomeActive = Field()
  background = Field()
  activationOrder = Field()
  options = Field()
  viewMode = Field()
  documentMode = Field()
  tabsClosable = Field()
  tabsMovable = Field()
  tabShape = Field()
  tabPosition = Field()
  ignoreGeometryChange = Field()
  ignoreWindowStateChange = Field()
  isActivated = Field()
  isSubWindowsTiled = Field()
  showActiveWindowMaximized = Field()
  tileCalledFromResizeEvent = Field()
  updatesDisabledByUs = Field()
  inViewModeChange = Field()
  indexToNextWindow = Field()
  indexToPreviousWindow = Field()
  indexToHighlighted = Field()
  indexToLastActiveTab = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cascader.GET
  def _getCascader(self) -> Optional[QMdi.Rearranger]:
    """
    Reads Qt's data member 'QMdi::Rearranger * QMdiAreaPrivate::cascader'.
    """
    #  reads the data member QMdi::Rearranger * QMdiAreaPrivate::cascader
    address = self.uglySide.call('ritual_get_15QMdiAreaPrivate8cascader')
    return QMdi.Rearranger._cuteAt(address)

  @regularTiler.GET
  def _getRegularTiler(self) -> Optional[QMdi.Rearranger]:
    """
    Reads Qt's data member 'QMdi::Rearranger *
    QMdiAreaPrivate::regularTiler'.
    """
    #  reads the data member QMdi::Rearranger * QMdiAreaPrivate::regularTiler
    address = self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate12regularTiler',
    )
    return QMdi.Rearranger._cuteAt(address)

  @iconTiler.GET
  def _getIconTiler(self) -> Optional[QMdi.Rearranger]:
    """
    Reads Qt's data member 'QMdi::Rearranger * QMdiAreaPrivate::iconTiler'.
    """
    #  reads the data member QMdi::Rearranger * QMdiAreaPrivate::iconTiler
    address = self.uglySide.call('ritual_get_15QMdiAreaPrivate9iconTiler')
    return QMdi.Rearranger._cuteAt(address)

  @placer.GET
  def _getPlacer(self) -> Optional[QMdi.Placer]:
    """
    Reads Qt's data member 'QMdi::Placer * QMdiAreaPrivate::placer'.
    """
    #  reads the data member QMdi::Placer * QMdiAreaPrivate::placer
    address = self.uglySide.call('ritual_get_15QMdiAreaPrivate6placer')
    return QMdi.Placer._cuteAt(address)

  @rubberBand.GET
  def _getRubberBand(self) -> Optional[QRubberBand]:
    """
    Reads Qt's data member 'QRubberBand * QMdiAreaPrivate::rubberBand'.
    """
    #  reads the data member QRubberBand * QMdiAreaPrivate::rubberBand
    address = self.uglySide.call('ritual_get_15QMdiAreaPrivate10rubberBand')
    from . import QRubberBand
    return QRubberBand._cuteAt(address)

  @tabBar.GET
  def _getTabBar(self) -> Optional[int]:
    """
    Reads Qt's data member 'QMdiAreaTabBar * QMdiAreaPrivate::tabBar'.
    """
    #  reads the data member QMdiAreaTabBar * QMdiAreaPrivate::tabBar
    return self.uglySide.call('ritual_get_15QMdiAreaPrivate6tabBar')

  @pendingRearrangements.GET
  def _getPendingRearrangements(self) -> QList[QMdi.Rearranger]:
    """
    Reads Qt's data member 'QList<QMdi::Rearranger *>
    QMdiAreaPrivate::pendingRearrangements' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMdiAreaPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QMdi::Rearranger *>
    #      QMdiAreaPrivate::pendingRearrangements
    address = self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate21pendingRearrangements',
    )
    return QList[QMdi.Rearranger]._cuteInside(address, self)

  @indicesToActivatedChildren.GET
  def _getIndicesToActivatedChildren(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QMdiAreaPrivate::indicesToActivatedChildren' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMdiAreaPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int>
    #      QMdiAreaPrivate::indicesToActivatedChildren
    address = self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate26indicesToActivatedChildren',
    )
    return QList[int]._cuteInside(address, self)

  @active.GET
  def _getActive(self) -> Optional[QMdiSubWindow]:
    """
    Reads Qt's data member 'QPointer<QMdiSubWindow> QMdiAreaPrivate::active'.
    """
    #  reads the data member QPointer<QMdiSubWindow> QMdiAreaPrivate::active
    address = self.uglySide.call('ritual_get_15QMdiAreaPrivate6active')
    from . import QMdiSubWindow
    return QMdiSubWindow._cuteAt(address)

  @aboutToBecomeActive.GET
  def _getAboutToBecomeActive(self) -> Optional[QMdiSubWindow]:
    """
    Reads Qt's data member 'QPointer<QMdiSubWindow>
    QMdiAreaPrivate::aboutToBecomeActive'.
    """
    #  reads the data member QPointer<QMdiSubWindow>
    #      QMdiAreaPrivate::aboutToBecomeActive
    address = self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate19aboutToBecomeActive',
    )
    from . import QMdiSubWindow
    return QMdiSubWindow._cuteAt(address)

  @background.GET
  def _getBackground(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QMdiAreaPrivate::background' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMdiAreaPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBrush QMdiAreaPrivate::background
    address = self.uglySide.call('ritual_get_15QMdiAreaPrivate10background')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @activationOrder.GET
  def _getActivationOrder(self) -> QMdiArea.WindowOrder:
    """
    Reads Qt's data member 'QMdiArea::WindowOrder
    QMdiAreaPrivate::activationOrder'.
    """
    #  reads the data member QMdiArea::WindowOrder
    #      QMdiAreaPrivate::activationOrder
    return QMdiArea.WindowOrder(self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate15activationOrder',
    ))

  @options.GET
  def _getOptions(self) -> QMdiArea.AreaOptions:
    """
    Reads Qt's data member 'QMdiArea::AreaOptions QMdiAreaPrivate::options'.
    """
    #  reads the data member QMdiArea::AreaOptions QMdiAreaPrivate::options
    return QMdiArea.AreaOptions(self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate7options',
    ))

  @viewMode.GET
  def _getViewMode(self) -> QMdiArea.ViewMode:
    """
    Reads Qt's data member 'QMdiArea::ViewMode QMdiAreaPrivate::viewMode'.
    """
    #  reads the data member QMdiArea::ViewMode QMdiAreaPrivate::viewMode
    return QMdiArea.ViewMode(self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate8viewMode',
    ))

  @documentMode.GET
  def _getDocumentMode(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::documentMode'.
    """
    #  reads the data member bool QMdiAreaPrivate::documentMode
    return self.uglySide.call('ritual_get_15QMdiAreaPrivate12documentMode')

  @tabsClosable.GET
  def _getTabsClosable(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::tabsClosable'.
    """
    #  reads the data member bool QMdiAreaPrivate::tabsClosable
    return self.uglySide.call('ritual_get_15QMdiAreaPrivate12tabsClosable')

  @tabsMovable.GET
  def _getTabsMovable(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::tabsMovable'.
    """
    #  reads the data member bool QMdiAreaPrivate::tabsMovable
    return self.uglySide.call('ritual_get_15QMdiAreaPrivate11tabsMovable')

  @tabShape.GET
  def _getTabShape(self) -> QTabWidget.TabShape:
    """
    Reads Qt's data member 'QTabWidget::TabShape QMdiAreaPrivate::tabShape'.
    """
    #  reads the data member QTabWidget::TabShape QMdiAreaPrivate::tabShape
    return QTabWidget.TabShape(self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate8tabShape',
    ))

  @tabPosition.GET
  def _getTabPosition(self) -> QTabWidget.TabPosition:
    """
    Reads Qt's data member 'QTabWidget::TabPosition
    QMdiAreaPrivate::tabPosition'.
    """
    #  reads the data member QTabWidget::TabPosition
    #      QMdiAreaPrivate::tabPosition
    return QTabWidget.TabPosition(self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate11tabPosition',
    ))

  @ignoreGeometryChange.GET
  def _getIgnoreGeometryChange(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::ignoreGeometryChange'.
    """
    #  reads the data member bool QMdiAreaPrivate::ignoreGeometryChange
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate20ignoreGeometryChange',
    )

  @ignoreWindowStateChange.GET
  def _getIgnoreWindowStateChange(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::ignoreWindowStateChange'.
    """
    #  reads the data member bool QMdiAreaPrivate::ignoreWindowStateChange
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate23ignoreWindowStateChange',
    )

  @isActivated.GET
  def _getIsActivated(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::isActivated'.
    """
    #  reads the data member bool QMdiAreaPrivate::isActivated
    return self.uglySide.call('ritual_get_15QMdiAreaPrivate11isActivated')

  @isSubWindowsTiled.GET
  def _getIsSubWindowsTiled(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::isSubWindowsTiled'.
    """
    #  reads the data member bool QMdiAreaPrivate::isSubWindowsTiled
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate17isSubWindowsTiled',
    )

  @showActiveWindowMaximized.GET
  def _getShowActiveWindowMaximized(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::showActiveWindowMaximized'.
    """
    #  reads the data member bool QMdiAreaPrivate::showActiveWindowMaximized
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate25showActiveWindowMaximized',
    )

  @tileCalledFromResizeEvent.GET
  def _getTileCalledFromResizeEvent(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::tileCalledFromResizeEvent'.
    """
    #  reads the data member bool QMdiAreaPrivate::tileCalledFromResizeEvent
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate25tileCalledFromResizeEvent',
    )

  @updatesDisabledByUs.GET
  def _getUpdatesDisabledByUs(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::updatesDisabledByUs'.
    """
    #  reads the data member bool QMdiAreaPrivate::updatesDisabledByUs
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate19updatesDisabledByUs',
    )

  @inViewModeChange.GET
  def _getInViewModeChange(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiAreaPrivate::inViewModeChange'.
    """
    #  reads the data member bool QMdiAreaPrivate::inViewModeChange
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate16inViewModeChange',
    )

  @indexToNextWindow.GET
  def _getIndexToNextWindow(self) -> int:
    """
    Reads Qt's data member 'int QMdiAreaPrivate::indexToNextWindow'.
    """
    #  reads the data member int QMdiAreaPrivate::indexToNextWindow
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate17indexToNextWindow',
    )

  @indexToPreviousWindow.GET
  def _getIndexToPreviousWindow(self) -> int:
    """
    Reads Qt's data member 'int QMdiAreaPrivate::indexToPreviousWindow'.
    """
    #  reads the data member int QMdiAreaPrivate::indexToPreviousWindow
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate21indexToPreviousWindow',
    )

  @indexToHighlighted.GET
  def _getIndexToHighlighted(self) -> int:
    """
    Reads Qt's data member 'int QMdiAreaPrivate::indexToHighlighted'.
    """
    #  reads the data member int QMdiAreaPrivate::indexToHighlighted
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate18indexToHighlighted',
    )

  @indexToLastActiveTab.GET
  def _getIndexToLastActiveTab(self) -> int:
    """
    Reads Qt's data member 'int QMdiAreaPrivate::indexToLastActiveTab'.
    """
    #  reads the data member int QMdiAreaPrivate::indexToLastActiveTab
    return self.uglySide.call(
        'ritual_get_15QMdiAreaPrivate20indexToLastActiveTab',
    )

  def scrollBarsEnabled(self) -> bool:
    """
    Calls Qt's 'bool QMdiAreaPrivate::scrollBarsEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#scrollBarsEnabled
    """
    #  bool QMdiAreaPrivate::scrollBarsEnabled() const
    return self.uglySide.call(
        'ritual_ZNK15QMdiAreaPrivate17scrollBarsEnabledEv',
    )

  def lastWindowAboutToBeDestroyed(self) -> bool:
    """
    Calls Qt's 'bool QMdiAreaPrivate::lastWindowAboutToBeDestroyed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#lastWindowAboutToBeDestroyed
    """
    #  bool QMdiAreaPrivate::lastWindowAboutToBeDestroyed() const
    return self.uglySide.call(
        'ritual_ZNK15QMdiAreaPrivate28lastWindowAboutToBeDestroyedEv',
    )

  @overload(int, QMdiArea.WindowOrder)
  @overload(int, QMdiArea.WindowOrder, int)
  @overload(int, QMdiArea.WindowOrder, int, int)
  def nextVisibleSubWindow(
      self,
      increaseFactor: int,
      order: QMdiArea.WindowOrder,
      removed: int = -1,
      fromIndex: int = -1,
  ) -> Optional[QMdiSubWindow]:
    """
    Calls Qt's 'QMdiSubWindow *QMdiAreaPrivate::nextVisibleSubWindow(int
    increaseFactor, QMdiArea::WindowOrder a1, int removed, int fromIndex)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#nextVisibleSubWindow

    Parameters
    ----------

    increaseFactor : int
      Passed on as it is.

    order : QMdiArea.WindowOrder
      Passed on as its number.

    removed : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    fromIndex : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    Optional[QMdiSubWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMdiSubWindow *QMdiAreaPrivate::nextVisibleSubWindow(int
    #      increaseFactor, QMdiArea::WindowOrder a1, int removed, int
    #      fromIndex) const
    address = self.uglySide.call(
        'ritual_ZNK15QMdiAreaPrivate20nextVisibleSubWindowEiN8QMdiArea11Win'
        'dowOrderEii',
        increaseFactor, order.value, removed, fromIndex,
    )
    from . import QMdiSubWindow
    return QMdiSubWindow._cuteAt(address)

  @overload(QMdiArea.WindowOrder)
  @overload(QMdiArea.WindowOrder, bool)
  def subWindowList(
      self,
      order: QMdiArea.WindowOrder,
      reversed: bool = False,
  ) -> QList[QMdiSubWindow]:
    """
    Calls Qt's 'QList<QMdiSubWindow *>
    QMdiAreaPrivate::subWindowList(QMdiArea::WindowOrder a0, bool reversed)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmdiareaprivate.html#subWindowList

    Parameters
    ----------

    order : QMdiArea.WindowOrder
      Passed on as its number.

    reversed : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    QList[QMdiSubWindow]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMdiSubWindow *>
    #      QMdiAreaPrivate::subWindowList(QMdiArea::WindowOrder a0, bool
    #      reversed) const
    address = self.uglySide.call(
        'ritual_ZNK15QMdiAreaPrivate13subWindowListEN8QMdiArea11WindowOrder'
        'Eb',
        order.value, reversed,
    )
    from . import QMdiSubWindow
    return QList[QMdiSubWindow]._cuteOwning(address)

  @overload(QMdiSubWindow)
  @overload(NoneType)
  def windowStaysOnTop(self, subWindow: Optional[QMdiSubWindow]) -> bool:
    """
    Calls Qt's 'bool QMdiAreaPrivate::windowStaysOnTop(QMdiSubWindow
    *subWindow) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#windowStaysOnTop

    Parameters
    ----------

    subWindow : Optional[QMdiSubWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMdiAreaPrivate::windowStaysOnTop(QMdiSubWindow *subWindow) const
    return self.uglySide.call(
        'ritual_ZNK15QMdiAreaPrivate16windowStaysOnTopEP13QMdiSubWindow',
        self._addressOf(subWindow),
    )

  @overload(QMdiSubWindow)
  @overload(NoneType)
  def isExplicitlyDeactivated(
      self,
      subWindow: Optional[QMdiSubWindow],
  ) -> bool:
    """
    Calls Qt's 'bool QMdiAreaPrivate::isExplicitlyDeactivated(QMdiSubWindow
    *subWindow) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#isExplicitlyDeactivated

    Parameters
    ----------

    subWindow : Optional[QMdiSubWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMdiAreaPrivate::isExplicitlyDeactivated(QMdiSubWindow
    #      *subWindow) const
    return self.uglySide.call(
        'ritual_ZNK15QMdiAreaPrivate23isExplicitlyDeactivatedEP13QMdiSubWin'
        'dow',
        self._addressOf(subWindow),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cascader.SET
  def _setCascader(self, value: QMdi.Rearranger) -> None:
    """
    Writes Qt's data member 'QMdi::Rearranger * QMdiAreaPrivate::cascader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QMdi.Rearranger, NoneType)):
      raise TypeException('cascader', value, QMdi.Rearranger, NoneType)
    #  writes the data member QMdi::Rearranger * QMdiAreaPrivate::cascader
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate8cascader', self._addressOf(value),
    )

  @regularTiler.SET
  def _setRegularTiler(self, value: QMdi.Rearranger) -> None:
    """
    Writes Qt's data member 'QMdi::Rearranger *
    QMdiAreaPrivate::regularTiler'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QMdi.Rearranger, NoneType)):
      raise TypeException('regularTiler', value, QMdi.Rearranger, NoneType)
    #  writes the data member QMdi::Rearranger *
    #      QMdiAreaPrivate::regularTiler
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate12regularTiler', self._addressOf(value),
    )

  @iconTiler.SET
  def _setIconTiler(self, value: QMdi.Rearranger) -> None:
    """
    Writes Qt's data member 'QMdi::Rearranger * QMdiAreaPrivate::iconTiler'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QMdi.Rearranger, NoneType)):
      raise TypeException('iconTiler', value, QMdi.Rearranger, NoneType)
    #  writes the data member QMdi::Rearranger * QMdiAreaPrivate::iconTiler
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate9iconTiler', self._addressOf(value),
    )

  @placer.SET
  def _setPlacer(self, value: QMdi.Placer) -> None:
    """
    Writes Qt's data member 'QMdi::Placer * QMdiAreaPrivate::placer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QMdi.Placer, NoneType)):
      raise TypeException('placer', value, QMdi.Placer, NoneType)
    #  writes the data member QMdi::Placer * QMdiAreaPrivate::placer
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate6placer', self._addressOf(value),
    )

  @rubberBand.SET
  def _setRubberBand(self, value: QRubberBand) -> None:
    """
    Writes Qt's data member 'QRubberBand * QMdiAreaPrivate::rubberBand'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRubberBand
    if not isinstance(value, (QRubberBand, NoneType)):
      raise TypeException('rubberBand', value, QRubberBand, NoneType)
    #  writes the data member QRubberBand * QMdiAreaPrivate::rubberBand
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate10rubberBand', self._addressOf(value),
    )

  @pendingRearrangements.SET
  def _setPendingRearrangements(self, value: QList[QMdi.Rearranger]) -> None:
    """
    Writes Qt's data member 'QList<QMdi::Rearranger *>
    QMdiAreaPrivate::pendingRearrangements'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QMdi.Rearranger](value)
    if not isinstance(value, QList[QMdi.Rearranger]):
      raise TypeException(
          'pendingRearrangements', value, QList[QMdi.Rearranger])
    #  writes the data member QList<QMdi::Rearranger *>
    #      QMdiAreaPrivate::pendingRearrangements
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate21pendingRearrangements',
        self._valueOf(value),
    )

  @indicesToActivatedChildren.SET
  def _setIndicesToActivatedChildren(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QMdiAreaPrivate::indicesToActivatedChildren'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('indicesToActivatedChildren', value, QList[int])
    #  writes the data member QList<int>
    #      QMdiAreaPrivate::indicesToActivatedChildren
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate26indicesToActivatedChildren',
        self._valueOf(value),
    )

  @background.SET
  def _setBackground(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QMdiAreaPrivate::background'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('background', value, QBrush)
    #  writes the data member QBrush QMdiAreaPrivate::background
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate10background', self._valueOf(value),
    )

  @activationOrder.SET
  def _setActivationOrder(self, value: QMdiArea.WindowOrder) -> None:
    """
    Writes Qt's data member 'QMdiArea::WindowOrder
    QMdiAreaPrivate::activationOrder'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMdiArea.WindowOrder):
      raise TypeException('activationOrder', value, QMdiArea.WindowOrder)
    #  writes the data member QMdiArea::WindowOrder
    #      QMdiAreaPrivate::activationOrder
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate15activationOrder', value.value,
    )

  @options.SET
  def _setOptions(self, value: QMdiArea.AreaOptions) -> None:
    """
    Writes Qt's data member 'QMdiArea::AreaOptions QMdiAreaPrivate::options'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMdiArea.AreaOptions):
      raise TypeException('options', value, QMdiArea.AreaOptions)
    #  writes the data member QMdiArea::AreaOptions QMdiAreaPrivate::options
    self.uglySide.call('ritual_set_15QMdiAreaPrivate7options', value.value)

  @viewMode.SET
  def _setViewMode(self, value: QMdiArea.ViewMode) -> None:
    """
    Writes Qt's data member 'QMdiArea::ViewMode QMdiAreaPrivate::viewMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMdiArea.ViewMode):
      raise TypeException('viewMode', value, QMdiArea.ViewMode)
    #  writes the data member QMdiArea::ViewMode QMdiAreaPrivate::viewMode
    self.uglySide.call('ritual_set_15QMdiAreaPrivate8viewMode', value.value)

  @documentMode.SET
  def _setDocumentMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiAreaPrivate::documentMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('documentMode', value, bool)
    #  writes the data member bool QMdiAreaPrivate::documentMode
    self.uglySide.call('ritual_set_15QMdiAreaPrivate12documentMode', value)

  @tabsClosable.SET
  def _setTabsClosable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiAreaPrivate::tabsClosable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tabsClosable', value, bool)
    #  writes the data member bool QMdiAreaPrivate::tabsClosable
    self.uglySide.call('ritual_set_15QMdiAreaPrivate12tabsClosable', value)

  @tabsMovable.SET
  def _setTabsMovable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiAreaPrivate::tabsMovable'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tabsMovable', value, bool)
    #  writes the data member bool QMdiAreaPrivate::tabsMovable
    self.uglySide.call('ritual_set_15QMdiAreaPrivate11tabsMovable', value)

  @tabShape.SET
  def _setTabShape(self, value: QTabWidget.TabShape) -> None:
    """
    Writes Qt's data member 'QTabWidget::TabShape QMdiAreaPrivate::tabShape'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTabWidget.TabShape):
      raise TypeException('tabShape', value, QTabWidget.TabShape)
    #  writes the data member QTabWidget::TabShape QMdiAreaPrivate::tabShape
    self.uglySide.call('ritual_set_15QMdiAreaPrivate8tabShape', value.value)

  @tabPosition.SET
  def _setTabPosition(self, value: QTabWidget.TabPosition) -> None:
    """
    Writes Qt's data member 'QTabWidget::TabPosition
    QMdiAreaPrivate::tabPosition'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTabWidget.TabPosition):
      raise TypeException('tabPosition', value, QTabWidget.TabPosition)
    #  writes the data member QTabWidget::TabPosition
    #      QMdiAreaPrivate::tabPosition
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate11tabPosition', value.value,
    )

  @ignoreGeometryChange.SET
  def _setIgnoreGeometryChange(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiAreaPrivate::ignoreGeometryChange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ignoreGeometryChange', value, bool)
    #  writes the data member bool QMdiAreaPrivate::ignoreGeometryChange
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate20ignoreGeometryChange', value,
    )

  @ignoreWindowStateChange.SET
  def _setIgnoreWindowStateChange(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiAreaPrivate::ignoreWindowStateChange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ignoreWindowStateChange', value, bool)
    #  writes the data member bool QMdiAreaPrivate::ignoreWindowStateChange
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate23ignoreWindowStateChange', value,
    )

  @isActivated.SET
  def _setIsActivated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiAreaPrivate::isActivated'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isActivated', value, bool)
    #  writes the data member bool QMdiAreaPrivate::isActivated
    self.uglySide.call('ritual_set_15QMdiAreaPrivate11isActivated', value)

  @isSubWindowsTiled.SET
  def _setIsSubWindowsTiled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiAreaPrivate::isSubWindowsTiled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isSubWindowsTiled', value, bool)
    #  writes the data member bool QMdiAreaPrivate::isSubWindowsTiled
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate17isSubWindowsTiled', value,
    )

  @showActiveWindowMaximized.SET
  def _setShowActiveWindowMaximized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMdiAreaPrivate::showActiveWindowMaximized'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showActiveWindowMaximized', value, bool)
    #  writes the data member bool QMdiAreaPrivate::showActiveWindowMaximized
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate25showActiveWindowMaximized', value,
    )

  @tileCalledFromResizeEvent.SET
  def _setTileCalledFromResizeEvent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMdiAreaPrivate::tileCalledFromResizeEvent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tileCalledFromResizeEvent', value, bool)
    #  writes the data member bool QMdiAreaPrivate::tileCalledFromResizeEvent
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate25tileCalledFromResizeEvent', value,
    )

  @updatesDisabledByUs.SET
  def _setUpdatesDisabledByUs(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiAreaPrivate::updatesDisabledByUs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updatesDisabledByUs', value, bool)
    #  writes the data member bool QMdiAreaPrivate::updatesDisabledByUs
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate19updatesDisabledByUs', value,
    )

  @inViewModeChange.SET
  def _setInViewModeChange(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiAreaPrivate::inViewModeChange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inViewModeChange', value, bool)
    #  writes the data member bool QMdiAreaPrivate::inViewModeChange
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate16inViewModeChange', value,
    )

  @indexToNextWindow.SET
  def _setIndexToNextWindow(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMdiAreaPrivate::indexToNextWindow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexToNextWindow', value, int)
    #  writes the data member int QMdiAreaPrivate::indexToNextWindow
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate17indexToNextWindow', value,
    )

  @indexToPreviousWindow.SET
  def _setIndexToPreviousWindow(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMdiAreaPrivate::indexToPreviousWindow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexToPreviousWindow', value, int)
    #  writes the data member int QMdiAreaPrivate::indexToPreviousWindow
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate21indexToPreviousWindow', value,
    )

  @indexToHighlighted.SET
  def _setIndexToHighlighted(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMdiAreaPrivate::indexToHighlighted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexToHighlighted', value, int)
    #  writes the data member int QMdiAreaPrivate::indexToHighlighted
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate18indexToHighlighted', value,
    )

  @indexToLastActiveTab.SET
  def _setIndexToLastActiveTab(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMdiAreaPrivate::indexToLastActiveTab'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexToLastActiveTab', value, int)
    #  writes the data member int QMdiAreaPrivate::indexToLastActiveTab
    self.uglySide.call(
        'ritual_set_15QMdiAreaPrivate20indexToLastActiveTab', value,
    )

  @overload()
  @overload(bool)
  @overload(bool, bool)
  def setChildActivationEnabled(
      self,
      enable: bool = True,
      onlyNextActivationEvent: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::setChildActivationEnabled(bool enable,
    bool onlyNextActivationEvent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#setChildActivationEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    onlyNextActivationEvent : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QMdiAreaPrivate::setChildActivationEnabled(bool enable, bool
    #      onlyNextActivationEvent) const
    self.uglySide.call(
        'ritual_ZNK15QMdiAreaPrivate25setChildActivationEnabledEbb',
        enable, onlyNextActivationEvent,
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
    Notes what was given, for Qt's 'QMdiAreaPrivate::QMdiAreaPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#QMdiAreaPrivate
    """
    #  QMdiAreaPrivate::QMdiAreaPrivate()
    self._noteCreation(QMdiAreaPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QMdiAreaPrivateC1Ev',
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

  def q_func(self) -> Optional[QMdiArea]:
    """
    Calls Qt's 'QMdiArea *QMdiAreaPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmdiareaprivate.html#q_func

    Returns
    -------

    Optional[QMdiArea]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMdiArea *QMdiAreaPrivate::q_func()
    address = self.uglySide.call('ritual_ZN15QMdiAreaPrivate6q_funcEv')
    return QMdiArea._cuteAt(address)

  @overload(int)
  def _q_closeTab(self, index: int) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::_q_closeTab(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qmdiareaprivate.html#_q_closeTab

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QMdiAreaPrivate::_q_closeTab(int index)
    self.uglySide.call('ritual_ZN15QMdiAreaPrivate11_q_closeTabEi', index)

  @overload(int, int)
  def _q_moveTab(self, from_: int, to: int) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::_q_moveTab(int from, int to)'.

    Qt's own words: https://doc.qt.io/qt-6/qmdiareaprivate.html#_q_moveTab

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.
    """
    #  void QMdiAreaPrivate::_q_moveTab(int from, int to)
    self.uglySide.call(
        'ritual_ZN15QMdiAreaPrivate10_q_moveTabEii', from_, to,
    )

  @overload()
  @overload(QMdiSubWindow)
  @overload(NoneType)
  def resetActiveWindow(self, child: Optional[QMdiSubWindow] = None) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::resetActiveWindow(QMdiSubWindow
    *child)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#resetActiveWindow

    Parameters
    ----------

    child : Optional[QMdiSubWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QMdiAreaPrivate::resetActiveWindow(QMdiSubWindow *child)
    self.uglySide.call(
        'ritual_ZN15QMdiAreaPrivate17resetActiveWindowEP13QMdiSubWindow',
        self._addressOf(child),
    )

  def updateScrollBars(self) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::updateScrollBars()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#updateScrollBars
    """
    #  void QMdiAreaPrivate::updateScrollBars()
    self.uglySide.call('ritual_ZN15QMdiAreaPrivate16updateScrollBarsEv')

  @overload(QMdiSubWindow)
  @overload(NoneType)
  def internalRaise(self, child: Optional[QMdiSubWindow]) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::internalRaise(QMdiSubWindow *child)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmdiareaprivate.html#internalRaise

    Parameters
    ----------

    child : Optional[QMdiSubWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMdiAreaPrivate::internalRaise(QMdiSubWindow *child) const
    self.uglySide.call(
        'ritual_ZNK15QMdiAreaPrivate13internalRaiseEP13QMdiSubWindow',
        self._addressOf(child),
    )

  @overload(QSize, int)
  def resizeToMinimumTileSize(
      self,
      minSubWindowSize: QSize,
      subWindowCount: int,
  ) -> QRect:
    """
    Calls Qt's 'QRect QMdiAreaPrivate::resizeToMinimumTileSize(const QSize
    &minSubWindowSize, int subWindowCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#resizeToMinimumTileSize

    Parameters
    ----------

    minSubWindowSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    subWindowCount : int
      Passed on as it is.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QMdiAreaPrivate::resizeToMinimumTileSize(const QSize
    #      &minSubWindowSize, int subWindowCount)
    address = self.uglySide.call(
        'ritual_ZN15QMdiAreaPrivate23resizeToMinimumTileSizeERK5QSizei',
        self._valueOf(minSubWindowSize), subWindowCount,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(Qt.Orientation, Qt.ScrollBarPolicy)
  def scrollBarPolicyChanged(
      self,
      orientation: Qt.Orientation,
      policy: Qt.ScrollBarPolicy,
  ) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::scrollBarPolicyChanged(Qt::Orientation
    a0, Qt::ScrollBarPolicy a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#scrollBarPolicyChanged

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    policy : Qt.ScrollBarPolicy
      Passed on as its number.
    """
    #  void QMdiAreaPrivate::scrollBarPolicyChanged(Qt::Orientation a0,
    #      Qt::ScrollBarPolicy a1)
    ritual = (
        'ritual_ZN15QMdiAreaPrivate22scrollBarPolicyChangedEN2Qt11Orientati'
        'onENS0_15ScrollBarPolicyE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QMdiAreaPrivate22scrollBarPolicyChangedEN2Qt11Ori'
          'entationENS0_15ScrollBarPolicyE')
    self.uglySide.call(ritual, orientation.value, policy.value)

  @overload(int)
  def highlightNextSubWindow(self, increaseFactor: int) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::highlightNextSubWindow(int
    increaseFactor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#highlightNextSubWindow

    Parameters
    ----------

    increaseFactor : int
      Passed on as it is.
    """
    #  void QMdiAreaPrivate::highlightNextSubWindow(int increaseFactor)
    self.uglySide.call(
        'ritual_ZN15QMdiAreaPrivate22highlightNextSubWindowEi',
        increaseFactor,
    )

  @overload(QObject)
  @overload(NoneType)
  def disconnectSubWindow(self, subWindow: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::disconnectSubWindow(QObject
    *subWindow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#disconnectSubWindow

    Parameters
    ----------

    subWindow : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMdiAreaPrivate::disconnectSubWindow(QObject *subWindow)
    self.uglySide.call(
        'ritual_ZN15QMdiAreaPrivate19disconnectSubWindowEP7QObject',
        self._addressOf(subWindow, 'QObject'),
    )

  def startResizeTimer(self) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::startResizeTimer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#startResizeTimer
    """
    #  void QMdiAreaPrivate::startResizeTimer()
    self.uglySide.call('ritual_ZN15QMdiAreaPrivate16startResizeTimerEv')

  def startTabToPreviousTimer(self) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::startTabToPreviousTimer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#startTabToPreviousTimer
    """
    #  void QMdiAreaPrivate::startTabToPreviousTimer()
    self.uglySide.call(
        'ritual_ZN15QMdiAreaPrivate23startTabToPreviousTimerEv',
    )

  @overload(QMdiSubWindow)
  @overload(NoneType)
  def showRubberBandFor(self, subWindow: Optional[QMdiSubWindow]) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::showRubberBandFor(QMdiSubWindow
    *subWindow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#showRubberBandFor

    Parameters
    ----------

    subWindow : Optional[QMdiSubWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMdiAreaPrivate::showRubberBandFor(QMdiSubWindow *subWindow)
    self.uglySide.call(
        'ritual_ZN15QMdiAreaPrivate17showRubberBandForEP13QMdiSubWindow',
        self._addressOf(subWindow),
    )

  def hideRubberBand(self) -> None:
    """
    Calls Qt's 'void QMdiAreaPrivate::hideRubberBand()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdiareaprivate.html#hideRubberBand
    """
    #  void QMdiAreaPrivate::hideRubberBand()
    self.uglySide.call('ritual_ZN15QMdiAreaPrivate14hideRubberBandEv')

  @staticmethod
  def _q_currentTabChanged(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::_q_currentTabChanged(int index)': leans on
    'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate._q_currentTabChanged' has no cute function yet. "
        "Qt's 'void QMdiAreaPrivate::_q_currentTabChanged(int index)': "
        "leans on 'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def _q_deactivateAllWindows(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::_q_deactivateAllWindows(QMdiSubWindow
    *aboutToActivate)': leans on
    'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate._q_deactivateAllWindows' has no cute function "
        "yet. Qt's 'void "
        "QMdiAreaPrivate::_q_deactivateAllWindows(QMdiSubWindow "
        "*aboutToActivate)': leans on "
        "'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def _q_processWindowStateChanged(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::_q_processWindowStateChanged(Qt::WindowStates
    oldState, Qt::WindowStates newState)': leans on
    'QMdiAreaPrivate::arrangeMinimizedSubWindows()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate._q_processWindowStateChanged' has no cute "
        "function yet. Qt's 'void "
        "QMdiAreaPrivate::_q_processWindowStateChanged(Qt::WindowStates "
        "oldState, Qt::WindowStates newState)': leans on "
        "'QMdiAreaPrivate::arrangeMinimizedSubWindows()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def activateCurrentWindow(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::activateCurrentWindow()': leans on
    'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.activateCurrentWindow' has no cute function yet. "
        "Qt's 'void QMdiAreaPrivate::activateCurrentWindow()': leans on "
        "'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def activateHighlightedWindow(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::activateHighlightedWindow()': leans on
    'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.activateHighlightedWindow' has no cute function "
        "yet. Qt's 'void QMdiAreaPrivate::activateHighlightedWindow()': "
        "leans on 'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def activateWindow(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::activateWindow(QMdiSubWindow *child)': leans
    on 'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.activateWindow' has no cute function yet. Qt's "
        "'void QMdiAreaPrivate::activateWindow(QMdiSubWindow *child)': "
        "leans on 'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def appendChild(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::appendChild(QMdiSubWindow *child)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'MinOverlapPlacer'; did you mean
    'QMdi::MinOverlapPlacer'?.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.appendChild' has no cute function yet. Qt's 'void "
        "QMdiAreaPrivate::appendChild(QMdiSubWindow *child)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: unknown type name 'MinOverlapPlacer'; did you "
        "mean 'QMdi::MinOverlapPlacer'?.")

  @staticmethod
  def arrangeMinimizedSubWindows(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::arrangeMinimizedSubWindows()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: unknown type name 'IconTiler'; did you mean
    'QMdi::IconTiler'?.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.arrangeMinimizedSubWindows' has no cute function "
        "yet. Qt's 'void QMdiAreaPrivate::arrangeMinimizedSubWindows()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: unknown type name 'IconTiler'; "
        "did you mean 'QMdi::IconTiler'?.")

  @staticmethod
  def emitWindowActivated(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::emitWindowActivated(QMdiSubWindow *child)':
    leans on 'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.emitWindowActivated' has no cute function yet. "
        "Qt's 'void QMdiAreaPrivate::emitWindowActivated(QMdiSubWindow "
        "*child)': leans on "
        "'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def place(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::place(QMdi::Placer *placer, QMdiSubWindow
    *child)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name 'Placer'.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.place' has no cute function yet. Qt's 'void "
        "QMdiAreaPrivate::place(QMdi::Placer *placer, QMdiSubWindow "
        "*child)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'Placer'.")

  @staticmethod
  def rearrange(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::rearrange(QMdi::Rearranger *rearranger)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: unknown type name 'Rearranger'.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.rearrange' has no cute function yet. Qt's 'void "
        "QMdiAreaPrivate::rearrange(QMdi::Rearranger *rearranger)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'Rearranger'.")

  @staticmethod
  def refreshTabBar(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::refreshTabBar()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier '_q_tb_tabBarShapeFrom'.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.refreshTabBar' has no cute function yet. Qt's "
        "'void QMdiAreaPrivate::refreshTabBar()': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier '_q_tb_tabBarShapeFrom'.")

  @staticmethod
  def setActive(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::setActive(QMdiSubWindow *subWindow, bool
    active, bool changeFocus) const': leans on
    'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.setActive' has no cute function yet. Qt's 'void "
        "QMdiAreaPrivate::setActive(QMdiSubWindow *subWindow, bool active, "
        "bool changeFocus) const': leans on "
        "'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setViewMode(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::setViewMode(QMdiArea::ViewMode mode)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    '_q_tb_tabBarShapeFrom'.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.setViewMode' has no cute function yet. Qt's 'void "
        "QMdiAreaPrivate::setViewMode(QMdiArea::ViewMode mode)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'_q_tb_tabBarShapeFrom'.")

  @staticmethod
  def updateActiveWindow(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::updateActiveWindow(int removedIndex, bool
    activeRemoved)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: no matching constructor for
    initialization of 'const QSignalBlocker'.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.updateActiveWindow' has no cute function yet. "
        "Qt's 'void QMdiAreaPrivate::updateActiveWindow(int removedIndex, "
        "bool activeRemoved)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: no "
        "matching constructor for initialization of 'const QSignalBlocker'.")

  @staticmethod
  def updateTabBarGeometry(*__, **_) -> Never:
    """
    Qt's 'void QMdiAreaPrivate::updateTabBarGeometry()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier '_q_tb_tabBarShapeFrom'.
    """
    raise NotImplementedError(
        "'QMdiAreaPrivate.updateTabBarGeometry' has no cute function yet. "
        "Qt's 'void QMdiAreaPrivate::updateTabBarGeometry()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'_q_tb_tabBarShapeFrom'.")
