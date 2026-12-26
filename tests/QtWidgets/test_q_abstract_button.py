"""
TestQAbstractButton asks each function of QAbstractButton what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QTimerEvent, Qt
from cutienator.QtGui import QFocusEvent, QIcon, QKeyEvent, QKeySequence
from cutienator.QtGui import QMouseEvent, QPaintEvent
from cutienator.QtWidgets import QAbstractButton, QApplication, QPushButton

from tests.charon_test import CharonTest


class TestQAbstractButton(CharonTest):
  """The functions of QAbstractButton."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPushButton('Hello World')
    self.other = QPushButton('a')

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractButton::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractButton.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractButton.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractButton.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractButton.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractButton::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QAbstractButton::text() const
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(other.text(), 'a')

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QIcon QAbstractButton::icon() const
    given = one.icon()
    self.assertIs(type(given), QIcon)
    given = other.icon()
    self.assertIs(type(given), QIcon)

  def test_icon_size(self) -> None:
    """What 'iconSize' answers."""
    one, other = self.one, self.other
    #  QSize QAbstractButton::iconSize() const
    self.assertAnswer(one.iconSize(), QSize(16, 16))
    self.assertAnswer(other.iconSize(), QSize(16, 16))

  def test_shortcut(self) -> None:
    """What 'shortcut' answers."""
    one, other = self.one, self.other
    #  QKeySequence QAbstractButton::shortcut() const
    self.assertAnswer(one.shortcut(), QKeySequence())
    self.assertAnswer(other.shortcut(), QKeySequence())

  def test_is_checkable(self) -> None:
    """What 'isCheckable' answers."""
    one, other = self.one, self.other
    #  bool QAbstractButton::isCheckable() const
    self.assertAnswer(one.isCheckable(), False)
    self.assertAnswer(other.isCheckable(), False)

  def test_is_checked(self) -> None:
    """What 'isChecked' answers."""
    one, other = self.one, self.other
    #  bool QAbstractButton::isChecked() const
    self.assertAnswer(one.isChecked(), False)
    self.assertAnswer(other.isChecked(), False)

  def test_is_down(self) -> None:
    """What 'isDown' answers."""
    one, other = self.one, self.other
    #  bool QAbstractButton::isDown() const
    self.assertAnswer(one.isDown(), False)
    self.assertAnswer(other.isDown(), False)

  def test_auto_repeat(self) -> None:
    """What 'autoRepeat' answers."""
    one, other = self.one, self.other
    #  bool QAbstractButton::autoRepeat() const
    self.assertAnswer(one.autoRepeat(), False)
    self.assertAnswer(other.autoRepeat(), False)

  def test_auto_repeat_delay(self) -> None:
    """What 'autoRepeatDelay' answers."""
    one, other = self.one, self.other
    #  int QAbstractButton::autoRepeatDelay() const
    self.assertAnswer(one.autoRepeatDelay(), 300)
    self.assertAnswer(other.autoRepeatDelay(), 300)

  def test_auto_repeat_interval(self) -> None:
    """What 'autoRepeatInterval' answers."""
    one, other = self.one, self.other
    #  int QAbstractButton::autoRepeatInterval() const
    self.assertAnswer(one.autoRepeatInterval(), 100)
    self.assertAnswer(other.autoRepeatInterval(), 100)

  def test_auto_exclusive(self) -> None:
    """What 'autoExclusive' answers."""
    one, other = self.one, self.other
    #  bool QAbstractButton::autoExclusive() const
    self.assertAnswer(one.autoExclusive(), False)
    self.assertAnswer(other.autoExclusive(), False)

  def test_group(self) -> None:
    """What 'group' answers."""
    one, other = self.one, self.other
    #  QButtonGroup *QAbstractButton::group() const
    self.assertIsNone(one.group())
    self.assertIsNone(other.group())

  def test_hit_button(self) -> None:
    """What 'hitButton' answers."""
    one, other = self.one, self.other
    #  bool QAbstractButton::hitButton(const QPoint &pos) const
    self.assertAnswer(one.hitButton(QPoint(3, -4)), False)
    self.assertAnswer(other.hitButton(QPoint(-7, 5)), False)
    self.assertAnswer(one.hitButton(QPoint(12, 9)), True)
    self.assertAnswer(other.hitButton(QPoint(3, -4)), False)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setText(const QString &text)
    one.setText('Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setIcon(const QIcon &icon)
    one.setIcon(QIcon())
    other.setIcon(QIcon())

  def test_set_shortcut(self) -> None:
    """What 'setShortcut' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setShortcut(const QKeySequence &key)
    one.setShortcut(QKeySequence('Ctrl+A'))
    self.assertAnswer(one.shortcut(), QKeySequence('Ctrl+A'))
    other.setShortcut(QKeySequence('Alt+F4'))
    self.assertAnswer(other.shortcut(), QKeySequence('Alt+F4'))

  def test_set_checkable(self) -> None:
    """What 'setCheckable' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setCheckable(bool a0)
    one.setCheckable(True)
    self.assertAnswer(one.isCheckable(), True)
    other.setCheckable(False)

  def test_set_down(self) -> None:
    """What 'setDown' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setDown(bool a0)
    one.setDown(True)
    self.assertAnswer(one.isDown(), True)
    other.setDown(False)

  def test_set_auto_repeat(self) -> None:
    """What 'setAutoRepeat' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setAutoRepeat(bool a0)
    one.setAutoRepeat(True)
    self.assertAnswer(one.autoRepeat(), True)
    other.setAutoRepeat(False)

  def test_set_auto_repeat_delay(self) -> None:
    """What 'setAutoRepeatDelay' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setAutoRepeatDelay(int a0)
    one.setAutoRepeatDelay(2)
    self.assertAnswer(one.autoRepeatDelay(), 2)
    other.setAutoRepeatDelay(3)
    self.assertAnswer(other.autoRepeatDelay(), 3)

  def test_set_auto_repeat_interval(self) -> None:
    """What 'setAutoRepeatInterval' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setAutoRepeatInterval(int a0)
    one.setAutoRepeatInterval(2)
    self.assertAnswer(one.autoRepeatInterval(), 2)
    other.setAutoRepeatInterval(3)
    self.assertAnswer(other.autoRepeatInterval(), 3)

  def test_set_auto_exclusive(self) -> None:
    """What 'setAutoExclusive' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setAutoExclusive(bool a0)
    one.setAutoExclusive(True)
    self.assertAnswer(one.autoExclusive(), True)
    other.setAutoExclusive(False)

  def test_set_icon_size(self) -> None:
    """What 'setIconSize' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setIconSize(const QSize &size)
    one.setIconSize(QSize(30, 20))
    self.assertAnswer(one.iconSize(), QSize(30, 20))
    other.setIconSize(QSize(7, 45))
    self.assertAnswer(other.iconSize(), QSize(7, 45))

  def test_set_checked(self) -> None:
    """What 'setChecked' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::setChecked(bool a0)
    one.setChecked(True)
    other.setChecked(False)

  def test_animate_click(self) -> None:
    """What 'animateClick' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::animateClick()
    one.animateClick()
    self.assertAnswer(one.isDown(), True)
    other.animateClick()
    self.assertAnswer(other.isDown(), True)

  def test_click(self) -> None:
    """What 'click' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::click()
    one.click()
    other.click()

  def test_toggle(self) -> None:
    """What 'toggle' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::toggle()
    one.toggle()
    other.toggle()

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::pressed()
    self.assertEmits(one.pressed, (), ())
    self.assertEmits(other.pressed, (), ())

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::released()
    self.assertEmits(one.released, (), ())
    self.assertEmits(other.released, (), ())

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::clicked(bool checked)
    self.assertEmits(one.clicked, (True,), (True,))
    self.assertEmits(other.clicked, (False,), (False,))
    self.assertEmits(one.clicked, (), (False,))

  def test_toggled(self) -> None:
    """What 'toggled' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::toggled(bool checked)
    self.assertEmits(one.toggled, (True,), (True,))
    self.assertEmits(other.toggled, (False,), (False,))

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::paintEvent(QPaintEvent *e)
    e = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(e)
    e = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(e)

  def test_check_state_set(self) -> None:
    """What 'checkStateSet' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::checkStateSet()
    one.checkStateSet()
    other.checkStateSet()

  def test_next_check_state(self) -> None:
    """What 'nextCheckState' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::nextCheckState()
    one.nextCheckState()
    other.nextCheckState()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAbstractButton::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::keyPressEvent(QKeyEvent *e)
    e = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(e)
    self.assertAnswer(one.isDown(), True)
    e = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(e)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::keyReleaseEvent(QKeyEvent *e)
    e = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(e)
    e = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(e)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::mousePressEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(e)
    self.assertAnswer(one.isDown(), True)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(e)
    self.assertAnswer(other.isDown(), True)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::mouseReleaseEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(e)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::mouseMoveEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(e)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::focusInEvent(QFocusEvent *e)
    e = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(e)
    e = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(e)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::focusOutEvent(QFocusEvent *e)
    e = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(e)
    e = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(e)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::changeEvent(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(e)
    e = QEvent(QEvent.Type.Leave)
    other.changeEvent(e)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractButton::timerEvent(QTimerEvent *e)
    e = QTimerEvent(3)
    one.timerEvent(e)
    e = QTimerEvent(5)
    other.timerEvent(e)

class TestQAbstractButtonOfQt(TestQAbstractButton):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
