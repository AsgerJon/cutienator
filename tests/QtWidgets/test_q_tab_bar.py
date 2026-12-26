"""
TestQTabBar asks each function of QTabBar what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QTimerEvent, QVariant, Qt
from cutienator.QtGui import QColor, QHideEvent, QIcon, QKeyEvent
from cutienator.QtGui import QMouseEvent, QPaintEvent, QResizeEvent
from cutienator.QtGui import QShowEvent, QWheelEvent
from cutienator.QtWidgets import QApplication, QStyleOptionTab, QTabBar
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQTabBar(CharonTest):
  """The functions of QTabBar."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTabBar()
    self.other = QTabBar()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTabBar::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTabBar.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTabBar.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTabBar.tr('Hello World'), 'Hello World')
    self.assertAnswer(QTabBar.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTabBar::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  Shape QTabBar::shape() const
    self.assertAnswer(one.shape(), QTabBar.Shape.RoundedNorth)
    self.assertAnswer(other.shape(), QTabBar.Shape.RoundedNorth)

  def test_is_tab_enabled(self) -> None:
    """What 'isTabEnabled' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::isTabEnabled(int index) const
    self.assertAnswer(one.isTabEnabled(2), False)
    self.assertAnswer(other.isTabEnabled(3), False)
    self.assertAnswer(one.isTabEnabled(5), False)
    self.assertAnswer(other.isTabEnabled(7), False)

  def test_is_tab_visible(self) -> None:
    """What 'isTabVisible' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::isTabVisible(int index) const
    self.assertAnswer(one.isTabVisible(2), False)
    self.assertAnswer(other.isTabVisible(3), False)
    self.assertAnswer(one.isTabVisible(5), False)
    self.assertAnswer(other.isTabVisible(7), False)

  def test_tab_text(self) -> None:
    """What 'tabText' answers."""
    one, other = self.one, self.other
    #  QString QTabBar::tabText(int index) const
    self.assertAnswer(one.tabText(2), '')
    self.assertAnswer(other.tabText(3), '')

  def test_tab_text_color(self) -> None:
    """What 'tabTextColor' answers."""
    one, other = self.one, self.other
    #  QColor QTabBar::tabTextColor(int index) const
    self.assertAnswer(one.tabTextColor(2), QColor())
    self.assertAnswer(other.tabTextColor(3), QColor())

  def test_tab_icon(self) -> None:
    """What 'tabIcon' answers."""
    one, other = self.one, self.other
    #  QIcon QTabBar::tabIcon(int index) const
    given = one.tabIcon(2)
    self.assertIs(type(given), QIcon)
    given = other.tabIcon(3)
    self.assertIs(type(given), QIcon)

  def test_elide_mode(self) -> None:
    """What 'elideMode' answers."""
    one, other = self.one, self.other
    #  Qt::TextElideMode QTabBar::elideMode() const
    self.assertAnswer(one.elideMode(), Qt.TextElideMode.ElideNone)
    self.assertAnswer(other.elideMode(), Qt.TextElideMode.ElideNone)

  def test_tab_tool_tip(self) -> None:
    """What 'tabToolTip' answers."""
    one, other = self.one, self.other
    #  QString QTabBar::tabToolTip(int index) const
    self.assertAnswer(one.tabToolTip(2), '')
    self.assertAnswer(other.tabToolTip(3), '')

  def test_tab_whats_this(self) -> None:
    """What 'tabWhatsThis' answers."""
    one, other = self.one, self.other
    #  QString QTabBar::tabWhatsThis(int index) const
    self.assertAnswer(one.tabWhatsThis(2), '')
    self.assertAnswer(other.tabWhatsThis(3), '')

  def test_tab_data(self) -> None:
    """What 'tabData' answers."""
    one, other = self.one, self.other
    #  QVariant QTabBar::tabData(int index) const
    self.assertAnswer(one.tabData(2), QVariant())
    self.assertAnswer(other.tabData(3), QVariant())

  def test_tab_rect(self) -> None:
    """What 'tabRect' answers."""
    one, other = self.one, self.other
    #  QRect QTabBar::tabRect(int index) const
    self.assertAnswer(one.tabRect(2), QRect(0, 0, 0, 0))
    self.assertAnswer(other.tabRect(3), QRect(0, 0, 0, 0))

  def test_tab_at(self) -> None:
    """What 'tabAt' answers."""
    one, other = self.one, self.other
    #  int QTabBar::tabAt(const QPoint &pos) const
    self.assertAnswer(one.tabAt(QPoint(3, -4)), -1)
    self.assertAnswer(other.tabAt(QPoint(-7, 5)), -1)

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  int QTabBar::currentIndex() const
    self.assertAnswer(one.currentIndex(), -1)
    self.assertAnswer(other.currentIndex(), -1)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QTabBar::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QTabBar::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(0, 0))
    self.assertAnswer(other.sizeHint(), QSize(0, 0))

  def test_draw_base(self) -> None:
    """What 'drawBase' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::drawBase() const
    self.assertAnswer(one.drawBase(), True)
    self.assertAnswer(other.drawBase(), True)

  def test_icon_size(self) -> None:
    """What 'iconSize' answers."""
    one, other = self.one, self.other
    #  QSize QTabBar::iconSize() const
    self.assertAnswer(one.iconSize(), QSize(16, 16))
    self.assertAnswer(other.iconSize(), QSize(16, 16))

  def test_uses_scroll_buttons(self) -> None:
    """What 'usesScrollButtons' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::usesScrollButtons() const
    self.assertAnswer(one.usesScrollButtons(), True)
    self.assertAnswer(other.usesScrollButtons(), True)

  def test_tabs_closable(self) -> None:
    """What 'tabsClosable' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::tabsClosable() const
    self.assertAnswer(one.tabsClosable(), False)
    self.assertAnswer(other.tabsClosable(), False)

  def test_tab_button(self) -> None:
    """What 'tabButton' answers."""
    one, other = self.one, self.other
    #  QWidget *QTabBar::tabButton(int index, ButtonPosition position) const
    self.assertIsNone(one.tabButton(2, QTabBar.ButtonPosition.RightSide))
    self.assertIsNone(other.tabButton(3, QTabBar.ButtonPosition.RightSide))

  def test_selection_behavior_on_remove(self) -> None:
    """What 'selectionBehaviorOnRemove' answers."""
    one, other = self.one, self.other
    #  SelectionBehavior QTabBar::selectionBehaviorOnRemove() const
    self.assertAnswer(
        one.selectionBehaviorOnRemove(),
        QTabBar.SelectionBehavior.SelectRightTab)
    self.assertAnswer(
        other.selectionBehaviorOnRemove(),
        QTabBar.SelectionBehavior.SelectRightTab)

  def test_expanding(self) -> None:
    """What 'expanding' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::expanding() const
    self.assertAnswer(one.expanding(), True)
    self.assertAnswer(other.expanding(), True)

  def test_is_movable(self) -> None:
    """What 'isMovable' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::isMovable() const
    self.assertAnswer(one.isMovable(), False)
    self.assertAnswer(other.isMovable(), False)

  def test_document_mode(self) -> None:
    """What 'documentMode' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::documentMode() const
    self.assertAnswer(one.documentMode(), False)
    self.assertAnswer(other.documentMode(), False)

  def test_auto_hide(self) -> None:
    """What 'autoHide' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::autoHide() const
    self.assertAnswer(one.autoHide(), False)
    self.assertAnswer(other.autoHide(), False)

  def test_change_current_on_drag(self) -> None:
    """What 'changeCurrentOnDrag' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::changeCurrentOnDrag() const
    self.assertAnswer(one.changeCurrentOnDrag(), False)
    self.assertAnswer(other.changeCurrentOnDrag(), False)

  def test_accessible_tab_name(self) -> None:
    """What 'accessibleTabName' answers."""
    one, other = self.one, self.other
    #  QString QTabBar::accessibleTabName(int index) const
    self.assertAnswer(one.accessibleTabName(2), '')
    self.assertAnswer(other.accessibleTabName(3), '')

  def test_tab_size_hint(self) -> None:
    """What 'tabSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QTabBar::tabSizeHint(int index) const
    self.assertAnswer(one.tabSizeHint(2), QSize(-1, -1))
    self.assertAnswer(other.tabSizeHint(3), QSize(-1, -1))

  def test_set_shape(self) -> None:
    """What 'setShape' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setShape(Shape shape)
    one.setShape(QTabBar.Shape.RoundedSouth)
    self.assertAnswer(one.shape(), QTabBar.Shape.RoundedSouth)
    other.setShape(QTabBar.Shape.TriangularEast)
    self.assertAnswer(other.shape(), QTabBar.Shape.TriangularEast)

  def test_set_tab_enabled(self) -> None:
    """What 'setTabEnabled' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setTabEnabled(int index, bool enabled)
    one.setTabEnabled(2, True)
    other.setTabEnabled(3, False)

  def test_set_tab_visible(self) -> None:
    """What 'setTabVisible' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setTabVisible(int index, bool visible)
    one.setTabVisible(2, True)
    other.setTabVisible(3, False)

  def test_set_tab_text(self) -> None:
    """What 'setTabText' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setTabText(int index, const QString &text)
    one.setTabText(2, 'Hello World')
    other.setTabText(3, 'abcdefgh')

  def test_set_tab_text_color(self) -> None:
    """What 'setTabTextColor' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setTabTextColor(int index, const QColor &color)
    one.setTabTextColor(2, QColor(12, 34, 56))
    other.setTabTextColor(3, QColor(200, 100, 50, 128))

  def test_set_tab_icon(self) -> None:
    """What 'setTabIcon' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setTabIcon(int index, const QIcon &icon)
    one.setTabIcon(2, QIcon())
    other.setTabIcon(3, QIcon())

  def test_set_elide_mode(self) -> None:
    """What 'setElideMode' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setElideMode(Qt::TextElideMode mode)
    one.setElideMode(Qt.TextElideMode.ElideRight)
    self.assertAnswer(one.elideMode(), Qt.TextElideMode.ElideRight)
    other.setElideMode(Qt.TextElideMode.ElideNone)

  def test_set_tab_tool_tip(self) -> None:
    """What 'setTabToolTip' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setTabToolTip(int index, const QString &tip)
    one.setTabToolTip(2, 'Hello World')
    other.setTabToolTip(3, 'abcdefgh')

  def test_set_tab_whats_this(self) -> None:
    """What 'setTabWhatsThis' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setTabWhatsThis(int index, const QString &text)
    one.setTabWhatsThis(2, 'Hello World')
    other.setTabWhatsThis(3, 'abcdefgh')

  def test_set_tab_data(self) -> None:
    """What 'setTabData' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setTabData(int index, const QVariant &data)
    one.setTabData(2, QVariant(5))
    other.setTabData(3, QVariant('12'))

  def test_set_draw_base(self) -> None:
    """What 'setDrawBase' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setDrawBase(bool drawTheBase)
    one.setDrawBase(True)
    other.setDrawBase(False)
    self.assertAnswer(other.drawBase(), False)

  def test_set_icon_size(self) -> None:
    """What 'setIconSize' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setIconSize(const QSize &size)
    one.setIconSize(QSize(30, 20))
    self.assertAnswer(one.iconSize(), QSize(30, 20))
    other.setIconSize(QSize(7, 45))
    self.assertAnswer(other.iconSize(), QSize(7, 45))

  def test_set_uses_scroll_buttons(self) -> None:
    """What 'setUsesScrollButtons' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setUsesScrollButtons(bool useButtons)
    one.setUsesScrollButtons(True)
    other.setUsesScrollButtons(False)
    self.assertAnswer(other.minimumSizeHint(), QSize(0, 0))
    self.assertAnswer(other.usesScrollButtons(), False)

  def test_set_tabs_closable(self) -> None:
    """What 'setTabsClosable' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setTabsClosable(bool closable)
    one.setTabsClosable(True)
    self.assertAnswer(one.tabsClosable(), True)
    other.setTabsClosable(False)

  def test_set_tab_button(self) -> None:
    """What 'setTabButton' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setTabButton(int index, ButtonPosition position, QWidget
    #      *widget)
    widget = QWidget()
    one.setTabButton(2, QTabBar.ButtonPosition.RightSide, widget)
    widget2 = QWidget()
    other.setTabButton(3, QTabBar.ButtonPosition.RightSide, widget2)

  def test_set_selection_behavior_on_remove(self) -> None:
    """What 'setSelectionBehaviorOnRemove' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setSelectionBehaviorOnRemove(SelectionBehavior behavior)
    one.setSelectionBehaviorOnRemove(
        QTabBar.SelectionBehavior.SelectRightTab)
    other.setSelectionBehaviorOnRemove(
        QTabBar.SelectionBehavior.SelectPreviousTab)
    self.assertAnswer(
        other.selectionBehaviorOnRemove(),
        QTabBar.SelectionBehavior.SelectPreviousTab)

  def test_set_expanding(self) -> None:
    """What 'setExpanding' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setExpanding(bool enabled)
    one.setExpanding(True)
    other.setExpanding(False)
    self.assertAnswer(other.expanding(), False)

  def test_set_movable(self) -> None:
    """What 'setMovable' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setMovable(bool movable)
    one.setMovable(True)
    self.assertAnswer(one.isMovable(), True)
    other.setMovable(False)

  def test_set_document_mode(self) -> None:
    """What 'setDocumentMode' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setDocumentMode(bool set)
    one.setDocumentMode(True)
    self.assertAnswer(one.documentMode(), True)
    other.setDocumentMode(False)

  def test_set_auto_hide(self) -> None:
    """What 'setAutoHide' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setAutoHide(bool hide)
    one.setAutoHide(True)
    self.assertAnswer(one.autoHide(), True)
    other.setAutoHide(False)

  def test_set_change_current_on_drag(self) -> None:
    """What 'setChangeCurrentOnDrag' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setChangeCurrentOnDrag(bool change)
    one.setChangeCurrentOnDrag(True)
    self.assertAnswer(one.changeCurrentOnDrag(), True)
    other.setChangeCurrentOnDrag(False)

  def test_set_accessible_tab_name(self) -> None:
    """What 'setAccessibleTabName' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setAccessibleTabName(int index, const QString &name)
    one.setAccessibleTabName(2, 'Hello World')
    other.setAccessibleTabName(3, 'abcdefgh')

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void QTabBar::setCurrentIndex(int index)
    one.setCurrentIndex(2)
    other.setCurrentIndex(3)

  def test_made(self) -> None:
    """What a new QTabBar answers."""
    #  QTabBar::QTabBar(QWidget *parent)
    parent = QWidget()
    made = QTabBar(parent)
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
    made = QTabBar(parent2)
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
    made = QTabBar()

  def test_add_tab(self) -> None:
    """What 'addTab' answers."""
    one, other = self.one, self.other
    #  int QTabBar::addTab(const QString &text)
    self.assertAnswer(one.addTab('Hello World'), 0)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(other.addTab('abcdefgh'), 0)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.count(), 1)
    #  int QTabBar::addTab(const QIcon &icon, const QString &text)
    self.assertAnswer(one.addTab(QIcon(), 'Hello World'), 1)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(other.addTab(QIcon(), 'abcdefgh'), 1)
    self.assertAnswer(other.count(), 2)

  def test_insert_tab(self) -> None:
    """What 'insertTab' answers."""
    one, other = self.one, self.other
    #  int QTabBar::insertTab(int index, const QString &text)
    self.assertAnswer(one.insertTab(2, 'Hello World'), 0)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(other.insertTab(3, 'abcdefgh'), 0)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.count(), 1)
    #  int QTabBar::insertTab(int index, const QIcon &icon, const QString
    #      &text)
    self.assertAnswer(one.insertTab(2, QIcon(), 'Hello World'), 1)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(other.insertTab(3, QIcon(), 'abcdefgh'), 1)
    self.assertAnswer(other.count(), 2)

  def test_remove_tab(self) -> None:
    """What 'removeTab' answers."""
    one, other = self.one, self.other
    #  void QTabBar::removeTab(int index)
    one.removeTab(2)
    other.removeTab(3)

  def test_move_tab(self) -> None:
    """What 'moveTab' answers."""
    one, other = self.one, self.other
    #  void QTabBar::moveTab(int from, int to)
    one.moveTab(2, 3)
    other.moveTab(3, 5)

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QTabBar::currentChanged(int index)
    self.assertEmits(one.currentChanged, (2,), (2,))
    self.assertEmits(other.currentChanged, (3,), (3,))

  def test_tab_close_requested(self) -> None:
    """What 'tabCloseRequested' answers."""
    one, other = self.one, self.other
    #  void QTabBar::tabCloseRequested(int index)
    self.assertEmits(one.tabCloseRequested, (2,), (2,))
    self.assertEmits(other.tabCloseRequested, (3,), (3,))

  def test_tab_moved(self) -> None:
    """What 'tabMoved' answers."""
    one, other = self.one, self.other
    #  void QTabBar::tabMoved(int from, int to)
    self.assertEmits(one.tabMoved, (2, 3), (2, 3))
    self.assertEmits(other.tabMoved, (3, 5), (3, 5))

  def test_tab_bar_clicked(self) -> None:
    """What 'tabBarClicked' answers."""
    one, other = self.one, self.other
    #  void QTabBar::tabBarClicked(int index)
    self.assertEmits(one.tabBarClicked, (2,), (2,))
    self.assertEmits(other.tabBarClicked, (3,), (3,))

  def test_tab_bar_double_clicked(self) -> None:
    """What 'tabBarDoubleClicked' answers."""
    one, other = self.one, self.other
    #  void QTabBar::tabBarDoubleClicked(int index)
    self.assertEmits(one.tabBarDoubleClicked, (2,), (2,))
    self.assertEmits(other.tabBarDoubleClicked, (3,), (3,))

  def test_tab_inserted(self) -> None:
    """What 'tabInserted' answers."""
    one, other = self.one, self.other
    #  void QTabBar::tabInserted(int index)
    one.tabInserted(2)
    other.tabInserted(3)

  def test_tab_removed(self) -> None:
    """What 'tabRemoved' answers."""
    one, other = self.one, self.other
    #  void QTabBar::tabRemoved(int index)
    one.tabRemoved(2)
    other.tabRemoved(3)

  def test_tab_layout_change(self) -> None:
    """What 'tabLayoutChange' answers."""
    one, other = self.one, self.other
    #  void QTabBar::tabLayoutChange()
    one.tabLayoutChange()
    other.tabLayoutChange()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QTabBar::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::resizeEvent(QResizeEvent *a0)
    a0 = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(a0)
    a0 = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(a0)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::showEvent(QShowEvent *a0)
    a0 = QShowEvent()
    one.showEvent(a0)
    a0 = QShowEvent()
    other.showEvent(a0)

  def test_hide_event(self) -> None:
    """What 'hideEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::hideEvent(QHideEvent *a0)
    a0 = QHideEvent()
    one.hideEvent(a0)
    a0 = QHideEvent()
    other.hideEvent(a0)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::mousePressEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(a0)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::mouseMoveEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(a0)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::mouseReleaseEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(a0)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::mouseDoubleClickEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseDoubleClickEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseDoubleClickEvent(a0)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::wheelEvent(QWheelEvent *event)
    event = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(event)
    event = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::keyPressEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(a0)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QTabBar::timerEvent(QTimerEvent *event)
    event = QTimerEvent(3)
    one.timerEvent(event)
    event = QTimerEvent(5)
    other.timerEvent(event)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QTabBar::initStyleOption(QStyleOptionTab *option, int tabIndex)
    #      const
    option = QStyleOptionTab()
    one.initStyleOption(option, 2)
    option = QStyleOptionTab()
    other.initStyleOption(option, 3)

class TestQTabBarOfQt(TestQTabBar):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
