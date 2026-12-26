"""
TestQMainWindow asks each function of QMainWindow what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QList, QPoint, QRect, QSize
from cutienator.QtCore import Qt
from cutienator.QtGui import QContextMenuEvent, QRegion
from cutienator.QtWidgets import QApplication, QDockWidget, QMainWindow
from cutienator.QtWidgets import QMenuBar, QStatusBar, QTabWidget, QToolBar
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQMainWindow(CharonTest):
  """The functions of QMainWindow."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMainWindow()
    self.other = QMainWindow()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMainWindow::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMainWindow.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMainWindow.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMainWindow.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMainWindow.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMainWindow::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_icon_size(self) -> None:
    """What 'iconSize' answers."""
    one, other = self.one, self.other
    #  QSize QMainWindow::iconSize() const
    self.assertAnswer(one.iconSize(), QSize(24, 24))
    self.assertAnswer(other.iconSize(), QSize(24, 24))

  def test_tool_button_style(self) -> None:
    """What 'toolButtonStyle' answers."""
    one, other = self.one, self.other
    #  Qt::ToolButtonStyle QMainWindow::toolButtonStyle() const
    self.assertAnswer(
        one.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonIconOnly)
    self.assertAnswer(
        other.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonIconOnly)

  def test_is_animated(self) -> None:
    """What 'isAnimated' answers."""
    one, other = self.one, self.other
    #  bool QMainWindow::isAnimated() const
    self.assertAnswer(one.isAnimated(), True)
    self.assertAnswer(other.isAnimated(), True)

  def test_is_dock_nesting_enabled(self) -> None:
    """What 'isDockNestingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QMainWindow::isDockNestingEnabled() const
    self.assertAnswer(one.isDockNestingEnabled(), False)
    self.assertAnswer(other.isDockNestingEnabled(), False)

  def test_document_mode(self) -> None:
    """What 'documentMode' answers."""
    one, other = self.one, self.other
    #  bool QMainWindow::documentMode() const
    self.assertAnswer(one.documentMode(), False)
    self.assertAnswer(other.documentMode(), False)

  def test_tab_shape(self) -> None:
    """What 'tabShape' answers."""
    one, other = self.one, self.other
    #  QTabWidget::TabShape QMainWindow::tabShape() const
    self.assertAnswer(one.tabShape(), QTabWidget.TabShape.Rounded)
    self.assertAnswer(other.tabShape(), QTabWidget.TabShape.Rounded)

  def test_tab_position(self) -> None:
    """What 'tabPosition' answers."""
    one, other = self.one, self.other
    #  QTabWidget::TabPosition QMainWindow::tabPosition(Qt::DockWidgetArea
    #      area) const
    self.assertAnswer(
        one.tabPosition(Qt.DockWidgetArea.LeftDockWidgetArea),
        QTabWidget.TabPosition.South)
    self.assertAnswer(
        other.tabPosition(Qt.DockWidgetArea.DockWidgetArea_Mask),
        QTabWidget.TabPosition.South)

  def test_dock_options(self) -> None:
    """What 'dockOptions' answers."""
    one, other = self.one, self.other
    #  DockOptions QMainWindow::dockOptions() const
    self.assertAnswer(
        one.dockOptions(),
        QMainWindow.DockOptions.AnimatedDocks |
        QMainWindow.DockOptions.AllowTabbedDocks)
    self.assertAnswer(
        other.dockOptions(),
        QMainWindow.DockOptions.AnimatedDocks |
        QMainWindow.DockOptions.AllowTabbedDocks)

  def test_is_separator(self) -> None:
    """What 'isSeparator' answers."""
    one, other = self.one, self.other
    #  bool QMainWindow::isSeparator(const QPoint &pos) const
    self.assertAnswer(one.isSeparator(QPoint(3, -4)), False)
    self.assertAnswer(other.isSeparator(QPoint(-7, 5)), False)
    self.assertAnswer(one.isSeparator(QPoint(12, 9)), False)
    self.assertAnswer(other.isSeparator(QPoint(3, -4)), False)

  def test_menu_bar(self) -> None:
    """What 'menuBar' answers."""
    one, other = self.one, self.other
    #  QMenuBar *QMainWindow::menuBar() const
    self.assertIs(type(one.menuBar()), QMenuBar)
    self.assertIs(type(other.menuBar()), QMenuBar)

  def test_menu_widget(self) -> None:
    """What 'menuWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QMainWindow::menuWidget() const
    self.assertIsNone(one.menuWidget())
    self.assertIsNone(other.menuWidget())

  def test_status_bar(self) -> None:
    """What 'statusBar' answers."""
    one, other = self.one, self.other
    #  QStatusBar *QMainWindow::statusBar() const
    self.assertIs(type(one.statusBar()), QStatusBar)
    self.assertIs(type(other.statusBar()), QStatusBar)

  def test_central_widget(self) -> None:
    """What 'centralWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QMainWindow::centralWidget() const
    self.assertIsNone(one.centralWidget())
    self.assertIsNone(other.centralWidget())

  def test_corner(self) -> None:
    """What 'corner' answers."""
    one, other = self.one, self.other
    #  Qt::DockWidgetArea QMainWindow::corner(Qt::Corner corner) const
    self.assertAnswer(
        one.corner(Qt.Corner.TopRightCorner),
        Qt.DockWidgetArea.TopDockWidgetArea)
    self.assertAnswer(
        other.corner(Qt.Corner.BottomRightCorner),
        Qt.DockWidgetArea.BottomDockWidgetArea)

  def test_unified_title_and_tool_bar_on_mac(self) -> None:
    """What 'unifiedTitleAndToolBarOnMac' answers."""
    one, other = self.one, self.other
    #  bool QMainWindow::unifiedTitleAndToolBarOnMac() const
    self.assertAnswer(one.unifiedTitleAndToolBarOnMac(), False)
    self.assertAnswer(other.unifiedTitleAndToolBarOnMac(), False)

  def test_tool_bar_area(self) -> None:
    """What 'toolBarArea' answers."""
    one, other = self.one, self.other
    #  Qt::ToolBarArea QMainWindow::toolBarArea(const QToolBar *toolbar)
    #      const
    toolbar = QToolBar()
    self.assertAnswer(one.toolBarArea(toolbar), Qt.ToolBarArea.NoToolBarArea)
    toolbar2 = QToolBar()
    self.assertAnswer(
        other.toolBarArea(toolbar2), Qt.ToolBarArea.NoToolBarArea)

  def test_tool_bar_break(self) -> None:
    """What 'toolBarBreak' answers."""
    one, other = self.one, self.other
    #  bool QMainWindow::toolBarBreak(QToolBar *toolbar) const
    toolbar = QToolBar()
    self.assertAnswer(one.toolBarBreak(toolbar), False)
    toolbar2 = QToolBar()
    self.assertAnswer(other.toolBarBreak(toolbar2), False)
    toolbar3 = QToolBar()
    self.assertAnswer(one.toolBarBreak(toolbar3), False)
    toolbar4 = QToolBar()
    self.assertAnswer(other.toolBarBreak(toolbar4), False)

  def test_tabified_dock_widgets(self) -> None:
    """What 'tabifiedDockWidgets' answers."""
    one, other = self.one, self.other
    #  QList<QDockWidget *> QMainWindow::tabifiedDockWidgets(QDockWidget
    #      *dockwidget) const
    dockwidget = QDockWidget()
    self.assertEqual(len(one.tabifiedDockWidgets(dockwidget)), 0)
    dockwidget2 = QDockWidget()
    self.assertEqual(len(other.tabifiedDockWidgets(dockwidget2)), 0)

  def test_dock_widget_area(self) -> None:
    """What 'dockWidgetArea' answers."""
    one, other = self.one, self.other
    #  Qt::DockWidgetArea QMainWindow::dockWidgetArea(QDockWidget
    #      *dockwidget) const
    dockwidget = QDockWidget()
    self.assertAnswer(
        one.dockWidgetArea(dockwidget), Qt.DockWidgetArea.NoDockWidgetArea)
    dockwidget2 = QDockWidget()
    self.assertAnswer(
        other.dockWidgetArea(dockwidget2),
        Qt.DockWidgetArea.NoDockWidgetArea)

  def test_save_state(self) -> None:
    """What 'saveState' answers."""
    one, other = self.one, self.other
    #  QByteArray QMainWindow::saveState(int version) const
    self.assertAnswer(
        one.saveState(2),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x02\xfd\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x04\x00\x00\x00\x04\x00'
            b'\x00\x00\x08\x00\x00\x00\x08\xfc\x00\x00\x00\x00'))
    self.assertAnswer(
        other.saveState(3),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x03\xfd\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x04\x00\x00\x00\x04\x00'
            b'\x00\x00\x08\x00\x00\x00\x08\xfc\x00\x00\x00\x00'))
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\xfd\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x04\x00\x00\x00\x04\x00'
            b'\x00\x00\x08\x00\x00\x00\x08\xfc\x00\x00\x00\x00'))

  def test_set_icon_size(self) -> None:
    """What 'setIconSize' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setIconSize(const QSize &iconSize)
    one.setIconSize(QSize(30, 20))
    self.assertAnswer(one.iconSize(), QSize(30, 20))
    other.setIconSize(QSize(7, 45))
    self.assertAnswer(other.iconSize(), QSize(7, 45))

  def test_set_tool_button_style(self) -> None:
    """What 'setToolButtonStyle' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setToolButtonStyle(Qt::ToolButtonStyle
    #      toolButtonStyle)
    one.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)
    self.assertAnswer(
        one.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonTextOnly)
    other.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonFollowStyle)
    self.assertAnswer(
        other.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonFollowStyle)

  def test_set_document_mode(self) -> None:
    """What 'setDocumentMode' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setDocumentMode(bool enabled)
    one.setDocumentMode(True)
    self.assertAnswer(one.documentMode(), True)
    other.setDocumentMode(False)

  def test_set_tab_shape(self) -> None:
    """What 'setTabShape' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setTabShape(QTabWidget::TabShape tabShape)
    one.setTabShape(QTabWidget.TabShape.Triangular)
    self.assertAnswer(one.tabShape(), QTabWidget.TabShape.Triangular)
    other.setTabShape(QTabWidget.TabShape.Triangular)
    self.assertAnswer(other.tabShape(), QTabWidget.TabShape.Triangular)

  def test_set_tab_position(self) -> None:
    """What 'setTabPosition' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setTabPosition(Qt::DockWidgetAreas areas,
    #      QTabWidget::TabPosition tabPosition)
    one.setTabPosition(
        Qt.DockWidgetAreas.LeftDockWidgetArea, QTabWidget.TabPosition.South)
    other.setTabPosition(
        Qt.DockWidgetAreas.DockWidgetArea_Mask, QTabWidget.TabPosition.East)

  def test_set_dock_options(self) -> None:
    """What 'setDockOptions' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setDockOptions(DockOptions options)
    one.setDockOptions(QMainWindow.DockOptions.AnimatedDocks)
    self.assertAnswer(
        one.dockOptions(), QMainWindow.DockOptions.AnimatedDocks)
    other.setDockOptions(QMainWindow.DockOptions.GroupedDragging)
    self.assertAnswer(other.isAnimated(), False)
    self.assertAnswer(
        other.dockOptions(), QMainWindow.DockOptions.GroupedDragging)

  def test_set_menu_bar(self) -> None:
    """What 'setMenuBar' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setMenuBar(QMenuBar *menubar)
    menubar = QMenuBar()
    one.setMenuBar(menubar)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    menubar2 = QMenuBar()
    other.setMenuBar(menubar2)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)

  def test_set_menu_widget(self) -> None:
    """What 'setMenuWidget' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setMenuWidget(QWidget *menubar)
    menubar = QWidget()
    one.setMenuWidget(menubar)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    menubar2 = QWidget()
    other.setMenuWidget(menubar2)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)

  def test_set_status_bar(self) -> None:
    """What 'setStatusBar' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setStatusBar(QStatusBar *statusbar)
    statusbar = QStatusBar()
    one.setStatusBar(statusbar)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    statusbar2 = QStatusBar()
    other.setStatusBar(statusbar2)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)

  def test_set_central_widget(self) -> None:
    """What 'setCentralWidget' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setCentralWidget(QWidget *widget)
    widget = QWidget()
    one.setCentralWidget(widget)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    widget2 = QWidget()
    other.setCentralWidget(widget2)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)

  def test_set_corner(self) -> None:
    """What 'setCorner' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setCorner(Qt::Corner corner, Qt::DockWidgetArea
    #      area)
    one.setCorner(
        Qt.Corner.TopRightCorner, Qt.DockWidgetArea.LeftDockWidgetArea)
    other.setCorner(
        Qt.Corner.BottomRightCorner, Qt.DockWidgetArea.DockWidgetArea_Mask)

  def test_set_animated(self) -> None:
    """What 'setAnimated' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setAnimated(bool enabled)
    one.setAnimated(True)
    other.setAnimated(False)
    self.assertAnswer(other.isAnimated(), False)
    self.assertAnswer(
        other.dockOptions(), QMainWindow.DockOptions.AllowTabbedDocks)

  def test_set_dock_nesting_enabled(self) -> None:
    """What 'setDockNestingEnabled' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setDockNestingEnabled(bool enabled)
    one.setDockNestingEnabled(True)
    self.assertAnswer(one.isDockNestingEnabled(), True)
    self.assertAnswer(
        one.dockOptions(),
        QMainWindow.DockOptions.AnimatedDocks |
        QMainWindow.DockOptions.AllowNestedDocks |
        QMainWindow.DockOptions.AllowTabbedDocks)
    other.setDockNestingEnabled(False)

  def test_set_unified_title_and_tool_bar_on_mac(self) -> None:
    """What 'setUnifiedTitleAndToolBarOnMac' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::setUnifiedTitleAndToolBarOnMac(bool set)
    one.setUnifiedTitleAndToolBarOnMac(True)
    other.setUnifiedTitleAndToolBarOnMac(False)

  def test_made(self) -> None:
    """What a new QMainWindow answers."""
    #  QMainWindow::QMainWindow(QWidget *parent, Qt::WindowFlags flags)
    parent = QWidget()
    made = QMainWindow(parent, Qt.WindowFlags.Window)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent2 = QWidget()
    made = QMainWindow(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    made = QMainWindow()
    parent3 = QWidget()
    made = QMainWindow(parent3)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))

  def test_take_central_widget(self) -> None:
    """What 'takeCentralWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QMainWindow::takeCentralWidget()
    self.assertIsNone(one.takeCentralWidget())
    self.assertIsNone(other.takeCentralWidget())

  def test_add_tool_bar_break(self) -> None:
    """What 'addToolBarBreak' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::addToolBarBreak(Qt::ToolBarArea area)
    one.addToolBarBreak(Qt.ToolBarArea.LeftToolBarArea)
    other.addToolBarBreak(Qt.ToolBarArea.ToolBarArea_Mask)
    one.addToolBarBreak()

  def test_insert_tool_bar_break(self) -> None:
    """What 'insertToolBarBreak' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::insertToolBarBreak(QToolBar *before)
    before = QToolBar()
    one.insertToolBarBreak(before)
    before2 = QToolBar()
    other.insertToolBarBreak(before2)

  def test_add_tool_bar(self) -> None:
    """What 'addToolBar' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::addToolBar(Qt::ToolBarArea area, QToolBar *toolbar)
    toolbar = QToolBar()
    one.addToolBar(Qt.ToolBarArea.LeftToolBarArea, toolbar)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    toolbar2 = QToolBar()
    other.addToolBar(Qt.ToolBarArea.ToolBarArea_Mask, toolbar2)
    #  void QMainWindow::addToolBar(QToolBar *toolbar)
    toolbar3 = QToolBar()
    one.addToolBar(toolbar3)
    self.assertEqual(len(one.children()), 3)
    toolbar4 = QToolBar()
    other.addToolBar(toolbar4)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)
    #  QToolBar *QMainWindow::addToolBar(const QString &title)
    self.assertIs(type(one.addToolBar('Hello World')), QToolBar)
    self.assertEqual(len(one.children()), 4)
    self.assertIs(type(other.addToolBar('abcdefgh')), QToolBar)
    self.assertEqual(len(other.children()), 3)

  def test_insert_tool_bar(self) -> None:
    """What 'insertToolBar' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::insertToolBar(QToolBar *before, QToolBar *toolbar)
    before = QToolBar()
    toolbar = QToolBar()
    one.insertToolBar(before, toolbar)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    before2 = QToolBar()
    toolbar2 = QToolBar()
    other.insertToolBar(before2, toolbar2)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)

  def test_remove_tool_bar(self) -> None:
    """What 'removeToolBar' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::removeToolBar(QToolBar *toolbar)
    toolbar = QToolBar()
    one.removeToolBar(toolbar)
    toolbar2 = QToolBar()
    other.removeToolBar(toolbar2)

  def test_remove_tool_bar_break(self) -> None:
    """What 'removeToolBarBreak' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::removeToolBarBreak(QToolBar *before)
    before = QToolBar()
    one.removeToolBarBreak(before)
    before2 = QToolBar()
    other.removeToolBarBreak(before2)

  def test_add_dock_widget(self) -> None:
    """What 'addDockWidget' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::addDockWidget(Qt::DockWidgetArea area, QDockWidget
    #      *dockwidget)
    dockwidget = QDockWidget()
    one.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, dockwidget)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    dockwidget2 = QDockWidget()
    other.addDockWidget(Qt.DockWidgetArea.DockWidgetArea_Mask, dockwidget2)
    #  void QMainWindow::addDockWidget(Qt::DockWidgetArea area, QDockWidget
    #      *dockwidget, Qt::Orientation orientation)
    dockwidget3 = QDockWidget()
    one.addDockWidget(
        Qt.DockWidgetArea.LeftDockWidgetArea,
        dockwidget3,
        Qt.Orientation.Horizontal)
    self.assertEqual(len(one.children()), 3)
    dockwidget4 = QDockWidget()
    other.addDockWidget(
        Qt.DockWidgetArea.DockWidgetArea_Mask,
        dockwidget4,
        Qt.Orientation.Vertical)

  def test_split_dock_widget(self) -> None:
    """What 'splitDockWidget' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::splitDockWidget(QDockWidget *after, QDockWidget
    #      *dockwidget, Qt::Orientation orientation)
    after = QDockWidget()
    dockwidget = QDockWidget()
    one.splitDockWidget(after, dockwidget, Qt.Orientation.Horizontal)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    after2 = QDockWidget()
    dockwidget2 = QDockWidget()
    other.splitDockWidget(after2, dockwidget2, Qt.Orientation.Vertical)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)

  def test_tabify_dock_widget(self) -> None:
    """What 'tabifyDockWidget' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::tabifyDockWidget(QDockWidget *first, QDockWidget
    #      *second)
    first = QDockWidget()
    second = QDockWidget()
    one.tabifyDockWidget(first, second)
    first2 = QDockWidget()
    second2 = QDockWidget()
    other.tabifyDockWidget(first2, second2)

  def test_remove_dock_widget(self) -> None:
    """What 'removeDockWidget' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::removeDockWidget(QDockWidget *dockwidget)
    dockwidget = QDockWidget()
    one.removeDockWidget(dockwidget)
    dockwidget2 = QDockWidget()
    other.removeDockWidget(dockwidget2)

  def test_restore_dock_widget(self) -> None:
    """What 'restoreDockWidget' answers."""
    one, other = self.one, self.other
    #  bool QMainWindow::restoreDockWidget(QDockWidget *dockwidget)
    dockwidget = QDockWidget()
    self.assertAnswer(one.restoreDockWidget(dockwidget), False)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    dockwidget2 = QDockWidget()
    self.assertAnswer(other.restoreDockWidget(dockwidget2), False)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)
    dockwidget3 = QDockWidget()
    self.assertAnswer(one.restoreDockWidget(dockwidget3), False)
    self.assertEqual(len(one.children()), 3)
    dockwidget4 = QDockWidget()
    self.assertAnswer(other.restoreDockWidget(dockwidget4), False)
    self.assertEqual(len(other.children()), 3)

  def test_resize_docks(self) -> None:
    """What 'resizeDocks' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::resizeDocks(const QList<QDockWidget *> &docks, const
    #      QList<int> &sizes, Qt::Orientation orientation)
    one.resizeDocks(
        QList[QDockWidget]([QDockWidget(), QDockWidget()]),
        QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),
        Qt.Orientation.Horizontal)
    other.resizeDocks(
        QList[QDockWidget]([QDockWidget(), QDockWidget()]),
        QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),
        Qt.Orientation.Vertical)

  def test_restore_state(self) -> None:
    """What 'restoreState' answers."""
    one, other = self.one, self.other
    #  bool QMainWindow::restoreState(const QByteArray &state, int version)
    self.assertAnswer(one.restoreState(QByteArray(b'Hello World'), 2), False)
    self.assertAnswer(other.restoreState(QByteArray(b'abcdefgh'), 3), False)
    self.assertAnswer(one.restoreState(QByteArray(b'x=1; y=2'), 5), False)
    self.assertAnswer(
        other.restoreState(QByteArray(b'Hello World'), 7), False)
    self.assertAnswer(one.restoreState(QByteArray(b'Hello World')), False)

  def test_create_popup_menu(self) -> None:
    """What 'createPopupMenu' answers."""
    one, other = self.one, self.other
    #  QMenu *QMainWindow::createPopupMenu()
    self.assertIsNone(one.createPopupMenu())
    self.assertIsNone(other.createPopupMenu())

  def test_icon_size_changed(self) -> None:
    """What 'iconSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::iconSizeChanged(const QSize &iconSize)
    self.assertEmits(one.iconSizeChanged, (QSize(30, 20),), (QSize(30, 20),))
    self.assertEmits(other.iconSizeChanged, (QSize(7, 45),), (QSize(7, 45),))

  def test_tool_button_style_changed(self) -> None:
    """What 'toolButtonStyleChanged' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::toolButtonStyleChanged(Qt::ToolButtonStyle
    #      toolButtonStyle)
    self.assertEmits(
        one.toolButtonStyleChanged,
        (Qt.ToolButtonStyle.ToolButtonTextOnly,),
        (Qt.ToolButtonStyle.ToolButtonTextOnly,))
    self.assertEmits(
        other.toolButtonStyleChanged,
        (Qt.ToolButtonStyle.ToolButtonFollowStyle,),
        (Qt.ToolButtonStyle.ToolButtonFollowStyle,))

  def test_tabified_dock_widget_activated(self) -> None:
    """What 'tabifiedDockWidgetActivated' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::tabifiedDockWidgetActivated(QDockWidget *dockWidget)
    dockWidget = QDockWidget()
    self.assertEmits(
        one.tabifiedDockWidgetActivated, (dockWidget,), (dockWidget,))
    dockWidget2 = QDockWidget()
    self.assertEmits(
        other.tabifiedDockWidgetActivated, (dockWidget2,), (dockWidget2,))

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QMainWindow::contextMenuEvent(QContextMenuEvent *event)
    event = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(event)
    event = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QMainWindow::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

class TestQMainWindowOfQt(TestQMainWindow):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
