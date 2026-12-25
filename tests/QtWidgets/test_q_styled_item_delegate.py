"""
TestQStyledItemDelegate asks each function of QStyledItemDelegate what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QLocale, QModelIndex, QObject
from cutienator.QtCore import QStringList, QStringListModel, QVariant
from cutienator.QtWidgets import QApplication, QStyledItemDelegate, QWidget

from tests.charon_test import CharonTest


class TestQStyledItemDelegate(CharonTest):
  """The functions of QStyledItemDelegate."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyledItemDelegate()
    self.other = QStyledItemDelegate()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QStyledItemDelegate::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QStyledItemDelegate.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QStyledItemDelegate.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStyledItemDelegate.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStyledItemDelegate.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QStyledItemDelegate::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_item_editor_factory(self) -> None:
    """What 'itemEditorFactory' answers."""
    one, other = self.one, self.other
    #  QItemEditorFactory *QStyledItemDelegate::itemEditorFactory() const
    self.assertIsNone(one.itemEditorFactory())
    self.assertIsNone(other.itemEditorFactory())

  def test_display_text(self) -> None:
    """What 'displayText' answers."""
    one, other = self.one, self.other
    #  QString QStyledItemDelegate::displayText(const QVariant &value, const
    #      QLocale &locale) const
    self.assertAnswer(
        one.displayText(
            QVariant(5),
            QLocale(QLocale.Language.German, QLocale.Country.Germany)),
        '5')
    self.assertAnswer(
        other.displayText(
            QVariant('12'),
            QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)),
        '12')

  def test_set_editor_data(self) -> None:
    """What 'setEditorData' answers."""
    one, other = self.one, self.other
    #  void QStyledItemDelegate::setEditorData(QWidget *editor, const
    #      QModelIndex &index) const
    editor = QWidget()
    one.setEditorData(editor, QModelIndex())
    editor2 = QWidget()
    other.setEditorData(editor2, QModelIndex())

  def test_set_model_data(self) -> None:
    """What 'setModelData' answers."""
    one, other = self.one, self.other
    #  void QStyledItemDelegate::setModelData(QWidget *editor,
    #      QAbstractItemModel *model, const QModelIndex &index) const
    editor = QWidget()
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModelData(editor, model, QModelIndex())
    editor2 = QWidget()
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModelData(editor2, model2, QModelIndex())

  def test_made(self) -> None:
    """What a new QStyledItemDelegate answers."""
    #  QStyledItemDelegate::QStyledItemDelegate(QObject *parent)
    parent = QObject()
    made = QStyledItemDelegate(parent)
    parent2 = QObject()
    made = QStyledItemDelegate(parent2)
    made = QStyledItemDelegate()

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QStyledItemDelegate::eventFilter(QObject *object, QEvent *event)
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
