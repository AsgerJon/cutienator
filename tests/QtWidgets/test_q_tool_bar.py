"""
TestQToolBar asks each function of QToolBar what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QRect, QSize, Qt
from cutienator.QtGui import QAction, QActionEvent, QPaintEvent
from cutienator.QtWidgets import QApplication, QSizePolicy
from cutienator.QtWidgets import QStyleOptionToolBar, QToolBar, QWidget
from cutienator.QtWidgets import QWidgetAction

from tests.charon_test import CharonTest


class TestQToolBar(CharonTest):
  """The functions of QToolBar."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QToolBar()
    self.other = QToolBar()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QToolBar::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QToolBar.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QToolBar.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QToolBar.tr('Hello World'), 'Hello World')
    self.assertAnswer(QToolBar.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QToolBar::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_movable(self) -> None:
    """What 'isMovable' answers."""
    one, other = self.one, self.other
    #  bool QToolBar::isMovable() const
    self.assertAnswer(one.isMovable(), True)
    self.assertAnswer(other.isMovable(), True)

  def test_allowed_areas(self) -> None:
    """What 'allowedAreas' answers."""
    one, other = self.one, self.other
    #  Qt::ToolBarAreas QToolBar::allowedAreas() const
    self.assertAnswer(one.allowedAreas(), Qt.ToolBarAreas.ToolBarArea_Mask)
    self.assertAnswer(other.allowedAreas(), Qt.ToolBarAreas.ToolBarArea_Mask)

  def test_is_area_allowed(self) -> None:
    """What 'isAreaAllowed' answers."""
    one, other = self.one, self.other
    #  bool QToolBar::isAreaAllowed(Qt::ToolBarArea area) const
    self.assertAnswer(
        one.isAreaAllowed(Qt.ToolBarArea.LeftToolBarArea), True)
    self.assertAnswer(
        other.isAreaAllowed(Qt.ToolBarArea.ToolBarArea_Mask), True)
    self.assertAnswer(one.isAreaAllowed(Qt.ToolBarArea.TopToolBarArea), True)
    self.assertAnswer(
        other.isAreaAllowed(Qt.ToolBarArea.RightToolBarArea), True)

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QToolBar::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Horizontal)

  def test_action_geometry(self) -> None:
    """What 'actionGeometry' answers."""
    one, other = self.one, self.other
    #  QRect QToolBar::actionGeometry(QAction *action) const
    action = QAction('Hello World')
    self.assertAnswer(one.actionGeometry(action), QRect(0, 0, 0, 0))
    action2 = QAction('abcdefgh')
    self.assertAnswer(other.actionGeometry(action2), QRect(0, 0, 0, 0))

  def test_action_at(self) -> None:
    """What 'actionAt' answers."""
    one, other = self.one, self.other
    #  QAction *QToolBar::actionAt(const QPoint &p) const
    self.assertIsNone(one.actionAt(QPoint(3, -4)))
    self.assertIsNone(other.actionAt(QPoint(-7, 5)))
    #  QAction *QToolBar::actionAt(int x, int y) const
    self.assertIsNone(one.actionAt(2, 3))
    self.assertIsNone(other.actionAt(3, 5))

  def test_toggle_view_action(self) -> None:
    """What 'toggleViewAction' answers."""
    one, other = self.one, self.other
    #  QAction *QToolBar::toggleViewAction() const
    self.assertIs(type(one.toggleViewAction()), QAction)
    self.assertIs(type(other.toggleViewAction()), QAction)

  def test_icon_size(self) -> None:
    """What 'iconSize' answers."""
    one, other = self.one, self.other
    #  QSize QToolBar::iconSize() const
    self.assertAnswer(one.iconSize(), QSize(24, 24))
    self.assertAnswer(other.iconSize(), QSize(24, 24))

  def test_tool_button_style(self) -> None:
    """What 'toolButtonStyle' answers."""
    one, other = self.one, self.other
    #  Qt::ToolButtonStyle QToolBar::toolButtonStyle() const
    self.assertAnswer(
        one.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonIconOnly)
    self.assertAnswer(
        other.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonIconOnly)

  def test_widget_for_action(self) -> None:
    """What 'widgetForAction' answers."""
    one, other = self.one, self.other
    #  QWidget *QToolBar::widgetForAction(QAction *action) const
    action = QAction('Hello World')
    self.assertIsNone(one.widgetForAction(action))
    action2 = QAction('abcdefgh')
    self.assertIsNone(other.widgetForAction(action2))

  def test_is_floatable(self) -> None:
    """What 'isFloatable' answers."""
    one, other = self.one, self.other
    #  bool QToolBar::isFloatable() const
    self.assertAnswer(one.isFloatable(), True)
    self.assertAnswer(other.isFloatable(), True)

  def test_is_floating(self) -> None:
    """What 'isFloating' answers."""
    one, other = self.one, self.other
    #  bool QToolBar::isFloating() const
    self.assertAnswer(one.isFloating(), True)
    self.assertAnswer(other.isFloating(), True)

  def test_set_movable(self) -> None:
    """What 'setMovable' answers."""
    one, other = self.one, self.other
    #  void QToolBar::setMovable(bool movable)
    one.setMovable(True)
    other.setMovable(False)
    self.assertAnswer(other.isMovable(), False)

  def test_set_allowed_areas(self) -> None:
    """What 'setAllowedAreas' answers."""
    one, other = self.one, self.other
    #  void QToolBar::setAllowedAreas(Qt::ToolBarAreas areas)
    one.setAllowedAreas(Qt.ToolBarAreas.LeftToolBarArea)
    self.assertAnswer(one.allowedAreas(), Qt.ToolBarAreas.LeftToolBarArea)
    other.setAllowedAreas(Qt.ToolBarAreas.ToolBarArea_Mask)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QToolBar::setOrientation(Qt::Orientation orientation)
    one.setOrientation(Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(1)))

  def test_set_floatable(self) -> None:
    """What 'setFloatable' answers."""
    one, other = self.one, self.other
    #  void QToolBar::setFloatable(bool floatable)
    one.setFloatable(True)
    other.setFloatable(False)
    self.assertAnswer(other.isFloatable(), False)

  def test_set_icon_size(self) -> None:
    """What 'setIconSize' answers."""
    one, other = self.one, self.other
    #  void QToolBar::setIconSize(const QSize &iconSize)
    one.setIconSize(QSize(30, 20))
    self.assertAnswer(one.iconSize(), QSize(30, 20))
    other.setIconSize(QSize(7, 45))
    self.assertAnswer(other.iconSize(), QSize(7, 45))

  def test_set_tool_button_style(self) -> None:
    """What 'setToolButtonStyle' answers."""
    one, other = self.one, self.other
    #  void QToolBar::setToolButtonStyle(Qt::ToolButtonStyle toolButtonStyle)
    one.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)
    self.assertAnswer(
        one.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonTextOnly)
    other.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonFollowStyle)
    self.assertAnswer(
        other.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonFollowStyle)

  def test_made(self) -> None:
    """What a new QToolBar answers."""
    #  QToolBar::QToolBar(const QString &title, QWidget *parent)
    parent = QWidget()
    made = QToolBar('Hello World', parent)
    self.assertAnswer(made.isFloating(), False)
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
    self.assertAnswer(made.windowTitle(), 'Hello World')
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QToolBar('abcdefgh', parent2)
    self.assertAnswer(made.isFloating(), False)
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
    self.assertAnswer(made.windowTitle(), 'abcdefgh')
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QToolBar('Hello World')
    self.assertAnswer(made.windowTitle(), 'Hello World')
    #  QToolBar::QToolBar(QWidget *parent)
    parent3 = QWidget()
    made = QToolBar(parent3)
    self.assertAnswer(made.isFloating(), False)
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
    parent4 = QWidget()
    made = QToolBar(parent4)
    self.assertAnswer(made.isFloating(), False)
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
    made = QToolBar()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QToolBar::clear()
    one.clear()
    other.clear()

  def test_add_separator(self) -> None:
    """What 'addSeparator' answers."""
    one, other = self.one, self.other
    #  QAction *QToolBar::addSeparator()
    self.assertIs(type(one.addSeparator()), QAction)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 5)
    self.assertIs(type(other.addSeparator()), QAction)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 5)

  def test_insert_separator(self) -> None:
    """What 'insertSeparator' answers."""
    one, other = self.one, self.other
    #  QAction *QToolBar::insertSeparator(QAction *before)
    before = QAction('Hello World')
    self.assertIs(type(one.insertSeparator(before)), QAction)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 5)
    before2 = QAction('abcdefgh')
    self.assertIs(type(other.insertSeparator(before2)), QAction)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 5)

  def test_add_widget(self) -> None:
    """What 'addWidget' answers."""
    one, other = self.one, self.other
    #  QAction *QToolBar::addWidget(QWidget *widget)
    widget = QWidget()
    self.assertIs(type(one.addWidget(widget)), QWidgetAction)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 5)
    widget2 = QWidget()
    self.assertIs(type(other.addWidget(widget2)), QWidgetAction)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 5)

  def test_insert_widget(self) -> None:
    """What 'insertWidget' answers."""
    one, other = self.one, self.other
    #  QAction *QToolBar::insertWidget(QAction *before, QWidget *widget)
    before = QAction('Hello World')
    widget = QWidget()
    self.assertIs(type(one.insertWidget(before, widget)), QWidgetAction)
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 5)
    before2 = QAction('abcdefgh')
    widget2 = QWidget()
    self.assertIs(type(other.insertWidget(before2, widget2)), QWidgetAction)
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 5)

  def test_action_triggered(self) -> None:
    """What 'actionTriggered' answers."""
    one, other = self.one, self.other
    #  void QToolBar::actionTriggered(QAction *action)
    action = QAction('Hello World')
    self.assertEmits(one.actionTriggered, (action,), (action,))
    action2 = QAction('abcdefgh')
    self.assertEmits(other.actionTriggered, (action2,), (action2,))

  def test_movable_changed(self) -> None:
    """What 'movableChanged' answers."""
    one, other = self.one, self.other
    #  void QToolBar::movableChanged(bool movable)
    self.assertEmits(one.movableChanged, (True,), (True,))
    self.assertEmits(other.movableChanged, (False,), (False,))

  def test_allowed_areas_changed(self) -> None:
    """What 'allowedAreasChanged' answers."""
    one, other = self.one, self.other
    #  void QToolBar::allowedAreasChanged(Qt::ToolBarAreas allowedAreas)
    self.assertEmits(
        one.allowedAreasChanged,
        (Qt.ToolBarAreas.LeftToolBarArea,),
        (Qt.ToolBarAreas.LeftToolBarArea,))
    self.assertEmits(
        other.allowedAreasChanged,
        (Qt.ToolBarAreas.ToolBarArea_Mask,),
        (Qt.ToolBarAreas.ToolBarArea_Mask,))

  def test_orientation_changed(self) -> None:
    """What 'orientationChanged' answers."""
    one, other = self.one, self.other
    #  void QToolBar::orientationChanged(Qt::Orientation orientation)
    self.assertEmits(
        one.orientationChanged,
        (Qt.Orientation.Horizontal,),
        (Qt.Orientation.Horizontal,))
    self.assertEmits(
        other.orientationChanged,
        (Qt.Orientation.Vertical,),
        (Qt.Orientation.Vertical,))

  def test_icon_size_changed(self) -> None:
    """What 'iconSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QToolBar::iconSizeChanged(const QSize &iconSize)
    self.assertEmits(one.iconSizeChanged, (QSize(30, 20),), (QSize(30, 20),))
    self.assertEmits(other.iconSizeChanged, (QSize(7, 45),), (QSize(7, 45),))

  def test_tool_button_style_changed(self) -> None:
    """What 'toolButtonStyleChanged' answers."""
    one, other = self.one, self.other
    #  void QToolBar::toolButtonStyleChanged(Qt::ToolButtonStyle
    #      toolButtonStyle)
    self.assertEmits(
        one.toolButtonStyleChanged,
        (Qt.ToolButtonStyle.ToolButtonTextOnly,),
        (Qt.ToolButtonStyle.ToolButtonTextOnly,))
    self.assertEmits(
        other.toolButtonStyleChanged,
        (Qt.ToolButtonStyle.ToolButtonFollowStyle,),
        (Qt.ToolButtonStyle.ToolButtonFollowStyle,))

  def test_top_level_changed(self) -> None:
    """What 'topLevelChanged' answers."""
    one, other = self.one, self.other
    #  void QToolBar::topLevelChanged(bool topLevel)
    self.assertEmits(one.topLevelChanged, (True,), (True,))
    self.assertEmits(other.topLevelChanged, (False,), (False,))

  def test_visibility_changed(self) -> None:
    """What 'visibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QToolBar::visibilityChanged(bool visible)
    self.assertEmits(one.visibilityChanged, (True,), (True,))
    self.assertEmits(other.visibilityChanged, (False,), (False,))

  def test_action_event(self) -> None:
    """What 'actionEvent' answers."""
    one, other = self.one, self.other
    #  void QToolBar::actionEvent(QActionEvent *event)
    event = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    one.actionEvent(event)
    self.assertEqual(len(one.children()), 4)
    event = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    other.actionEvent(event)
    self.assertEqual(len(other.children()), 4)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QToolBar::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QToolBar::paintEvent(QPaintEvent *event)
    event = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(event)
    event = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QToolBar::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QToolBar::initStyleOption(QStyleOptionToolBar *option) const
    option = QStyleOptionToolBar()
    one.initStyleOption(option)
    option = QStyleOptionToolBar()
    other.initStyleOption(option)

class TestQToolBarOfQt(TestQToolBar):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
