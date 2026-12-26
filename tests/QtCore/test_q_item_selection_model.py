"""
TestQItemSelectionModel asks each function of QItemSelectionModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QItemSelection, QItemSelectionModel, QList
from cutienator.QtCore import QModelIndex, QObject, QStringList
from cutienator.QtCore import QStringListModel

from tests.charon_test import CharonTest


class TestQItemSelectionModel(CharonTest):
  """The functions of QItemSelectionModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QItemSelectionModel()
    self.other = QItemSelectionModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QItemSelectionModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QItemSelectionModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QItemSelectionModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QItemSelectionModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QItemSelectionModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QItemSelectionModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  QModelIndex QItemSelectionModel::currentIndex() const
    self.assertAnswer(one.currentIndex(), QModelIndex())
    self.assertAnswer(other.currentIndex(), QModelIndex())

  def test_is_selected(self) -> None:
    """What 'isSelected' answers."""
    one, other = self.one, self.other
    #  bool QItemSelectionModel::isSelected(const QModelIndex &index) const
    self.assertAnswer(one.isSelected(QModelIndex()), False)
    self.assertAnswer(other.isSelected(QModelIndex()), False)
    self.assertAnswer(one.isSelected(QModelIndex()), False)
    self.assertAnswer(other.isSelected(QModelIndex()), False)

  def test_is_row_selected(self) -> None:
    """What 'isRowSelected' answers."""
    one, other = self.one, self.other
    #  bool QItemSelectionModel::isRowSelected(int row, const QModelIndex
    #      &parent) const
    self.assertAnswer(one.isRowSelected(2, QModelIndex()), False)
    self.assertAnswer(other.isRowSelected(3, QModelIndex()), False)
    self.assertAnswer(one.isRowSelected(5, QModelIndex()), False)
    self.assertAnswer(other.isRowSelected(7, QModelIndex()), False)
    self.assertAnswer(one.isRowSelected(2), False)

  def test_is_column_selected(self) -> None:
    """What 'isColumnSelected' answers."""
    one, other = self.one, self.other
    #  bool QItemSelectionModel::isColumnSelected(int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.isColumnSelected(2, QModelIndex()), False)
    self.assertAnswer(other.isColumnSelected(3, QModelIndex()), False)
    self.assertAnswer(one.isColumnSelected(5, QModelIndex()), False)
    self.assertAnswer(other.isColumnSelected(7, QModelIndex()), False)
    self.assertAnswer(one.isColumnSelected(2), False)

  def test_row_intersects_selection(self) -> None:
    """What 'rowIntersectsSelection' answers."""
    one, other = self.one, self.other
    #  bool QItemSelectionModel::rowIntersectsSelection(int row, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.rowIntersectsSelection(2, QModelIndex()), False)
    self.assertAnswer(other.rowIntersectsSelection(3, QModelIndex()), False)
    self.assertAnswer(one.rowIntersectsSelection(5, QModelIndex()), False)
    self.assertAnswer(other.rowIntersectsSelection(7, QModelIndex()), False)
    self.assertAnswer(one.rowIntersectsSelection(2), False)

  def test_column_intersects_selection(self) -> None:
    """What 'columnIntersectsSelection' answers."""
    one, other = self.one, self.other
    #  bool QItemSelectionModel::columnIntersectsSelection(int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.columnIntersectsSelection(2, QModelIndex()), False)
    self.assertAnswer(
        other.columnIntersectsSelection(3, QModelIndex()), False)
    self.assertAnswer(one.columnIntersectsSelection(5, QModelIndex()), False)
    self.assertAnswer(
        other.columnIntersectsSelection(7, QModelIndex()), False)
    self.assertAnswer(one.columnIntersectsSelection(2), False)

  def test_has_selection(self) -> None:
    """What 'hasSelection' answers."""
    one, other = self.one, self.other
    #  bool QItemSelectionModel::hasSelection() const
    self.assertAnswer(one.hasSelection(), False)
    self.assertAnswer(other.hasSelection(), False)

  def test_selected_indexes(self) -> None:
    """What 'selectedIndexes' answers."""
    one, other = self.one, self.other
    #  QModelIndexList QItemSelectionModel::selectedIndexes() const
    self.assertAnswer(one.selectedIndexes(), QList[QModelIndex]([]))
    self.assertAnswer(other.selectedIndexes(), QList[QModelIndex]([]))

  def test_selected_rows(self) -> None:
    """What 'selectedRows' answers."""
    one, other = self.one, self.other
    #  QModelIndexList QItemSelectionModel::selectedRows(int column) const
    self.assertAnswer(one.selectedRows(2), QList[QModelIndex]([]))
    self.assertAnswer(other.selectedRows(3), QList[QModelIndex]([]))
    self.assertAnswer(one.selectedRows(), QList[QModelIndex]([]))

  def test_selected_columns(self) -> None:
    """What 'selectedColumns' answers."""
    one, other = self.one, self.other
    #  QModelIndexList QItemSelectionModel::selectedColumns(int row) const
    self.assertAnswer(one.selectedColumns(2), QList[QModelIndex]([]))
    self.assertAnswer(other.selectedColumns(3), QList[QModelIndex]([]))
    self.assertAnswer(one.selectedColumns(), QList[QModelIndex]([]))

  def test_selection(self) -> None:
    """What 'selection' answers."""
    one, other = self.one, self.other
    #  const QItemSelection QItemSelectionModel::selection() const
    given = one.selection()
    self.assertIs(type(given), QItemSelection)
    given = other.selection()
    self.assertIs(type(given), QItemSelection)

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  const QAbstractItemModel *QItemSelectionModel::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::setCurrentIndex(const QModelIndex &index,
    #      QItemSelectionModel::SelectionFlags command)
    one.setCurrentIndex(
        QModelIndex(), QItemSelectionModel.SelectionFlags.Clear)
    other.setCurrentIndex(
        QModelIndex(), QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_made(self) -> None:
    """What a new QItemSelectionModel answers."""
    #  QItemSelectionModel::QItemSelectionModel(QAbstractItemModel *model)
    model3 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemSelectionModel(model3)
    model4 = QStringListModel(QStringList(['x', 'gh']))
    made = QItemSelectionModel(model4)
    made = QItemSelectionModel()
    #  QItemSelectionModel::QItemSelectionModel(QAbstractItemModel *model,
    #      QObject *parent)
    model5 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent3 = QObject()
    made = QItemSelectionModel(model5, parent3)
    model6 = QStringListModel(QStringList(['x', 'gh']))
    parent4 = QObject()
    made = QItemSelectionModel(model6, parent4)

  def test_select(self) -> None:
    """What 'select' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::select(const QModelIndex &index,
    #      QItemSelectionModel::SelectionFlags command)
    one.select(QModelIndex(), QItemSelectionModel.SelectionFlags.Clear)
    other.select(
        QModelIndex(), QItemSelectionModel.SelectionFlags.ClearAndSelect)
    #  void QItemSelectionModel::select(const QItemSelection &selection,
    #      QItemSelectionModel::SelectionFlags command)
    one.select(
        QItemSelection(QModelIndex(), QModelIndex()),
        QItemSelectionModel.SelectionFlags.Clear)
    other.select(
        QItemSelection(QModelIndex(), QModelIndex()),
        QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::clear()
    one.clear()
    other.clear()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::reset()
    one.reset()
    other.reset()

  def test_clear_selection(self) -> None:
    """What 'clearSelection' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::clearSelection()
    one.clearSelection()
    other.clearSelection()

  def test_clear_current_index(self) -> None:
    """What 'clearCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::clearCurrentIndex()
    one.clearCurrentIndex()
    other.clearCurrentIndex()

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::currentChanged(const QModelIndex &current,
    #      const QModelIndex &previous)
    self.assertEmits(
        one.currentChanged,
        (QModelIndex(), QModelIndex()),
        (QModelIndex(), QModelIndex()))
    self.assertEmits(
        other.currentChanged,
        (QModelIndex(), QModelIndex()),
        (QModelIndex(), QModelIndex()))

  def test_current_row_changed(self) -> None:
    """What 'currentRowChanged' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::currentRowChanged(const QModelIndex
    #      &current, const QModelIndex &previous)
    self.assertEmits(
        one.currentRowChanged,
        (QModelIndex(), QModelIndex()),
        (QModelIndex(), QModelIndex()))
    self.assertEmits(
        other.currentRowChanged,
        (QModelIndex(), QModelIndex()),
        (QModelIndex(), QModelIndex()))

  def test_current_column_changed(self) -> None:
    """What 'currentColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::currentColumnChanged(const QModelIndex
    #      &current, const QModelIndex &previous)
    self.assertEmits(
        one.currentColumnChanged,
        (QModelIndex(), QModelIndex()),
        (QModelIndex(), QModelIndex()))
    self.assertEmits(
        other.currentColumnChanged,
        (QModelIndex(), QModelIndex()),
        (QModelIndex(), QModelIndex()))

  def test_model_changed(self) -> None:
    """What 'modelChanged' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::modelChanged(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    self.assertEmits(one.modelChanged, (model,), (model,))
    model2 = QStringListModel(QStringList(['x', 'gh']))
    self.assertEmits(other.modelChanged, (model2,), (model2,))

  def test_emit_selection_changed(self) -> None:
    """What 'emitSelectionChanged' answers."""
    one, other = self.one, self.other
    #  void QItemSelectionModel::emitSelectionChanged(const QItemSelection
    #      &newSelection, const QItemSelection &oldSelection)
    one.emitSelectionChanged(
        QItemSelection(QModelIndex(), QModelIndex()),
        QItemSelection(QModelIndex(), QModelIndex()))
    other.emitSelectionChanged(
        QItemSelection(QModelIndex(), QModelIndex()),
        QItemSelection(QModelIndex(), QModelIndex()))

class TestQItemSelectionModelOfQt(TestQItemSelectionModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
