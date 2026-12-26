"""
TestQTabWidget asks each function of QTabWidget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtGui import QIcon, QKeyEvent, QPaintEvent, QRegion
from cutienator.QtGui import QResizeEvent, QShowEvent
from cutienator.QtWidgets import QApplication, QStyleOptionTabWidgetFrame
from cutienator.QtWidgets import QTabBar, QTabWidget, QWidget

from tests.charon_test import CharonTest


class TestQTabWidget(CharonTest):
  """The functions of QTabWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTabWidget()
    self.other = QTabWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTabWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTabWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTabWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTabWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTabWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTabWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_tab_enabled(self) -> None:
    """What 'isTabEnabled' answers."""
    one, other = self.one, self.other
    #  bool QTabWidget::isTabEnabled(int index) const
    self.assertAnswer(one.isTabEnabled(2), False)
    self.assertAnswer(other.isTabEnabled(3), False)
    self.assertAnswer(one.isTabEnabled(5), False)
    self.assertAnswer(other.isTabEnabled(7), False)

  def test_is_tab_visible(self) -> None:
    """What 'isTabVisible' answers."""
    one, other = self.one, self.other
    #  bool QTabWidget::isTabVisible(int index) const
    self.assertAnswer(one.isTabVisible(2), False)
    self.assertAnswer(other.isTabVisible(3), False)
    self.assertAnswer(one.isTabVisible(5), False)
    self.assertAnswer(other.isTabVisible(7), False)

  def test_tab_text(self) -> None:
    """What 'tabText' answers."""
    one, other = self.one, self.other
    #  QString QTabWidget::tabText(int index) const
    self.assertAnswer(one.tabText(2), '')
    self.assertAnswer(other.tabText(3), '')

  def test_tab_icon(self) -> None:
    """What 'tabIcon' answers."""
    one, other = self.one, self.other
    #  QIcon QTabWidget::tabIcon(int index) const
    given = one.tabIcon(2)
    self.assertIs(type(given), QIcon)
    given = other.tabIcon(3)
    self.assertIs(type(given), QIcon)

  def test_tab_tool_tip(self) -> None:
    """What 'tabToolTip' answers."""
    one, other = self.one, self.other
    #  QString QTabWidget::tabToolTip(int index) const
    self.assertAnswer(one.tabToolTip(2), '')
    self.assertAnswer(other.tabToolTip(3), '')

  def test_tab_whats_this(self) -> None:
    """What 'tabWhatsThis' answers."""
    one, other = self.one, self.other
    #  QString QTabWidget::tabWhatsThis(int index) const
    self.assertAnswer(one.tabWhatsThis(2), '')
    self.assertAnswer(other.tabWhatsThis(3), '')

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  int QTabWidget::currentIndex() const
    self.assertAnswer(one.currentIndex(), -1)
    self.assertAnswer(other.currentIndex(), -1)

  def test_current_widget(self) -> None:
    """What 'currentWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QTabWidget::currentWidget() const
    self.assertIsNone(one.currentWidget())
    self.assertIsNone(other.currentWidget())

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QTabWidget::widget(int index) const
    self.assertIsNone(one.widget(2))
    self.assertIsNone(other.widget(3))

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  int QTabWidget::indexOf(const QWidget *widget) const
    widget = QWidget()
    self.assertAnswer(one.indexOf(widget), -1)
    widget2 = QWidget()
    self.assertAnswer(other.indexOf(widget2), -1)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QTabWidget::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_tab_position(self) -> None:
    """What 'tabPosition' answers."""
    one, other = self.one, self.other
    #  TabPosition QTabWidget::tabPosition() const
    self.assertAnswer(one.tabPosition(), QTabWidget.TabPosition.North)
    self.assertAnswer(other.tabPosition(), QTabWidget.TabPosition.North)

  def test_tabs_closable(self) -> None:
    """What 'tabsClosable' answers."""
    one, other = self.one, self.other
    #  bool QTabWidget::tabsClosable() const
    self.assertAnswer(one.tabsClosable(), False)
    self.assertAnswer(other.tabsClosable(), False)

  def test_is_movable(self) -> None:
    """What 'isMovable' answers."""
    one, other = self.one, self.other
    #  bool QTabWidget::isMovable() const
    self.assertAnswer(one.isMovable(), False)
    self.assertAnswer(other.isMovable(), False)

  def test_tab_shape(self) -> None:
    """What 'tabShape' answers."""
    one, other = self.one, self.other
    #  TabShape QTabWidget::tabShape() const
    self.assertAnswer(one.tabShape(), QTabWidget.TabShape.Rounded)
    self.assertAnswer(other.tabShape(), QTabWidget.TabShape.Rounded)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QTabWidget::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(4, 3))
    self.assertAnswer(other.sizeHint(), QSize(4, 3))

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QTabWidget::heightForWidth(int width) const
    self.assertAnswer(one.heightForWidth(2), 3)
    self.assertAnswer(other.heightForWidth(3), 3)

  def test_has_height_for_width(self) -> None:
    """What 'hasHeightForWidth' answers."""
    one, other = self.one, self.other
    #  bool QTabWidget::hasHeightForWidth() const
    self.assertAnswer(one.hasHeightForWidth(), False)
    self.assertAnswer(other.hasHeightForWidth(), False)

  def test_corner_widget(self) -> None:
    """What 'cornerWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QTabWidget::cornerWidget(Qt::Corner corner) const
    self.assertIsNone(one.cornerWidget(Qt.Corner.TopRightCorner))
    self.assertIsNone(other.cornerWidget(Qt.Corner.BottomRightCorner))
    self.assertIsNone(one.cornerWidget())

  def test_elide_mode(self) -> None:
    """What 'elideMode' answers."""
    one, other = self.one, self.other
    #  Qt::TextElideMode QTabWidget::elideMode() const
    self.assertAnswer(one.elideMode(), Qt.TextElideMode.ElideNone)
    self.assertAnswer(other.elideMode(), Qt.TextElideMode.ElideNone)

  def test_icon_size(self) -> None:
    """What 'iconSize' answers."""
    one, other = self.one, self.other
    #  QSize QTabWidget::iconSize() const
    self.assertAnswer(one.iconSize(), QSize(16, 16))
    self.assertAnswer(other.iconSize(), QSize(16, 16))

  def test_uses_scroll_buttons(self) -> None:
    """What 'usesScrollButtons' answers."""
    one, other = self.one, self.other
    #  bool QTabWidget::usesScrollButtons() const
    self.assertAnswer(one.usesScrollButtons(), True)
    self.assertAnswer(other.usesScrollButtons(), True)

  def test_document_mode(self) -> None:
    """What 'documentMode' answers."""
    one, other = self.one, self.other
    #  bool QTabWidget::documentMode() const
    self.assertAnswer(one.documentMode(), False)
    self.assertAnswer(other.documentMode(), False)

  def test_tab_bar_auto_hide(self) -> None:
    """What 'tabBarAutoHide' answers."""
    one, other = self.one, self.other
    #  bool QTabWidget::tabBarAutoHide() const
    self.assertAnswer(one.tabBarAutoHide(), False)
    self.assertAnswer(other.tabBarAutoHide(), False)

  def test_tab_bar(self) -> None:
    """What 'tabBar' answers."""
    one, other = self.one, self.other
    #  QTabBar *QTabWidget::tabBar() const
    self.assertIs(type(one.tabBar()), QTabBar)
    self.assertIs(type(other.tabBar()), QTabBar)

  def test_set_tab_enabled(self) -> None:
    """What 'setTabEnabled' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabEnabled(int index, bool enabled)
    one.setTabEnabled(2, True)
    other.setTabEnabled(3, False)

  def test_set_tab_visible(self) -> None:
    """What 'setTabVisible' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabVisible(int index, bool visible)
    one.setTabVisible(2, True)
    other.setTabVisible(3, False)

  def test_set_tab_text(self) -> None:
    """What 'setTabText' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabText(int index, const QString &text)
    one.setTabText(2, 'Hello World')
    other.setTabText(3, 'abcdefgh')

  def test_set_tab_icon(self) -> None:
    """What 'setTabIcon' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabIcon(int index, const QIcon &icon)
    one.setTabIcon(2, QIcon())
    other.setTabIcon(3, QIcon())

  def test_set_tab_tool_tip(self) -> None:
    """What 'setTabToolTip' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabToolTip(int index, const QString &tip)
    one.setTabToolTip(2, 'Hello World')
    other.setTabToolTip(3, 'abcdefgh')

  def test_set_tab_whats_this(self) -> None:
    """What 'setTabWhatsThis' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabWhatsThis(int index, const QString &text)
    one.setTabWhatsThis(2, 'Hello World')
    other.setTabWhatsThis(3, 'abcdefgh')

  def test_set_tab_position(self) -> None:
    """What 'setTabPosition' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabPosition(TabPosition position)
    one.setTabPosition(QTabWidget.TabPosition.South)
    self.assertAnswer(one.tabPosition(), QTabWidget.TabPosition.South)
    other.setTabPosition(QTabWidget.TabPosition.East)
    self.assertAnswer(other.tabPosition(), QTabWidget.TabPosition.East)
    self.assertAnswer(other.sizeHint(), QSize(3, 4))

  def test_set_tabs_closable(self) -> None:
    """What 'setTabsClosable' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabsClosable(bool closeable)
    one.setTabsClosable(True)
    self.assertAnswer(one.tabsClosable(), True)
    other.setTabsClosable(False)

  def test_set_movable(self) -> None:
    """What 'setMovable' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setMovable(bool movable)
    one.setMovable(True)
    self.assertAnswer(one.isMovable(), True)
    other.setMovable(False)

  def test_set_tab_shape(self) -> None:
    """What 'setTabShape' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabShape(TabShape s)
    one.setTabShape(QTabWidget.TabShape.Triangular)
    self.assertAnswer(one.tabShape(), QTabWidget.TabShape.Triangular)
    other.setTabShape(QTabWidget.TabShape.Triangular)
    self.assertAnswer(other.tabShape(), QTabWidget.TabShape.Triangular)

  def test_set_corner_widget(self) -> None:
    """What 'setCornerWidget' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setCornerWidget(QWidget *w, Qt::Corner corner)
    w = QWidget()
    one.setCornerWidget(w, Qt.Corner.TopRightCorner)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 3)
    w2 = QWidget()
    other.setCornerWidget(w2, Qt.Corner.BottomRightCorner)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 3)
    w3 = QWidget()
    one.setCornerWidget(w3)
    self.assertEqual(len(one.children()), 4)

  def test_set_elide_mode(self) -> None:
    """What 'setElideMode' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setElideMode(Qt::TextElideMode mode)
    one.setElideMode(Qt.TextElideMode.ElideRight)
    self.assertAnswer(one.elideMode(), Qt.TextElideMode.ElideRight)
    other.setElideMode(Qt.TextElideMode.ElideNone)

  def test_set_icon_size(self) -> None:
    """What 'setIconSize' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setIconSize(const QSize &size)
    one.setIconSize(QSize(30, 20))
    self.assertAnswer(one.iconSize(), QSize(30, 20))
    other.setIconSize(QSize(7, 45))
    self.assertAnswer(other.iconSize(), QSize(7, 45))

  def test_set_uses_scroll_buttons(self) -> None:
    """What 'setUsesScrollButtons' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setUsesScrollButtons(bool useButtons)
    one.setUsesScrollButtons(True)
    other.setUsesScrollButtons(False)
    self.assertAnswer(other.minimumSizeHint(), QSize(4, 4))
    self.assertAnswer(other.usesScrollButtons(), False)

  def test_set_document_mode(self) -> None:
    """What 'setDocumentMode' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setDocumentMode(bool set)
    one.setDocumentMode(True)
    self.assertAnswer(one.documentMode(), True)
    other.setDocumentMode(False)

  def test_set_tab_bar_auto_hide(self) -> None:
    """What 'setTabBarAutoHide' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabBarAutoHide(bool enabled)
    one.setTabBarAutoHide(True)
    self.assertAnswer(one.sizeHint(), QSize(3, 3))
    self.assertAnswer(one.minimumSizeHint(), QSize(4, 4))
    self.assertAnswer(one.tabBarAutoHide(), True)
    other.setTabBarAutoHide(False)

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setCurrentIndex(int index)
    one.setCurrentIndex(2)
    other.setCurrentIndex(3)

  def test_set_current_widget(self) -> None:
    """What 'setCurrentWidget' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setCurrentWidget(QWidget *widget)
    widget = QWidget()
    one.setCurrentWidget(widget)
    widget2 = QWidget()
    other.setCurrentWidget(widget2)

  def test_set_tab_bar(self) -> None:
    """What 'setTabBar' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::setTabBar(QTabBar *a0)
    a0 = QTabBar()
    one.setTabBar(a0)
    a02 = QTabBar()
    other.setTabBar(a02)

  def test_made(self) -> None:
    """What a new QTabWidget answers."""
    #  QTabWidget::QTabWidget(QWidget *parent)
    parent = QWidget()
    made = QTabWidget(parent)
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
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QTabWidget(parent2)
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
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QTabWidget()

  def test_add_tab(self) -> None:
    """What 'addTab' answers."""
    one, other = self.one, self.other
    #  int QTabWidget::addTab(QWidget *widget, const QString &a1)
    widget = QWidget()
    self.assertAnswer(one.addTab(widget, 'Hello World'), 0)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.count(), 1)
    widget2 = QWidget()
    self.assertAnswer(other.addTab(widget2, 'abcdefgh'), 0)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.count(), 1)
    #  int QTabWidget::addTab(QWidget *widget, const QIcon &icon, const
    #      QString &label)
    widget3 = QWidget()
    self.assertAnswer(one.addTab(widget3, QIcon(), 'Hello World'), 1)
    self.assertAnswer(one.count(), 2)
    widget4 = QWidget()
    self.assertAnswer(other.addTab(widget4, QIcon(), 'abcdefgh'), 1)
    self.assertAnswer(other.count(), 2)

  def test_insert_tab(self) -> None:
    """What 'insertTab' answers."""
    one, other = self.one, self.other
    #  int QTabWidget::insertTab(int index, QWidget *widget, const QString
    #      &a2)
    widget = QWidget()
    self.assertAnswer(one.insertTab(2, widget, 'Hello World'), 0)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.count(), 1)
    widget2 = QWidget()
    self.assertAnswer(other.insertTab(3, widget2, 'abcdefgh'), 0)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.count(), 1)
    #  int QTabWidget::insertTab(int index, QWidget *widget, const QIcon
    #      &icon, const QString &label)
    widget3 = QWidget()
    self.assertAnswer(one.insertTab(2, widget3, QIcon(), 'Hello World'), 1)
    self.assertAnswer(one.count(), 2)
    widget4 = QWidget()
    self.assertAnswer(other.insertTab(3, widget4, QIcon(), 'abcdefgh'), 1)
    self.assertAnswer(other.count(), 2)

  def test_remove_tab(self) -> None:
    """What 'removeTab' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::removeTab(int index)
    one.removeTab(2)
    other.removeTab(3)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::clear()
    one.clear()
    other.clear()

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::currentChanged(int index)
    self.assertEmits(one.currentChanged, (2,), (2,))
    self.assertEmits(other.currentChanged, (3,), (3,))

  def test_tab_close_requested(self) -> None:
    """What 'tabCloseRequested' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::tabCloseRequested(int index)
    self.assertEmits(one.tabCloseRequested, (2,), (2,))
    self.assertEmits(other.tabCloseRequested, (3,), (3,))

  def test_tab_bar_clicked(self) -> None:
    """What 'tabBarClicked' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::tabBarClicked(int index)
    self.assertEmits(one.tabBarClicked, (2,), (2,))
    self.assertEmits(other.tabBarClicked, (3,), (3,))

  def test_tab_bar_double_clicked(self) -> None:
    """What 'tabBarDoubleClicked' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::tabBarDoubleClicked(int index)
    self.assertEmits(one.tabBarDoubleClicked, (2,), (2,))
    self.assertEmits(other.tabBarDoubleClicked, (3,), (3,))

  def test_tab_inserted(self) -> None:
    """What 'tabInserted' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::tabInserted(int index)
    one.tabInserted(2)
    other.tabInserted(3)

  def test_tab_removed(self) -> None:
    """What 'tabRemoved' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::tabRemoved(int index)
    one.tabRemoved(2)
    other.tabRemoved(3)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::showEvent(QShowEvent *a0)
    a0 = QShowEvent()
    one.showEvent(a0)
    a0 = QShowEvent()
    other.showEvent(a0)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::resizeEvent(QResizeEvent *a0)
    a0 = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(a0)
    a0 = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(a0)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::keyPressEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(a0)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QTabWidget::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QTabWidget::initStyleOption(QStyleOptionTabWidgetFrame *option)
    #      const
    option = QStyleOptionTabWidgetFrame()
    one.initStyleOption(option)
    option = QStyleOptionTabWidgetFrame()
    other.initStyleOption(option)

class TestQTabWidgetOfQt(TestQTabWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
