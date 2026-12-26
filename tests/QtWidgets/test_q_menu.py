"""
TestQMenu asks each function of QMenu what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QTimerEvent, Qt
from cutienator.QtGui import QAction, QActionEvent, QEnterEvent, QHideEvent
from cutienator.QtGui import QIcon, QKeyEvent, QKeySequence, QMouseEvent
from cutienator.QtGui import QPaintEvent, QWheelEvent
from cutienator.QtWidgets import QApplication, QMenu, QStyleOptionMenuItem
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQMenu(CharonTest):
  """The functions of QMenu."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMenu()
    self.other = QMenu()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMenu::tr(const char *s, const char *c, int n)
    self.assertAnswer(QMenu.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMenu.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMenu.tr('Hello World'), 'Hello World')
    self.assertAnswer(QMenu.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_menu_in_action(self) -> None:
    """What 'menuInAction' answers."""
    #  QMenu *QMenu::menuInAction(const QAction *action)
    action = QAction('Hello World')
    self.assertIsNone(QMenu.menuInAction(action))
    action2 = QAction('abcdefgh')
    self.assertIsNone(QMenu.menuInAction(action2))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMenu::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QMenu::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_tear_off_enabled(self) -> None:
    """What 'isTearOffEnabled' answers."""
    one, other = self.one, self.other
    #  bool QMenu::isTearOffEnabled() const
    self.assertAnswer(one.isTearOffEnabled(), False)
    self.assertAnswer(other.isTearOffEnabled(), False)

  def test_is_tear_off_menu_visible(self) -> None:
    """What 'isTearOffMenuVisible' answers."""
    one, other = self.one, self.other
    #  bool QMenu::isTearOffMenuVisible() const
    self.assertAnswer(one.isTearOffMenuVisible(), False)
    self.assertAnswer(other.isTearOffMenuVisible(), False)

  def test_default_action(self) -> None:
    """What 'defaultAction' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::defaultAction() const
    self.assertIsNone(one.defaultAction())
    self.assertIsNone(other.defaultAction())

  def test_active_action(self) -> None:
    """What 'activeAction' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::activeAction() const
    self.assertIsNone(one.activeAction())
    self.assertIsNone(other.activeAction())

  def test_action_geometry(self) -> None:
    """What 'actionGeometry' answers."""
    one, other = self.one, self.other
    #  QRect QMenu::actionGeometry(QAction *a0) const
    a0 = QAction('Hello World')
    self.assertAnswer(one.actionGeometry(a0), QRect(0, 0, 0, 0))
    a02 = QAction('abcdefgh')
    self.assertAnswer(other.actionGeometry(a02), QRect(0, 0, 0, 0))

  def test_action_at(self) -> None:
    """What 'actionAt' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::actionAt(const QPoint &a0) const
    self.assertIsNone(one.actionAt(QPoint(3, -4)))
    self.assertIsNone(other.actionAt(QPoint(-7, 5)))

  def test_menu_action(self) -> None:
    """What 'menuAction' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::menuAction() const
    self.assertIs(type(one.menuAction()), QAction)
    self.assertIs(type(other.menuAction()), QAction)

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QMenu::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QIcon QMenu::icon() const
    given = one.icon()
    self.assertIs(type(given), QIcon)
    given = other.icon()
    self.assertIs(type(given), QIcon)

  def test_separators_collapsible(self) -> None:
    """What 'separatorsCollapsible' answers."""
    one, other = self.one, self.other
    #  bool QMenu::separatorsCollapsible() const
    self.assertAnswer(one.separatorsCollapsible(), True)
    self.assertAnswer(other.separatorsCollapsible(), True)

  def test_tool_tips_visible(self) -> None:
    """What 'toolTipsVisible' answers."""
    one, other = self.one, self.other
    #  bool QMenu::toolTipsVisible() const
    self.assertAnswer(one.toolTipsVisible(), False)
    self.assertAnswer(other.toolTipsVisible(), False)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QMenu::columnCount() const
    self.assertAnswer(one.columnCount(), 0)
    self.assertAnswer(other.columnCount(), 0)

  def test_platform_menu(self) -> None:
    """What 'platformMenu' answers."""
    one, other = self.one, self.other
    #  QPlatformMenu *QMenu::platformMenu()
    self.assertIsNone(one.platformMenu())
    self.assertIsNone(other.platformMenu())

  def test_set_tear_off_enabled(self) -> None:
    """What 'setTearOffEnabled' answers."""
    one, other = self.one, self.other
    #  void QMenu::setTearOffEnabled(bool a0)
    one.setTearOffEnabled(True)
    self.assertAnswer(one.isTearOffEnabled(), True)
    other.setTearOffEnabled(False)

  def test_set_default_action(self) -> None:
    """What 'setDefaultAction' answers."""
    one, other = self.one, self.other
    #  void QMenu::setDefaultAction(QAction *a0)
    a0 = QAction('Hello World')
    one.setDefaultAction(a0)
    a02 = QAction('abcdefgh')
    other.setDefaultAction(a02)

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QMenu::setTitle(const QString &title)
    one.setTitle('Hello World')
    self.assertAnswer(one.title(), 'Hello World')
    other.setTitle('abcdefgh')
    self.assertAnswer(other.title(), 'abcdefgh')

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QMenu::setIcon(const QIcon &icon)
    one.setIcon(QIcon())
    other.setIcon(QIcon())

  def test_set_no_replay_for(self) -> None:
    """What 'setNoReplayFor' answers."""
    one, other = self.one, self.other
    #  void QMenu::setNoReplayFor(QWidget *widget)
    widget = QWidget()
    one.setNoReplayFor(widget)
    widget2 = QWidget()
    other.setNoReplayFor(widget2)

  def test_set_separators_collapsible(self) -> None:
    """What 'setSeparatorsCollapsible' answers."""
    one, other = self.one, self.other
    #  void QMenu::setSeparatorsCollapsible(bool collapse)
    one.setSeparatorsCollapsible(True)
    other.setSeparatorsCollapsible(False)
    self.assertAnswer(other.separatorsCollapsible(), False)

  def test_set_tool_tips_visible(self) -> None:
    """What 'setToolTipsVisible' answers."""
    one, other = self.one, self.other
    #  void QMenu::setToolTipsVisible(bool visible)
    one.setToolTipsVisible(True)
    self.assertAnswer(one.toolTipsVisible(), True)
    other.setToolTipsVisible(False)

  def test_made(self) -> None:
    """What a new QMenu answers."""
    #  QMenu::QMenu(QWidget *parent)
    parent = QWidget()
    made = QMenu(parent)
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
    made = QMenu(parent2)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    made = QMenu()
    #  QMenu::QMenu(const QString &title, QWidget *parent)
    parent3 = QWidget()
    made = QMenu('Hello World', parent3)
    self.assertAnswer(made.title(), 'Hello World')
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent4 = QWidget()
    made = QMenu('abcdefgh', parent4)
    self.assertAnswer(made.title(), 'abcdefgh')
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    made = QMenu('Hello World')
    self.assertAnswer(made.title(), 'Hello World')

  def test_add_action(self) -> None:
    """What 'addAction' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::addAction(const QString &text, const QObject
    #      *receiver, const char *member, const QKeySequence &shortcut)
    receiver = QObject()
    self.assertIs(
        type(
            one.addAction(
                'Hello World',
                receiver,
                'Hello World',
                QKeySequence('Ctrl+A'))),
        QAction)
    self.assertAnswer(one.isEmpty(), False)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 2)
    receiver2 = QObject()
    self.assertIs(
        type(
            other.addAction(
                'abcdefgh', receiver2, 'abcdefgh', QKeySequence('Alt+F4'))),
        QAction)
    self.assertAnswer(other.isEmpty(), False)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 2)
    #  QAction *QMenu::addAction(const QIcon &icon, const QString &text,
    #      const QObject *receiver, const char *member, const QKeySequence
    #      &shortcut)
    receiver3 = QObject()
    self.assertIs(
        type(
            one.addAction(
                QIcon(),
                'Hello World',
                receiver3,
                'Hello World',
                QKeySequence('Ctrl+A'))),
        QAction)
    self.assertEqual(len(one.actions()), 2)
    self.assertEqual(len(one.children()), 3)
    receiver4 = QObject()
    self.assertIs(
        type(
            other.addAction(
                QIcon(),
                'abcdefgh',
                receiver4,
                'abcdefgh',
                QKeySequence('Alt+F4'))),
        QAction)
    self.assertEqual(len(other.actions()), 2)
    self.assertEqual(len(other.children()), 3)

  def test_add_menu(self) -> None:
    """What 'addMenu' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::addMenu(QMenu *menu)
    menu = QMenu()
    self.assertIs(type(one.addMenu(menu)), QAction)
    self.assertAnswer(one.isEmpty(), False)
    self.assertEqual(len(one.actions()), 1)
    menu2 = QMenu()
    self.assertIs(type(other.addMenu(menu2)), QAction)
    self.assertAnswer(other.isEmpty(), False)
    self.assertEqual(len(other.actions()), 1)
    #  QMenu *QMenu::addMenu(const QString &title)
    self.assertIs(type(one.addMenu('Hello World')), QMenu)
    self.assertEqual(len(one.actions()), 2)
    self.assertEqual(len(one.children()), 2)
    self.assertIs(type(other.addMenu('abcdefgh')), QMenu)
    self.assertEqual(len(other.actions()), 2)
    self.assertEqual(len(other.children()), 2)
    #  QMenu *QMenu::addMenu(const QIcon &icon, const QString &title)
    self.assertIs(type(one.addMenu(QIcon(), 'Hello World')), QMenu)
    self.assertEqual(len(one.actions()), 3)
    self.assertEqual(len(one.children()), 3)
    self.assertIs(type(other.addMenu(QIcon(), 'abcdefgh')), QMenu)
    self.assertEqual(len(other.actions()), 3)
    self.assertEqual(len(other.children()), 3)

  def test_add_separator(self) -> None:
    """What 'addSeparator' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::addSeparator()
    self.assertIs(type(one.addSeparator()), QAction)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 2)
    self.assertIs(type(other.addSeparator()), QAction)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 2)

  def test_add_section(self) -> None:
    """What 'addSection' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::addSection(const QString &text)
    self.assertIs(type(one.addSection('Hello World')), QAction)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 2)
    self.assertIs(type(other.addSection('abcdefgh')), QAction)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 2)
    #  QAction *QMenu::addSection(const QIcon &icon, const QString &text)
    self.assertIs(type(one.addSection(QIcon(), 'Hello World')), QAction)
    self.assertEqual(len(one.actions()), 2)
    self.assertEqual(len(one.children()), 3)
    self.assertIs(type(other.addSection(QIcon(), 'abcdefgh')), QAction)
    self.assertEqual(len(other.actions()), 2)
    self.assertEqual(len(other.children()), 3)

  def test_insert_menu(self) -> None:
    """What 'insertMenu' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::insertMenu(QAction *before, QMenu *menu)
    before = QAction('Hello World')
    menu = QMenu()
    self.assertIs(type(one.insertMenu(before, menu)), QAction)
    self.assertAnswer(one.isEmpty(), False)
    self.assertEqual(len(one.actions()), 1)
    before2 = QAction('abcdefgh')
    menu2 = QMenu()
    self.assertIs(type(other.insertMenu(before2, menu2)), QAction)
    self.assertAnswer(other.isEmpty(), False)
    self.assertEqual(len(other.actions()), 1)

  def test_insert_separator(self) -> None:
    """What 'insertSeparator' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::insertSeparator(QAction *before)
    before = QAction('Hello World')
    self.assertIs(type(one.insertSeparator(before)), QAction)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 2)
    before2 = QAction('abcdefgh')
    self.assertIs(type(other.insertSeparator(before2)), QAction)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 2)

  def test_insert_section(self) -> None:
    """What 'insertSection' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::insertSection(QAction *before, const QString &text)
    before = QAction('Hello World')
    self.assertIs(type(one.insertSection(before, 'Hello World')), QAction)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 2)
    before2 = QAction('abcdefgh')
    self.assertIs(type(other.insertSection(before2, 'abcdefgh')), QAction)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 2)
    #  QAction *QMenu::insertSection(QAction *before, const QIcon &icon,
    #      const QString &text)
    before3 = QAction('Hello World')
    self.assertIs(
        type(one.insertSection(before3, QIcon(), 'Hello World')), QAction)
    self.assertEqual(len(one.actions()), 2)
    self.assertEqual(len(one.children()), 3)
    before4 = QAction('abcdefgh')
    self.assertIs(
        type(other.insertSection(before4, QIcon(), 'abcdefgh')), QAction)
    self.assertEqual(len(other.actions()), 2)
    self.assertEqual(len(other.children()), 3)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QMenu::clear()
    one.clear()
    other.clear()

  def test_show_tear_off_menu(self) -> None:
    """What 'showTearOffMenu' answers."""
    one, other = self.one, self.other
    #  void QMenu::showTearOffMenu()
    one.showTearOffMenu()
    self.assertAnswer(one.isTearOffMenuVisible(), True)
    self.assertEqual(len(one.children()), 2)
    other.showTearOffMenu()
    self.assertAnswer(other.isTearOffMenuVisible(), True)
    self.assertEqual(len(other.children()), 2)
    #  void QMenu::showTearOffMenu(const QPoint &pos)
    one.showTearOffMenu(QPoint(3, -4))
    other.showTearOffMenu(QPoint(-7, 5))

  def test_hide_tear_off_menu(self) -> None:
    """What 'hideTearOffMenu' answers."""
    one, other = self.one, self.other
    #  void QMenu::hideTearOffMenu()
    one.hideTearOffMenu()
    other.hideTearOffMenu()

  def test_popup(self) -> None:
    """What 'popup' answers."""
    one, other = self.one, self.other
    #  void QMenu::popup(const QPoint &pos, QAction *at)
    at = QAction('Hello World')
    one.popup(QPoint(3, -4), at)
    at2 = QAction('abcdefgh')
    other.popup(QPoint(-7, 5), at2)
    one.popup(QPoint(3, -4))

  def test_exec(self) -> None:
    """What 'exec' answers."""
    one, other = self.one, self.other
    #  QAction *QMenu::exec()
    self.assertIsNone(one.exec())
    self.assertIsNone(other.exec())
    #  QAction *QMenu::exec(const QPoint &pos, QAction *at)
    at = QAction('Hello World')
    self.assertIsNone(one.exec(QPoint(3, -4), at))
    at2 = QAction('abcdefgh')
    self.assertIsNone(other.exec(QPoint(-7, 5), at2))
    self.assertIsNone(one.exec(QPoint(3, -4)))

  def test_about_to_show(self) -> None:
    """What 'aboutToShow' answers."""
    one, other = self.one, self.other
    #  void QMenu::aboutToShow()
    self.assertEmits(one.aboutToShow, (), ())
    self.assertEmits(other.aboutToShow, (), ())

  def test_about_to_hide(self) -> None:
    """What 'aboutToHide' answers."""
    one, other = self.one, self.other
    #  void QMenu::aboutToHide()
    self.assertEmits(one.aboutToHide, (), ())
    self.assertEmits(other.aboutToHide, (), ())

  def test_triggered(self) -> None:
    """What 'triggered' answers."""
    one, other = self.one, self.other
    #  void QMenu::triggered(QAction *action)
    action = QAction('Hello World')
    self.assertEmits(one.triggered, (action,), (action,))
    action2 = QAction('abcdefgh')
    self.assertEmits(other.triggered, (action2,), (action2,))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QMenu::hovered(QAction *action)
    action = QAction('Hello World')
    self.assertEmits(one.hovered, (action,), (action,))
    action2 = QAction('abcdefgh')
    self.assertEmits(other.hovered, (action2,), (action2,))

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QMenu::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QMenu::keyPressEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(a0)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QMenu::mouseReleaseEvent(QMouseEvent *a0)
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
    #  void QMenu::mousePressEvent(QMouseEvent *a0)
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
    #  void QMenu::mouseMoveEvent(QMouseEvent *a0)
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

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QMenu::wheelEvent(QWheelEvent *a0)
    a0 = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(a0)
    a0 = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(a0)

  def test_enter_event(self) -> None:
    """What 'enterEvent' answers."""
    one, other = self.one, self.other
    #  void QMenu::enterEvent(QEnterEvent *a0)
    a0 = QEnterEvent(
        QPointF(1.5, 2.0), QPointF(1.5, 2.0), QPointF(11.5, 12.0))
    one.enterEvent(a0)
    a0 = QEnterEvent(
        QPointF(3.0, 4.5), QPointF(3.0, 4.5), QPointF(13.0, 14.5))
    other.enterEvent(a0)

  def test_leave_event(self) -> None:
    """What 'leaveEvent' answers."""
    one, other = self.one, self.other
    #  void QMenu::leaveEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.leaveEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.leaveEvent(a0)

  def test_hide_event(self) -> None:
    """What 'hideEvent' answers."""
    one, other = self.one, self.other
    #  void QMenu::hideEvent(QHideEvent *a0)
    a0 = QHideEvent()
    one.hideEvent(a0)
    a0 = QHideEvent()
    other.hideEvent(a0)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QMenu::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_action_event(self) -> None:
    """What 'actionEvent' answers."""
    one, other = self.one, self.other
    #  void QMenu::actionEvent(QActionEvent *a0)
    a0 = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    one.actionEvent(a0)
    a0 = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    other.actionEvent(a0)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QMenu::timerEvent(QTimerEvent *a0)
    a0 = QTimerEvent(3)
    one.timerEvent(a0)
    a0 = QTimerEvent(5)
    other.timerEvent(a0)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QMenu::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QMenu::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), True)
    self.assertAnswer(other.focusNextPrevChild(False), True)
    self.assertAnswer(one.focusNextPrevChild(True), True)
    self.assertAnswer(other.focusNextPrevChild(False), True)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QMenu::initStyleOption(QStyleOptionMenuItem *option, const
    #      QAction *action) const
    option = QStyleOptionMenuItem()
    action = QAction('Hello World')
    one.initStyleOption(option, action)
    option = QStyleOptionMenuItem()
    action2 = QAction('abcdefgh')
    other.initStyleOption(option, action2)
