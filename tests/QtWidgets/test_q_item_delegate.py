"""
TestQItemDelegate asks each function of QItemDelegate what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QModelIndex, QObject, QStringList
from cutienator.QtCore import QStringListModel
from cutienator.QtWidgets import QApplication, QItemDelegate, QWidget

from tests.charon_test import CharonTest


class TestQItemDelegate(CharonTest):
  """The functions of QItemDelegate."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QItemDelegate()
    self.other = QItemDelegate()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QItemDelegate::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QItemDelegate.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QItemDelegate.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QItemDelegate.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QItemDelegate.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QItemDelegate::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_has_clipping(self) -> None:
    """What 'hasClipping' answers."""
    one, other = self.one, self.other
    #  bool QItemDelegate::hasClipping() const
    self.assertAnswer(one.hasClipping(), True)
    self.assertAnswer(other.hasClipping(), True)

  def test_item_editor_factory(self) -> None:
    """What 'itemEditorFactory' answers."""
    one, other = self.one, self.other
    #  QItemEditorFactory *QItemDelegate::itemEditorFactory() const
    self.assertIsNone(one.itemEditorFactory())
    self.assertIsNone(other.itemEditorFactory())

  def test_set_clipping(self) -> None:
    """What 'setClipping' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::setClipping(bool clip)
    one.setClipping(True)
    other.setClipping(False)
    self.assertAnswer(other.hasClipping(), False)

  def test_set_editor_data(self) -> None:
    """What 'setEditorData' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::setEditorData(QWidget *editor, const QModelIndex
    #      &index) const
    editor = QWidget()
    one.setEditorData(editor, QModelIndex())
    editor2 = QWidget()
    other.setEditorData(editor2, QModelIndex())

  def test_set_model_data(self) -> None:
    """What 'setModelData' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::setModelData(QWidget *editor, QAbstractItemModel
    #      *model, const QModelIndex &index) const
    editor = QWidget()
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModelData(editor, model, QModelIndex())
    editor2 = QWidget()
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModelData(editor2, model2, QModelIndex())

  def test_made(self) -> None:
    """What a new QItemDelegate answers."""
    #  QItemDelegate::QItemDelegate(QObject *parent)
    parent = QObject()
    made = QItemDelegate(parent)
    parent2 = QObject()
    made = QItemDelegate(parent2)
    made = QItemDelegate()

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QItemDelegate::eventFilter(QObject *object, QEvent *event)
    object = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object, event), False)
    object2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object2, event), False)
    object3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object3, event), False)
    object4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object4, event), False)
