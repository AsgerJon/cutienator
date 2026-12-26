"""
TestQUndoStack asks each function of QUndoStack what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAction, QGuiApplication, QUndoCommand
from cutienator.QtGui import QUndoStack

from tests.charon_test import CharonTest


class TestQUndoStack(CharonTest):
  """The functions of QUndoStack."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUndoStack()
    self.other = QUndoStack()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QUndoStack::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QUndoStack.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QUndoStack.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QUndoStack.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QUndoStack.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QUndoStack::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_can_undo(self) -> None:
    """What 'canUndo' answers."""
    one, other = self.one, self.other
    #  bool QUndoStack::canUndo() const
    self.assertAnswer(one.canUndo(), False)
    self.assertAnswer(other.canUndo(), False)

  def test_can_redo(self) -> None:
    """What 'canRedo' answers."""
    one, other = self.one, self.other
    #  bool QUndoStack::canRedo() const
    self.assertAnswer(one.canRedo(), False)
    self.assertAnswer(other.canRedo(), False)

  def test_undo_text(self) -> None:
    """What 'undoText' answers."""
    one, other = self.one, self.other
    #  QString QUndoStack::undoText() const
    self.assertAnswer(one.undoText(), '')
    self.assertAnswer(other.undoText(), '')

  def test_redo_text(self) -> None:
    """What 'redoText' answers."""
    one, other = self.one, self.other
    #  QString QUndoStack::redoText() const
    self.assertAnswer(one.redoText(), '')
    self.assertAnswer(other.redoText(), '')

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QUndoStack::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  int QUndoStack::index() const
    self.assertAnswer(one.index(), 0)
    self.assertAnswer(other.index(), 0)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QUndoStack::text(int idx) const
    self.assertAnswer(one.text(2), '')
    self.assertAnswer(other.text(3), '')

  def test_create_undo_action(self) -> None:
    """What 'createUndoAction' answers."""
    one, other = self.one, self.other
    #  QAction *QUndoStack::createUndoAction(QObject *parent, const QString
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
    #  QAction *QUndoStack::createRedoAction(QObject *parent, const QString
    #      &prefix) const
    parent = QObject()
    self.assertIs(type(one.createRedoAction(parent, 'Hello World')), QAction)
    parent2 = QObject()
    self.assertIs(type(other.createRedoAction(parent2, 'abcdefgh')), QAction)
    parent3 = QObject()
    self.assertIs(type(one.createRedoAction(parent3)), QAction)

  def test_is_active(self) -> None:
    """What 'isActive' answers."""
    one, other = self.one, self.other
    #  bool QUndoStack::isActive() const
    self.assertAnswer(one.isActive(), True)
    self.assertAnswer(other.isActive(), True)

  def test_is_clean(self) -> None:
    """What 'isClean' answers."""
    one, other = self.one, self.other
    #  bool QUndoStack::isClean() const
    self.assertAnswer(one.isClean(), True)
    self.assertAnswer(other.isClean(), True)

  def test_clean_index(self) -> None:
    """What 'cleanIndex' answers."""
    one, other = self.one, self.other
    #  int QUndoStack::cleanIndex() const
    self.assertAnswer(one.cleanIndex(), 0)
    self.assertAnswer(other.cleanIndex(), 0)

  def test_undo_limit(self) -> None:
    """What 'undoLimit' answers."""
    one, other = self.one, self.other
    #  int QUndoStack::undoLimit() const
    self.assertAnswer(one.undoLimit(), 0)
    self.assertAnswer(other.undoLimit(), 0)

  def test_command(self) -> None:
    """What 'command' answers."""
    one, other = self.one, self.other
    #  const QUndoCommand *QUndoStack::command(int index) const
    self.assertIsNone(one.command(2))
    self.assertIsNone(other.command(3))

  def test_set_undo_limit(self) -> None:
    """What 'setUndoLimit' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::setUndoLimit(int limit)
    one.setUndoLimit(2)
    self.assertAnswer(one.undoLimit(), 2)
    other.setUndoLimit(3)
    self.assertAnswer(other.undoLimit(), 3)

  def test_set_clean(self) -> None:
    """What 'setClean' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::setClean()
    one.setClean()
    other.setClean()

  def test_set_index(self) -> None:
    """What 'setIndex' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::setIndex(int idx)
    one.setIndex(2)
    other.setIndex(3)

  def test_set_active(self) -> None:
    """What 'setActive' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::setActive(bool active)
    one.setActive(True)
    other.setActive(False)
    one.setActive()

  def test_made(self) -> None:
    """What a new QUndoStack answers."""
    #  QUndoStack::QUndoStack(QObject *parent)
    parent = QObject()
    made = QUndoStack(parent)
    parent2 = QObject()
    made = QUndoStack(parent2)
    made = QUndoStack()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::clear()
    one.clear()
    other.clear()

  def test_push(self) -> None:
    """What 'push' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::push(QUndoCommand *cmd)
    cmd = QUndoCommand('Hello World')
    one.push(cmd)
    self.assertAnswer(one.canUndo(), True)
    self.assertAnswer(one.undoText(), 'Hello World')
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.index(), 1)
    self.assertAnswer(one.isClean(), False)
    cmd2 = QUndoCommand('abcdefgh')
    other.push(cmd2)
    self.assertAnswer(other.canUndo(), True)
    self.assertAnswer(other.undoText(), 'abcdefgh')
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.index(), 1)
    self.assertAnswer(other.isClean(), False)

  def test_begin_macro(self) -> None:
    """What 'beginMacro' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::beginMacro(const QString &text)
    one.beginMacro('Hello World')
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.isClean(), False)
    other.beginMacro('abcdefgh')
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.isClean(), False)

  def test_end_macro(self) -> None:
    """What 'endMacro' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::endMacro()
    one.endMacro()
    other.endMacro()

  def test_reset_clean(self) -> None:
    """What 'resetClean' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::resetClean()
    one.resetClean()
    self.assertAnswer(one.isClean(), False)
    self.assertAnswer(one.cleanIndex(), -1)
    other.resetClean()
    self.assertAnswer(other.isClean(), False)
    self.assertAnswer(other.cleanIndex(), -1)

  def test_undo(self) -> None:
    """What 'undo' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::undo()
    one.undo()
    other.undo()

  def test_redo(self) -> None:
    """What 'redo' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::redo()
    one.redo()
    other.redo()

  def test_index_changed(self) -> None:
    """What 'indexChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::indexChanged(int idx)
    self.assertEmits(one.indexChanged, (2,), (2,))
    self.assertEmits(other.indexChanged, (3,), (3,))

  def test_clean_changed(self) -> None:
    """What 'cleanChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::cleanChanged(bool clean)
    self.assertEmits(one.cleanChanged, (True,), (True,))
    self.assertEmits(other.cleanChanged, (False,), (False,))

  def test_can_undo_changed(self) -> None:
    """What 'canUndoChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::canUndoChanged(bool canUndo)
    self.assertEmits(one.canUndoChanged, (True,), (True,))
    self.assertEmits(other.canUndoChanged, (False,), (False,))

  def test_can_redo_changed(self) -> None:
    """What 'canRedoChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::canRedoChanged(bool canRedo)
    self.assertEmits(one.canRedoChanged, (True,), (True,))
    self.assertEmits(other.canRedoChanged, (False,), (False,))

  def test_undo_text_changed(self) -> None:
    """What 'undoTextChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::undoTextChanged(const QString &undoText)
    self.assertEmits(one.undoTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.undoTextChanged, ('abcdefgh',), ('abcdefgh',))

  def test_redo_text_changed(self) -> None:
    """What 'redoTextChanged' answers."""
    one, other = self.one, self.other
    #  void QUndoStack::redoTextChanged(const QString &redoText)
    self.assertEmits(one.redoTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.redoTextChanged, ('abcdefgh',), ('abcdefgh',))
