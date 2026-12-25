"""
TestQSortFilterProxyModel asks each function of QSortFilterProxyModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QModelIndex
from cutienator.QtCore import QRegularExpression
from cutienator.QtCore import QSize
from cutienator.QtCore import QSortFilterProxyModel
from cutienator.QtCore import QStringList
from cutienator.QtCore import QVariant
from cutienator.QtCore import Qt

from tests.charon_test import CharonTest


class TestQSortFilterProxyModel(CharonTest):
  """The functions of QSortFilterProxyModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSortFilterProxyModel()
    self.other = QSortFilterProxyModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSortFilterProxyModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSortFilterProxyModel.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QSortFilterProxyModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSortFilterProxyModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSortFilterProxyModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_filter_regular_expression(self) -> None:
    """What 'filterRegularExpression' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QSortFilterProxyModel::filterRegularExpression()
    #      const
    self.assertAnswer(
        one.filterRegularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.filterRegularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_filter_key_column(self) -> None:
    """What 'filterKeyColumn' answers."""
    one, other = self.one, self.other
    #  int QSortFilterProxyModel::filterKeyColumn() const
    self.assertAnswer(one.filterKeyColumn(), 0)
    self.assertAnswer(other.filterKeyColumn(), 0)

  def test_filter_case_sensitivity(self) -> None:
    """What 'filterCaseSensitivity' answers."""
    one, other = self.one, self.other
    #  Qt::CaseSensitivity QSortFilterProxyModel::filterCaseSensitivity()
    #      const
    self.assertAnswer(
        one.filterCaseSensitivity(), Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(
        other.filterCaseSensitivity(), Qt.CaseSensitivity.CaseSensitive)

  def test_sort_case_sensitivity(self) -> None:
    """What 'sortCaseSensitivity' answers."""
    one, other = self.one, self.other
    #  Qt::CaseSensitivity QSortFilterProxyModel::sortCaseSensitivity() const
    self.assertAnswer(
        one.sortCaseSensitivity(), Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(
        other.sortCaseSensitivity(), Qt.CaseSensitivity.CaseSensitive)

  def test_is_sort_locale_aware(self) -> None:
    """What 'isSortLocaleAware' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::isSortLocaleAware() const
    self.assertAnswer(one.isSortLocaleAware(), False)
    self.assertAnswer(other.isSortLocaleAware(), False)

  def test_sort_column(self) -> None:
    """What 'sortColumn' answers."""
    one, other = self.one, self.other
    #  int QSortFilterProxyModel::sortColumn() const
    self.assertAnswer(one.sortColumn(), -1)
    self.assertAnswer(other.sortColumn(), -1)

  def test_sort_order(self) -> None:
    """What 'sortOrder' answers."""
    one, other = self.one, self.other
    #  Qt::SortOrder QSortFilterProxyModel::sortOrder() const
    self.assertAnswer(one.sortOrder(), Qt.SortOrder.AscendingOrder)
    self.assertAnswer(other.sortOrder(), Qt.SortOrder.AscendingOrder)

  def test_dynamic_sort_filter(self) -> None:
    """What 'dynamicSortFilter' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::dynamicSortFilter() const
    self.assertAnswer(one.dynamicSortFilter(), True)
    self.assertAnswer(other.dynamicSortFilter(), True)

  def test_sort_role(self) -> None:
    """What 'sortRole' answers."""
    one, other = self.one, self.other
    #  int QSortFilterProxyModel::sortRole() const
    self.assertAnswer(one.sortRole(), 0)
    self.assertAnswer(other.sortRole(), 0)

  def test_filter_role(self) -> None:
    """What 'filterRole' answers."""
    one, other = self.one, self.other
    #  int QSortFilterProxyModel::filterRole() const
    self.assertAnswer(one.filterRole(), 0)
    self.assertAnswer(other.filterRole(), 0)

  def test_is_recursive_filtering_enabled(self) -> None:
    """What 'isRecursiveFilteringEnabled' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::isRecursiveFilteringEnabled() const
    self.assertAnswer(one.isRecursiveFilteringEnabled(), False)
    self.assertAnswer(other.isRecursiveFilteringEnabled(), False)

  def test_auto_accept_child_rows(self) -> None:
    """What 'autoAcceptChildRows' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::autoAcceptChildRows() const
    self.assertAnswer(one.autoAcceptChildRows(), False)
    self.assertAnswer(other.autoAcceptChildRows(), False)

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QSortFilterProxyModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)
    self.assertAnswer(one.rowCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QSortFilterProxyModel::columnCount(const QModelIndex &parent)
    #      const
    self.assertAnswer(one.columnCount(QModelIndex()), 0)
    self.assertAnswer(other.columnCount(QModelIndex()), 0)
    self.assertAnswer(one.columnCount(), 0)

  def test_has_children(self) -> None:
    """What 'hasChildren' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::hasChildren(const QModelIndex &parent)
    #      const
    self.assertAnswer(one.hasChildren(QModelIndex()), False)
    self.assertAnswer(other.hasChildren(QModelIndex()), False)
    self.assertAnswer(one.hasChildren(QModelIndex()), False)
    self.assertAnswer(other.hasChildren(QModelIndex()), False)
    self.assertAnswer(one.hasChildren(), False)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QSortFilterProxyModel::data(const QModelIndex &index, int
    #      role) const
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())
    self.assertAnswer(one.data(QModelIndex()), QVariant())

  def test_header_data(self) -> None:
    """What 'headerData' answers."""
    one, other = self.one, self.other
    #  QVariant QSortFilterProxyModel::headerData(int section,
    #      Qt::Orientation orientation, int role) const
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal, 3), QVariant())
    self.assertAnswer(
        other.headerData(3, Qt.Orientation.Vertical, 5), QVariant())
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal), QVariant())

  def test_can_fetch_more(self) -> None:
    """What 'canFetchMore' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::canFetchMore(const QModelIndex &parent)
    #      const
    self.assertAnswer(one.canFetchMore(QModelIndex()), False)
    self.assertAnswer(other.canFetchMore(QModelIndex()), False)
    self.assertAnswer(one.canFetchMore(QModelIndex()), False)
    self.assertAnswer(other.canFetchMore(QModelIndex()), False)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QSortFilterProxyModel::flags(const QModelIndex &index)
    #      const
    self.assertAnswer(one.flags(QModelIndex()), Qt.ItemFlags.NoItemFlags)
    self.assertAnswer(other.flags(QModelIndex()), Qt.ItemFlags.NoItemFlags)

  def test_span(self) -> None:
    """What 'span' answers."""
    one, other = self.one, self.other
    #  QSize QSortFilterProxyModel::span(const QModelIndex &index) const
    self.assertAnswer(one.span(QModelIndex()), QSize(1, 1))
    self.assertAnswer(other.span(QModelIndex()), QSize(1, 1))

  def test_mime_types(self) -> None:
    """What 'mimeTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QSortFilterProxyModel::mimeTypes() const
    self.assertAnswer(
        one.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))
    self.assertAnswer(
        other.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))

  def test_supported_drop_actions(self) -> None:
    """What 'supportedDropActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QSortFilterProxyModel::supportedDropActions() const
    self.assertAnswer(one.supportedDropActions(), Qt.DropActions.CopyAction)
    self.assertAnswer(
        other.supportedDropActions(), Qt.DropActions.CopyAction)

  def test_set_filter_key_column(self) -> None:
    """What 'setFilterKeyColumn' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setFilterKeyColumn(int column)
    one.setFilterKeyColumn(2)
    self.assertAnswer(one.filterKeyColumn(), 2)
    other.setFilterKeyColumn(3)
    self.assertAnswer(other.filterKeyColumn(), 3)

  def test_set_filter_case_sensitivity(self) -> None:
    """What 'setFilterCaseSensitivity' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setFilterCaseSensitivity(Qt::
    #      CaseSensitivity cs)
    one.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)
    other.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)

  def test_set_sort_case_sensitivity(self) -> None:
    """What 'setSortCaseSensitivity' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setSortCaseSensitivity(Qt::CaseSensitivity
    #      cs)
    one.setSortCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)
    other.setSortCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)

  def test_set_sort_locale_aware(self) -> None:
    """What 'setSortLocaleAware' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setSortLocaleAware(bool on)
    one.setSortLocaleAware(True)
    self.assertAnswer(one.isSortLocaleAware(), True)
    other.setSortLocaleAware(False)

  def test_set_dynamic_sort_filter(self) -> None:
    """What 'setDynamicSortFilter' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setDynamicSortFilter(bool enable)
    one.setDynamicSortFilter(True)
    other.setDynamicSortFilter(False)
    self.assertAnswer(other.dynamicSortFilter(), False)

  def test_set_sort_role(self) -> None:
    """What 'setSortRole' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setSortRole(int role)
    one.setSortRole(Qt.ItemDataRole.DecorationRole)
    self.assertAnswer(one.sortRole(), 1)
    other.setSortRole(Qt.ItemDataRole.RemoteObjectsCacheRole)
    self.assertAnswer(other.sortRole(), 255)
    one.setSortRole(2)
    self.assertAnswer(one.sortRole(), 2)
    other.setSortRole(3)
    self.assertAnswer(other.sortRole(), 3)

  def test_set_filter_role(self) -> None:
    """What 'setFilterRole' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setFilterRole(int role)
    one.setFilterRole(Qt.ItemDataRole.DecorationRole)
    self.assertAnswer(one.filterRole(), 1)
    other.setFilterRole(Qt.ItemDataRole.RemoteObjectsCacheRole)
    self.assertAnswer(other.filterRole(), 255)
    one.setFilterRole(2)
    self.assertAnswer(one.filterRole(), 2)
    other.setFilterRole(3)
    self.assertAnswer(other.filterRole(), 3)

  def test_set_recursive_filtering_enabled(self) -> None:
    """What 'setRecursiveFilteringEnabled' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setRecursiveFilteringEnabled(bool
    #      recursive)
    one.setRecursiveFilteringEnabled(True)
    self.assertAnswer(one.isRecursiveFilteringEnabled(), True)
    other.setRecursiveFilteringEnabled(False)

  def test_set_auto_accept_child_rows(self) -> None:
    """What 'setAutoAcceptChildRows' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setAutoAcceptChildRows(bool accept)
    one.setAutoAcceptChildRows(True)
    self.assertAnswer(one.autoAcceptChildRows(), True)
    other.setAutoAcceptChildRows(False)

  def test_set_filter_regular_expression(self) -> None:
    """What 'setFilterRegularExpression' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setFilterRegularExpression(const QString
    #      &pattern)
    one.setFilterRegularExpression('Hello World')
    self.assertAnswer(
        one.filterRegularExpression(),
        QRegularExpression(
            'Hello World', QRegularExpression.PatternOption(0)))
    other.setFilterRegularExpression('abcdefgh')
    self.assertAnswer(
        other.filterRegularExpression(),
        QRegularExpression('abcdefgh', QRegularExpression.PatternOption(0)))
    #  void QSortFilterProxyModel::setFilterRegularExpression(const
    #      QRegularExpression &regularExpression)
    one.setFilterRegularExpression(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.filterRegularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setFilterRegularExpression(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.filterRegularExpression(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_filter_wildcard(self) -> None:
    """What 'setFilterWildcard' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setFilterWildcard(const QString &pattern)
    one.setFilterWildcard('Hello World')
    self.assertAnswer(
        one.filterRegularExpression(),
        QRegularExpression(
            '(?s:Hello World)', QRegularExpression.PatternOption(0)))
    other.setFilterWildcard('abcdefgh')
    self.assertAnswer(
        other.filterRegularExpression(),
        QRegularExpression(
            '(?s:abcdefgh)', QRegularExpression.PatternOption(0)))

  def test_set_filter_fixed_string(self) -> None:
    """What 'setFilterFixedString' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setFilterFixedString(const QString
    #      &pattern)
    one.setFilterFixedString('Hello World')
    self.assertAnswer(
        one.filterRegularExpression(),
        QRegularExpression(
            'Hello\\ World', QRegularExpression.PatternOption(0)))
    other.setFilterFixedString('abcdefgh')
    self.assertAnswer(
        other.filterRegularExpression(),
        QRegularExpression('abcdefgh', QRegularExpression.PatternOption(0)))

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::setData(const QModelIndex &index, const
    #      QVariant &value, int role)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(5), 2), False)
    self.assertAnswer(other.setData(QModelIndex(), QVariant('12'), 3), False)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(2.5), 5), False)
    self.assertAnswer(other.setData(QModelIndex(), QVariant(5), 7), False)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(5)), False)

  def test_set_header_data(self) -> None:
    """What 'setHeaderData' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::setHeaderData(int section, Qt::Orientation
    #      orientation, const QVariant &value, int role)
    self.assertAnswer(
        one.setHeaderData(2, Qt.Orientation.Horizontal, QVariant(5), 3),
        False)
    self.assertAnswer(
        other.setHeaderData(3, Qt.Orientation.Vertical, QVariant('12'), 5),
        False)
    self.assertAnswer(
        one.setHeaderData(5, Qt.Orientation.Horizontal, QVariant(2.5), 7),
        False)
    self.assertAnswer(
        other.setHeaderData(7, Qt.Orientation.Vertical, QVariant(5), 2),
        False)
    self.assertAnswer(
        one.setHeaderData(2, Qt.Orientation.Horizontal, QVariant(5)), False)

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::invalidate()
    one.invalidate()
    other.invalidate()

  def test_insert_rows(self) -> None:
    """What 'insertRows' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::insertRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.insertRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.insertRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertRows(2, 3), False)

  def test_insert_columns(self) -> None:
    """What 'insertColumns' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::insertColumns(int column, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertColumns(2, 3, QModelIndex()), False)
    self.assertAnswer(other.insertColumns(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertColumns(5, 7, QModelIndex()), False)
    self.assertAnswer(other.insertColumns(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertColumns(2, 3), False)

  def test_remove_rows(self) -> None:
    """What 'removeRows' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::removeRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeRows(2, 3), False)

  def test_remove_columns(self) -> None:
    """What 'removeColumns' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::removeColumns(int column, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeColumns(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeColumns(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeColumns(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeColumns(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeColumns(2, 3), False)

  def test_fetch_more(self) -> None:
    """What 'fetchMore' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::fetchMore(const QModelIndex &parent)
    one.fetchMore(QModelIndex())
    other.fetchMore(QModelIndex())

  def test_sort(self) -> None:
    """What 'sort' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::sort(int column, Qt::SortOrder order)
    one.sort(2, Qt.SortOrder.DescendingOrder)
    self.assertAnswer(one.sortColumn(), 2)
    self.assertAnswer(one.sortOrder(), Qt.SortOrder.DescendingOrder)
    other.sort(3, Qt.SortOrder.DescendingOrder)
    self.assertAnswer(other.sortColumn(), 3)
    self.assertAnswer(other.sortOrder(), Qt.SortOrder.DescendingOrder)
    one.sort(2)
    self.assertAnswer(one.sortOrder(), Qt.SortOrder.AscendingOrder)
