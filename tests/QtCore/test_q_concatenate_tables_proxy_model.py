"""
TestQConcatenateTablesProxyModel asks each function of
QConcatenateTablesProxyModel what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QConcatenateTablesProxyModel, QHash
from cutienator.QtCore import QMimeData, QModelIndex, QObject, QSize
from cutienator.QtCore import QStringList, QStringListModel, QVariant, Qt

from tests.charon_test import CharonTest


class TestQConcatenateTablesProxyModel(CharonTest):
  """The functions of QConcatenateTablesProxyModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QConcatenateTablesProxyModel()
    self.other = QConcatenateTablesProxyModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QConcatenateTablesProxyModel::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QConcatenateTablesProxyModel.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QConcatenateTablesProxyModel.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QConcatenateTablesProxyModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QConcatenateTablesProxyModel.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QConcatenateTablesProxyModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source_models(self) -> None:
    """What 'sourceModels' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractItemModel *>
    #      QConcatenateTablesProxyModel::sourceModels() const
    self.assertEqual(len(one.sourceModels()), 0)
    self.assertEqual(len(other.sourceModels()), 0)

  def test_map_from_source(self) -> None:
    """What 'mapFromSource' answers."""
    one, other = self.one, self.other
    #  QModelIndex QConcatenateTablesProxyModel::mapFromSource(const
    #      QModelIndex &sourceIndex) const
    self.assertAnswer(one.mapFromSource(QModelIndex()), QModelIndex())
    self.assertAnswer(other.mapFromSource(QModelIndex()), QModelIndex())

  def test_map_to_source(self) -> None:
    """What 'mapToSource' answers."""
    one, other = self.one, self.other
    #  QModelIndex QConcatenateTablesProxyModel::mapToSource(const
    #      QModelIndex &proxyIndex) const
    self.assertAnswer(one.mapToSource(QModelIndex()), QModelIndex())
    self.assertAnswer(other.mapToSource(QModelIndex()), QModelIndex())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QConcatenateTablesProxyModel::data(const QModelIndex &index,
    #      int role) const
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())
    self.assertAnswer(one.data(QModelIndex()), QVariant())

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QConcatenateTablesProxyModel::flags(const QModelIndex
    #      &index) const
    self.assertAnswer(one.flags(QModelIndex()), Qt.ItemFlags.NoItemFlags)
    self.assertAnswer(other.flags(QModelIndex()), Qt.ItemFlags.NoItemFlags)

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  QModelIndex QConcatenateTablesProxyModel::index(int row, int column,
    #      const QModelIndex &parent) const
    self.assertAnswer(one.index(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.index(3, 5, QModelIndex()), QModelIndex())
    self.assertAnswer(one.index(2, 3), QModelIndex())

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QConcatenateTablesProxyModel::parent(const QModelIndex
    #      &index) const
    self.assertAnswer(one.parent(QModelIndex()), QModelIndex())
    self.assertAnswer(other.parent(QModelIndex()), QModelIndex())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QConcatenateTablesProxyModel::rowCount(const QModelIndex &parent)
    #      const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)
    self.assertAnswer(one.rowCount(), 0)

  def test_header_data(self) -> None:
    """What 'headerData' answers."""
    one, other = self.one, self.other
    #  QVariant QConcatenateTablesProxyModel::headerData(int section,
    #      Qt::Orientation orientation, int role) const
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal, 3), QVariant())
    self.assertAnswer(
        other.headerData(3, Qt.Orientation.Vertical, 5), QVariant())
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal), QVariant())

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QConcatenateTablesProxyModel::columnCount(const QModelIndex
    #      &parent) const
    self.assertAnswer(one.columnCount(QModelIndex()), 0)
    self.assertAnswer(other.columnCount(QModelIndex()), 0)
    self.assertAnswer(one.columnCount(), 0)

  def test_mime_types(self) -> None:
    """What 'mimeTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QConcatenateTablesProxyModel::mimeTypes() const
    self.assertAnswer(one.mimeTypes(), QStringList([]))
    self.assertAnswer(other.mimeTypes(), QStringList([]))

  def test_can_drop_mime_data(self) -> None:
    """What 'canDropMimeData' answers."""
    one, other = self.one, self.other
    #  bool QConcatenateTablesProxyModel::canDropMimeData(const QMimeData
    #      *data, Qt::DropAction action, int row, int column, const
    #      QModelIndex &parent) const
    data = QMimeData()
    self.assertAnswer(
        one.canDropMimeData(
            data, Qt.DropAction.CopyAction, 2, 3, QModelIndex()),
        False)
    data2 = QMimeData()
    self.assertAnswer(
        other.canDropMimeData(
            data2, Qt.DropAction.TargetMoveAction, 3, 5, QModelIndex()),
        False)
    data3 = QMimeData()
    self.assertAnswer(
        one.canDropMimeData(
            data3, Qt.DropAction.LinkAction, 5, 7, QModelIndex()),
        False)
    data4 = QMimeData()
    self.assertAnswer(
        other.canDropMimeData(
            data4, Qt.DropAction.MoveAction, 7, 2, QModelIndex()),
        False)

  def test_span(self) -> None:
    """What 'span' answers."""
    one, other = self.one, self.other
    #  QSize QConcatenateTablesProxyModel::span(const QModelIndex &index)
    #      const
    self.assertAnswer(one.span(QModelIndex()), QSize(-1, -1))
    self.assertAnswer(other.span(QModelIndex()), QSize(-1, -1))

  def test_role_names(self) -> None:
    """What 'roleNames' answers."""
    one, other = self.one, self.other
    #  QHash<int, QByteArray> QConcatenateTablesProxyModel::roleNames() const
    self.assertAnswer(
        one.roleNames(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                1: QByteArray(b'decoration'),
                2: QByteArray(b'edit'),
                3: QByteArray(b'toolTip'),
                4: QByteArray(b'statusTip'),
                5: QByteArray(b'whatsThis')}))
    self.assertAnswer(
        other.roleNames(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                1: QByteArray(b'decoration'),
                2: QByteArray(b'edit'),
                3: QByteArray(b'toolTip'),
                4: QByteArray(b'statusTip'),
                5: QByteArray(b'whatsThis')}))

  def test_made(self) -> None:
    """What a new QConcatenateTablesProxyModel answers."""
    #  QConcatenateTablesProxyModel::QConcatenateTablesProxyModel(QObject
    #      *parent)
    parent = QObject()
    made = QConcatenateTablesProxyModel(parent)
    parent2 = QObject()
    made = QConcatenateTablesProxyModel(parent2)
    made = QConcatenateTablesProxyModel()

  def test_add_source_model(self) -> None:
    """What 'addSourceModel' answers."""
    one, other = self.one, self.other
    #  void QConcatenateTablesProxyModel::addSourceModel(QAbstractItemModel
    #      *sourceModel)
    sourceModel = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.addSourceModel(sourceModel)
    self.assertEqual(len(one.sourceModels()), 1)
    self.assertAnswer(
        one.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))
    sourceModel2 = QStringListModel(QStringList(['x', 'gh']))
    other.addSourceModel(sourceModel2)
    self.assertEqual(len(other.sourceModels()), 1)
    self.assertAnswer(
        other.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))

  def test_drop_mime_data(self) -> None:
    """What 'dropMimeData' answers."""
    one, other = self.one, self.other
    #  bool QConcatenateTablesProxyModel::dropMimeData(const QMimeData *data,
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

class TestQConcatenateTablesProxyModelOfQt(TestQConcatenateTablesProxyModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
