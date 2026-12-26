"""
TestQGraphicsSceneHelpEvent asks each function of QGraphicsSceneHelpEvent
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF
from cutienator.QtWidgets import QApplication, QGraphicsSceneHelpEvent

from tests.charon_test import CharonTest


class TestQGraphicsSceneHelpEvent(CharonTest):
  """The functions of QGraphicsSceneHelpEvent."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsSceneHelpEvent(QEvent.Type.GraphicsSceneHelp)
    self.other = QGraphicsSceneHelpEvent(QEvent.Type.GraphicsSceneHelp)

  def test_scene_pos(self) -> None:
    """What 'scenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneHelpEvent::scenePos() const
    self.assertAnswer(one.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.scenePos(), QPointF(0.0, 0.0))

  def test_screen_pos(self) -> None:
    """What 'screenPos' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsSceneHelpEvent::screenPos() const
    self.assertAnswer(one.screenPos(), QPoint(0, 0))
    self.assertAnswer(other.screenPos(), QPoint(0, 0))

  def test_set_scene_pos(self) -> None:
    """What 'setScenePos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneHelpEvent::setScenePos(const QPointF &pos)
    one.setScenePos(QPointF(1.5, -2.0))
    self.assertAnswer(one.scenePos(), QPointF(1.5, -2.0))
    other.setScenePos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.scenePos(), QPointF(-0.75, 3.25))

  def test_set_screen_pos(self) -> None:
    """What 'setScreenPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneHelpEvent::setScreenPos(const QPoint &pos)
    one.setScreenPos(QPoint(3, -4))
    self.assertAnswer(one.screenPos(), QPoint(3, -4))
    other.setScreenPos(QPoint(-7, 5))
    self.assertAnswer(other.screenPos(), QPoint(-7, 5))

  def test_made(self) -> None:
    """What a new QGraphicsSceneHelpEvent answers."""
    #  QGraphicsSceneHelpEvent::QGraphicsSceneHelpEvent(Type type)
    made = QGraphicsSceneHelpEvent(QEvent.Type.Timer)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QGraphicsSceneHelpEvent(QEvent.Type.MaxUser)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QGraphicsSceneHelpEvent()
    self.assertAnswer(made.type(), QEvent.Type.NULL)
