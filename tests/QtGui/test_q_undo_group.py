"""
TestQUndoGroup asks each function of QUndoGroup what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAction, QGuiApplication, QUndoGroup, QUndoStack

from tests.charon_test import CharonTest


class TestQUndoGroup(CharonTest):
  """The functions of QUndoGroup."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUndoGroup()
    self.other = QUndoGroup()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QUndoGroup::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QUndoGroup.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QUndoGroup.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QUndoGroup.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QUndoGroup.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QUndoGroup::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_stacks(self) -> None:
    """What 'stacks' answers."""
    one, other = self.one, self.other
    #  QList<QUndoStack *> QUndoGroup::stacks() const
    self.assertEqual(len(one.stacks()), 0)
    self.assertEqual(len(other.stacks()), 0)

  def test_active_stack(self) -> None:
    """What 'activeStack' answers."""
    one, other = self.one, self.other
    #  QUndoStack *QUndoGroup::activeStack() const
    self.assertIsNone(one.activeStack())
    self.assertIsNone(other.activeStack())

  def test_create_undo_action(self) -> None:
    """What 'createUndoAction' answers."""
    one, other = self.one, self.other
    #  QAction *QUndoGroup::createUndoAction(QObject *parent, const QString
    #      &prefix) const
    parent = QObject()
    self.assertIs(type(one.createUndoAction(parent, 'Hello World')), QAction)
    parent2 = QObject()
    self.assertIs(type(other.createUndoAction(parent2, 'abcdefgh')), QAction)
    parent3 = QObject()
    self.assertIs(type(one.createUndoAction(parent3)), QAction)

  def test_create_redo_action(self) -> None:
    """What 'createRedoAction' answers."""
    one, other = self.one, self.other
    #  QAction *QUndoGroup::createRedoAction(QObject *parent, const QString
    #      &prefix) const
    parent = QObject()
    self.assertIs(type(one.createRedoAction(parent, 'Hello World')), QAction)
    parent2 = QObject()
    self.assertIs(type(other.createRedoAction(parent2, 'abcdefgh')), QAction)
    parent3 = QObject()
    self.assertIs(type(one.createRedoAction(parent3)), QAction)

  def test_can_undo(self) -> None:
    """What 'canUndo' answers."""
    one, other = self.one, self.other
    #  bool QUndoGroup::canUndo() const
    self.assertAnswer(one.canUndo(), False)
    self.assertAnswer(other.canUndo(), False)

  def test_can_redo(self) -> None:
    """What 'canRedo' answers."""
    one, other = self.one, self.other
    #  bool QUndoGroup::canRedo() const
    self.assertAnswer(one.canRedo(), False)
    self.assertAnswer(other.canRedo(), False)

  def test_undo_text(self) -> None:
    """What 'undoText' answers."""
    one, other = self.one, self.other
    #  QString QUndoGroup::undoText() const
    self.assertAnswer(one.undoText(), '')
    self.assertAnswer(other.undoText(), '')

  def test_redo_text(self) -> None:
    """What 'redoText' answers."""
    one, other = self.one, self.other
    #  QString QUndoGroup::redoText() const
    self.assertAnswer(one.redoText(), '')
    self.assertAnswer(other.redoText(), '')

  def test_is_clean(self) -> None:
    """What 'isClean' answers."""
    one, other = self.one, self.other
    #  bool QUndoGroup::isClean() const
    self.assertAnswer(one.isClean(), True)
    self.assertAnswer(other.isClean(), True)

  def test_set_active_stack(self) -> None:
    """What 'setActiveStack' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::setActiveStack(QUndoStack *stack)
    stack = QUndoStack()
    one.setActiveStack(stack)
    stack2 = QUndoStack()
    other.setActiveStack(stack2)

  def test_made(self) -> None:
    """What a new QUndoGroup answers."""
    #  QUndoGroup::QUndoGroup(QObject *parent)
    parent = QObject()
    made = QUndoGroup(parent)
    parent2 = QObject()
    made = QUndoGroup(parent2)
    made = QUndoGroup()

  def test_add_stack(self) -> None:
    """What 'addStack' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::addStack(QUndoStack *stack)
    stack = QUndoStack()
    one.addStack(stack)
    self.assertEqual(len(one.stacks()), 1)
    stack2 = QUndoStack()
    other.addStack(stack2)
    self.assertEqual(len(other.stacks()), 1)

  def test_remove_stack(self) -> None:
    """What 'removeStack' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::removeStack(QUndoStack *stack)
    stack = QUndoStack()
    one.removeStack(stack)
    stack2 = QUndoStack()
    other.removeStack(stack2)

  def test_undo(self) -> None:
    """What 'undo' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::undo()
    one.undo()
    other.undo()

  def test_redo(self) -> None:
    """What 'redo' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::redo()
    one.redo()
    other.redo()

  def test_active_stack_changed(self) -> None:
    """What 'activeStackChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::activeStackChanged(QUndoStack *stack)
    stack = QUndoStack()
    self.assertEmits(one.activeStackChanged, (stack,), (stack,))
    stack2 = QUndoStack()
    self.assertEmits(other.activeStackChanged, (stack2,), (stack2,))

  def test_index_changed(self) -> None:
    """What 'indexChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::indexChanged(int idx)
    self.assertEmits(one.indexChanged, (2,), (2,))
    self.assertEmits(other.indexChanged, (3,), (3,))

  def test_clean_changed(self) -> None:
    """What 'cleanChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::cleanChanged(bool clean)
    self.assertEmits(one.cleanChanged, (True,), (True,))
    self.assertEmits(other.cleanChanged, (False,), (False,))

  def test_can_undo_changed(self) -> None:
    """What 'canUndoChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::canUndoChanged(bool canUndo)
    self.assertEmits(one.canUndoChanged, (True,), (True,))
    self.assertEmits(other.canUndoChanged, (False,), (False,))

  def test_can_redo_changed(self) -> None:
    """What 'canRedoChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::canRedoChanged(bool canRedo)
    self.assertEmits(one.canRedoChanged, (True,), (True,))
    self.assertEmits(other.canRedoChanged, (False,), (False,))

  def test_undo_text_changed(self) -> None:
    """What 'undoTextChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::undoTextChanged(const QString &undoText)
    self.assertEmits(one.undoTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.undoTextChanged, ('abcdefgh',), ('abcdefgh',))

  def test_redo_text_changed(self) -> None:
    """What 'redoTextChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoGroup::redoTextChanged(const QString &redoText)
    self.assertEmits(one.redoTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.redoTextChanged, ('abcdefgh',), ('abcdefgh',))
