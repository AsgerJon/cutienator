"""
TestQDropEvent asks each function of QDropEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMimeData, QPoint, QPointF, Qt
from cutienator.QtGui import QDropEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQDropEvent(CharonTest):
  """The functions of QDropEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    self.other = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QDropEvent *QDropEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPoint QDropEvent::pos() const
    self.assertAnswer(one.pos(), QPoint(2, 2))
    self.assertAnswer(other.pos(), QPoint(2, 2))

  def test_pos_f(self) -> None:
    """What 'posF' answers."""
    one, other = self.one, self.other
    #  QPointF QDropEvent::posF() const
    self.assertAnswer(one.posF(), QPointF(1.5, 2.0))
    self.assertAnswer(other.posF(), QPointF(1.5, 2.0))

  def test_mouse_buttons(self) -> None:
    """What 'mouseButtons' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButtons QDropEvent::mouseButtons() const
    self.assertAnswer(one.mouseButtons(), Qt.MouseButtons.LeftButton)
    self.assertAnswer(other.mouseButtons(), Qt.MouseButtons.LeftButton)

  def test_keyboard_modifiers(self) -> None:
    """What 'keyboardModifiers' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QDropEvent::keyboardModifiers() const
    self.assertAnswer(
        one.keyboardModifiers(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(
        other.keyboardModifiers(), Qt.KeyboardModifiers.NoModifier)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPointF QDropEvent::position() const
    self.assertAnswer(one.position(), QPointF(1.5, 2.0))
    self.assertAnswer(other.position(), QPointF(1.5, 2.0))

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButtons QDropEvent::buttons() const
    self.assertAnswer(one.buttons(), Qt.MouseButtons.LeftButton)
    self.assertAnswer(other.buttons(), Qt.MouseButtons.LeftButton)

  def test_modifiers(self) -> None:
    """What 'modifiers' answers."""
    one, other = self.one, self.other
    #  Qt::KeyboardModifiers QDropEvent::modifiers() const
    self.assertAnswer(one.modifiers(), Qt.KeyboardModifiers.NoModifier)
    self.assertAnswer(other.modifiers(), Qt.KeyboardModifiers.NoModifier)

  def test_possible_actions(self) -> None:
    """What 'possibleActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QDropEvent::possibleActions() const
    self.assertAnswer(one.possibleActions(), Qt.DropActions.CopyAction)
    self.assertAnswer(other.possibleActions(), Qt.DropActions.CopyAction)

  def test_proposed_action(self) -> None:
    """What 'proposedAction' answers."""
    one, other = self.one, self.other
    #  Qt::DropAction QDropEvent::proposedAction() const
    self.assertAnswer(one.proposedAction(), Qt.DropAction.CopyAction)
    self.assertAnswer(other.proposedAction(), Qt.DropAction.CopyAction)

  def test_drop_action(self) -> None:
    """What 'dropAction' answers."""
    one, other = self.one, self.other
    #  Qt::DropAction QDropEvent::dropAction() const
    self.assertAnswer(one.dropAction(), Qt.DropAction.CopyAction)
    self.assertAnswer(other.dropAction(), Qt.DropAction.CopyAction)

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QObject *QDropEvent::source() const
    self.assertIsNone(one.source())
    self.assertIsNone(other.source())

  def test_mime_data(self) -> None:
    """What 'mimeData' answers."""
    one, other = self.one, self.other
    #  const QMimeData *QDropEvent::mimeData() const
    self.assertIs(type(one.mimeData()), QMimeData)
    self.assertIs(type(other.mimeData()), QMimeData)

  def test_set_drop_action(self) -> None:
    """What 'setDropAction' answers."""
    one, other = self.one, self.other
    #  void QDropEvent::setDropAction(Qt::DropAction action)
    one.setDropAction(Qt.DropAction.CopyAction)
    other.setDropAction(Qt.DropAction.TargetMoveAction)

  def test_made(self) -> None:
    """What a new QDropEvent answers."""
    one, other = self.one, self.other
    #  QDropEvent::QDropEvent(const QDropEvent &a0)
    made = QDropEvent(other)
    made = QDropEvent(one)
    #  QDropEvent::QDropEvent(const QPointF &pos, Qt::DropActions actions,
    #      const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, Type type)
    data3 = QMimeData()
    made = QDropEvent(
        QPointF(1.5, -2.0),
        Qt.DropActions.CopyAction,
        data3,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        QEvent.Type.Timer)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.keyboardModifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    data4 = QMimeData()
    made = QDropEvent(
        QPointF(-0.75, 3.25),
        Qt.DropActions.TargetMoveAction,
        data4,
        Qt.MouseButtons.MouseButtonMask,
        Qt.KeyboardModifiers.KeyboardModifierMask,
        QEvent.Type.MaxUser)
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
    data5 = QMimeData()
    made = QDropEvent(
        QPointF(1.5, -2.0),
        Qt.DropActions.CopyAction,
        data5,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.pos(), QPoint(2, -2))
    self.assertAnswer(made.posF(), QPointF(1.5, -2.0))
    self.assertAnswer(
        made.keyboardModifiers(), Qt.KeyboardModifiers.ShiftModifier)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.modifiers(), Qt.KeyboardModifiers.ShiftModifier)

  def test_accept_proposed_action(self) -> None:
    """What 'acceptProposedAction' answers."""
    one, other = self.one, self.other
    #  void QDropEvent::acceptProposedAction()
    one.acceptProposedAction()
    self.assertAnswer(one.isAccepted(), True)
    other.acceptProposedAction()
    self.assertAnswer(other.isAccepted(), True)

class TestQDropEventOfQt(TestQDropEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
