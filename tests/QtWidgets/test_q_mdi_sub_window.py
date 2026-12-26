"""
TestQMdiSubWindow asks each function of QMdiSubWindow what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChildEvent, QEvent, QObject, QPoint, QPointF
from cutienator.QtCore import QRect, QSize, QTimerEvent, Qt
from cutienator.QtGui import QCloseEvent, QContextMenuEvent, QFocusEvent
from cutienator.QtGui import QHideEvent, QKeyEvent, QMouseEvent, QMoveEvent
from cutienator.QtGui import QPaintEvent, QRegion, QResizeEvent, QShowEvent
from cutienator.QtWidgets import QApplication, QMdiSubWindow, QMenu, QWidget

from tests.charon_test import CharonTest


class TestQMdiSubWindow(CharonTest):
  """The functions of QMdiSubWindow."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMdiSubWindow()
    self.other = QMdiSubWindow()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMdiSubWindow::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMdiSubWindow.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QMdiSubWindow.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMdiSubWindow.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMdiSubWindow.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMdiSubWindow::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QMdiSubWindow::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(0, 0))
    self.assertAnswer(other.sizeHint(), QSize(0, 0))

  def test_minimum_size_hint(self) -> None:
    """What 'minimumSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QMdiSubWindow::minimumSizeHint() const
    self.assertAnswer(one.minimumSizeHint(), QSize(0, 0))
    self.assertAnswer(other.minimumSizeHint(), QSize(0, 0))

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QMdiSubWindow::widget() const
    self.assertIsNone(one.widget())
    self.assertIsNone(other.widget())

  def test_maximized_buttons_widget(self) -> None:
    """What 'maximizedButtonsWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QMdiSubWindow::maximizedButtonsWidget() const
    self.assertIsNone(one.maximizedButtonsWidget())
    self.assertIsNone(other.maximizedButtonsWidget())

  def test_maximized_system_menu_icon_widget(self) -> None:
    """What 'maximizedSystemMenuIconWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QMdiSubWindow::maximizedSystemMenuIconWidget() const
    self.assertIsNone(one.maximizedSystemMenuIconWidget())
    self.assertIsNone(other.maximizedSystemMenuIconWidget())

  def test_is_shaded(self) -> None:
    """What 'isShaded' answers."""
    one, other = self.one, self.other
    #  bool QMdiSubWindow::isShaded() const
    self.assertAnswer(one.isShaded(), False)
    self.assertAnswer(other.isShaded(), False)

  def test_test_option(self) -> None:
    """What 'testOption' answers."""
    one, other = self.one, self.other
    #  bool QMdiSubWindow::testOption(SubWindowOption a0) const
    self.assertAnswer(
        one.testOption(
            QMdiSubWindow.SubWindowOption.AllowOutsideAreaHorizontally),
        False)
    self.assertAnswer(
        other.testOption(QMdiSubWindow.SubWindowOption.RubberBandMove),
        False)
    self.assertAnswer(
        one.testOption(QMdiSubWindow.SubWindowOption.RubberBandResize),
        False)
    self.assertAnswer(
        other.testOption(
            QMdiSubWindow.SubWindowOption.AllowOutsideAreaVertically),
        False)

  def test_keyboard_single_step(self) -> None:
    """What 'keyboardSingleStep' answers."""
    one, other = self.one, self.other
    #  int QMdiSubWindow::keyboardSingleStep() const
    self.assertAnswer(one.keyboardSingleStep(), 5)
    self.assertAnswer(other.keyboardSingleStep(), 5)

  def test_keyboard_page_step(self) -> None:
    """What 'keyboardPageStep' answers."""
    one, other = self.one, self.other
    #  int QMdiSubWindow::keyboardPageStep() const
    self.assertAnswer(one.keyboardPageStep(), 20)
    self.assertAnswer(other.keyboardPageStep(), 20)

  def test_system_menu(self) -> None:
    """What 'systemMenu' answers."""
    one, other = self.one, self.other
    #  QMenu *QMdiSubWindow::systemMenu() const
    self.assertIs(type(one.systemMenu()), QMenu)
    self.assertIs(type(other.systemMenu()), QMenu)

  def test_mdi_area(self) -> None:
    """What 'mdiArea' answers."""
    one, other = self.one, self.other
    #  QMdiArea *QMdiSubWindow::mdiArea() const
    self.assertIsNone(one.mdiArea())
    self.assertIsNone(other.mdiArea())

  def test_set_widget(self) -> None:
    """What 'setWidget' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::setWidget(QWidget *widget)
    widget = QWidget()
    one.setWidget(widget)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 4)
    widget2 = QWidget()
    other.setWidget(widget2)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 4)

  def test_set_option(self) -> None:
    """What 'setOption' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::setOption(SubWindowOption option, bool on)
    one.setOption(
        QMdiSubWindow.SubWindowOption.AllowOutsideAreaHorizontally, True)
    other.setOption(QMdiSubWindow.SubWindowOption.RubberBandMove, False)
    one.setOption(QMdiSubWindow.SubWindowOption.AllowOutsideAreaHorizontally)

  def test_set_keyboard_single_step(self) -> None:
    """What 'setKeyboardSingleStep' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::setKeyboardSingleStep(int step)
    one.setKeyboardSingleStep(2)
    self.assertAnswer(one.keyboardSingleStep(), 2)
    other.setKeyboardSingleStep(3)
    self.assertAnswer(other.keyboardSingleStep(), 3)

  def test_set_keyboard_page_step(self) -> None:
    """What 'setKeyboardPageStep' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::setKeyboardPageStep(int step)
    one.setKeyboardPageStep(2)
    self.assertAnswer(one.keyboardPageStep(), 2)
    other.setKeyboardPageStep(3)
    self.assertAnswer(other.keyboardPageStep(), 3)

  def test_made(self) -> None:
    """What a new QMdiSubWindow answers."""
    #  QMdiSubWindow::QMdiSubWindow(QWidget *parent, Qt::WindowFlags flags)
    parent = QWidget()
    made = QMdiSubWindow(parent, Qt.WindowFlags.Window)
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(134279186))
    self.assertAnswer(made.windowType(), Qt.WindowType.SubWindow)
    parent2 = QWidget()
    made = QMdiSubWindow(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(134279186))
    self.assertAnswer(made.windowType(), Qt.WindowType.SubWindow)
    made = QMdiSubWindow()
    parent3 = QWidget()
    made = QMdiSubWindow(parent3)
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(134279186))
    self.assertAnswer(made.windowType(), Qt.WindowType.SubWindow)

  def test_window_state_changed(self) -> None:
    """What 'windowStateChanged' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::windowStateChanged(Qt::WindowStates oldState,
    #      Qt::WindowStates newState)
    self.assertEmits(
        one.windowStateChanged,
        (Qt.WindowStates.WindowMinimized, Qt.WindowStates.WindowActive),
        (Qt.WindowStates.WindowMinimized, Qt.WindowStates.WindowActive))
    self.assertEmits(
        other.windowStateChanged,
        (Qt.WindowStates.WindowActive, Qt.WindowStates.WindowFullScreen),
        (Qt.WindowStates.WindowActive, Qt.WindowStates.WindowFullScreen))

  def test_about_to_activate(self) -> None:
    """What 'aboutToActivate' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::aboutToActivate()
    self.assertEmits(one.aboutToActivate, (), ())
    self.assertEmits(other.aboutToActivate, (), ())

  def test_show_system_menu(self) -> None:
    """What 'showSystemMenu' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::showSystemMenu()
    one.showSystemMenu()
    other.showSystemMenu()

  def test_show_shaded(self) -> None:
    """What 'showShaded' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::showShaded()
    one.showShaded()
    other.showShaded()

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QMdiSubWindow::eventFilter(QObject *object, QEvent *event)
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

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QMdiSubWindow::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::showEvent(QShowEvent *showEvent)
    showEvent = QShowEvent()
    one.showEvent(showEvent)
    showEvent = QShowEvent()
    other.showEvent(showEvent)

  def test_hide_event(self) -> None:
    """What 'hideEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::hideEvent(QHideEvent *hideEvent)
    hideEvent = QHideEvent()
    one.hideEvent(hideEvent)
    hideEvent = QHideEvent()
    other.hideEvent(hideEvent)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::changeEvent(QEvent *changeEvent)
    changeEvent = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(changeEvent)
    changeEvent = QEvent(QEvent.Type.Leave)
    other.changeEvent(changeEvent)

  def test_close_event(self) -> None:
    """What 'closeEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::closeEvent(QCloseEvent *closeEvent)
    closeEvent = QCloseEvent()
    one.closeEvent(closeEvent)
    closeEvent = QCloseEvent()
    other.closeEvent(closeEvent)

  def test_leave_event(self) -> None:
    """What 'leaveEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::leaveEvent(QEvent *leaveEvent)
    leaveEvent = QEvent(QEvent.Type.EnabledChange)
    one.leaveEvent(leaveEvent)
    leaveEvent = QEvent(QEvent.Type.Leave)
    other.leaveEvent(leaveEvent)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::resizeEvent(QResizeEvent *resizeEvent)
    resizeEvent = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(resizeEvent)
    resizeEvent = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(resizeEvent)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::timerEvent(QTimerEvent *timerEvent)
    timerEvent = QTimerEvent(3)
    one.timerEvent(timerEvent)
    timerEvent = QTimerEvent(5)
    other.timerEvent(timerEvent)

  def test_move_event(self) -> None:
    """What 'moveEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::moveEvent(QMoveEvent *moveEvent)
    moveEvent = QMoveEvent(QPoint(4, 3), QPoint(2, 1))
    one.moveEvent(moveEvent)
    moveEvent = QMoveEvent(QPoint(25, 15), QPoint(4, 3))
    other.moveEvent(moveEvent)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::paintEvent(QPaintEvent *paintEvent)
    paintEvent = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(paintEvent)
    paintEvent = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(paintEvent)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::mousePressEvent(QMouseEvent *mouseEvent)
    mouseEvent = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(mouseEvent)
    mouseEvent = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(mouseEvent)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::mouseDoubleClickEvent(QMouseEvent *mouseEvent)
    mouseEvent = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseDoubleClickEvent(mouseEvent)
    mouseEvent = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseDoubleClickEvent(mouseEvent)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::mouseReleaseEvent(QMouseEvent *mouseEvent)
    mouseEvent = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(mouseEvent)
    mouseEvent = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(mouseEvent)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::mouseMoveEvent(QMouseEvent *mouseEvent)
    mouseEvent = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(mouseEvent)
    mouseEvent = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(mouseEvent)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::keyPressEvent(QKeyEvent *keyEvent)
    keyEvent = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(keyEvent)
    keyEvent = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(keyEvent)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::contextMenuEvent(QContextMenuEvent
    #      *contextMenuEvent)
    contextMenuEvent = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(contextMenuEvent)
    contextMenuEvent = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(contextMenuEvent)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::focusInEvent(QFocusEvent *focusInEvent)
    focusInEvent = QFocusEvent(
        QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(focusInEvent)
    focusInEvent = QFocusEvent(
        QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(focusInEvent)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::focusOutEvent(QFocusEvent *focusOutEvent)
    focusOutEvent = QFocusEvent(
        QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(focusOutEvent)
    focusOutEvent = QFocusEvent(
        QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(focusOutEvent)

  def test_child_event(self) -> None:
    """What 'childEvent' answers."""
    one, other = self.one, self.other
    #  void QMdiSubWindow::childEvent(QChildEvent *childEvent)
    childEvent = QChildEvent(QEvent.Type.ChildAdded, QObject())
    one.childEvent(childEvent)
    childEvent = QChildEvent(QEvent.Type.ChildAdded, QObject())
    other.childEvent(childEvent)

class TestQMdiSubWindowOfQt(TestQMdiSubWindow):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
