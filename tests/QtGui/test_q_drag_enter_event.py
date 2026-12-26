"""
TestQDragEnterEvent asks each function of QDragEnterEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMimeData, QPoint, QPointF, QRect, Qt
from cutienator.QtGui import QDragEnterEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQDragEnterEvent(CharonTest):
  """The functions of QDragEnterEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    self.other = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QDragEnterEvent *QDragEnterEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_made(self) -> None:
    """What a new QDragEnterEvent answers."""
    one, other = self.one, self.other
    #  QDragEnterEvent::QDragEnterEvent(const QDragEnterEvent &a0)
    made = QDragEnterEvent(other)
    made = QDragEnterEvent(one)
    #  QDragEnterEvent::QDragEnterEvent(const QPoint &pos, Qt::DropActions
    #      actions, const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers)
    data5 = QMimeData()
    made = QDragEnterEvent(
        QPoint(3, -4),
        Qt.DropActions.CopyAction,
        data5,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.answerRect(), QRect(3, -4, 1, 1))
    self.assertAnswer(made.pos(), QPoint(3, -4))
    self.assertAnswer(made.posF(), QPointF(3.0, -4.0))
    self.assertAnswer(
        made.keyboardModifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.position(), QPointF(3.0, -4.0))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    data6 = QMimeData()
    made = QDragEnterEvent(
        QPoint(-7, 5),
        Qt.DropActions.TargetMoveAction,
        data6,
        Qt.MouseButtons.MouseButtonMask,
        Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.answerRect(), QRect(-7, 5, 1, 1))
    self.assertAnswer(made.pos(), QPoint(-7, 5))
    self.assertAnswer(made.posF(), QPointF(-7.0, 5.0))
    self.assertAnswer(made.mouseButtons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(
        made.keyboardModifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.position(), QPointF(-7.0, 5.0))
    self.assertAnswer(made.buttons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        made.possibleActions(), Qt.DropActions.TargetMoveAction)
    self.assertAnswer(made.proposedAction(), Qt.DropAction.MoveAction)
    self.assertAnswer(made.dropAction(), Qt.DropAction.MoveAction)
    #  QDragEnterEvent::QDragEnterEvent(QPointF pos, Qt::DropActions actions,
    #      const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers)
    data7 = QMimeData()
    made = QDragEnterEvent(
        QPointF(1.5, -2.0),
        Qt.DropActions.CopyAction,
        data7,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.answerRect(), QRect(2, -2, 1, 1))
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.keyboardModifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    data8 = QMimeData()
    made = QDragEnterEvent(
        QPointF(-0.75, 3.25),
        Qt.DropActions.TargetMoveAction,
        data8,
        Qt.MouseButtons.MouseButtonMask,
        Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.answerRect(), QRect(-1, 3, 1, 1))
    self.assertAnswer(made.pos(), QPoint(-1, 3))
    self.assertAnswer(made.posF(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.mouseButtons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(
        made.keyboardModifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.buttons(), Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(
        made.modifiers(), Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertAnswer(
        made.possibleActions(), Qt.DropActions.TargetMoveAction)
    self.assertAnswer(made.proposedAction(), Qt.DropAction.MoveAction)
    self.assertAnswer(made.dropAction(), Qt.DropAction.MoveAction)

class TestQDragEnterEventOfQt(TestQDragEnterEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
