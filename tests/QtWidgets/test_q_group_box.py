"""
TestQGroupBox asks each function of QGroupBox what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChildEvent, QEvent, QObject, QPointF, QRect
from cutienator.QtCore import QSize, Qt
from cutienator.QtGui import QFocusEvent, QMouseEvent, QResizeEvent
from cutienator.QtWidgets import QApplication, QGroupBox
from cutienator.QtWidgets import QStyleOptionGroupBox, QWidget

from tests.charon_test import CharonTest


class TestQGroupBox(CharonTest):
  """The functions of QGroupBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGroupBox()
    self.other = QGroupBox()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGroupBox::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGroupBox.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QGroupBox.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGroupBox.tr('Hello World'), 'Hello World')
    self.assertAnswer(QGroupBox.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGroupBox::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QGroupBox::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QGroupBox::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignLeft)

  def test_is_flat(self) -> None:
    """What 'isFlat' answers."""
    one, other = self.one, self.other
    #  bool QGroupBox::isFlat() const
    self.assertAnswer(one.isFlat(), False)
    self.assertAnswer(other.isFlat(), False)

  def test_is_checkable(self) -> None:
    """What 'isCheckable' answers."""
    one, other = self.one, self.other
    #  bool QGroupBox::isCheckable() const
    self.assertAnswer(one.isCheckable(), False)
    self.assertAnswer(other.isCheckable(), False)

  def test_is_checked(self) -> None:
    """What 'isChecked' answers."""
    one, other = self.one, self.other
    #  bool QGroupBox::isChecked() const
    self.assertAnswer(one.isChecked(), False)
    self.assertAnswer(other.isChecked(), False)

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::setTitle(const QString &title)
    one.setTitle('Hello World')
    self.assertAnswer(one.title(), 'Hello World')
    other.setTitle('abcdefgh')
    self.assertAnswer(other.title(), 'abcdefgh')

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::setAlignment(int alignment)
    one.setAlignment(Qt.AlignmentFlag.AlignLeft)
    other.setAlignment(Qt.AlignmentFlag.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)
    one.setAlignment(2)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignRight)
    other.setAlignment(3)
    self.assertAnswer(
        other.alignment(), Qt.Alignment.AlignLeft | Qt.Alignment.AlignRight)

  def test_set_flat(self) -> None:
    """What 'setFlat' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::setFlat(bool flat)
    one.setFlat(True)
    self.assertAnswer(one.isFlat(), True)
    other.setFlat(False)

  def test_set_checkable(self) -> None:
    """What 'setCheckable' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::setCheckable(bool checkable)
    one.setCheckable(True)
    self.assertAnswer(one.isCheckable(), True)
    self.assertAnswer(one.isChecked(), True)
    self.assertAnswer(one.focusPolicy(), Qt.FocusPolicy.StrongFocus)
    other.setCheckable(False)

  def test_set_checked(self) -> None:
    """What 'setChecked' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::setChecked(bool checked)
    one.setChecked(True)
    other.setChecked(False)

  def test_made(self) -> None:
    """What a new QGroupBox answers."""
    #  QGroupBox::QGroupBox(QWidget *parent)
    parent = QWidget()
    made = QGroupBox(parent)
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QGroupBox(parent2)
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QGroupBox()
    #  QGroupBox::QGroupBox(const QString &title, QWidget *parent)
    parent3 = QWidget()
    made = QGroupBox('Hello World', parent3)
    self.assertAnswer(made.title(), 'Hello World')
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent4 = QWidget()
    made = QGroupBox('abcdefgh', parent4)
    self.assertAnswer(made.title(), 'abcdefgh')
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QGroupBox('Hello World')
    self.assertAnswer(made.title(), 'Hello World')

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::clicked(bool checked)
    self.assertEmits(one.clicked, (True,), (True,))
    self.assertEmits(other.clicked, (False,), (False,))
    self.assertEmits(one.clicked, (), (False,))

  def test_toggled(self) -> None:
    """What 'toggled' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::toggled(bool a0)
    self.assertEmits(one.toggled, (True,), (True,))
    self.assertEmits(other.toggled, (False,), (False,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QGroupBox::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_child_event(self) -> None:
    """What 'childEvent' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::childEvent(QChildEvent *event)
    event = QChildEvent(QEvent.Type.ChildAdded, QObject())
    one.childEvent(event)
    event = QChildEvent(QEvent.Type.ChildAdded, QObject())
    other.childEvent(event)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::mousePressEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::mouseMoveEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::mouseReleaseEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(event)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QGroupBox::initStyleOption(QStyleOptionGroupBox *option) const
    option = QStyleOptionGroupBox()
    one.initStyleOption(option)
    option = QStyleOptionGroupBox()
    other.initStyleOption(option)

class TestQGroupBoxOfQt(TestQGroupBox):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
