"""
TestQStringListModel asks each function of QStringListModel what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QModelIndex, QObject, QStringList
from cutienator.QtCore import QStringListModel, QVariant, Qt

from tests.charon_test import CharonTest


class TestQStringListModel(CharonTest):
  """The functions of QStringListModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStringListModel()
    self.other = QStringListModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QStringListModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QStringListModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QStringListModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStringListModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStringListModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QStringListModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QStringListModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)
    self.assertAnswer(one.rowCount(), 0)

  def test_sibling(self) -> None:
    """What 'sibling' answers."""
    one, other = self.one, self.other
    #  QModelIndex QStringListModel::sibling(int row, int column, const
    #      QModelIndex &idx) const
    self.assertAnswer(one.sibling(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.sibling(3, 5, QModelIndex()), QModelIndex())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QStringListModel::data(const QModelIndex &index, int role)
    #      const
    self.assertAnswer(
        one.data(QModelIndex(), Qt.ItemDataRole.DecorationRole), QVariant())
    self.assertAnswer(
        other.data(QModelIndex(), Qt.ItemDataRole.RemoteObjectsCacheRole),
        QVariant())
    self.assertAnswer(one.data(QModelIndex()), QVariant())
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QStringListModel::flags(const QModelIndex &index) const
    self.assertAnswer(
        one.flags(QModelIndex()), Qt.ItemFlags.ItemIsDropEnabled)
    self.assertAnswer(
        other.flags(QModelIndex()), Qt.ItemFlags.ItemIsDropEnabled)

  def test_item_data(self) -> None:
    """What 'itemData' answers."""
    one, other = self.one, self.other
    #  QMap<int, QVariant> QStringListModel::itemData(const QModelIndex
    #      &index) const
    self.assertAnswer(one.itemData(QModelIndex()), QMap[int, QVariant]({}))
    self.assertAnswer(other.itemData(QModelIndex()), QMap[int, QVariant]({}))

  def test_string_list(self) -> None:
    """What 'stringList' answers."""
    one, other = self.one, self.other
    #  QStringList QStringListModel::stringList() const
    self.assertAnswer(one.stringList(), QStringList([]))
    self.assertAnswer(other.stringList(), QStringList([]))

  def test_supported_drop_actions(self) -> None:
    """What 'supportedDropActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QStringListModel::supportedDropActions() const
    self.assertAnswer(
        one.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  bool QStringListModel::setData(const QModelIndex &index, const
    #      QVariant &value, int role)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(5), 2), False)
    self.assertAnswer(other.setData(QModelIndex(), QVariant('12'), 3), False)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(2.5), 5), False)
    self.assertAnswer(other.setData(QModelIndex(), QVariant(5), 7), False)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(5)), False)

  def test_set_item_data(self) -> None:
    """What 'setItemData' answers."""
    one, other = self.one, self.other
    #  bool QStringListModel::setItemData(const QModelIndex &index, const
    #      QMap<int, QVariant> &roles)
    self.assertAnswer(
        one.setItemData(
            QModelIndex(),
            QMap[int, QVariant]({2: QVariant(5), 3: QVariant('12')})),
        False)
    self.assertAnswer(
        other.setItemData(
            QModelIndex(),
            QMap[int, QVariant]({2: QVariant('12'), 3: QVariant(2.5)})),
        False)
    self.assertAnswer(
        one.setItemData(
            QModelIndex(),
            QMap[int, QVariant]({2: QVariant(5), 3: QVariant('12')})),
        False)
    self.assertAnswer(
        other.setItemData(
            QModelIndex(),
            QMap[int, QVariant]({2: QVariant('12'), 3: QVariant(2.5)})),
        False)

  def test_set_string_list(self) -> None:
    """What 'setStringList' answers."""
    one, other = self.one, self.other
    #  void QStringListModel::setStringList(const QStringList &strings)
    one.setStringList(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.stringList(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setStringList(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.stringList(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_made(self) -> None:
    """What a new QStringListModel answers."""
    #  QStringListModel::QStringListModel(QObject *parent)
    parent = QObject()
    made = QStringListModel(parent)
    parent2 = QObject()
    made = QStringListModel(parent2)
    made = QStringListModel()
    #  QStringListModel::QStringListModel(const QStringList &strings, QObject
    #      *parent)
    parent3 = QObject()
    made = QStringListModel(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        parent3)
    self.assertAnswer(
        made.stringList(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    parent4 = QObject()
    made = QStringListModel(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']), parent4)
    self.assertAnswer(
        made.stringList(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    made = QStringListModel(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        made.stringList(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))

  def test_clear_item_data(self) -> None:
    """What 'clearItemData' answers."""
    one, other = self.one, self.other
    #  bool QStringListModel::clearItemData(const QModelIndex &index)
    self.assertAnswer(one.clearItemData(QModelIndex()), False)
    self.assertAnswer(other.clearItemData(QModelIndex()), False)
    self.assertAnswer(one.clearItemData(QModelIndex()), False)
    self.assertAnswer(other.clearItemData(QModelIndex()), False)

  def test_insert_rows(self) -> None:
    """What 'insertRows' answers."""
    one, other = self.one, self.other
    #  bool QStringListModel::insertRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.insertRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.insertRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertRows(2, 3), False)

  def test_remove_rows(self) -> None:
    """What 'removeRows' answers."""
    one, other = self.one, self.other
    #  bool QStringListModel::removeRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeRows(2, 3), False)

  def test_move_rows(self) -> None:
    """What 'moveRows' answers."""
    one, other = self.one, self.other
    #  bool QStringListModel::moveRows(const QModelIndex &sourceParent, int
    #      sourceRow, int count, const QModelIndex &destinationParent, int
    #      destinationChild)
    self.assertAnswer(
        one.moveRows(QModelIndex(), 2, 3, QModelIndex(), 5), False)
    self.assertAnswer(
        other.moveRows(QModelIndex(), 3, 5, QModelIndex(), 7), False)
    self.assertAnswer(
        one.moveRows(QModelIndex(), 5, 7, QModelIndex(), 2), False)
    self.assertAnswer(
        other.moveRows(QModelIndex(), 7, 2, QModelIndex(), 3), False)

  def test_sort(self) -> None:
    """What 'sort' answers."""
    one, other = self.one, self.other
    #  void QStringListModel::sort(int column, Qt::SortOrder order)
    one.sort(2, Qt.SortOrder.DescendingOrder)
    other.sort(3, Qt.SortOrder.DescendingOrder)
    one.sort(2)

class TestQStringListModelOfQt(TestQStringListModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
