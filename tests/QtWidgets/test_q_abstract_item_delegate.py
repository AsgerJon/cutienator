"""
TestQAbstractItemDelegate asks each function of QAbstractItemDelegate what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QModelIndex, QObject
from cutienator.QtCore import QStringList, QStringListModel
from cutienator.QtWidgets import QAbstractItemDelegate, QApplication
from cutienator.QtWidgets import QStyledItemDelegate, QWidget

from tests.charon_test import CharonTest


class TestQAbstractItemDelegate(CharonTest):
  """The functions of QAbstractItemDelegate."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyledItemDelegate()
    self.other = QStyledItemDelegate()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractItemDelegate::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractItemDelegate.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractItemDelegate.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractItemDelegate.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractItemDelegate.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractItemDelegate::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_painting_roles(self) -> None:
    """What 'paintingRoles' answers."""
    one, other = self.one, self.other
    #  QList<int> QAbstractItemDelegate::paintingRoles() const
    self.assertAnswer(one.paintingRoles(), QList[int]([]))
    self.assertAnswer(other.paintingRoles(), QList[int]([]))

  def test_set_editor_data(self) -> None:
    """What 'setEditorData' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemDelegate::setEditorData(QWidget *editor, const
    #      QModelIndex &index) const
    editor = QWidget()
    one.setEditorData(editor, QModelIndex())
    editor2 = QWidget()
    other.setEditorData(editor2, QModelIndex())

  def test_set_model_data(self) -> None:
    """What 'setModelData' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemDelegate::setModelData(QWidget *editor,
    #      QAbstractItemModel *model, const QModelIndex &index) const
    editor = QWidget()
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModelData(editor, model, QModelIndex())
    editor2 = QWidget()
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModelData(editor2, model2, QModelIndex())

  def test_destroy_editor(self) -> None:
    """What 'destroyEditor' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemDelegate::destroyEditor(QWidget *editor, const
    #      QModelIndex &index) const
    editor = QWidget()
    one.destroyEditor(editor, QModelIndex())
    editor2 = QWidget()
    other.destroyEditor(editor2, QModelIndex())

  def test_handle_editor_event(self) -> None:
    """What 'handleEditorEvent' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemDelegate::handleEditorEvent(QObject *object, QEvent
    #      *event)
    object = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.handleEditorEvent(object, event), False)
    object2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.handleEditorEvent(object2, event), False)
    object3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.handleEditorEvent(object3, event), False)
    object4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.handleEditorEvent(object4, event), False)

  def test_commit_data(self) -> None:
    """What 'commitData' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemDelegate::commitData(QWidget *editor)
    editor = QWidget()
    self.assertEmits(one.commitData, (editor,), (editor,))
    editor2 = QWidget()
    self.assertEmits(other.commitData, (editor2,), (editor2,))

  def test_close_editor(self) -> None:
    """What 'closeEditor' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemDelegate::closeEditor(QWidget *editor,
    #      QAbstractItemDelegate::EndEditHint hint)
    editor = QWidget()
    self.assertEmits(
        one.closeEditor,
        (editor, QAbstractItemDelegate.EndEditHint.EditNextItem),
        (editor, QAbstractItemDelegate.EndEditHint.EditNextItem))
    editor2 = QWidget()
    self.assertEmits(
        other.closeEditor,
        (editor2, QAbstractItemDelegate.EndEditHint.RevertModelCache),
        (editor2, QAbstractItemDelegate.EndEditHint.RevertModelCache))
    editor3 = QWidget()
    self.assertEmits(
        one.closeEditor,
        (editor3,),
        (editor3, QAbstractItemDelegate.EndEditHint.NoHint))

  def test_size_hint_changed(self) -> None:
    """What 'sizeHintChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemDelegate::sizeHintChanged(const QModelIndex &a0)
    self.assertEmits(one.sizeHintChanged, (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(
        other.sizeHintChanged, (QModelIndex(),), (QModelIndex(),))
