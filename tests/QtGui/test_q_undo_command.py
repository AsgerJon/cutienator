"""
TestQUndoCommand asks each function of QUndoCommand what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QUndoCommand

from tests.charon_test import CharonTest


class TestQUndoCommand(CharonTest):
  """The functions of QUndoCommand."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUndoCommand()
    self.other = QUndoCommand()

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QUndoCommand::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_action_text(self) -> None:
    """What 'actionText' answers."""
    one, other = self.one, self.other
    #  QString QUndoCommand::actionText() const
    self.assertAnswer(one.actionText(), '')
    self.assertAnswer(other.actionText(), '')

  def test_is_obsolete(self) -> None:
    """What 'isObsolete' answers."""
    one, other = self.one, self.other
    #  bool QUndoCommand::isObsolete() const
    self.assertAnswer(one.isObsolete(), False)
    self.assertAnswer(other.isObsolete(), False)

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  int QUndoCommand::id() const
    self.assertAnswer(one.id(), -1)
    self.assertAnswer(other.id(), -1)

  def test_child_count(self) -> None:
    """What 'childCount' answers."""
    one, other = self.one, self.other
    #  int QUndoCommand::childCount() const
    self.assertAnswer(one.childCount(), 0)
    self.assertAnswer(other.childCount(), 0)

  def test_child(self) -> None:
    """What 'child' answers."""
    one, other = self.one, self.other
    #  const QUndoCommand *QUndoCommand::child(int index) const
    self.assertIsNone(one.child(2))
    self.assertIsNone(other.child(3))

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QUndoCommand::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.actionText(), 'Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.actionText(), 'abcdefgh')

  def test_set_obsolete(self) -> None:
    """What 'setObsolete' answers."""
    one, other = self.one, self.other
    #  void QUndoCommand::setObsolete(bool obsolete)
    one.setObsolete(True)
    self.assertAnswer(one.isObsolete(), True)
    other.setObsolete(False)

  def test_undo(self) -> None:
    """What 'undo' answers."""
    one, other = self.one, self.other
    #  void QUndoCommand::undo()
    one.undo()
    other.undo()

  def test_redo(self) -> None:
    """What 'redo' answers."""
    one, other = self.one, self.other
    #  void QUndoCommand::redo()
    one.redo()
    other.redo()
