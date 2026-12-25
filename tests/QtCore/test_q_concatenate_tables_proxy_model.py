"""
TestQConcatenateTablesProxyModel asks each function of
QConcatenateTablesProxyModel what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtCore import QConcatenateTablesProxyModel
from cutienator.QtCore import QHash
from cutienator.QtCore import QModelIndex
from cutienator.QtCore import QSize
from cutienator.QtCore import QStringList
from cutienator.QtCore import QVariant
from cutienator.QtCore import Qt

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
