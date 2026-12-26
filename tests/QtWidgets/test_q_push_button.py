"""
TestQPushButton asks each function of QPushButton what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, QRect, QSize, Qt
from cutienator.QtGui import QFocusEvent, QIcon, QKeyEvent, QMouseEvent
from cutienator.QtGui import QPaintEvent
from cutienator.QtWidgets import QApplication, QMenu, QPushButton
from cutienator.QtWidgets import QStyleOptionButton, QWidget

from tests.charon_test import CharonTest


class TestQPushButton(CharonTest):
  """The functions of QPushButton."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPushButton()
    self.other = QPushButton()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPushButton::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPushButton.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPushButton.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPushButton.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPushButton.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPushButton::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_auto_default(self) -> None:
    """What 'autoDefault' answers."""
    one, other = self.one, self.other
    #  bool QPushButton::autoDefault() const
    self.assertAnswer(one.autoDefault(), False)
    self.assertAnswer(other.autoDefault(), False)

  def test_is_default(self) -> None:
    """What 'isDefault' answers."""
    one, other = self.one, self.other
    #  bool QPushButton::isDefault() const
    self.assertAnswer(one.isDefault(), False)
    self.assertAnswer(other.isDefault(), False)

  def test_menu(self) -> None:
    """What 'menu' answers."""
    one, other = self.one, self.other
    #  QMenu *QPushButton::menu() const
    self.assertIsNone(one.menu())
    self.assertIsNone(other.menu())

  def test_is_flat(self) -> None:
    """What 'isFlat' answers."""
    one, other = self.one, self.other
    #  bool QPushButton::isFlat() const
    self.assertAnswer(one.isFlat(), False)
    self.assertAnswer(other.isFlat(), False)

  def test_hit_button(self) -> None:
    """What 'hitButton' answers."""
    one, other = self.one, self.other
    #  bool QPushButton::hitButton(const QPoint &pos) const
    self.assertAnswer(one.hitButton(QPoint(3, -4)), False)
    self.assertAnswer(other.hitButton(QPoint(-7, 5)), False)
    self.assertAnswer(one.hitButton(QPoint(12, 9)), True)
    self.assertAnswer(other.hitButton(QPoint(3, -4)), False)

  def test_set_auto_default(self) -> None:
    """What 'setAutoDefault' answers."""
    one, other = self.one, self.other
    #  void QPushButton::setAutoDefault(bool a0)
    one.setAutoDefault(True)
    self.assertAnswer(one.autoDefault(), True)
    other.setAutoDefault(False)

  def test_set_default(self) -> None:
    """What 'setDefault' answers."""
    one, other = self.one, self.other
    #  void QPushButton::setDefault(bool a0)
    one.setDefault(True)
    self.assertAnswer(one.isDefault(), True)
    other.setDefault(False)

  def test_set_menu(self) -> None:
    """What 'setMenu' answers."""
    one, other = self.one, self.other
    #  void QPushButton::setMenu(QMenu *menu)
    menu = QMenu()
    one.setMenu(menu)
    self.assertEqual(len(one.actions()), 1)
    menu2 = QMenu()
    other.setMenu(menu2)
    self.assertEqual(len(other.actions()), 1)

  def test_set_flat(self) -> None:
    """What 'setFlat' answers."""
    one, other = self.one, self.other
    #  void QPushButton::setFlat(bool a0)
    one.setFlat(True)
    self.assertAnswer(one.isFlat(), True)
    other.setFlat(False)

  def test_made(self) -> None:
    """What a new QPushButton answers."""
    #  QPushButton::QPushButton(QWidget *parent)
    parent = QWidget()
    made = QPushButton(parent)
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
    made = QPushButton(parent2)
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
    made = QPushButton()
    #  QPushButton::QPushButton(const QString &text, QWidget *parent)
    parent3 = QWidget()
    made = QPushButton('Hello World', parent3)
    self.assertAnswer(made.text(), 'Hello World')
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
    made = QPushButton('abcdefgh', parent4)
    self.assertAnswer(made.text(), 'abcdefgh')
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
    made = QPushButton('Hello World')
    self.assertAnswer(made.text(), 'Hello World')
    #  QPushButton::QPushButton(const QIcon &icon, const QString &text,
    #      QWidget *parent)
    parent5 = QWidget()
    made = QPushButton(QIcon(), 'Hello World', parent5)
    self.assertAnswer(made.text(), 'Hello World')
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
    parent6 = QWidget()
    made = QPushButton(QIcon(), 'abcdefgh', parent6)
    self.assertAnswer(made.text(), 'abcdefgh')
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
    made = QPushButton(QIcon(), 'Hello World')
    self.assertAnswer(made.text(), 'Hello World')

  def test_show_menu(self) -> None:
    """What 'showMenu' answers."""
    one, other = self.one, self.other
    #  void QPushButton::showMenu()
    one.showMenu()
    other.showMenu()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QPushButton::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QPushButton::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QPushButton::keyPressEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(a0)
    self.assertAnswer(one.isDown(), True)
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(a0)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QPushButton::focusInEvent(QFocusEvent *a0)
    a0 = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(a0)
    a0 = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(a0)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QPushButton::focusOutEvent(QFocusEvent *a0)
    a0 = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(a0)
    a0 = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(a0)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QPushButton::mouseMoveEvent(QMouseEvent *a0)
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

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QPushButton::initStyleOption(QStyleOptionButton *option) const
    option = QStyleOptionButton()
    one.initStyleOption(option)
    option = QStyleOptionButton()
    other.initStyleOption(option)

class TestQPushButtonOfQt(TestQPushButton):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
