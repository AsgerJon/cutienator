"""
TestQGraphicsSceneHoverEvent asks each function of QGraphicsSceneHoverEvent
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsSceneHoverEvent

from tests.charon_test import CharonTest


class TestQGraphicsSceneHoverEvent(CharonTest):
  """The functions of QGraphicsSceneHoverEvent."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    self.other = QGraphicsSceneHoverEvent(
        QEvent.Type.GraphicsSceneHoverLeave)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneHoverEvent::pos() const
    self.assertAnswer(one.pos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.pos(), QPointF(0.0, 0.0))

  def test_scene_pos(self) -> None:
    """What 'scenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneHoverEvent::scenePos() const
    self.assertAnswer(one.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.scenePos(), QPointF(0.0, 0.0))

  def test_screen_pos(self) -> None:
    """What 'screenPos' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsSceneHoverEvent::screenPos() const
    self.assertAnswer(one.screenPos(), QPoint(0, 0))
    self.assertAnswer(other.screenPos(), QPoint(0, 0))

  def test_last_pos(self) -> None:
    """What 'lastPos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneHoverEvent::lastPos() const
    self.assertAnswer(one.lastPos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.lastPos(), QPointF(0.0, 0.0))

  def test_last_scene_pos(self) -> None:
    """What 'lastScenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneHoverEvent::lastScenePos() const
    self.assertAnswer(one.lastScenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.lastScenePos(), QPointF(0.0, 0.0))

  def test_last_screen_pos(self) -> None:
    """What 'lastScreenPos' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsSceneHoverEvent::lastScreenPos() const
    self.assertAnswer(one.lastScreenPos(), QPoint(0, 0))
    self.assertAnswer(other.lastScreenPos(), QPoint(0, 0))

  def test_modifiers(self) -> None:
    """What 'modifiers' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QGraphicsSceneHoverEvent::modifiers() const
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(other.modifiers(), Qt.KeyboardModifiers.NoModifier)

  def test_set_pos(self) -> None:
    """What 'setPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneHoverEvent::setPos(const QPointF &pos)
    one.setPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.pos(), QPointF(1.5, -2.0))
    other.setPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.pos(), QPointF(-0.75, 3.25))

  def test_set_scene_pos(self) -> None:
    """What 'setScenePos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneHoverEvent::setScenePos(const QPointF &pos)
    one.setScenePos(QPointF(1.5, -2.0))
    self.assertAnswer(one.scenePos(), QPointF(1.5, -2.0))
    other.setScenePos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.scenePos(), QPointF(-0.75, 3.25))

  def test_set_screen_pos(self) -> None:
    """What 'setScreenPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneHoverEvent::setScreenPos(const QPoint &pos)
    one.setScreenPos(QPoint(3, -4))
    self.assertAnswer(one.screenPos(), QPoint(3, -4))
    other.setScreenPos(QPoint(-7, 5))
    self.assertAnswer(other.screenPos(), QPoint(-7, 5))

  def test_set_last_pos(self) -> None:
    """What 'setLastPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneHoverEvent::setLastPos(const QPointF &pos)
    one.setLastPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.lastPos(), QPointF(1.5, -2.0))
    other.setLastPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.lastPos(), QPointF(-0.75, 3.25))

  def test_set_last_scene_pos(self) -> None:
    """What 'setLastScenePos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneHoverEvent::setLastScenePos(const QPointF &pos)
    one.setLastScenePos(QPointF(1.5, -2.0))
    self.assertAnswer(one.lastScenePos(), QPointF(1.5, -2.0))
    other.setLastScenePos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.lastScenePos(), QPointF(-0.75, 3.25))

  def test_set_last_screen_pos(self) -> None:
    """What 'setLastScreenPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneHoverEvent::setLastScreenPos(const QPoint &pos)
    one.setLastScreenPos(QPoint(3, -4))
    self.assertAnswer(one.lastScreenPos(), QPoint(3, -4))
    other.setLastScreenPos(QPoint(-7, 5))
    self.assertAnswer(other.lastScreenPos(), QPoint(-7, 5))

  def test_set_modifiers(self) -> None:
    """What 'setModifiers' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneHoverEvent::setModifiers(Qt::KeyboardModifiers
    #      modifiers)
    one.setModifiers(Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    other.setModifiers(Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        other.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)

  def test_made(self) -> None:
    """What a new QGraphicsSceneHoverEvent answers."""
    #  QGraphicsSceneHoverEvent::QGraphicsSceneHoverEvent(Type type)
    made = QGraphicsSceneHoverEvent(QEvent.Type.Timer)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QGraphicsSceneHoverEvent(QEvent.Type.MaxUser)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QGraphicsSceneHoverEvent()
    self.assertAnswer(made.type(), QEvent.Type.NULL)
