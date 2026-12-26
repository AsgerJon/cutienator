"""
TestQGraphicsSceneContextMenuEvent asks each function of
QGraphicsSceneContextMenuEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsSceneContextMenuEvent

from tests.charon_test import CharonTest


class TestQGraphicsSceneContextMenuEvent(CharonTest):
  """The functions of QGraphicsSceneContextMenuEvent."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsSceneContextMenuEvent(
        QEvent.Type.GraphicsSceneContextMenu)
    self.other = QGraphicsSceneContextMenuEvent(
        QEvent.Type.GraphicsSceneContextMenu)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneContextMenuEvent::pos() const
    self.assertAnswer(one.pos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.pos(), QPointF(0.0, 0.0))

  def test_scene_pos(self) -> None:
    """What 'scenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneContextMenuEvent::scenePos() const
    self.assertAnswer(one.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.scenePos(), QPointF(0.0, 0.0))

  def test_screen_pos(self) -> None:
    """What 'screenPos' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsSceneContextMenuEvent::screenPos() const
    self.assertAnswer(one.screenPos(), QPoint(0, 0))
    self.assertAnswer(other.screenPos(), QPoint(0, 0))

  def test_modifiers(self) -> None:
    """What 'modifiers' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QGraphicsSceneContextMenuEvent::modifiers()
    #      const
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(other.modifiers(), Qt.KeyboardModifiers.NoModifier)

  def test_reason(self) -> None:
    """What 'reason' answers."""
    one, other = self.one, self.other
    #  Reason QGraphicsSceneContextMenuEvent::reason() const
    self.assertAnswer(
        one.reason(), QGraphicsSceneContextMenuEvent.Reason.Other)
    self.assertAnswer(
        other.reason(), QGraphicsSceneContextMenuEvent.Reason.Other)

  def test_set_pos(self) -> None:
    """What 'setPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneContextMenuEvent::setPos(const QPointF &pos)
    one.setPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.pos(), QPointF(1.5, -2.0))
    other.setPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.pos(), QPointF(-0.75, 3.25))

  def test_set_scene_pos(self) -> None:
    """What 'setScenePos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneContextMenuEvent::setScenePos(const QPointF &pos)
    one.setScenePos(QPointF(1.5, -2.0))
    self.assertAnswer(one.scenePos(), QPointF(1.5, -2.0))
    other.setScenePos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.scenePos(), QPointF(-0.75, 3.25))

  def test_set_screen_pos(self) -> None:
    """What 'setScreenPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneContextMenuEvent::setScreenPos(const QPoint &pos)
    one.setScreenPos(QPoint(3, -4))
    self.assertAnswer(one.screenPos(), QPoint(3, -4))
    other.setScreenPos(QPoint(-7, 5))
    self.assertAnswer(other.screenPos(), QPoint(-7, 5))

  def test_set_modifiers(self) -> None:
    """What 'setModifiers' answers."""
    one, other = self.one, self.other
    #  void
    #      QGraphicsSceneContextMenuEvent::setModifiers(Qt::KeyboardModifiers
    #      modifiers)
    one.setModifiers(Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    other.setModifiers(Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        other.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)

  def test_set_reason(self) -> None:
    """What 'setReason' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneContextMenuEvent::setReason(Reason reason)
    one.setReason(QGraphicsSceneContextMenuEvent.Reason.Keyboard)
    self.assertAnswer(
        one.reason(), QGraphicsSceneContextMenuEvent.Reason.Keyboard)
    other.setReason(QGraphicsSceneContextMenuEvent.Reason.Other)

  def test_made(self) -> None:
    """What a new QGraphicsSceneContextMenuEvent answers."""
    #  QGraphicsSceneContextMenuEvent::QGraphicsSceneContextMenuEvent(Type
    #      type)
    made = QGraphicsSceneContextMenuEvent(QEvent.Type.Timer)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QGraphicsSceneContextMenuEvent(QEvent.Type.MaxUser)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QGraphicsSceneContextMenuEvent()
    self.assertAnswer(made.type(), QEvent.Type.NULL)
