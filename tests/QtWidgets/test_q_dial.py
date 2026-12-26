"""
TestQDial asks each function of QDial what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPointF, QRect, QSize, Qt
from cutienator.QtGui import QMouseEvent, QResizeEvent
from cutienator.QtWidgets import QAbstractSlider, QApplication, QDial
from cutienator.QtWidgets import QStyleOptionSlider, QWidget

from tests.charon_test import CharonTest


class TestQDial(CharonTest):
  """The functions of QDial."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDial()
    self.other = QDial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDial::tr(const char *s, const char *c, int n)
    self.assertAnswer(QDial.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QDial.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDial.tr('Hello World'), 'Hello World')
    self.assertAnswer(QDial.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDial::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_wrapping(self) -> None:
    """What 'wrapping' answers."""
    one, other = self.one, self.other
    #  bool QDial::wrapping() const
    self.assertAnswer(one.wrapping(), False)
    self.assertAnswer(other.wrapping(), False)

  def test_notch_size(self) -> None:
    """What 'notchSize' answers."""
    one, other = self.one, self.other
    #  int QDial::notchSize() const
    self.assertAnswer(one.notchSize(), 1)
    self.assertAnswer(other.notchSize(), 1)

  def test_notch_target(self) -> None:
    """What 'notchTarget' answers."""
    one, other = self.one, self.other
    #  qreal QDial::notchTarget() const
    self.assertAnswer(one.notchTarget(), 3.7)
    self.assertAnswer(other.notchTarget(), 3.7)

  def test_notches_visible(self) -> None:
    """What 'notchesVisible' answers."""
    one, other = self.one, self.other
    #  bool QDial::notchesVisible() const
    self.assertAnswer(one.notchesVisible(), False)
    self.assertAnswer(other.notchesVisible(), False)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QDial::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(100, 100))
    self.assertAnswer(other.sizeHint(), QSize(100, 100))

  def test_minimum_size_hint(self) -> None:
    """What 'minimumSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QDial::minimumSizeHint() const
    self.assertAnswer(one.minimumSizeHint(), QSize(50, 50))
    self.assertAnswer(other.minimumSizeHint(), QSize(50, 50))

  def test_set_notch_target(self) -> None:
    """What 'setNotchTarget' answers."""
    one, other = self.one, self.other
    #  void QDial::setNotchTarget(double target)
    one.setNotchTarget(1.5)
    self.assertAnswer(one.notchTarget(), 1.5)
    other.setNotchTarget(0.25)
    self.assertAnswer(other.notchTarget(), 0.25)

  def test_set_notches_visible(self) -> None:
    """What 'setNotchesVisible' answers."""
    one, other = self.one, self.other
    #  void QDial::setNotchesVisible(bool visible)
    one.setNotchesVisible(True)
    self.assertAnswer(one.notchesVisible(), True)
    other.setNotchesVisible(False)

  def test_set_wrapping(self) -> None:
    """What 'setWrapping' answers."""
    one, other = self.one, self.other
    #  void QDial::setWrapping(bool on)
    one.setWrapping(True)
    self.assertAnswer(one.wrapping(), True)
    other.setWrapping(False)

  def test_made(self) -> None:
    """What a new QDial answers."""
    #  QDial::QDial(QWidget *parent)
    parent = QWidget()
    made = QDial(parent)
    self.assertAnswer(made.notchSize(), 4)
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
    made = QDial(parent2)
    self.assertAnswer(made.notchSize(), 4)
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
    made = QDial()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QDial::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QDial::resizeEvent(QResizeEvent *re)
    re = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(re)
    re = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(re)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QDial::mousePressEvent(QMouseEvent *me)
    me = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(me)
    self.assertAnswer(one.isSliderDown(), True)
    self.assertAnswer(one.sliderPosition(), 32)
    self.assertAnswer(one.value(), 32)
    me = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(me)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QDial::mouseReleaseEvent(QMouseEvent *me)
    me = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(me)
    self.assertAnswer(one.sliderPosition(), 32)
    self.assertAnswer(one.value(), 32)
    me = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(me)
    self.assertAnswer(other.sliderPosition(), 32)
    self.assertAnswer(other.value(), 32)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QDial::mouseMoveEvent(QMouseEvent *me)
    me = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(me)
    self.assertAnswer(one.sliderPosition(), 32)
    self.assertAnswer(one.value(), 32)
    me = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(me)

  def test_slider_change(self) -> None:
    """What 'sliderChange' answers."""
    one, other = self.one, self.other
    #  void QDial::sliderChange(SliderChange change)
    one.sliderChange(QAbstractSlider.SliderChange.SliderOrientationChange)
    other.sliderChange(QAbstractSlider.SliderChange.SliderValueChange)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QDial::initStyleOption(QStyleOptionSlider *option) const
    option = QStyleOptionSlider()
    one.initStyleOption(option)
    option = QStyleOptionSlider()
    other.initStyleOption(option)

class TestQDialOfQt(TestQDial):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
