"""
TestQStyledItemDelegate asks each function of QStyledItemDelegate what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QLocale, QModelIndex, QObject, QSize
from cutienator.QtCore import QStringList, QStringListModel, QVariant
from cutienator.QtGui import QPainter, QPixmap
from cutienator.QtWidgets import QApplication, QStyleOptionViewItem
from cutienator.QtWidgets import QStyledItemDelegate, QWidget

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

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QStyledItemDelegate::sizeHint(const QStyleOptionViewItem
    #      &option, const QModelIndex &index) const
    self.assertAnswer(
        one.sizeHint(QStyleOptionViewItem(), QModelIndex()), QSize(0, 12))
    self.assertAnswer(
        other.sizeHint(QStyleOptionViewItem(), QModelIndex()), QSize(0, 12))

  def test_create_editor(self) -> None:
    """What 'createEditor' answers."""
    one, other = self.one, self.other
    #  QWidget *QStyledItemDelegate::createEditor(QWidget *parent, const
    #      QStyleOptionViewItem &option, const QModelIndex &index) const
    parent = QWidget()
    self.assertIsNone(
        one.createEditor(parent, QStyleOptionViewItem(), QModelIndex()))
    parent2 = QWidget()
    self.assertIsNone(
        other.createEditor(parent2, QStyleOptionViewItem(), QModelIndex()))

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

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QStyledItemDelegate::paint(QPainter *painter, const
    #      QStyleOptionViewItem &option, const QModelIndex &index) const
    painter = QPainter(QPixmap(40, 30))
    one.paint(painter, QStyleOptionViewItem(), QModelIndex())
    painter2 = QPainter(QPixmap(40, 30))
    other.paint(painter2, QStyleOptionViewItem(), QModelIndex())

  def test_update_editor_geometry(self) -> None:
    """What 'updateEditorGeometry' answers."""
    one, other = self.one, self.other
    #  void QStyledItemDelegate::updateEditorGeometry(QWidget *editor, const
    #      QStyleOptionViewItem &option, const QModelIndex &index) const
    editor = QWidget()
    one.updateEditorGeometry(editor, QStyleOptionViewItem(), QModelIndex())
    editor2 = QWidget()
    other.updateEditorGeometry(
        editor2, QStyleOptionViewItem(), QModelIndex())

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QStyledItemDelegate::initStyleOption(QStyleOptionViewItem
    #      *option, const QModelIndex &index) const
    option = QStyleOptionViewItem()
    one.initStyleOption(option, QModelIndex())
    option = QStyleOptionViewItem()
    other.initStyleOption(option, QModelIndex())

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

  def test_editor_event(self) -> None:
    """What 'editorEvent' answers."""
    one, other = self.one, self.other
    #  bool QStyledItemDelegate::editorEvent(QEvent *event,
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

class TestQStyledItemDelegateOfQt(TestQStyledItemDelegate):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
