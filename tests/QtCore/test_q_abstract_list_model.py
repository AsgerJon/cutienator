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
    given = one.index(2, 3, QModelIndex())
    self.assertIs(type(given), QModelIndex)
    given = other.index(3, 5, QModelIndex())
    self.assertIs(type(given), QModelIndex)
    given = one.index(2)
    self.assertIs(type(given), QModelIndex)
    self.assertAnswer(given.row(), 2)
    self.assertAnswer(given.column(), 0)
    self.assertAnswer(
        given.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsEditable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsEnabled |
        Qt.ItemFlags.ItemNeverHasChildren)
    self.assertAnswer(given.isValid(), True)
    given = one.index(2, 3)
    self.assertIs(type(given), QModelIndex)

  def test_sibling(self) -> None:
    """What 'sibling' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractListModel::sibling(int row, int column, const
    #      QModelIndex &idx) const
    given = one.sibling(2, 3, QModelIndex())
    self.assertIs(type(given), QModelIndex)
    given = other.sibling(3, 5, QModelIndex())
    self.assertIs(type(given), QModelIndex)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QAbstractListModel::flags(const QModelIndex &index)
    #      const
    self.assertAnswer(
        one.flags(QModelIndex()), Qt.ItemFlags.ItemIsDropEnabled)
    self.assertAnswer(
        other.flags(QModelIndex()), Qt.ItemFlags.ItemIsDropEnabled)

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
            data3, Qt.DropAction.CopyAction, 5, 7, QModelIndex()),
        False)
    data4 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(
            data4, Qt.DropAction.TargetMoveAction, 7, 2, QModelIndex()),
        False)
