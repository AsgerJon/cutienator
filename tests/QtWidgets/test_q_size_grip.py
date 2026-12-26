"""
TestQSizeGrip asks each function of QSizeGrip what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPoint, QPointF, QRect, Qt
from cutienator.QtGui import QHideEvent, QMouseEvent, QMoveEvent, QPaintEvent
from cutienator.QtGui import QShowEvent
from cutienator.QtWidgets import QApplication, QSizeGrip, QWidget

from tests.charon_test import CharonTest


class TestQSizeGrip(CharonTest):
  """The functions of QSizeGrip."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSizeGrip(QWidget())
    self.other = QSizeGrip(QWidget())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSizeGrip::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSizeGrip.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSizeGrip.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSizeGrip.tr('Hello World'), 'Hello World')
    self.assertAnswer(QSizeGrip.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSizeGrip::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QSizeGrip::setVisible(bool a0)
    one.setVisible(True)
    self.assertAnswer(one.widthMM(), 4)
    self.assertAnswer(one.heightMM(), 4)
    other.setVisible(False)
    self.assertAnswer(other.isHidden(), True)

  def test_made(self) -> None:
    """What a new QSizeGrip answers."""
    #  QSizeGrip::QSizeGrip(QWidget *parent)
    parent3 = QWidget()
    made = QSizeGrip(parent3)
    parent4 = QWidget()
    made = QSizeGrip(parent4)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QSizeGrip::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QSizeGrip::mousePressEvent(QMouseEvent *a0)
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
    #  void QSizeGrip::mouseMoveEvent(QMouseEvent *a0)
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

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QSizeGrip::mouseReleaseEvent(QMouseEvent *mouseEvent)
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

  def test_move_event(self) -> None:
    """What 'moveEvent' answers."""
    one, other = self.one, self.other
    #  void QSizeGrip::moveEvent(QMoveEvent *moveEvent)
    moveEvent = QMoveEvent(QPoint(4, 3), QPoint(2, 1))
    one.moveEvent(moveEvent)
    moveEvent = QMoveEvent(QPoint(25, 15), QPoint(4, 3))
    other.moveEvent(moveEvent)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QSizeGrip::showEvent(QShowEvent *showEvent)
    showEvent = QShowEvent()
    one.showEvent(showEvent)
    showEvent = QShowEvent()
    other.showEvent(showEvent)

  def test_hide_event(self) -> None:
    """What 'hideEvent' answers."""
    one, other = self.one, self.other
    #  void QSizeGrip::hideEvent(QHideEvent *hideEvent)
    hideEvent = QHideEvent()
    one.hideEvent(hideEvent)
    hideEvent = QHideEvent()
    other.hideEvent(hideEvent)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QSizeGrip::eventFilter(QObject *a0, QEvent *a1)
    a0 = QObject()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(a0, a1), False)
    a02 = QObject()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(a02, a1), False)
    a03 = QObject()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(a03, a1), False)
    a04 = QObject()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(a04, a1), False)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QSizeGrip::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

class TestQSizeGripOfQt(TestQSizeGrip):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
