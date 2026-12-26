"""
TestQMdiArea asks each function of QMdiArea what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChildEvent, QEvent, QObject, QRect, QSize
from cutienator.QtCore import QTimerEvent, Qt
from cutienator.QtGui import QBrush, QColor, QPaintEvent, QRegion
from cutienator.QtGui import QResizeEvent, QShowEvent
from cutienator.QtWidgets import QApplication, QMdiArea, QMdiSubWindow
from cutienator.QtWidgets import QTabWidget, QWidget

from tests.charon_test import CharonTest


class TestQMdiArea(CharonTest):
  """The functions of QMdiArea."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMdiArea()
    self.other = QMdiArea()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMdiArea::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMdiArea.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMdiArea.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMdiArea.tr('Hello World'), 'Hello World')
    self.assertAnswer(QMdiArea.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMdiArea::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_current_sub_window(self) -> None:
    """What 'currentSubWindow' answers."""
    one, other = self.one, self.other
    #  QMdiSubWindow *QMdiArea::currentSubWindow() const
    self.assertIsNone(one.currentSubWindow())
    self.assertIsNone(other.currentSubWindow())

  def test_active_sub_window(self) -> None:
    """What 'activeSubWindow' answers."""
    one, other = self.one, self.other
    #  QMdiSubWindow *QMdiArea::activeSubWindow() const
    self.assertIsNone(one.activeSubWindow())
    self.assertIsNone(other.activeSubWindow())

  def test_sub_window_list(self) -> None:
    """What 'subWindowList' answers."""
    one, other = self.one, self.other
    #  QList<QMdiSubWindow *> QMdiArea::subWindowList(WindowOrder order)
    #      const
    self.assertEqual(
        len(one.subWindowList(QMdiArea.WindowOrder.StackingOrder)), 0)
    self.assertEqual(
        len(
            other.subWindowList(
                QMdiArea.WindowOrder.ActivationHistoryOrder)),
        0)
    self.assertEqual(len(one.subWindowList()), 0)

  def test_background(self) -> None:
    """What 'background' answers."""
    one, other = self.one, self.other
    #  QBrush QMdiArea::background() const
    self.assertAnswer(
        one.background(),
        QBrush(
            QColor.fromRgba64(40948, 40948, 40948, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.background(),
        QBrush(
            QColor.fromRgba64(40948, 40948, 40948, 65535), Qt.BrushStyle(1)))

  def test_activation_order(self) -> None:
    """What 'activationOrder' answers."""
    one, other = self.one, self.other
    #  WindowOrder QMdiArea::activationOrder() const
    self.assertAnswer(
        one.activationOrder(), QMdiArea.WindowOrder.CreationOrder)
    self.assertAnswer(
        other.activationOrder(), QMdiArea.WindowOrder.CreationOrder)

  def test_test_option(self) -> None:
    """What 'testOption' answers."""
    one, other = self.one, self.other
    #  bool QMdiArea::testOption(AreaOption opton) const
    self.assertAnswer(
        one.testOption(
            QMdiArea.AreaOption.DontMaximizeSubWindowOnActivation),
        False)
    self.assertAnswer(
        other.testOption(
            QMdiArea.AreaOption.DontMaximizeSubWindowOnActivation),
        False)
    self.assertAnswer(
        one.testOption(
            QMdiArea.AreaOption.DontMaximizeSubWindowOnActivation),
        False)
    self.assertAnswer(
        other.testOption(
            QMdiArea.AreaOption.DontMaximizeSubWindowOnActivation),
        False)

  def test_view_mode(self) -> None:
    """What 'viewMode' answers."""
    one, other = self.one, self.other
    #  ViewMode QMdiArea::viewMode() const
    self.assertAnswer(one.viewMode(), QMdiArea.ViewMode.SubWindowView)
    self.assertAnswer(other.viewMode(), QMdiArea.ViewMode.SubWindowView)

  def test_document_mode(self) -> None:
    """What 'documentMode' answers."""
    one, other = self.one, self.other
    #  bool QMdiArea::documentMode() const
    self.assertAnswer(one.documentMode(), False)
    self.assertAnswer(other.documentMode(), False)

  def test_tabs_closable(self) -> None:
    """What 'tabsClosable' answers."""
    one, other = self.one, self.other
    #  bool QMdiArea::tabsClosable() const
    self.assertAnswer(one.tabsClosable(), False)
    self.assertAnswer(other.tabsClosable(), False)

  def test_tabs_movable(self) -> None:
    """What 'tabsMovable' answers."""
    one, other = self.one, self.other
    #  bool QMdiArea::tabsMovable() const
    self.assertAnswer(one.tabsMovable(), False)
    self.assertAnswer(other.tabsMovable(), False)

  def test_tab_shape(self) -> None:
    """What 'tabShape' answers."""
    one, other = self.one, self.other
    #  QTabWidget::TabShape QMdiArea::tabShape() const
    self.assertAnswer(one.tabShape(), QTabWidget.TabShape.Rounded)
    self.assertAnswer(other.tabShape(), QTabWidget.TabShape.Rounded)

  def test_tab_position(self) -> None:
    """What 'tabPosition' answers."""
    one, other = self.one, self.other
    #  QTabWidget::TabPosition QMdiArea::tabPosition() const
    self.assertAnswer(one.tabPosition(), QTabWidget.TabPosition.North)
    self.assertAnswer(other.tabPosition(), QTabWidget.TabPosition.North)

  def test_set_background(self) -> None:
    """What 'setBackground' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setBackground(const QBrush &background)
    one.setBackground(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.background(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBackground(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.background(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_activation_order(self) -> None:
    """What 'setActivationOrder' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setActivationOrder(WindowOrder order)
    one.setActivationOrder(QMdiArea.WindowOrder.StackingOrder)
    self.assertAnswer(
        one.activationOrder(), QMdiArea.WindowOrder.StackingOrder)
    other.setActivationOrder(QMdiArea.WindowOrder.ActivationHistoryOrder)
    self.assertAnswer(
        other.activationOrder(), QMdiArea.WindowOrder.ActivationHistoryOrder)

  def test_set_option(self) -> None:
    """What 'setOption' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setOption(AreaOption option, bool on)
    one.setOption(
        QMdiArea.AreaOption.DontMaximizeSubWindowOnActivation, True)
    other.setOption(
        QMdiArea.AreaOption.DontMaximizeSubWindowOnActivation, False)
    one.setOption(QMdiArea.AreaOption.DontMaximizeSubWindowOnActivation)

  def test_set_view_mode(self) -> None:
    """What 'setViewMode' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setViewMode(ViewMode mode)
    one.setViewMode(QMdiArea.ViewMode.TabbedView)
    self.assertAnswer(one.viewMode(), QMdiArea.ViewMode.TabbedView)
    self.assertEqual(len(one.children()), 4)
    other.setViewMode(QMdiArea.ViewMode.TabbedView)
    self.assertAnswer(other.viewMode(), QMdiArea.ViewMode.TabbedView)
    self.assertEqual(len(other.children()), 4)

  def test_set_document_mode(self) -> None:
    """What 'setDocumentMode' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setDocumentMode(bool enabled)
    one.setDocumentMode(True)
    self.assertAnswer(one.documentMode(), True)
    other.setDocumentMode(False)

  def test_set_tabs_closable(self) -> None:
    """What 'setTabsClosable' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setTabsClosable(bool closable)
    one.setTabsClosable(True)
    self.assertAnswer(one.tabsClosable(), True)
    other.setTabsClosable(False)

  def test_set_tabs_movable(self) -> None:
    """What 'setTabsMovable' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setTabsMovable(bool movable)
    one.setTabsMovable(True)
    self.assertAnswer(one.tabsMovable(), True)
    other.setTabsMovable(False)

  def test_set_tab_shape(self) -> None:
    """What 'setTabShape' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setTabShape(QTabWidget::TabShape shape)
    one.setTabShape(QTabWidget.TabShape.Triangular)
    self.assertAnswer(one.tabShape(), QTabWidget.TabShape.Triangular)
    other.setTabShape(QTabWidget.TabShape.Triangular)
    self.assertAnswer(other.tabShape(), QTabWidget.TabShape.Triangular)

  def test_set_tab_position(self) -> None:
    """What 'setTabPosition' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setTabPosition(QTabWidget::TabPosition position)
    one.setTabPosition(QTabWidget.TabPosition.South)
    self.assertAnswer(one.tabPosition(), QTabWidget.TabPosition.South)
    other.setTabPosition(QTabWidget.TabPosition.East)
    self.assertAnswer(other.tabPosition(), QTabWidget.TabPosition.East)

  def test_set_active_sub_window(self) -> None:
    """What 'setActiveSubWindow' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setActiveSubWindow(QMdiSubWindow *window)
    window = QMdiSubWindow()
    one.setActiveSubWindow(window)
    window2 = QMdiSubWindow()
    other.setActiveSubWindow(window2)

  def test_made(self) -> None:
    """What a new QMdiArea answers."""
    #  QMdiArea::QMdiArea(QWidget *parent)
    parent = QWidget()
    made = QMdiArea(parent)
    self.assertAnswer(made.maximumViewportSize(), QSize(100, 30))
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QMdiArea(parent2)
    self.assertAnswer(made.maximumViewportSize(), QSize(100, 30))
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QMdiArea()

  def test_add_sub_window(self) -> None:
    """What 'addSubWindow' answers."""
    one, other = self.one, self.other
    #  QMdiSubWindow *QMdiArea::addSubWindow(QWidget *widget, Qt::WindowFlags
    #      flags)
    widget = QWidget()
    self.assertIs(
        type(one.addSubWindow(widget, Qt.WindowFlags.Window)), QMdiSubWindow)
    widget2 = QWidget()
    self.assertIs(
        type(
            other.addSubWindow(
                widget2, Qt.WindowFlags.WindowFullscreenButtonHint)),
        QMdiSubWindow)
    widget3 = QWidget()
    self.assertIs(type(one.addSubWindow(widget3)), QMdiSubWindow)

  def test_remove_sub_window(self) -> None:
    """What 'removeSubWindow' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::removeSubWindow(QWidget *widget)
    widget = QWidget()
    one.removeSubWindow(widget)
    widget2 = QWidget()
    other.removeSubWindow(widget2)

  def test_sub_window_activated(self) -> None:
    """What 'subWindowActivated' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::subWindowActivated(QMdiSubWindow *a0)
    a0 = QMdiSubWindow()
    self.assertEmits(one.subWindowActivated, (a0,), (a0,))
    a02 = QMdiSubWindow()
    self.assertEmits(other.subWindowActivated, (a02,), (a02,))

  def test_tile_sub_windows(self) -> None:
    """What 'tileSubWindows' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::tileSubWindows()
    one.tileSubWindows()
    other.tileSubWindows()

  def test_cascade_sub_windows(self) -> None:
    """What 'cascadeSubWindows' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::cascadeSubWindows()
    one.cascadeSubWindows()
    other.cascadeSubWindows()

  def test_close_active_sub_window(self) -> None:
    """What 'closeActiveSubWindow' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::closeActiveSubWindow()
    one.closeActiveSubWindow()
    other.closeActiveSubWindow()

  def test_close_all_sub_windows(self) -> None:
    """What 'closeAllSubWindows' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::closeAllSubWindows()
    one.closeAllSubWindows()
    other.closeAllSubWindows()

  def test_activate_next_sub_window(self) -> None:
    """What 'activateNextSubWindow' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::activateNextSubWindow()
    one.activateNextSubWindow()
    other.activateNextSubWindow()

  def test_activate_previous_sub_window(self) -> None:
    """What 'activatePreviousSubWindow' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::activatePreviousSubWindow()
    one.activatePreviousSubWindow()
    other.activatePreviousSubWindow()

  def test_setup_viewport(self) -> None:
    """What 'setupViewport' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::setupViewport(QWidget *viewport)
    viewport = QWidget()
    one.setupViewport(viewport)
    viewport2 = QWidget()
    other.setupViewport(viewport2)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QMdiArea::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QMdiArea::eventFilter(QObject *object, QEvent *event)
    object = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object, event), False)
    object2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object2, event), False)
    object3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object3, event), False)
    object4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object4, event), False)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::paintEvent(QPaintEvent *paintEvent)
    paintEvent = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(paintEvent)
    paintEvent = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(paintEvent)

  def test_child_event(self) -> None:
    """What 'childEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::childEvent(QChildEvent *childEvent)
    childEvent = QChildEvent(QEvent.Type.ChildAdded, QObject())
    one.childEvent(childEvent)
    childEvent = QChildEvent(QEvent.Type.ChildAdded, QObject())
    other.childEvent(childEvent)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::resizeEvent(QResizeEvent *resizeEvent)
    resizeEvent = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(resizeEvent)
    resizeEvent = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(resizeEvent)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::timerEvent(QTimerEvent *timerEvent)
    timerEvent = QTimerEvent(3)
    one.timerEvent(timerEvent)
    timerEvent = QTimerEvent(5)
    other.timerEvent(timerEvent)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::showEvent(QShowEvent *showEvent)
    showEvent = QShowEvent()
    one.showEvent(showEvent)
    showEvent = QShowEvent()
    other.showEvent(showEvent)

  def test_viewport_event(self) -> None:
    """What 'viewportEvent' answers."""
    one, other = self.one, self.other
    #  bool QMdiArea::viewportEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(event), False)

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QMdiArea::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

class TestQMdiAreaOfQt(TestQMdiArea):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
