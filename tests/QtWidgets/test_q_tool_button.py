"""
TestQToolButton asks each function of QToolButton what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QTimerEvent, Qt
from cutienator.QtGui import QAction, QActionEvent, QEnterEvent, QMouseEvent
from cutienator.QtGui import QPaintEvent
from cutienator.QtWidgets import QApplication, QMenu, QStyleOptionToolButton
from cutienator.QtWidgets import QToolButton, QWidget

from tests.charon_test import CharonTest


class TestQToolButton(CharonTest):
  """The functions of QToolButton."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QToolButton()
    self.other = QToolButton()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QToolButton::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QToolButton.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QToolButton.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QToolButton.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QToolButton.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QToolButton::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_tool_button_style(self) -> None:
    """What 'toolButtonStyle' answers."""
    one, other = self.one, self.other
    #  Qt::ToolButtonStyle QToolButton::toolButtonStyle() const
    self.assertAnswer(
        one.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonIconOnly)
    self.assertAnswer(
        other.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonIconOnly)

  def test_arrow_type(self) -> None:
    """What 'arrowType' answers."""
    one, other = self.one, self.other
    #  Qt::ArrowType QToolButton::arrowType() const
    self.assertAnswer(one.arrowType(), Qt.ArrowType.NoArrow)
    self.assertAnswer(other.arrowType(), Qt.ArrowType.NoArrow)

  def test_menu(self) -> None:
    """What 'menu' answers."""
    one, other = self.one, self.other
    #  QMenu *QToolButton::menu() const
    self.assertIsNone(one.menu())
    self.assertIsNone(other.menu())

  def test_popup_mode(self) -> None:
    """What 'popupMode' answers."""
    one, other = self.one, self.other
    #  ToolButtonPopupMode QToolButton::popupMode() const
    self.assertAnswer(
        one.popupMode(), QToolButton.ToolButtonPopupMode.DelayedPopup)
    self.assertAnswer(
        other.popupMode(), QToolButton.ToolButtonPopupMode.DelayedPopup)

  def test_default_action(self) -> None:
    """What 'defaultAction' answers."""
    one, other = self.one, self.other
    #  QAction *QToolButton::defaultAction() const
    self.assertIsNone(one.defaultAction())
    self.assertIsNone(other.defaultAction())

  def test_auto_raise(self) -> None:
    """What 'autoRaise' answers."""
    one, other = self.one, self.other
    #  bool QToolButton::autoRaise() const
    self.assertAnswer(one.autoRaise(), False)
    self.assertAnswer(other.autoRaise(), False)

  def test_hit_button(self) -> None:
    """What 'hitButton' answers."""
    one, other = self.one, self.other
    #  bool QToolButton::hitButton(const QPoint &pos) const
    self.assertAnswer(one.hitButton(QPoint(3, -4)), False)
    self.assertAnswer(other.hitButton(QPoint(-7, 5)), False)
    self.assertAnswer(one.hitButton(QPoint(12, 9)), True)
    self.assertAnswer(other.hitButton(QPoint(3, -4)), False)

  def test_set_arrow_type(self) -> None:
    """What 'setArrowType' answers."""
    one, other = self.one, self.other
    #  void QToolButton::setArrowType(Qt::ArrowType type)
    one.setArrowType(Qt.ArrowType.UpArrow)
    self.assertAnswer(one.arrowType(), Qt.ArrowType.UpArrow)
    other.setArrowType(Qt.ArrowType.RightArrow)
    self.assertAnswer(other.arrowType(), Qt.ArrowType.RightArrow)

  def test_set_menu(self) -> None:
    """What 'setMenu' answers."""
    one, other = self.one, self.other
    #  void QToolButton::setMenu(QMenu *menu)
    menu = QMenu()
    one.setMenu(menu)
    self.assertEqual(len(one.actions()), 1)
    menu2 = QMenu()
    other.setMenu(menu2)
    self.assertEqual(len(other.actions()), 1)

  def test_set_popup_mode(self) -> None:
    """What 'setPopupMode' answers."""
    one, other = self.one, self.other
    #  void QToolButton::setPopupMode(ToolButtonPopupMode mode)
    one.setPopupMode(QToolButton.ToolButtonPopupMode.MenuButtonPopup)
    self.assertAnswer(
        one.popupMode(), QToolButton.ToolButtonPopupMode.MenuButtonPopup)
    other.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
    self.assertAnswer(
        other.popupMode(), QToolButton.ToolButtonPopupMode.InstantPopup)

  def test_set_auto_raise(self) -> None:
    """What 'setAutoRaise' answers."""
    one, other = self.one, self.other
    #  void QToolButton::setAutoRaise(bool enable)
    one.setAutoRaise(True)
    self.assertAnswer(one.autoRaise(), True)
    other.setAutoRaise(False)

  def test_set_tool_button_style(self) -> None:
    """What 'setToolButtonStyle' answers."""
    one, other = self.one, self.other
    #  void QToolButton::setToolButtonStyle(Qt::ToolButtonStyle style)
    one.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)
    self.assertAnswer(
        one.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonTextOnly)
    other.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonFollowStyle)
    self.assertAnswer(
        other.toolButtonStyle(), Qt.ToolButtonStyle.ToolButtonFollowStyle)

  def test_set_default_action(self) -> None:
    """What 'setDefaultAction' answers."""
    one, other = self.one, self.other
    #  void QToolButton::setDefaultAction(QAction *a0)
    a0 = QAction('Hello World')
    one.setDefaultAction(a0)
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.toolTip(), 'Hello World')
    self.assertEqual(len(one.actions()), 1)
    a02 = QAction('abcdefgh')
    other.setDefaultAction(a02)
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.toolTip(), 'abcdefgh')
    self.assertEqual(len(other.actions()), 1)

  def test_made(self) -> None:
    """What a new QToolButton answers."""
    #  QToolButton::QToolButton(QWidget *parent)
    parent = QWidget()
    made = QToolButton(parent)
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
    made = QToolButton(parent2)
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
    made = QToolButton()

  def test_show_menu(self) -> None:
    """What 'showMenu' answers."""
    one, other = self.one, self.other
    #  void QToolButton::showMenu()
    one.showMenu()
    other.showMenu()

  def test_triggered(self) -> None:
    """What 'triggered' answers."""
    one, other = self.one, self.other
    #  void QToolButton::triggered(QAction *a0)
    a0 = QAction('Hello World')
    self.assertEmits(one.triggered, (a0,), (a0,))
    a02 = QAction('abcdefgh')
    self.assertEmits(other.triggered, (a02,), (a02,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QToolButton::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QToolButton::mousePressEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(a0)
    self.assertAnswer(one.isDown(), True)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(a0)
    self.assertAnswer(other.isDown(), True)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QToolButton::mouseReleaseEvent(QMouseEvent *a0)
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

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QToolButton::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_action_event(self) -> None:
    """What 'actionEvent' answers."""
    one, other = self.one, self.other
    #  void QToolButton::actionEvent(QActionEvent *a0)
    a0 = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    one.actionEvent(a0)
    a0 = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    other.actionEvent(a0)

  def test_enter_event(self) -> None:
    """What 'enterEvent' answers."""
    one, other = self.one, self.other
    #  void QToolButton::enterEvent(QEnterEvent *a0)
    a0 = QEnterEvent(
        QPointF(1.5, 2.0), QPointF(1.5, 2.0), QPointF(11.5, 12.0))
    one.enterEvent(a0)
    a0 = QEnterEvent(
        QPointF(3.0, 4.5), QPointF(3.0, 4.5), QPointF(13.0, 14.5))
    other.enterEvent(a0)

  def test_leave_event(self) -> None:
    """What 'leaveEvent' answers."""
    one, other = self.one, self.other
    #  void QToolButton::leaveEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.leaveEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.leaveEvent(a0)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QToolButton::timerEvent(QTimerEvent *a0)
    a0 = QTimerEvent(3)
    one.timerEvent(a0)
    a0 = QTimerEvent(5)
    other.timerEvent(a0)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QToolButton::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_check_state_set(self) -> None:
    """What 'checkStateSet' answers."""
    one, other = self.one, self.other
    #  void QToolButton::checkStateSet()
    one.checkStateSet()
    other.checkStateSet()

  def test_next_check_state(self) -> None:
    """What 'nextCheckState' answers."""
    one, other = self.one, self.other
    #  void QToolButton::nextCheckState()
    one.nextCheckState()
    other.nextCheckState()

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QToolButton::initStyleOption(QStyleOptionToolButton *option)
    #      const
    option = QStyleOptionToolButton()
    one.initStyleOption(option)
    option = QStyleOptionToolButton()
    other.initStyleOption(option)

class TestQToolButtonOfQt(TestQToolButton):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
