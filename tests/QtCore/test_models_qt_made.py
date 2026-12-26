"""
TestModelsQtMade asks models that Qt made and only hands out: those of the
lists, tables and trees, and of what completes a word. By hand: Charon has
no object of Qt's own of these classes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List

from worktoy.work_test import BaseTest

from cutienator.QtCore import QAbstractItemModel, QAbstractListModel
from cutienator.QtCore import QAbstractProxyModel, QAbstractTableModel
from cutienator.QtCore import QItemSelection, QList, QMap, QMimeData
from cutienator.QtCore import QModelIndex, QStringListModel, QVariant, Qt
from cutienator.QtWidgets import QApplication, QCompleter, QListWidget
from cutienator.QtWidgets import QTableWidget, QTableWidgetItem, QTreeWidget
from cutienator.QtWidgets import QTreeWidgetItem

NOWHERE = QModelIndex()
SHOWN, EDIT = Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole


class TestModelsQtMade(BaseTest):
  """The models of QTreeWidget, QTableWidget, QListWidget, QCompleter."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets want an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication([])

  @staticmethod
  def words(model: QAbstractItemModel) -> List[Any]:
    """Gives what the first column holds."""
    return [model.data(model.index(row, 0)).value()
            for row in range(model.rowCount())]

  def dragged(self, model: QAbstractItemModel, row: int) -> QMimeData:
    """Gives a row as it is dragged."""
    data = model.mimeData(QList[QModelIndex]([model.index(row, 0)]))
    self.assertTrue(data.formats())
    return data

  def test_tree(self) -> None:
    """The model of a QTreeWidget is a QAbstractItemModel."""
    tree = QTreeWidget()
    tree.setColumnCount(2)
    for word in ('b', 'a', 'c'):
      top = QTreeWidgetItem(tree, [word, word * 2])
      QTreeWidgetItem(top, ['below %s' % word])
    one = tree.model()
    self.assertIs(type(one), QAbstractItemModel)
    self.assertFalse(one.uglySide.isOurs())
    first = one.index(0, 0)
    self.assertEqual(one.sibling(0, 1, first).data().value(), 'bb')
    self.assertEqual(one.sibling(2, 0, first).data().value(), 'c')
    self.assertTrue(one.hasChildren(first))
    self.assertFalse(one.hasChildren(one.index(0, 0, first)))
    self.assertEqual(one.parent(one.index(0, 0, first)), first)
    self.assertFalse(one.parent(first).isValid())
    self.assertEqual(one.itemData(first)[SHOWN.value].value(), 'b')
    self.assertTrue(one.setItemData(first, QMap[int, QVariant]({
        EDIT.value: QVariant('d'), 300: QVariant(7)})))
    self.assertEqual(tree.topLevelItem(0).text(0), 'd')
    self.assertEqual(tree.topLevelItem(0).data(0, 300).value(), 7)
    self.assertTrue(one.clearItemData(first))
    self.assertEqual(tree.topLevelItem(0).text(0), '')
    self.assertFalse(tree.topLevelItem(0).data(0, 300).isValid())
    self.assertTrue(one.setData(first, QVariant('d')))
    self.assertTrue(one.flags(first) & Qt.ItemFlag.ItemIsEnabled)
    self.assertFalse(one.flags(first) & Qt.ItemFlag.ItemIsEditable)
    self.assertTrue(one.supportedDropActions() & Qt.DropAction.CopyAction)
    one.sort(0)
    self.assertEqual(self.words(one), ['a', 'c', 'd'])
    one.sort(0, Qt.SortOrder.DescendingOrder)
    self.assertEqual(self.words(one), ['d', 'c', 'a'])

  def test_tree_changed(self) -> None:
    """Rows and columns of the model of a QTreeWidget come and go."""
    tree = QTreeWidget()
    for word in 'abc':
      QTreeWidgetItem(tree, [word])
    one = tree.model()
    self.assertTrue(one.insertRows(1, 2))
    self.assertEqual(tree.topLevelItemCount(), 5)
    self.assertEqual(self.words(one), ['a', None, None, 'b', 'c'])
    self.assertTrue(one.removeRows(1, 2))
    self.assertEqual(self.words(one), ['a', 'b', 'c'])
    #  Qt's own words for a tree of widgets: neither is there.
    self.assertFalse(one.moveRows(NOWHERE, 0, 1, NOWHERE, 3))
    self.assertFalse(one.moveColumns(NOWHERE, 0, 1, NOWHERE, 1))
    self.assertFalse(one.removeColumns(0, 1))
    data = self.dragged(one, 2)
    self.assertTrue(one.canDropMimeData(
        data, Qt.DropAction.CopyAction, 0, 0, NOWHERE))
    self.assertTrue(one.dropMimeData(
        data, Qt.DropAction.CopyAction, 0, 0, NOWHERE))
    self.assertEqual(self.words(one), ['c', 'a', 'b', 'c'])
    self.assertFalse(one.dropMimeData(
        data, Qt.DropAction.LinkAction, 0, 0, NOWHERE))

  def test_table(self) -> None:
    """The model of a QTableWidget is a QAbstractTableModel."""
    table = QTableWidget(2, 2)
    for row in range(2):
      for column in range(2):
        table.setItem(row, column, QTableWidgetItem('%d%d' % (row, column)))
    one = table.model()
    self.assertIs(type(one), QAbstractTableModel)
    first = one.index(0, 0)
    self.assertEqual(one.sibling(1, 1, first).data().value(), '11')
    self.assertTrue(one.flags(first) & Qt.ItemFlag.ItemIsEditable)
    table.item(0, 0).setFlags(Qt.ItemFlag.ItemIsEnabled)
    self.assertEqual(one.flags(first), Qt.ItemFlag.ItemIsEnabled)
    data = self.dragged(one, 1)
    self.assertTrue(one.dropMimeData(
        data, Qt.DropAction.CopyAction, -1, -1, one.index(0, 1)))
    self.assertEqual(table.item(0, 1).text(), '10')

  def test_list(self) -> None:
    """The model of a QListWidget is a QAbstractListModel."""
    shown = QListWidget()
    shown.addItems(['a', 'b', 'c'])
    one = shown.model()
    self.assertIs(type(one), QAbstractListModel)
    first = one.index(0, 0)
    self.assertEqual(one.sibling(2, 0, first).data().value(), 'c')
    self.assertFalse(one.sibling(0, 1, first).isValid())
    self.assertTrue(one.moveRows(NOWHERE, 0, 1, NOWHERE, 3))
    self.assertEqual(self.words(one), ['b', 'c', 'a'])
    self.assertTrue(one.dropMimeData(
        self.dragged(one, 0), Qt.DropAction.CopyAction, 2, 0, NOWHERE))
    #  Qt's QListWidget writes over the item that is there.
    self.assertEqual(self.words(one), ['b', 'c', 'b'])

  def test_words_of_a_completer(self) -> None:
    """QCompleter makes a QStringListModel of the words it is given."""
    held = QCompleter(['a', 'b', 'c'])
    one = held.model()
    self.assertIs(type(one), QStringListModel)
    self.assertFalse(one.uglySide.isOurs())
    self.assertTrue(one.moveRows(NOWHERE, 0, 1, NOWHERE, 3))
    self.assertEqual([*one.stringList()], ['b', 'c', 'a'])
    self.assertTrue(one.removeRows(1, 2))
    self.assertEqual([*one.stringList()], ['b'])
    self.assertFalse(one.removeRows(1, 2))

  def test_proxy_of_a_completer(self) -> None:
    """What a QCompleter found lies in a QAbstractProxyModel."""
    held = QCompleter(['pear', 'plum', 'apple', 'peach'])
    held.setCompletionPrefix('pea')
    one = held.completionModel()
    self.assertIs(type(one), QAbstractProxyModel)
    self.assertEqual(self.words(one), ['pear', 'peach'])
    source = one.sourceModel()
    below = one.mapToSource(one.index(1, 0))
    self.assertEqual((below.row(), below.model()), (3, source))
    self.assertEqual(one.mapFromSource(source.index(3, 0)), one.index(1, 0))
    self.assertFalse(one.mapFromSource(source.index(2, 0)).isValid())
    chosen = QItemSelection(one.index(0, 0), one.index(1, 0))
    self.assertEqual(
        sorted(x.row() for x in one.mapSelectionToSource(chosen).indexes()),
        [0, 3])
    chosen = QItemSelection(source.index(0, 0), source.index(3, 0))
    self.assertEqual(sorted(
        x.row() for x in one.mapSelectionFromSource(chosen).indexes()),
        [0, 1])
    self.assertEqual(one.sibling(1, 0, one.index(0, 0)), one.index(1, 0))
    self.assertEqual(
        one.headerData(0, Qt.Orientation.Horizontal).value(),
        source.headerData(0, Qt.Orientation.Horizontal).value())
    self.assertFalse(one.dropMimeData(
        self.dragged(one, 0), Qt.DropAction.LinkAction, 0, 0, NOWHERE))
    other = QStringListModel(['pea soup', 'rice'])
    one.setSourceModel(other)
    self.assertIs(one.sourceModel(), other)
