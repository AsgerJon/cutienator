"""
TestQTouchEvent asks each function of QTouchEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent
from cutienator.QtGui import QEventPoint, QGuiApplication, QTouchEvent

from tests.charon_test import CharonTest


class TestQTouchEvent(CharonTest):
  """The functions of QTouchEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTouchEvent(QEvent.Type.Timer)
    self.other = QTouchEvent(QEvent.Type.MaxUser)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QTouchEvent *QTouchEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  QObject *QTouchEvent::target() const
    self.assertIsNone(one.target())
    self.assertIsNone(other.target())

  def test_touch_point_states(self) -> None:
    """What 'touchPointStates' answers."""
    one, other = self.one, self.other
    #  QEventPoint::States QTouchEvent::touchPointStates() const
    self.assertAnswer(one.touchPointStates(), QEventPoint.States.Unknown)
    self.assertAnswer(other.touchPointStates(), QEventPoint.States.Unknown)

  def test_is_begin_event(self) -> None:
    """What 'isBeginEvent' answers."""
    one, other = self.one, self.other
    #  bool QTouchEvent::isBeginEvent() const
    self.assertAnswer(one.isBeginEvent(), False)
    self.assertAnswer(other.isBeginEvent(), False)

  def test_is_update_event(self) -> None:
    """What 'isUpdateEvent' answers."""
    one, other = self.one, self.other
    #  bool QTouchEvent::isUpdateEvent() const
    self.assertAnswer(one.isUpdateEvent(), True)
    self.assertAnswer(other.isUpdateEvent(), True)

  def test_is_end_event(self) -> None:
    """What 'isEndEvent' answers."""
    one, other = self.one, self.other
    #  bool QTouchEvent::isEndEvent() const
    self.assertAnswer(one.isEndEvent(), False)
    self.assertAnswer(other.isEndEvent(), False)
