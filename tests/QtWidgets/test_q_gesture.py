"""
TestQGesture asks each function of QGesture what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF, Qt
from cutienator.QtWidgets import QApplication, QGesture

from tests.charon_test import CharonTest


class TestQGesture(CharonTest):
  """The functions of QGesture."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGesture()
    self.other = QGesture()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGesture::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGesture.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QGesture.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGesture.tr('Hello World'), 'Hello World')
    self.assertAnswer(QGesture.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGesture::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_gesture_type(self) -> None:
    """What 'gestureType' answers."""
    one, other = self.one, self.other
    #  Qt::GestureType QGesture::gestureType() const
    self.assertAnswer(one.gestureType(), Qt.GestureType.CustomGesture)
    self.assertAnswer(other.gestureType(), Qt.GestureType.CustomGesture)

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  Qt::GestureState QGesture::state() const
    self.assertAnswer(one.state(), Qt.GestureState.NoGesture)
    self.assertAnswer(other.state(), Qt.GestureState.NoGesture)

  def test_hot_spot(self) -> None:
    """What 'hotSpot' answers."""
    one, other = self.one, self.other
    #  QPointF QGesture::hotSpot() const
    self.assertAnswer(one.hotSpot(), QPointF(0.0, 0.0))
    self.assertAnswer(other.hotSpot(), QPointF(0.0, 0.0))

  def test_has_hot_spot(self) -> None:
    """What 'hasHotSpot' answers."""
    one, other = self.one, self.other
    #  bool QGesture::hasHotSpot() const
    self.assertAnswer(one.hasHotSpot(), False)
    self.assertAnswer(other.hasHotSpot(), False)

  def test_gesture_cancel_policy(self) -> None:
    """What 'gestureCancelPolicy' answers."""
    one, other = self.one, self.other
    #  GestureCancelPolicy QGesture::gestureCancelPolicy() const
    self.assertAnswer(
        one.gestureCancelPolicy(), QGesture.GestureCancelPolicy.CancelNone)
    self.assertAnswer(
        other.gestureCancelPolicy(), QGesture.GestureCancelPolicy.CancelNone)

  def test_set_hot_spot(self) -> None:
    """What 'setHotSpot' answers."""
    one, other = self.one, self.other
    #  void QGesture::setHotSpot(const QPointF &value)
    one.setHotSpot(QPointF(1.5, -2.0))
    self.assertAnswer(one.hotSpot(), QPointF(1.5, -2.0))
    self.assertAnswer(one.hasHotSpot(), True)
    other.setHotSpot(QPointF(-0.75, 3.25))
    self.assertAnswer(other.hotSpot(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.hasHotSpot(), True)

  def test_set_gesture_cancel_policy(self) -> None:
    """What 'setGestureCancelPolicy' answers."""
    one, other = self.one, self.other
    #  void QGesture::setGestureCancelPolicy(GestureCancelPolicy policy)
    one.setGestureCancelPolicy(
        QGesture.GestureCancelPolicy.CancelAllInContext)
    self.assertAnswer(
        one.gestureCancelPolicy(),
        QGesture.GestureCancelPolicy.CancelAllInContext)
    other.setGestureCancelPolicy(
        QGesture.GestureCancelPolicy.CancelAllInContext)
    self.assertAnswer(
        other.gestureCancelPolicy(),
        QGesture.GestureCancelPolicy.CancelAllInContext)

  def test_made(self) -> None:
    """What a new QGesture answers."""
    #  QGesture::QGesture(QObject *parent)
    parent = QObject()
    made = QGesture(parent)
    parent2 = QObject()
    made = QGesture(parent2)
    made = QGesture()

  def test_unset_hot_spot(self) -> None:
    """What 'unsetHotSpot' answers."""
    one, other = self.one, self.other
    #  void QGesture::unsetHotSpot()
    one.unsetHotSpot()
    other.unsetHotSpot()
