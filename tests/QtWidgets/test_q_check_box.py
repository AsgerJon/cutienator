"""
TestQCheckBox asks each function of QCheckBox what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, QRect, QSize, Qt
from cutienator.QtGui import QMouseEvent, QPaintEvent
from cutienator.QtWidgets import QApplication, QCheckBox, QStyleOptionButton
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQCheckBox(CharonTest):
  """The functions of QCheckBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCheckBox()
    self.other = QCheckBox()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCheckBox::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCheckBox.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QCheckBox.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCheckBox.tr('Hello World'), 'Hello World')
    self.assertAnswer(QCheckBox.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCheckBox::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_tristate(self) -> None:
    """What 'isTristate' answers."""
    one, other = self.one, self.other
    #  bool QCheckBox::isTristate() const
    self.assertAnswer(one.isTristate(), False)
    self.assertAnswer(other.isTristate(), False)

  def test_check_state(self) -> None:
    """What 'checkState' answers."""
    one, other = self.one, self.other
    #  Qt::CheckState QCheckBox::checkState() const
    self.assertAnswer(one.checkState(), Qt.CheckState.Unchecked)
    self.assertAnswer(other.checkState(), Qt.CheckState.Unchecked)

  def test_hit_button(self) -> None:
    """What 'hitButton' answers."""
    one, other = self.one, self.other
    #  bool QCheckBox::hitButton(const QPoint &pos) const
    self.assertAnswer(one.hitButton(QPoint(3, -4)), False)
    self.assertAnswer(other.hitButton(QPoint(-7, 5)), False)
    self.assertAnswer(one.hitButton(QPoint(12, 9)), False)
    self.assertAnswer(other.hitButton(QPoint(3, -4)), False)

  def test_set_tristate(self) -> None:
    """What 'setTristate' answers."""
    one, other = self.one, self.other
    #  void QCheckBox::setTristate(bool y)
    one.setTristate(True)
    self.assertAnswer(one.isTristate(), True)
    other.setTristate(False)
    one.setTristate()

  def test_set_check_state(self) -> None:
    """What 'setCheckState' answers."""
    one, other = self.one, self.other
    #  void QCheckBox::setCheckState(Qt::CheckState state)
    one.setCheckState(Qt.CheckState.PartiallyChecked)
    self.assertAnswer(one.isTristate(), True)
    self.assertAnswer(one.checkState(), Qt.CheckState.PartiallyChecked)
    self.assertAnswer(one.isChecked(), True)
    other.setCheckState(Qt.CheckState.Checked)
    self.assertAnswer(other.checkState(), Qt.CheckState.Checked)
    self.assertAnswer(other.isChecked(), True)

  def test_made(self) -> None:
    """What a new QCheckBox answers."""
    #  QCheckBox::QCheckBox(QWidget *parent)
    parent = QWidget()
    made = QCheckBox(parent)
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
    made = QCheckBox(parent2)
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
    made = QCheckBox()
    #  QCheckBox::QCheckBox(const QString &text, QWidget *parent)
    parent3 = QWidget()
    made = QCheckBox('Hello World', parent3)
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
    made = QCheckBox('abcdefgh', parent4)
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
    made = QCheckBox('Hello World')
    self.assertAnswer(made.text(), 'Hello World')

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QCheckBox::stateChanged(int a0)
    self.assertEmits(one.stateChanged, (2,), (2,))
    self.assertEmits(other.stateChanged, (3,), (3,))

  def test_check_state_changed(self) -> None:
    """What 'checkStateChanged' answers."""
    one, other = self.one, self.other
    #  void QCheckBox::checkStateChanged(Qt::CheckState a0)
    self.assertEmits(
        one.checkStateChanged,
        (Qt.CheckState.PartiallyChecked,),
        (Qt.CheckState.PartiallyChecked,))
    self.assertEmits(
        other.checkStateChanged,
        (Qt.CheckState.Checked,),
        (Qt.CheckState.Checked,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QCheckBox::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_check_state_set(self) -> None:
    """What 'checkStateSet' answers."""
    one, other = self.one, self.other
    #  void QCheckBox::checkStateSet()
    one.checkStateSet()
    other.checkStateSet()

  def test_next_check_state(self) -> None:
    """What 'nextCheckState' answers."""
    one, other = self.one, self.other
    #  void QCheckBox::nextCheckState()
    one.nextCheckState()
    self.assertAnswer(one.checkState(), Qt.CheckState.Checked)
    self.assertAnswer(one.isChecked(), True)
    other.nextCheckState()
    self.assertAnswer(other.checkState(), Qt.CheckState.Checked)
    self.assertAnswer(other.isChecked(), True)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QCheckBox::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QCheckBox::mouseMoveEvent(QMouseEvent *a0)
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
    #  void QCheckBox::initStyleOption(QStyleOptionButton *option) const
    option = QStyleOptionButton()
    one.initStyleOption(option)
    option = QStyleOptionButton()
    other.initStyleOption(option)

class TestQCheckBoxOfQt(TestQCheckBox):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
