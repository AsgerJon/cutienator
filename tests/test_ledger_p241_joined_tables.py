"""
Ledger P241: a source of a QConcatenateTablesProxyModel goes. Qt keeps its
address and reads through it at the next use of the proxy; its rows leave the
proxy now. And what else Qt takes for granted there: that there is a source
for each row, and that no model shows itself.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any, List
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QAbstractItemModel  # NOQA
from cutienator.QtCore import QAbstractTableModel  # NOQA
from cutienator.QtCore import QConcatenateTablesProxyModel  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent  # NOQA
from cutienator.QtCore import QIdentityProxyModel, QMimeData  # NOQA
from cutienator.QtCore import QModelIndex, QObject  # NOQA
from cutienator.QtCore import QPersistentModelIndex  # NOQA
from cutienator.QtCore import QSortFilterProxyModel, Qt  # NOQA
from cutienator.QtCore import QTransposeProxyModel  # NOQA
from cutienator.QtGui import QStandardItem, QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QTableView  # NOQA
from cutienator.QtWidgets import QTableWidget  # NOQA


class TestJoinedTables(TestCase):
  """What a proxy of several tables shows as one of them goes."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def setUp(self) -> None:
    """Holds what fills freed memory again."""
    self.kept = []  # type: List[Any]

  def _table(self, name: str, rows: int = 3,
             columns: int = 2) -> QStandardItemModel:
    """A table whose cells say where they are."""
    out = QStandardItemModel(rows, columns)
    for row in range(rows):
      for column in range(columns):
        out.setItem(row, column, QStandardItem(
            '%s%d%d' % (name, row, column)))
    return out

  def _joined(self, *sources: Any) -> QConcatenateTablesProxyModel:
    """A proxy of some sources."""
    out = QConcatenateTablesProxyModel()
    for source in sources:
      out.addSourceModel(source)
    return out

  def _remove(self, *objects: Any) -> None:
    """Has Qt remove some objects, and their memory filled again."""
    for each in objects:
      each.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.kept.append([bytes(range(200)) + bytes([i]) for i in range(200)])

  def _texts(self, model: QAbstractItemModel) -> List[Any]:
    """The first column."""
    return [model.index(row, 0).data().value()
            for row in range(model.rowCount())]

  def test_each_place(self) -> None:
    """The first, the last, one between, and all of them."""
    for number in range(3):
      sources = [self._table(name) for name in 'abc']
      proxy = self._joined(*sources)
      gone = sources.pop(number)
      self._remove(gone)
      left = ['%s%d0' % (name, row) for name in 'abc' for row in range(3)
              if name != 'abc'[number]]
      self.assertEqual(self._texts(proxy), left)
      self.assertEqual(len(proxy.sourceModels()), 2)
      self._remove(*sources)
      self.assertEqual((proxy.rowCount(), proxy.columnCount()), (0, 0))
      self.assertEqual(proxy.sourceModels().size(), 0)
      self.assertEqual(proxy.flags(QModelIndex()), Qt.ItemFlag.NoItemFlags)

  def test_what_else_it_answers(self) -> None:
    """Headers, names of roles, kinds of data, and more columns."""
    first, second = self._table('a', 3, 1), self._table('b', 2, 4)
    proxy = self._joined(first, second)
    self.assertEqual(proxy.columnCount(), 1)
    self._remove(first)
    self.assertEqual(proxy.columnCount(), 4)
    self.assertEqual(
        proxy.headerData(1, Qt.Orientation.Vertical).value(), 2)
    self.assertGreater(len(proxy.roleNames()), 0)
    self.assertGreater(len(proxy.mimeTypes()), 0)

  def test_the_view_hears_it(self) -> None:
    """Rows go out with the signals of rows, and the current one moves."""
    first, second = self._table('a'), self._table('b')
    proxy, view, heard = self._joined(first, second), QTableView(), []
    view.setModel(proxy)
    view.show()
    view.setCurrentIndex(proxy.index(4, 0))
    self.app.processEvents()
    proxy.rowsAboutToBeRemoved.connect(
        lambda parent, one, last: heard.append(
            (one, last, self._texts(proxy))))
    proxy.rowsRemoved.connect(
        lambda parent, one, last: heard.append(
            (one, last, self._texts(proxy))))
    self._remove(first)
    self.app.processEvents()
    view.grab()
    left = ['b00', 'b10', 'b20']
    self.assertEqual(heard, [(0, 2, [None] * 3 + left), (0, 2, left)])
    self.assertEqual(view.currentIndex().row(), 1)
    self.assertEqual(view.verticalHeader().count(), 3)

  def test_kept_indexes(self) -> None:
    """A persistent index goes with its row, or on to where that is."""
    first, second = self._table('a'), self._table('b')
    proxy = self._joined(first, second)
    gone = QPersistentModelIndex(proxy.index(1, 0))
    there = QPersistentModelIndex(proxy.index(4, 0))
    self._remove(first)
    self.assertFalse(gone.isValid())
    self.assertEqual((there.row(), there.data().value()), (1, 'b10'))

  def test_of_any_kind(self) -> None:
    """The model of a table widget, one of a program, one of a parent."""

    class Mine(QAbstractTableModel):
      """A table of a program."""

      def rowCount(self, parent: Any = None) -> int:
        """Asked by Qt."""
        return 2

      def columnCount(self, parent: Any = None) -> int:
        """Asked by Qt."""
        return 2

      def data(self, index: Any, role: int = 0) -> Any:
        """Asked by Qt."""
        return 'mine' if role == 0 else None

    left = self._table('b', 1)
    holder = QObject()
    widget = QTableWidget(2, 2)
    for source, gone in ((widget.model(), widget), (Mine(), None),
                         (QStandardItemModel(4, 2, holder), holder)):
      proxy = self._joined(source, left)
      self.assertGreater(proxy.rowCount(), 1)
      self._remove(source if gone is None else gone)
      self.assertEqual(self._texts(proxy), ['b00'])

  def test_in_several_proxies(self) -> None:
    """In two at once, below a filter, and one proxy in another."""
    first, second = self._table('a'), self._table('b')
    one, two = self._joined(first, second), self._joined(second, first)
    above = QSortFilterProxyModel()
    above.setSourceModel(self._joined(one, self._table('c', 1)))
    above.sort(0, Qt.SortOrder.DescendingOrder)
    self.kept.append(above.sourceModel())
    self.assertEqual(above.rowCount(), 7)
    self._remove(first)
    left = ['b00', 'b10', 'b20']
    self.assertEqual((self._texts(one), self._texts(two)), (left, left))
    self.assertEqual(above.rowCount(), len(self._texts(above)))
    self.assertEqual(self._texts(above)[-3:], left[::-1])

  def test_a_source_told_nobody(self) -> None:
    """'source.disconnect()' takes Qt's own connections along, and the end of
    the source is heard all the same."""
    first, second = self._table('a'), self._table('b')
    proxy = self._joined(first, second)
    first.disconnect()
    self._remove(first)
    self.assertEqual(self._texts(proxy), ['b00', 'b10', 'b20'])

  def test_while_another_changes(self) -> None:
    """One goes in a slot of another that is in the middle of a change,
    before the proxy heard the end of that and after it."""
    for isEarly in (True, False):
      first, second = self._table('a'), self._table('b')

      def slot(*_: Any) -> None:
        """Called as the row of the second is out."""
        self._remove(first)

      if isEarly:
        second.rowsRemoved.connect(slot)
      proxy, view = self._joined(first, second), QTableView()
      view.setModel(proxy)
      if not isEarly:
        second.rowsRemoved.connect(slot)
      second.removeRow(0)
      self.app.processEvents()
      view.grab()
      self.assertEqual(self._texts(proxy), ['b10', 'b20'])
      self.assertEqual(view.verticalHeader().count(), 2)

  def test_the_proxy_goes_first(self) -> None:
    """The source goes on, and goes later."""
    first, second = self._table('a'), self._table('b')
    proxy = self._joined(first, second)
    self._remove(proxy)
    first.appendRow(QStandardItem('more'))
    self._remove(first)
    self.assertEqual(second.rowCount(), 3)

  def test_put_in_and_taken_out(self) -> None:
    """Twice, none, a stranger; and another in the place of one gone."""
    first, second = self._table('a'), self._table('b')
    proxy = self._joined(first)
    with self.assertRaises(ValueError):
      proxy.addSourceModel(first)
    with self.assertRaises(ValueError):
      proxy.removeSourceModel(second)
    for function in (proxy.addSourceModel, proxy.removeSourceModel):
      with self.assertRaises(TypeError):
        function(None)
    self._remove(first)
    proxy.addSourceModel(second)
    self.assertEqual(self._texts(proxy), ['b00', 'b10', 'b20'])
    proxy.removeSourceModel(second)
    self.assertEqual(proxy.rowCount(), 0)
    with self.assertRaises(ValueError):
      proxy.removeSourceModel(second)

  def test_taken_out_in_a_slot_and_put_in_again(self) -> None:
    """As its rows are out."""
    first, second = self._table('a'), self._table('b')
    proxy, turns = self._joined(first, second), []

    def slot(*_: Any) -> None:
      """Puts it behind the other, once."""
      if not turns:
        turns.append(1)
        proxy.addSourceModel(first)

    proxy.rowsRemoved.connect(slot)
    proxy.removeSourceModel(first)
    self.assertEqual(self._texts(proxy), [
        'b00', 'b10', 'b20', 'a00', 'a10', 'a20'])
    self._remove(first)
    self.assertEqual(self._texts(proxy), ['b00', 'b10', 'b20'])

  def test_rows_nobody_was_told_of(self) -> None:
    """A source has fewer rows, or more, than the proxy heard of."""
    first, second = self._table('a'), self._table('b')
    proxy, view = self._joined(first, second), QTableView()
    view.setModel(proxy)
    view.show()
    last = proxy.index(5, 0)
    second.blockSignals(True)
    second.setRowCount(1)
    self.assertFalse(proxy.index(5, 0).isValid())
    self.assertEqual(proxy.flags(last), Qt.ItemFlag.NoItemFlags)
    self.assertEqual(len(proxy.itemData(last)), 0)
    self.assertFalse(proxy.setData(last, 'x'))
    self.assertFalse(proxy.setItemData(last, {0: 'x'}))
    self.assertFalse(proxy.span(last).isValid())
    second.blockSignals(False)
    #  Now the proxy has heard of it: 'second' says so (the ledger's P248).
    self.assertEqual(proxy.rowCount(), 4)
    with self.assertRaises(RuntimeError):
      proxy.flags(last)
    self.app.processEvents()
    view.grab()
    second.appendRow([QStandardItem('new'), QStandardItem('new')])
    self.app.processEvents()
    self.assertEqual(self._texts(proxy), [
        'a00', 'a10', 'a20', 'b00', 'new'])
    second.blockSignals(True)
    for _ in range(9):
      second.appendRow([QStandardItem('more'), QStandardItem('more')])
    second.blockSignals(False)
    proxy.removeSourceModel(second)
    self.app.processEvents()
    view.grab()
    self.assertEqual(self._texts(proxy), ['a00', 'a10', 'a20'])
    self.assertEqual(view.verticalHeader().count(), 3)

  def test_the_layout_tells_of_new_rows(self) -> None:
    """A program that has more rows says 'layoutChanged', as many do."""
    first, second = self._table('a'), self._table('b')
    proxy = self._joined(first, second)
    second.blockSignals(True)
    second.appendRow([QStandardItem('new'), QStandardItem('new')])
    second.blockSignals(False)
    second.layoutChanged.emit()
    self.assertEqual(self._texts(proxy)[-1], 'new')

  def test_places_that_are_not_there(self) -> None:
    """Headers and drops past the last row, and rows of two sources."""
    first, second = self._table('a'), self._table('b')
    proxy, data = self._joined(first, second), QMimeData()
    data.setText('x')
    for section in (-1, 6, 99):
      self.assertFalse(proxy.headerData(
          section, Qt.Orientation.Vertical).isValid())
    for row in (-2, 7, 99):
      for function in (proxy.canDropMimeData, proxy.dropMimeData):
        self.assertFalse(function(
            data, Qt.DropAction.CopyAction, row, 0, QModelIndex()))
    with self.assertRaises(ValueError):
      proxy.mimeData([proxy.index(0, 0), proxy.index(4, 0)])
    self.assertIsNotNone(
        proxy.mimeData([proxy.index(3, 0), proxy.index(4, 0)]))

  def test_no_model_shows_itself(self) -> None:
    """Itself as its source, and by way of others."""
    kinds = (QSortFilterProxyModel, QIdentityProxyModel,
             QTransposeProxyModel, QConcatenateTablesProxyModel)

    def put(proxy: Any, source: Any) -> None:
      """Makes one the source of another."""
      if isinstance(proxy, QConcatenateTablesProxyModel):
        proxy.addSourceModel(source)
      else:
        proxy.setSourceModel(source)

    for outer in kinds:
      one = outer()
      put(one, self.kept.append(self._table('a')) or self.kept[-1])
      with self.assertRaises(ValueError):
        put(one, one)
      for inner in kinds:
        two, three = inner(), QSortFilterProxyModel()
        put(two, one)
        put(three, two)
        with self.assertRaises(ValueError):
          put(one, two)
        with self.assertRaises(ValueError):
          put(one, three)
        self.assertGreater(one.rowCount(), 0)
