"""
TestQAbstractListModel asks each function of QAbstractListModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractListModel, QMimeData, QModelIndex
from cutienator.QtCore import QStringList, QStringListModel, Qt

from tests.charon_test import CharonTest


class TestQAbstractListModel(CharonTest):
  """The functions of QAbstractListModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStringListModel(QStringList(['a', 'bc', 'def']))
    self.other = QStringListModel(QStringList(['x', 'gh']))

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractListModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractListModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractListModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractListModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractListModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractListModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractListModel::index(int row, int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.index(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.index(3, 5, QModelIndex()), QModelIndex())
    self.assertAnswer(one.index(2, 3), QModelIndex())

  def test_sibling(self) -> None:
    """What 'sibling' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractListModel::sibling(int row, int column, const
    #      QModelIndex &idx) const
    self.assertAnswer(one.sibling(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.sibling(3, 5, QModelIndex()), QModelIndex())

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QAbstractListModel::flags(const QModelIndex &index)
    #      const
    self.assertAnswer(
        one.flags(QModelIndex()), Qt.ItemFlags.ItemIsDropEnabled)
    self.assertAnswer(
        other.flags(QModelIndex()), Qt.ItemFlags.ItemIsDropEnabled)

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractListModel::parent(const QModelIndex &child) const
    self.assertAnswer(one.parent(QModelIndex()), QModelIndex())
    self.assertAnswer(other.parent(QModelIndex()), QModelIndex())

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QAbstractListModel::columnCount(const QModelIndex &parent) const
    self.assertAnswer(one.columnCount(QModelIndex()), 1)
    self.assertAnswer(other.columnCount(QModelIndex()), 1)

  def test_has_children(self) -> None:
    """What 'hasChildren' answers."""
    one, other = self.one, self.other
    #  bool QAbstractListModel::hasChildren(const QModelIndex &parent) const
    self.assertAnswer(one.hasChildren(QModelIndex()), True)
    self.assertAnswer(other.hasChildren(QModelIndex()), True)
    self.assertAnswer(one.hasChildren(QModelIndex()), True)
    self.assertAnswer(other.hasChildren(QModelIndex()), True)

  def test_drop_mime_data(self) -> None:
    """What 'dropMimeData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractListModel::dropMimeData(const QMimeData *data,
    #      Qt::DropAction action, int row, int column, const QModelIndex
    #      &parent)
    data = QMimeData()
    self.assertAnswer(
        one.dropMimeData(
            data, Qt.DropAction.CopyAction, 2, 3, QModelIndex()),
        False)
    data2 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(
            data2, Qt.DropAction.TargetMoveAction, 3, 5, QModelIndex()),
        False)
    data3 = QMimeData()
    self.assertAnswer(
        one.dropMimeData(
            data3, Qt.DropAction.LinkAction, 5, 7, QModelIndex()),
        False)
    data4 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(
            data4, Qt.DropAction.MoveAction, 7, 2, QModelIndex()),
        False)

class TestQAbstractListModelOfQt(TestQAbstractListModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
