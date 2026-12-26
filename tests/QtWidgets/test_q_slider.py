"""
TestQSlider asks each function of QSlider what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPointF, QRect, QSize, Qt
from cutienator.QtGui import QMouseEvent, QPaintEvent
from cutienator.QtWidgets import QApplication, QSizePolicy, QSlider
from cutienator.QtWidgets import QStyleOptionSlider, QWidget

from tests.charon_test import CharonTest


class TestQSlider(CharonTest):
  """The functions of QSlider."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSlider()
    self.other = QSlider()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSlider::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSlider.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSlider.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSlider.tr('Hello World'), 'Hello World')
    self.assertAnswer(QSlider.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSlider::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_tick_position(self) -> None:
    """What 'tickPosition' answers."""
    one, other = self.one, self.other
    #  TickPosition QSlider::tickPosition() const
    self.assertAnswer(one.tickPosition(), QSlider.TickPosition.NoTicks)
    self.assertAnswer(other.tickPosition(), QSlider.TickPosition.NoTicks)

  def test_tick_interval(self) -> None:
    """What 'tickInterval' answers."""
    one, other = self.one, self.other
    #  int QSlider::tickInterval() const
    self.assertAnswer(one.tickInterval(), 0)
    self.assertAnswer(other.tickInterval(), 0)

  def test_set_tick_position(self) -> None:
    """What 'setTickPosition' answers."""
    one, other = self.one, self.other
    #  void QSlider::setTickPosition(TickPosition position)
    one.setTickPosition(QSlider.TickPosition.TicksAbove)
    self.assertAnswer(one.tickPosition(), QSlider.TickPosition.TicksAbove)
    other.setTickPosition(QSlider.TickPosition.TicksBothSides)
    self.assertAnswer(
        other.tickPosition(), QSlider.TickPosition.TicksBothSides)

  def test_set_tick_interval(self) -> None:
    """What 'setTickInterval' answers."""
    one, other = self.one, self.other
    #  void QSlider::setTickInterval(int ti)
    one.setTickInterval(2)
    self.assertAnswer(one.tickInterval(), 2)
    other.setTickInterval(3)
    self.assertAnswer(other.tickInterval(), 3)

  def test_made(self) -> None:
    """What a new QSlider answers."""
    #  QSlider::QSlider(QWidget *parent)
    parent = QWidget()
    made = QSlider(parent)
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
    made = QSlider(parent2)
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
    made = QSlider()
    #  QSlider::QSlider(Qt::Orientation orientation, QWidget *parent)
    parent3 = QWidget()
    made = QSlider(Qt.Orientation.Horizontal, parent3)
    self.assertAnswer(made.orientation(), Qt.Orientation.Horizontal)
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
    self.assertAnswer(
        made.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(7),
            QSizePolicy.Policy(0),
            QSizePolicy.ControlType(2048)))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent4 = QWidget()
    made = QSlider(Qt.Orientation.Vertical, parent4)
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
    made = QSlider(Qt.Orientation.Horizontal)
    self.assertAnswer(made.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(
        made.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(7),
            QSizePolicy.Policy(0),
            QSizePolicy.ControlType(2048)))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QSlider::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QSlider::paintEvent(QPaintEvent *ev)
    ev = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(ev)
    ev = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(ev)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QSlider::mousePressEvent(QMouseEvent *ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(ev)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QSlider::mouseReleaseEvent(QMouseEvent *ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(ev)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QSlider::mouseMoveEvent(QMouseEvent *ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(ev)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QSlider::initStyleOption(QStyleOptionSlider *option) const
    option = QStyleOptionSlider()
    one.initStyleOption(option)
    option = QStyleOptionSlider()
    other.initStyleOption(option)

class TestQSliderOfQt(TestQSlider):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
