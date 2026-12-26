"""
TestQSortFilterProxyModel asks each function of QSortFilterProxyModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QItemSelection, QList, QMimeData, QModelIndex
from cutienator.QtCore import QObject, QRegularExpression, QSize
from cutienator.QtCore import QSortFilterProxyModel, QStringList
from cutienator.QtCore import QStringListModel, QVariant, Qt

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

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSortFilterProxyModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_map_to_source(self) -> None:
    """What 'mapToSource' answers."""
    one, other = self.one, self.other
    #  QModelIndex QSortFilterProxyModel::mapToSource(const QModelIndex
    #      &proxyIndex) const
    self.assertAnswer(one.mapToSource(QModelIndex()), QModelIndex())
    self.assertAnswer(other.mapToSource(QModelIndex()), QModelIndex())

  def test_map_from_source(self) -> None:
    """What 'mapFromSource' answers."""
    one, other = self.one, self.other
    #  QModelIndex QSortFilterProxyModel::mapFromSource(const QModelIndex
    #      &sourceIndex) const
    self.assertAnswer(one.mapFromSource(QModelIndex()), QModelIndex())
    self.assertAnswer(other.mapFromSource(QModelIndex()), QModelIndex())

  def test_map_selection_to_source(self) -> None:
    """What 'mapSelectionToSource' answers."""
    one, other = self.one, self.other
    #  QItemSelection QSortFilterProxyModel::mapSelectionToSource(const
    #      QItemSelection &proxySelection) const
    given = one.mapSelectionToSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)
    given = other.mapSelectionToSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)

  def test_map_selection_from_source(self) -> None:
    """What 'mapSelectionFromSource' answers."""
    one, other = self.one, self.other
    #  QItemSelection QSortFilterProxyModel::mapSelectionFromSource(const
    #      QItemSelection &sourceSelection) const
    given = one.mapSelectionFromSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)
    given = other.mapSelectionFromSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)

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

  def test_filter_accepts_row(self) -> None:
    """What 'filterAcceptsRow' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::filterAcceptsRow(int source_row, const
    #      QModelIndex &source_parent) const
    self.assertAnswer(one.filterAcceptsRow(2, QModelIndex()), True)
    self.assertAnswer(other.filterAcceptsRow(3, QModelIndex()), True)
    self.assertAnswer(one.filterAcceptsRow(5, QModelIndex()), True)
    self.assertAnswer(other.filterAcceptsRow(7, QModelIndex()), True)

  def test_filter_accepts_column(self) -> None:
    """What 'filterAcceptsColumn' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::filterAcceptsColumn(int source_column,
    #      const QModelIndex &source_parent) const
    self.assertAnswer(one.filterAcceptsColumn(2, QModelIndex()), True)
    self.assertAnswer(other.filterAcceptsColumn(3, QModelIndex()), True)
    self.assertAnswer(one.filterAcceptsColumn(5, QModelIndex()), True)
    self.assertAnswer(other.filterAcceptsColumn(7, QModelIndex()), True)

  def test_less_than(self) -> None:
    """What 'lessThan' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::lessThan(const QModelIndex &source_left,
    #      const QModelIndex &source_right) const
    self.assertAnswer(one.lessThan(QModelIndex(), QModelIndex()), False)
    self.assertAnswer(other.lessThan(QModelIndex(), QModelIndex()), False)
    self.assertAnswer(one.lessThan(QModelIndex(), QModelIndex()), False)
    self.assertAnswer(other.lessThan(QModelIndex(), QModelIndex()), False)

  def test_data_change_relevance_flags(self) -> None:
    """What 'dataChangeRelevanceFlags' answers."""
    one, other = self.one, self.other
    #  DataChangeRelevanceFlags
    #      QSortFilterProxyModel::dataChangeRelevanceFlags(const QModelIndex
    #      &sourceTopLeft, const QModelIndex &sourceBottomRight, const
    #      QList<int> &roles) const
    self.assertAnswer(
        one.dataChangeRelevanceFlags(
            QModelIndex(),
            QModelIndex(),
            QList[int]([2, 3, 5, 7, 2, 3, 5, 7])),
        QSortFilterProxyModel.DataChangeRelevanceFlags
        .RelevantForFilteringAndSorting)
    self.assertAnswer(
        other.dataChangeRelevanceFlags(
            QModelIndex(),
            QModelIndex(),
            QList[int]([3, 5, 7, 2, 3, 5, 7, 2])),
        QSortFilterProxyModel.DataChangeRelevanceFlags
        .RelevantForFilteringAndSorting)

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  QModelIndex QSortFilterProxyModel::index(int row, int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.index(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.index(3, 5, QModelIndex()), QModelIndex())
    self.assertAnswer(one.index(2, 3), QModelIndex())

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QSortFilterProxyModel::parent(const QModelIndex &child)
    #      const
    self.assertAnswer(one.parent(QModelIndex()), QModelIndex())
    self.assertAnswer(other.parent(QModelIndex()), QModelIndex())

  def test_sibling(self) -> None:
    """What 'sibling' answers."""
    one, other = self.one, self.other
    #  QModelIndex QSortFilterProxyModel::sibling(int row, int column, const
    #      QModelIndex &idx) const
    self.assertAnswer(one.sibling(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.sibling(3, 5, QModelIndex()), QModelIndex())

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

  def test_mime_data(self) -> None:
    """What 'mimeData' answers."""
    one, other = self.one, self.other
    #  QMimeData *QSortFilterProxyModel::mimeData(const QModelIndexList
    #      &indexes) const
    self.assertIs(
        type(
            one.mimeData(
                QList[QModelIndex](
                    [
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex()]))),
        QMimeData)
    self.assertIs(
        type(
            other.mimeData(
                QList[QModelIndex](
                    [
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex()]))),
        QMimeData)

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

  def test_buddy(self) -> None:
    """What 'buddy' answers."""
    one, other = self.one, self.other
    #  QModelIndex QSortFilterProxyModel::buddy(const QModelIndex &index)
    #      const
    self.assertAnswer(one.buddy(QModelIndex()), QModelIndex())
    self.assertAnswer(other.buddy(QModelIndex()), QModelIndex())

  def test_match(self) -> None:
    """What 'match' answers."""
    one, other = self.one, self.other
    #  QModelIndexList QSortFilterProxyModel::match(const QModelIndex &start,
    #      int role, const QVariant &value, int hits, Qt::MatchFlags flags)
    #      const
    self.assertAnswer(
        one.match(
            QModelIndex(), 2, QVariant(5), 3, Qt.MatchFlags.MatchContains),
        QList[QModelIndex]([]))
    self.assertAnswer(
        other.match(
            QModelIndex(),
            3,
            QVariant('12'),
            5,
            Qt.MatchFlags.MatchRecursive),
        QList[QModelIndex]([]))
    self.assertAnswer(
        one.match(QModelIndex(), 2, QVariant(5)), QList[QModelIndex]([]))
    self.assertAnswer(
        one.match(QModelIndex(), 2, QVariant(5), 3), QList[QModelIndex]([]))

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

  def test_set_source_model(self) -> None:
    """What 'setSourceModel' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::setSourceModel(QAbstractItemModel
    #      *sourceModel)
    sourceModel = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setSourceModel(sourceModel)
    self.assertAnswer(
        one.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        one.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    sourceModel2 = QStringListModel(QStringList(['x', 'gh']))
    other.setSourceModel(sourceModel2)
    self.assertAnswer(
        other.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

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
    #  void
    #      QSortFilterProxyModel::setFilterCaseSensitivity(Qt::CaseSensitivit
    #      y cs)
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

  def test_made(self) -> None:
    """What a new QSortFilterProxyModel answers."""
    #  QSortFilterProxyModel::QSortFilterProxyModel(QObject *parent)
    parent = QObject()
    made = QSortFilterProxyModel(parent)
    parent2 = QObject()
    made = QSortFilterProxyModel(parent2)
    made = QSortFilterProxyModel()

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::invalidate()
    one.invalidate()
    other.invalidate()

  def test_begin_filter_change(self) -> None:
    """What 'beginFilterChange' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::beginFilterChange()
    one.beginFilterChange()
    other.beginFilterChange()

  def test_end_filter_change(self) -> None:
    """What 'endFilterChange' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::endFilterChange(Directions directions)
    one.endFilterChange(QSortFilterProxyModel.Directions.Rows)
    other.endFilterChange(QSortFilterProxyModel.Directions.Both)
    one.endFilterChange()

  def test_invalidate_filter(self) -> None:
    """What 'invalidateFilter' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::invalidateFilter()
    one.invalidateFilter()
    other.invalidateFilter()

  def test_invalidate_rows_filter(self) -> None:
    """What 'invalidateRowsFilter' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::invalidateRowsFilter()
    one.invalidateRowsFilter()
    other.invalidateRowsFilter()

  def test_invalidate_columns_filter(self) -> None:
    """What 'invalidateColumnsFilter' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::invalidateColumnsFilter()
    one.invalidateColumnsFilter()
    other.invalidateColumnsFilter()

  def test_drop_mime_data(self) -> None:
    """What 'dropMimeData' answers."""
    one, other = self.one, self.other
    #  bool QSortFilterProxyModel::dropMimeData(const QMimeData *data,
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

  def test_dynamic_sort_filter_changed(self) -> None:
    """What 'dynamicSortFilterChanged' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::dynamicSortFilterChanged(bool
    #      dynamicSortFilter)
    self.assertEmits(one.dynamicSortFilterChanged, (True,), (True,))
    self.assertEmits(other.dynamicSortFilterChanged, (False,), (False,))

  def test_filter_case_sensitivity_changed(self) -> None:
    """What 'filterCaseSensitivityChanged' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::filterCaseSensitivityChanged(Qt::CaseSensi
    #      tivity filterCaseSensitivity)
    self.assertEmits(
        one.filterCaseSensitivityChanged,
        (Qt.CaseSensitivity.CaseSensitive,),
        (Qt.CaseSensitivity.CaseSensitive,))
    self.assertEmits(
        other.filterCaseSensitivityChanged,
        (Qt.CaseSensitivity.CaseSensitive,),
        (Qt.CaseSensitivity.CaseSensitive,))

  def test_sort_case_sensitivity_changed(self) -> None:
    """What 'sortCaseSensitivityChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      QSortFilterProxyModel::sortCaseSensitivityChanged(Qt::CaseSensitiv
    #      ity sortCaseSensitivity)
    self.assertEmits(
        one.sortCaseSensitivityChanged,
        (Qt.CaseSensitivity.CaseSensitive,),
        (Qt.CaseSensitivity.CaseSensitive,))
    self.assertEmits(
        other.sortCaseSensitivityChanged,
        (Qt.CaseSensitivity.CaseSensitive,),
        (Qt.CaseSensitivity.CaseSensitive,))

  def test_sort_locale_aware_changed(self) -> None:
    """What 'sortLocaleAwareChanged' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::sortLocaleAwareChanged(bool
    #      sortLocaleAware)
    self.assertEmits(one.sortLocaleAwareChanged, (True,), (True,))
    self.assertEmits(other.sortLocaleAwareChanged, (False,), (False,))

  def test_sort_role_changed(self) -> None:
    """What 'sortRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::sortRoleChanged(int sortRole)
    self.assertEmits(one.sortRoleChanged, (2,), (2,))
    self.assertEmits(other.sortRoleChanged, (3,), (3,))

  def test_filter_role_changed(self) -> None:
    """What 'filterRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::filterRoleChanged(int filterRole)
    self.assertEmits(one.filterRoleChanged, (2,), (2,))
    self.assertEmits(other.filterRoleChanged, (3,), (3,))

  def test_recursive_filtering_enabled_changed(self) -> None:
    """What 'recursiveFilteringEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::recursiveFilteringEnabledChanged(bool
    #      recursiveFilteringEnabled)
    self.assertEmits(one.recursiveFilteringEnabledChanged, (True,), (True,))
    self.assertEmits(
        other.recursiveFilteringEnabledChanged, (False,), (False,))

  def test_auto_accept_child_rows_changed(self) -> None:
    """What 'autoAcceptChildRowsChanged' answers."""
    one, other = self.one, self.other
    #  void QSortFilterProxyModel::autoAcceptChildRowsChanged(bool
    #      autoAcceptChildRows)
    self.assertEmits(one.autoAcceptChildRowsChanged, (True,), (True,))
    self.assertEmits(other.autoAcceptChildRowsChanged, (False,), (False,))

class TestQSortFilterProxyModelOfQt(TestQSortFilterProxyModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
