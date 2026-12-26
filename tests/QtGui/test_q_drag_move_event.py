"""
TestQDragMoveEvent asks each function of QDragMoveEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMimeData, QPoint, QPointF, QRect, Qt
from cutienator.QtGui import QDragMoveEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQDragMoveEvent(CharonTest):
  """The functions of QDragMoveEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    self.other = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QDragMoveEvent *QDragMoveEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_answer_rect(self) -> None:
    """What 'answerRect' answers."""
    one, other = self.one, self.other
    #  QRect QDragMoveEvent::answerRect() const
    self.assertAnswer(one.answerRect(), QRect(3, 4, 1, 1))
    self.assertAnswer(other.answerRect(), QRect(3, 4, 1, 1))

  def test_made(self) -> None:
    """What a new QDragMoveEvent answers."""
    one, other = self.one, self.other
    #  QDragMoveEvent::QDragMoveEvent(const QDragMoveEvent &a0)
    made = QDragMoveEvent(other)
    made = QDragMoveEvent(one)
    #  QDragMoveEvent::QDragMoveEvent(const QPoint &pos, Qt::DropActions
    #      actions, const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, Type type)
    data5 = QMimeData()
    made = QDragMoveEvent(
        QPoint(3, -4),
        Qt.DropActions.CopyAction,
        data5,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        QEvent.Type.Timer)
    self.assertAnswer(made.answerRect(), QRect(3, -4, 1, 1))
    self.assertAnswer(made.pos(), QPoint(3, -4))
    self.assertAnswer(made.posF(), QPointF(3.0, -4.0))
    self.assertAnswer(
        made.keyboardModifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.position(), QPointF(3.0, -4.0))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    data6 = QMimeData()
    made = QDragMoveEvent(
        QPoint(-7, 5),
        Qt.DropActions.TargetMoveAction,
        data6,
        Qt.MouseButtons.MouseButtonMask,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        QEvent.Type.MaxUser)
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
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    data7 = QMimeData()
    made = QDragMoveEvent(
        QPoint(3, -4),
        Qt.DropActions.CopyAction,
        data7,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.answerRect(), QRect(3, -4, 1, 1))
    self.assertAnswer(made.pos(), QPoint(3, -4))
    self.assertAnswer(made.posF(), QPointF(3.0, -4.0))
    self.assertAnswer(
        made.keyboardModifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.position(), QPointF(3.0, -4.0))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    #  QDragMoveEvent::QDragMoveEvent(QPointF pos, Qt::DropActions actions,
    #      const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, Type type)
    data8 = QMimeData()
    made = QDragMoveEvent(
        QPointF(1.5, -2.0),
        Qt.DropActions.CopyAction,
        data8,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        QEvent.Type.Timer)
    self.assertAnswer(made.answerRect(), QRect(2, -2, 1, 1))
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.keyboardModifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    data9 = QMimeData()
    made = QDragMoveEvent(
        QPointF(-0.75, 3.25),
        Qt.DropActions.TargetMoveAction,
        data9,
        Qt.MouseButtons.MouseButtonMask,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        QEvent.Type.MaxUser)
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
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    data10 = QMimeData()
    made = QDragMoveEvent(
        QPointF(1.5, -2.0),
        Qt.DropActions.CopyAction,
        data10,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.answerRect(), QRect(2, -2, 1, 1))
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.keyboardModifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)

  def test_accept(self) -> None:
    """What 'accept' answers."""
    one, other = self.one, self.other
    #  void QDragMoveEvent::accept()
    one.accept()
    self.assertAnswer(one.isAccepted(), True)
    other.accept()
    self.assertAnswer(other.isAccepted(), True)
    #  void QDragMoveEvent::accept(const QRect &r)
    one.accept(QRect(2, 3, 40, 30))
    self.assertAnswer(one.answerRect(), QRect(2, 3, 40, 30))
    other.accept(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.answerRect(), QRect(-5, 10, 25, 15))

  def test_ignore(self) -> None:
    """What 'ignore' answers."""
    one, other = self.one, self.other
    #  void QDragMoveEvent::ignore()
    one.ignore()
    other.ignore()
    #  void QDragMoveEvent::ignore(const QRect &r)
    one.ignore(QRect(2, 3, 40, 30))
    self.assertAnswer(one.answerRect(), QRect(2, 3, 40, 30))
    other.ignore(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.answerRect(), QRect(-5, 10, 25, 15))

class TestQDragMoveEventOfQt(TestQDragMoveEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
