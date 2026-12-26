"""
TestQMenuBar asks each function of QMenuBar what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QTimerEvent, Qt
from cutienator.QtGui import QAction, QActionEvent, QFocusEvent, QIcon
from cutienator.QtGui import QKeyEvent, QMouseEvent, QPaintEvent, QRegion
from cutienator.QtGui import QResizeEvent
from cutienator.QtWidgets import QApplication, QMenu, QMenuBar
from cutienator.QtWidgets import QStyleOptionMenuItem, QWidget

from tests.charon_test import CharonTest


class TestQMenuBar(CharonTest):
  """The functions of QMenuBar."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMenuBar()
    self.other = QMenuBar()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMenuBar::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMenuBar.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMenuBar.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMenuBar.tr('Hello World'), 'Hello World')
    self.assertAnswer(QMenuBar.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMenuBar::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_active_action(self) -> None:
    """What 'activeAction' answers."""
    one, other = self.one, self.other
    #  QAction *QMenuBar::activeAction() const
    self.assertIsNone(one.activeAction())
    self.assertIsNone(other.activeAction())

  def test_is_default_up(self) -> None:
    """What 'isDefaultUp' answers."""
    one, other = self.one, self.other
    #  bool QMenuBar::isDefaultUp() const
    self.assertAnswer(one.isDefaultUp(), False)
    self.assertAnswer(other.isDefaultUp(), False)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QMenuBar::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(0, 0))
    self.assertAnswer(other.sizeHint(), QSize(0, 0))

  def test_minimum_size_hint(self) -> None:
    """What 'minimumSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QMenuBar::minimumSizeHint() const
    self.assertAnswer(one.minimumSizeHint(), QSize(0, 0))
    self.assertAnswer(other.minimumSizeHint(), QSize(0, 0))

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QMenuBar::heightForWidth(int a0) const
    self.assertAnswer(one.heightForWidth(2), 0)
    self.assertAnswer(other.heightForWidth(3), 0)

  def test_action_geometry(self) -> None:
    """What 'actionGeometry' answers."""
    one, other = self.one, self.other
    #  QRect QMenuBar::actionGeometry(QAction *a0) const
    a0 = QAction('Hello World')
    self.assertAnswer(one.actionGeometry(a0), QRect(0, 0, 0, 0))
    a02 = QAction('abcdefgh')
    self.assertAnswer(other.actionGeometry(a02), QRect(0, 0, 0, 0))

  def test_action_at(self) -> None:
    """What 'actionAt' answers."""
    one, other = self.one, self.other
    #  QAction *QMenuBar::actionAt(const QPoint &a0) const
    self.assertIsNone(one.actionAt(QPoint(3, -4)))
    self.assertIsNone(other.actionAt(QPoint(-7, 5)))

  def test_corner_widget(self) -> None:
    """What 'cornerWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QMenuBar::cornerWidget(Qt::Corner corner) const
    self.assertIsNone(one.cornerWidget(Qt.Corner.TopRightCorner))
    self.assertIsNone(other.cornerWidget(Qt.Corner.BottomRightCorner))
    self.assertIsNone(one.cornerWidget())

  def test_is_native_menu_bar(self) -> None:
    """What 'isNativeMenuBar' answers."""
    one, other = self.one, self.other
    #  bool QMenuBar::isNativeMenuBar() const
    self.assertAnswer(one.isNativeMenuBar(), False)
    self.assertAnswer(other.isNativeMenuBar(), False)

  def test_platform_menu_bar(self) -> None:
    """What 'platformMenuBar' answers."""
    one, other = self.one, self.other
    #  QPlatformMenuBar *QMenuBar::platformMenuBar()
    self.assertIsNone(one.platformMenuBar())
    self.assertIsNone(other.platformMenuBar())

  def test_set_active_action(self) -> None:
    """What 'setActiveAction' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::setActiveAction(QAction *action)
    action = QAction('Hello World')
    one.setActiveAction(action)
    action2 = QAction('abcdefgh')
    other.setActiveAction(action2)

  def test_set_default_up(self) -> None:
    """What 'setDefaultUp' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::setDefaultUp(bool a0)
    one.setDefaultUp(True)
    self.assertAnswer(one.isDefaultUp(), True)
    other.setDefaultUp(False)

  def test_set_corner_widget(self) -> None:
    """What 'setCornerWidget' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::setCornerWidget(QWidget *w, Qt::Corner corner)
    w = QWidget()
    one.setCornerWidget(w, Qt.Corner.TopRightCorner)
    self.assertAnswer(one.sizeHint(), QSize(-1, 0))
    self.assertAnswer(one.minimumSizeHint(), QSize(-1, 0))
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    w2 = QWidget()
    other.setCornerWidget(w2, Qt.Corner.BottomRightCorner)
    w3 = QWidget()
    one.setCornerWidget(w3)
    self.assertEqual(len(one.children()), 3)

  def test_set_native_menu_bar(self) -> None:
    """What 'setNativeMenuBar' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::setNativeMenuBar(bool nativeMenuBar)
    one.setNativeMenuBar(True)
    other.setNativeMenuBar(False)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::setVisible(bool visible)
    one.setVisible(True)
    self.assertAnswer(one.geometry(), QRect(0, 0, 200, 0))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 200, 0))
    self.assertAnswer(one.size(), QSize(200, 0))
    self.assertAnswer(one.width(), 200)
    self.assertAnswer(one.height(), 0)
    self.assertAnswer(one.rect(), QRect(0, 0, 200, 0))
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 200, 0))
    self.assertAnswer(one.heightMM(), 0)
    other.setVisible(False)

  def test_made(self) -> None:
    """What a new QMenuBar answers."""
    #  QMenuBar::QMenuBar(QWidget *parent)
    parent = QWidget()
    made = QMenuBar(parent)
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
    made = QMenuBar(parent2)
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
    made = QMenuBar()

  def test_add_menu(self) -> None:
    """What 'addMenu' answers."""
    one, other = self.one, self.other
    #  QAction *QMenuBar::addMenu(QMenu *menu)
    menu = QMenu()
    self.assertIs(type(one.addMenu(menu)), QAction)
    self.assertEqual(len(one.actions()), 1)
    menu2 = QMenu()
    self.assertIs(type(other.addMenu(menu2)), QAction)
    self.assertEqual(len(other.actions()), 1)
    #  QMenu *QMenuBar::addMenu(const QString &title)
    self.assertIs(type(one.addMenu('Hello World')), QMenu)
    self.assertEqual(len(one.actions()), 2)
    self.assertEqual(len(one.children()), 2)
    self.assertIs(type(other.addMenu('abcdefgh')), QMenu)
    self.assertEqual(len(other.actions()), 2)
    self.assertEqual(len(other.children()), 2)
    #  QMenu *QMenuBar::addMenu(const QIcon &icon, const QString &title)
    self.assertIs(type(one.addMenu(QIcon(), 'Hello World')), QMenu)
    self.assertEqual(len(one.actions()), 3)
    self.assertEqual(len(one.children()), 3)
    self.assertIs(type(other.addMenu(QIcon(), 'abcdefgh')), QMenu)
    self.assertEqual(len(other.actions()), 3)
    self.assertEqual(len(other.children()), 3)

  def test_add_separator(self) -> None:
    """What 'addSeparator' answers."""
    one, other = self.one, self.other
    #  QAction *QMenuBar::addSeparator()
    self.assertIs(type(one.addSeparator()), QAction)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 2)
    self.assertIs(type(other.addSeparator()), QAction)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 2)

  def test_insert_separator(self) -> None:
    """What 'insertSeparator' answers."""
    one, other = self.one, self.other
    #  QAction *QMenuBar::insertSeparator(QAction *before)
    before = QAction('Hello World')
    self.assertIs(type(one.insertSeparator(before)), QAction)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 2)
    before2 = QAction('abcdefgh')
    self.assertIs(type(other.insertSeparator(before2)), QAction)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 2)

  def test_insert_menu(self) -> None:
    """What 'insertMenu' answers."""
    one, other = self.one, self.other
    #  QAction *QMenuBar::insertMenu(QAction *before, QMenu *menu)
    before = QAction('Hello World')
    menu = QMenu()
    self.assertIs(type(one.insertMenu(before, menu)), QAction)
    self.assertEqual(len(one.actions()), 1)
    before2 = QAction('abcdefgh')
    menu2 = QMenu()
    self.assertIs(type(other.insertMenu(before2, menu2)), QAction)
    self.assertEqual(len(other.actions()), 1)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::clear()
    one.clear()
    other.clear()

  def test_triggered(self) -> None:
    """What 'triggered' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::triggered(QAction *action)
    action = QAction('Hello World')
    self.assertEmits(one.triggered, (action,), (action,))
    action2 = QAction('abcdefgh')
    self.assertEmits(other.triggered, (action2,), (action2,))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::hovered(QAction *action)
    action = QAction('Hello World')
    self.assertEmits(one.hovered, (action,), (action,))
    action2 = QAction('abcdefgh')
    self.assertEmits(other.hovered, (action2,), (action2,))

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::keyPressEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(a0)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::mouseReleaseEvent(QMouseEvent *a0)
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

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::mousePressEvent(QMouseEvent *a0)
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
    #  void QMenuBar::mouseMoveEvent(QMouseEvent *a0)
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

  def test_leave_event(self) -> None:
    """What 'leaveEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::leaveEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.leaveEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.leaveEvent(a0)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::resizeEvent(QResizeEvent *a0)
    a0 = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(a0)
    a0 = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(a0)

  def test_action_event(self) -> None:
    """What 'actionEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::actionEvent(QActionEvent *a0)
    a0 = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    one.actionEvent(a0)
    a0 = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    other.actionEvent(a0)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::focusOutEvent(QFocusEvent *a0)
    a0 = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(a0)
    a0 = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(a0)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::focusInEvent(QFocusEvent *a0)
    a0 = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(a0)
    a0 = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(a0)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QMenuBar::timerEvent(QTimerEvent *a0)
    a0 = QTimerEvent(3)
    one.timerEvent(a0)
    a0 = QTimerEvent(5)
    other.timerEvent(a0)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QMenuBar::eventFilter(QObject *a0, QEvent *a1)
    a0 = QObject()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(a0, a1), False)
    a02 = QObject()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(a02, a1), False)
    a03 = QObject()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(a03, a1), False)
    a04 = QObject()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(a04, a1), False)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QMenuBar::event(QEvent *a0)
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
    #  void QMenuBar::initStyleOption(QStyleOptionMenuItem *option, const
    #      QAction *action) const
    option = QStyleOptionMenuItem()
    action = QAction('Hello World')
    one.initStyleOption(option, action)
    option = QStyleOptionMenuItem()
    action2 = QAction('abcdefgh')
    other.initStyleOption(option, action2)

class TestQMenuBarOfQt(TestQMenuBar):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
