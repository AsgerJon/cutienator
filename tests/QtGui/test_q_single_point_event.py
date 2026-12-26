"""
TestQSinglePointEvent asks each function of QSinglePointEvent what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF, Qt
from cutienator.QtGui import QEnterEvent, QGuiApplication, QSinglePointEvent

from tests.charon_test import CharonTest


class TestQSinglePointEvent(CharonTest):
  """The functions of QSinglePointEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEnterEvent(
        QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    self.other = QEnterEvent(
        QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QSinglePointEvent *QSinglePointEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_button(self) -> None:
    """What 'button' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButton QSinglePointEvent::button() const
    self.assertAnswer(one.button(), Qt.MouseButton.NoButton)
    self.assertAnswer(other.button(), Qt.MouseButton.NoButton)

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButtons QSinglePointEvent::buttons() const
    self.assertAnswer(one.buttons(), Qt.MouseButtons.NoButton)
    self.assertAnswer(other.buttons(), Qt.MouseButtons.NoButton)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPointF QSinglePointEvent::position() const
    self.assertAnswer(one.position(), QPointF(1.5, -2.0))
    self.assertAnswer(other.position(), QPointF(-0.75, 3.25))

  def test_scene_position(self) -> None:
    """What 'scenePosition' answers."""
    one, other = self.one, self.other
    #  QPointF QSinglePointEvent::scenePosition() const
    self.assertAnswer(one.scenePosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.scenePosition(), QPointF(4.0, 0.5))

  def test_global_position(self) -> None:
    """What 'globalPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QSinglePointEvent::globalPosition() const
    self.assertAnswer(one.globalPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(other.globalPosition(), QPointF(1.5, -2.0))

  def test_is_begin_event(self) -> None:
    """What 'isBeginEvent' answers."""
    one, other = self.one, self.other
    #  bool QSinglePointEvent::isBeginEvent() const
    self.assertAnswer(one.isBeginEvent(), False)
    self.assertAnswer(other.isBeginEvent(), False)

  def test_is_update_event(self) -> None:
    """What 'isUpdateEvent' answers."""
    one, other = self.one, self.other
    #  bool QSinglePointEvent::isUpdateEvent() const
    self.assertAnswer(one.isUpdateEvent(), True)
    self.assertAnswer(other.isUpdateEvent(), True)

  def test_is_end_event(self) -> None:
    """What 'isEndEvent' answers."""
    one, other = self.one, self.other
    #  bool QSinglePointEvent::isEndEvent() const
    self.assertAnswer(one.isEndEvent(), False)
    self.assertAnswer(other.isEndEvent(), False)

  def test_exclusive_point_grabber(self) -> None:
    """What 'exclusivePointGrabber' answers."""
    one, other = self.one, self.other
    #  QObject *QSinglePointEvent::exclusivePointGrabber() const
    self.assertIsNone(one.exclusivePointGrabber())
    self.assertIsNone(other.exclusivePointGrabber())

  def test_set_exclusive_point_grabber(self) -> None:
    """What 'setExclusivePointGrabber' answers."""
    one, other = self.one, self.other
    #  void QSinglePointEvent::setExclusivePointGrabber(QObject
    #      *exclusiveGrabber)
    exclusiveGrabber = QObject()
    one.setExclusivePointGrabber(exclusiveGrabber)
    self.assertAnswer(one.allPointsGrabbed(), True)
    exclusiveGrabber2 = QObject()
    other.setExclusivePointGrabber(exclusiveGrabber2)
    self.assertAnswer(other.allPointsGrabbed(), True)
