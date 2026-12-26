"""
TestQAbstractItemDelegate asks each function of QAbstractItemDelegate what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QModelIndex, QObject, QPoint
from cutienator.QtCore import QSize, QStringList, QStringListModel
from cutienator.QtGui import QHelpEvent, QPainter, QPixmap
from cutienator.QtWidgets import QAbstractItemDelegate, QApplication
from cutienator.QtWidgets import QListView, QStyleOptionViewItem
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

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QAbstractItemDelegate::sizeHint(const QStyleOptionViewItem
    #      &option, const QModelIndex &index) const
    self.assertAnswer(
        one.sizeHint(QStyleOptionViewItem(), QModelIndex()), QSize(0, 12))
    self.assertAnswer(
        other.sizeHint(QStyleOptionViewItem(), QModelIndex()), QSize(0, 12))

  def test_create_editor(self) -> None:
    """What 'createEditor' answers."""
    one, other = self.one, self.other
    #  QWidget *QAbstractItemDelegate::createEditor(QWidget *parent, const
    #      QStyleOptionViewItem &option, const QModelIndex &index) const
    parent = QWidget()
    self.assertIsNone(
        one.createEditor(parent, QStyleOptionViewItem(), QModelIndex()))
    parent2 = QWidget()
    self.assertIsNone(
        other.createEditor(parent2, QStyleOptionViewItem(), QModelIndex()))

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

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemDelegate::paint(QPainter *painter, const
    #      QStyleOptionViewItem &option, const QModelIndex &index) const
    painter = QPainter(QPixmap(40, 30))
    one.paint(painter, QStyleOptionViewItem(), QModelIndex())
    painter2 = QPainter(QPixmap(40, 30))
    other.paint(painter2, QStyleOptionViewItem(), QModelIndex())

  def test_destroy_editor(self) -> None:
    """What 'destroyEditor' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemDelegate::destroyEditor(QWidget *editor, const
    #      QModelIndex &index) const
    editor = QWidget()
    one.destroyEditor(editor, QModelIndex())
    editor2 = QWidget()
    other.destroyEditor(editor2, QModelIndex())

  def test_update_editor_geometry(self) -> None:
    """What 'updateEditorGeometry' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemDelegate::updateEditorGeometry(QWidget *editor,
    #      const QStyleOptionViewItem &option, const QModelIndex &index)
    #      const
    editor = QWidget()
    one.updateEditorGeometry(editor, QStyleOptionViewItem(), QModelIndex())
    editor2 = QWidget()
    other.updateEditorGeometry(
        editor2, QStyleOptionViewItem(), QModelIndex())

  def test_editor_event(self) -> None:
    """What 'editorEvent' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemDelegate::editorEvent(QEvent *event,
    #      QAbstractItemModel *model, const QStyleOptionViewItem &option,
    #      const QModelIndex &index)
    event = QEvent(QEvent.Type.EnabledChange)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    self.assertAnswer(
        one.editorEvent(event, model, QStyleOptionViewItem(), QModelIndex()),
        False)
    event = QEvent(QEvent.Type.Leave)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    self.assertAnswer(
        other.editorEvent(
            event, model2, QStyleOptionViewItem(), QModelIndex()),
        False)
    event = QEvent(QEvent.Type.EnabledChange)
    model3 = QStringListModel(QStringList(['a', 'bc', 'def']))
    self.assertAnswer(
        one.editorEvent(
            event, model3, QStyleOptionViewItem(), QModelIndex()),
        False)
    event = QEvent(QEvent.Type.Leave)
    model4 = QStringListModel(QStringList(['x', 'gh']))
    self.assertAnswer(
        other.editorEvent(
            event, model4, QStyleOptionViewItem(), QModelIndex()),
        False)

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

  def test_help_event(self) -> None:
    """What 'helpEvent' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemDelegate::helpEvent(QHelpEvent *event,
    #      QAbstractItemView *view, const QStyleOptionViewItem &option, const
    #      QModelIndex &index)
    event = QHelpEvent(QEvent.Type.ToolTip, QPoint(4, 3), QPoint(14, 13))
    view = QListView()
    self.assertAnswer(
        one.helpEvent(event, view, QStyleOptionViewItem(), QModelIndex()),
        False)
    event = QHelpEvent(QEvent.Type.WhatsThis, QPoint(2, 1), QPoint(12, 11))
    view2 = QListView()
    self.assertAnswer(
        other.helpEvent(event, view2, QStyleOptionViewItem(), QModelIndex()),
        False)
    event = QHelpEvent(QEvent.Type.ToolTip, QPoint(4, 3), QPoint(14, 13))
    view3 = QListView()
    self.assertAnswer(
        one.helpEvent(event, view3, QStyleOptionViewItem(), QModelIndex()),
        False)
    event = QHelpEvent(QEvent.Type.WhatsThis, QPoint(2, 1), QPoint(12, 11))
    view4 = QListView()
    self.assertAnswer(
        other.helpEvent(event, view4, QStyleOptionViewItem(), QModelIndex()),
        False)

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

class TestQAbstractItemDelegateOfQt(TestQAbstractItemDelegate):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
