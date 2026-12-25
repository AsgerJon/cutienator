"""
TestQGestureEvent asks each function of QGestureEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QPointF, Qt
from cutienator.QtWidgets import QApplication, QGesture, QGestureEvent
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQGestureEvent(CharonTest):
  """The functions of QGestureEvent."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGestureEvent(QList[QGesture]([QGesture(), QGesture()]))
    self.other = QGestureEvent(QList[QGesture]([QGesture(), QGesture()]))

  def test_gestures(self) -> None:
    """What 'gestures' answers."""
    one, other = self.one, self.other
    #  QList<QGesture *> QGestureEvent::gestures() const
    self.assertEqual(len(one.gestures()), 2)
    self.assertEqual(len(other.gestures()), 2)

  def test_gesture(self) -> None:
    """What 'gesture' answers."""
    one, other = self.one, self.other
    #  QGesture *QGestureEvent::gesture(Qt::GestureType type) const
    self.assertIsNone(one.gesture(Qt.GestureType.TapGesture))
    self.assertIs(
        type(other.gesture(Qt.GestureType.CustomGesture)), QGesture)

  def test_active_gestures(self) -> None:
    """What 'activeGestures' answers."""
    one, other = self.one, self.other
    #  QList<QGesture *> QGestureEvent::activeGestures() const
    self.assertEqual(len(one.activeGestures()), 2)
    self.assertEqual(len(other.activeGestures()), 2)

  def test_canceled_gestures(self) -> None:
    """What 'canceledGestures' answers."""
    one, other = self.one, self.other
    #  QList<QGesture *> QGestureEvent::canceledGestures() const
    self.assertEqual(len(one.canceledGestures()), 0)
    self.assertEqual(len(other.canceledGestures()), 0)

  def test_is_accepted(self) -> None:
    """What 'isAccepted' answers."""
    one, other = self.one, self.other
    #  bool QGestureEvent::isAccepted(QGesture *a0) const
    a0 = QGesture()
    self.assertAnswer(one.isAccepted(a0), True)
    a02 = QGesture()
    self.assertAnswer(other.isAccepted(a02), True)
    a03 = QGesture()
    self.assertAnswer(one.isAccepted(a03), True)
    a04 = QGesture()
    self.assertAnswer(other.isAccepted(a04), True)
    #  bool QGestureEvent::isAccepted(Qt::GestureType a0) const
    self.assertAnswer(one.isAccepted(Qt.GestureType.TapGesture), True)
    self.assertAnswer(other.isAccepted(Qt.GestureType.CustomGesture), True)
    self.assertAnswer(one.isAccepted(Qt.GestureType.PinchGesture), True)
    self.assertAnswer(other.isAccepted(Qt.GestureType.PanGesture), True)
    #  bool QEvent::isAccepted() const
    self.assertAnswer(one.isAccepted(), True)
    self.assertAnswer(other.isAccepted(), True)

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QGestureEvent::widget() const
    self.assertIsNone(one.widget())
    self.assertIsNone(other.widget())

  def test_map_to_graphics_scene(self) -> None:
    """What 'mapToGraphicsScene' answers."""
    one, other = self.one, self.other
    #  QPointF QGestureEvent::mapToGraphicsScene(const QPointF &gesturePoint)
    #      const
    self.assertAnswer(
        one.mapToGraphicsScene(QPointF(1.5, -2.0)), QPointF(0.0, 0.0))
    self.assertAnswer(
        other.mapToGraphicsScene(QPointF(-0.75, 3.25)), QPointF(0.0, 0.0))

  def test_set_accepted(self) -> None:
    """What 'setAccepted' answers."""
    one, other = self.one, self.other
    #  void QGestureEvent::setAccepted(QGesture *a0, bool a1)
    a0 = QGesture()
    one.setAccepted(a0, True)
    a02 = QGesture()
    other.setAccepted(a02, False)
    #  void QGestureEvent::setAccepted(Qt::GestureType a0, bool a1)
    one.setAccepted(Qt.GestureType.TapGesture, True)
    other.setAccepted(Qt.GestureType.CustomGesture, False)

  def test_set_widget(self) -> None:
    """What 'setWidget' answers."""
    one, other = self.one, self.other
    #  void QGestureEvent::setWidget(QWidget *widget)
    widget = QWidget()
    one.setWidget(widget)
    widget2 = QWidget()
    other.setWidget(widget2)

  def test_made(self) -> None:
    """What a new QGestureEvent answers."""
    one, other = self.one, self.other
    #  QGestureEvent::QGestureEvent(const QList<QGesture *> &gestures)
    made = QGestureEvent(QList[QGesture]([QGesture(), QGesture()]))
    made = QGestureEvent(QList[QGesture]([QGesture(), QGesture()]))
    #  QGestureEvent::QGestureEvent(const QGestureEvent &other)
    made = QGestureEvent(other)
    made = QGestureEvent(one)

  def test_accept(self) -> None:
    """What 'accept' answers."""
    one, other = self.one, self.other
    #  void QGestureEvent::accept(QGesture *a0)
    a0 = QGesture()
    one.accept(a0)
    a02 = QGesture()
    other.accept(a02)
    #  void QGestureEvent::accept(Qt::GestureType a0)
    one.accept(Qt.GestureType.TapGesture)
    other.accept(Qt.GestureType.CustomGesture)
    #  void QEvent::accept()
    one.accept()
    other.accept()

  def test_ignore(self) -> None:
    """What 'ignore' answers."""
    one, other = self.one, self.other
    #  void QGestureEvent::ignore(QGesture *a0)
    a0 = QGesture()
    one.ignore(a0)
    a02 = QGesture()
    other.ignore(a02)
    #  void QGestureEvent::ignore(Qt::GestureType a0)
    one.ignore(Qt.GestureType.TapGesture)
    other.ignore(Qt.GestureType.CustomGesture)
    #  void QEvent::ignore()
    one.ignore()
    other.ignore()
