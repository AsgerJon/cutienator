"""
TestQGraphicsSceneDragDropEvent asks each function of
QGraphicsSceneDragDropEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMimeData, QPoint, QPointF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsSceneDragDropEvent
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQGraphicsSceneDragDropEvent(CharonTest):
  """The functions of QGraphicsSceneDragDropEvent."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsSceneDragDropEvent(
        QEvent.Type.GraphicsSceneDragEnter)
    self.other = QGraphicsSceneDragDropEvent(
        QEvent.Type.GraphicsSceneDragEnter)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneDragDropEvent::pos() const
    self.assertAnswer(one.pos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.pos(), QPointF(0.0, 0.0))

  def test_scene_pos(self) -> None:
    """What 'scenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsSceneDragDropEvent::scenePos() const
    self.assertAnswer(one.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.scenePos(), QPointF(0.0, 0.0))

  def test_screen_pos(self) -> None:
    """What 'screenPos' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsSceneDragDropEvent::screenPos() const
    self.assertAnswer(one.screenPos(), QPoint(0, 0))
    self.assertAnswer(other.screenPos(), QPoint(0, 0))

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButtons QGraphicsSceneDragDropEvent::buttons() const
    self.assertAnswer(one.buttons(), Qt.MouseButtons.NoButton)
    self.assertAnswer(other.buttons(), Qt.MouseButtons.NoButton)

  def test_modifiers(self) -> None:
    """What 'modifiers' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QGraphicsSceneDragDropEvent::modifiers() const
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(other.modifiers(), Qt.KeyboardModifiers.NoModifier)

  def test_possible_actions(self) -> None:
    """What 'possibleActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QGraphicsSceneDragDropEvent::possibleActions() const
    self.assertAnswer(one.possibleActions(), Qt.DropActions.IgnoreAction)
    self.assertAnswer(other.possibleActions(), Qt.DropActions.IgnoreAction)

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QWidget *QGraphicsSceneDragDropEvent::source() const
    self.assertIsNone(one.source())
    self.assertIsNone(other.source())

  def test_mime_data(self) -> None:
    """What 'mimeData' answers."""
    one, other = self.one, self.other
    #  const QMimeData *QGraphicsSceneDragDropEvent::mimeData() const
    self.assertIsNone(one.mimeData())
    self.assertIsNone(other.mimeData())

  def test_set_pos(self) -> None:
    """What 'setPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::setPos(const QPointF &pos)
    one.setPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.pos(), QPointF(1.5, -2.0))
    other.setPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.pos(), QPointF(-0.75, 3.25))

  def test_set_scene_pos(self) -> None:
    """What 'setScenePos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::setScenePos(const QPointF &pos)
    one.setScenePos(QPointF(1.5, -2.0))
    self.assertAnswer(one.scenePos(), QPointF(1.5, -2.0))
    other.setScenePos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.scenePos(), QPointF(-0.75, 3.25))

  def test_set_screen_pos(self) -> None:
    """What 'setScreenPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::setScreenPos(const QPoint &pos)
    one.setScreenPos(QPoint(3, -4))
    self.assertAnswer(one.screenPos(), QPoint(3, -4))
    other.setScreenPos(QPoint(-7, 5))
    self.assertAnswer(other.screenPos(), QPoint(-7, 5))

  def test_set_buttons(self) -> None:
    """What 'setButtons' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::setButtons(Qt::MouseButtons buttons)
    one.setButtons(Qt.MouseButtons.LeftButton)
    self.assertAnswer(one.buttons(), Qt.MouseButtons.LeftButton)
    other.setButtons(Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(other.buttons(), Qt.MouseButtons.MouseButtonMask)

  def test_set_modifiers(self) -> None:
    """What 'setModifiers' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::setModifiers(Qt::KeyboardModifiers
    #      modifiers)
    one.setModifiers(Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    other.setModifiers(Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        other.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)

  def test_set_possible_actions(self) -> None:
    """What 'setPossibleActions' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::setPossibleActions(Qt::DropActions
    #      actions)
    one.setPossibleActions(Qt.DropActions.CopyAction)
    self.assertAnswer(one.possibleActions(), Qt.DropActions.CopyAction)
    other.setPossibleActions(Qt.DropActions.TargetMoveAction)
    self.assertAnswer(
        other.possibleActions(), Qt.DropActions.TargetMoveAction)

  def test_set_proposed_action(self) -> None:
    """What 'setProposedAction' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::setProposedAction(Qt::DropAction
    #      action)
    one.setProposedAction(Qt.DropAction.CopyAction)
    self.assertAnswer(one.proposedAction(), Qt.DropAction.CopyAction)
    other.setProposedAction(Qt.DropAction.TargetMoveAction)
    self.assertAnswer(other.proposedAction(), Qt.DropAction.TargetMoveAction)

  def test_set_drop_action(self) -> None:
    """What 'setDropAction' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::setDropAction(Qt::DropAction action)
    one.setDropAction(Qt.DropAction.CopyAction)
    self.assertAnswer(one.dropAction(), Qt.DropAction.CopyAction)
    other.setDropAction(Qt.DropAction.TargetMoveAction)
    self.assertAnswer(other.dropAction(), Qt.DropAction.TargetMoveAction)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::setSource(QWidget *source)
    source = QWidget()
    one.setSource(source)
    source2 = QWidget()
    other.setSource(source2)

  def test_set_mime_data(self) -> None:
    """What 'setMimeData' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::setMimeData(const QMimeData *data)
    data = QMimeData()
    one.setMimeData(data)
    data2 = QMimeData()
    other.setMimeData(data2)

  def test_made(self) -> None:
    """What a new QGraphicsSceneDragDropEvent answers."""
    #  QGraphicsSceneDragDropEvent::QGraphicsSceneDragDropEvent(Type type)
    made = QGraphicsSceneDragDropEvent(QEvent.Type.Timer)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QGraphicsSceneDragDropEvent(QEvent.Type.MaxUser)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QGraphicsSceneDragDropEvent()
    self.assertAnswer(made.type(), QEvent.Type.NULL)

  def test_accept_proposed_action(self) -> None:
    """What 'acceptProposedAction' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneDragDropEvent::acceptProposedAction()
    one.acceptProposedAction()
    other.acceptProposedAction()
