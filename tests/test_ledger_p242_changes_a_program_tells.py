"""
Ledger P242: a program changes the rows of its model and says so itself, by
'layoutChanged.emit()' alone, as many do, or by numbers that are not true. A
QSortFilterProxyModel over it left the selection of its view with addresses
of memory it had given back.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any, Callable, List, Optional
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QAbstractItemModel  # NOQA
from cutienator.QtCore import QAbstractTableModel  # NOQA
from cutienator.QtCore import QConcatenateTablesProxyModel  # NOQA
from cutienator.QtCore import QIdentityProxyModel, QModelIndex  # NOQA
from cutienator.QtCore import QSortFilterProxyModel, Qt  # NOQA
from cutienator.QtCore import QTransposeProxyModel  # NOQA
from cutienator.QtGui import QStandardItem, QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QTableView  # NOQA
from cutienator.QtWidgets import QTreeView  # NOQA


class Table(QAbstractTableModel):
  """A table of a program: a list of its own."""

  def __init__(self, rows: str = 'abcd') -> None:
    super().__init__()
    self.rows = [*rows]

  def rowCount(self, parent: Any = None) -> int:
    """Asked by Qt."""
    return len(self.rows)

  def columnCount(self, parent: Any = None) -> int:
    """Asked by Qt."""
    return 2

  def data(self, index: Any, role: int = 0) -> Any:
    """Asked by Qt."""
    return self.rows[index.row()] if role == 0 else None


KINDS = (None, QSortFilterProxyModel, QIdentityProxyModel,
         QTransposeProxyModel, QConcatenateTablesProxyModel)


class TestChangesAProgramTells(TestCase):
  """What proxies and views do as a program says what it changed."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def setUp(self) -> None:
    """Holds what a test makes."""
    self.kept = []  # type: List[Any]

  def _over(self, model: Any, kind: Optional[type]) -> QAbstractItemModel:
    """A proxy over a model, or the model."""
    if kind is None:
      return model
    out = kind()
    if kind is QConcatenateTablesProxyModel:
      out.addSourceModel(model)
    else:
      out.setSourceModel(model)
    if kind is QSortFilterProxyModel:
      out.sort(0, Qt.SortOrder.DescendingOrder)
    self.kept.append(out)
    return out

  def _seen(self, model: Any, kind: Optional[type],
            change: Callable, view: type = QTableView) -> int:
    """Has a view with a selection look on as a model changes; gives how
    many rows it shows then."""
    top, looks = self._over(model, kind), view()
    looks.setModel(top)
    looks.resize(300, 300)
    looks.show()
    looks.setCurrentIndex(top.index(1, 0))
    looks.selectAll()
    self.app.processEvents()
    change()
    self.kept.append([bytes(range(200)) + bytes([i]) for i in range(100)])
    self.app.processEvents()
    looks.grab()
    looks.setCurrentIndex(top.index(0, 0))
    looks.selectAll()
    looks.selectedIndexes()
    self.app.processEvents()
    looks.grab()
    out = top.rowCount()
    looks.setModel(None)
    return out

  def test_layout_changed_alone(self) -> None:
    """Rows put in, taken out, turned around, all gone."""

    def putIn(rows: List[str]) -> None:
      """One more."""
      rows.append('new')

    for change, count in ((putIn, 5), (lambda rows: rows.pop(), 3),
                          (lambda rows: rows.pop(0), 3),
                          (lambda rows: rows.reverse(), 4),
                          (lambda rows: rows.clear(), 0)):
      for kind in KINDS:
        for view in (QTableView, QTreeView):
          model = Table()

          def told() -> None:
            """As many programs do it."""
            change(model.rows)
            model.layoutChanged.emit()

          shown = self._seen(model, kind, told, view)
          self.assertEqual(
              shown, 2 if kind is QTransposeProxyModel else count)

  def test_the_selection_stays(self) -> None:
    """The row that was chosen is chosen after it, below a filter."""
    model = Table()
    top, view = self._over(model, QSortFilterProxyModel), QTableView()
    view.setModel(top)
    view.setCurrentIndex(top.index(0, 0))
    self.assertEqual(view.currentIndex().data().value(), 'd')
    model.rows.append('e')
    model.layoutChanged.emit()
    self.assertEqual(view.currentIndex().data().value(), 'd')
    self.assertEqual(top.index(0, 0).data().value(), 'e')

  def test_what_is_sent(self) -> None:
    """The first of the two is sent where the program did not, and never
    twice."""
    model, heard = Table(), []
    self._over(model, QSortFilterProxyModel)
    model.layoutAboutToBeChanged.connect(lambda *_: heard.append('about'))
    model.layoutChanged.connect(lambda *_: heard.append('done'))
    model.layoutChanged.emit()
    self.assertEqual(heard, ['about', 'done'])
    model.layoutAboutToBeChanged.emit()
    model.layoutChanged.emit()
    self.assertEqual(heard, ['about', 'done'] * 2)
    model.rowsAboutToBeInserted.connect(
        lambda parent, first, last: heard.append(('about', first, last)))
    model.rowsInserted.connect(
        lambda parent, first, last: heard.append(('done', first, last)))
    del heard[:]
    for change in (
        lambda: model.rowsInserted.emit(QModelIndex(), 4, 4),
        lambda: (model.rowsAboutToBeInserted.emit(QModelIndex(), 4, 4),
                 model.rowsInserted.emit(QModelIndex(), 4, 4)),
        lambda: (model.beginInsertRows(QModelIndex(), 4, 4),
                 model.endInsertRows())):
      change()
      self.assertEqual(heard, [('about', 4, 4), ('done', 4, 4)])
      del heard[:]

  def test_the_second_signal_alone(self) -> None:
    """'rowsInserted' and its like, sent by hand with nothing before."""

    def add(model: Table) -> None:
      """One more row."""
      model.rows.append('new')
      model.rowsInserted.emit(QModelIndex(), 4, 4)

    def drop(model: Table) -> None:
      """The last one out."""
      model.rows.pop()
      model.rowsRemoved.emit(QModelIndex(), 3, 3)

    def move(model: Table) -> None:
      """The first one to the end."""
      model.rows.append(model.rows.pop(0))
      model.rowsMoved.emit(QModelIndex(), 0, 0, QModelIndex(), 4)

    for change, count in ((add, 5), (drop, 3), (move, 4)):
      for kind in KINDS:
        model = Table()
        shown = self._seen(model, kind, lambda: change(model))
        self.assertEqual(
            shown, 2 if kind is QTransposeProxyModel else count)

  def test_numbers_that_cannot_be(self) -> None:
    """The last before the first, below 0, and no place to go to."""
    for kind in KINDS:
      model = Table()
      top = self._over(model, kind)
      self.assertGreater(top.rowCount(), 0)
      for first, last in ((3, 1), (-1, -1), (-5, 2)):
        for name in ('beginInsertRows', 'beginRemoveRows',
                     'beginInsertColumns', 'beginRemoveColumns'):
          with self.assertRaises(ValueError):
            getattr(model, name)(QModelIndex(), first, last)
        for name in ('rowsInserted', 'rowsAboutToBeRemoved',
                     'columnsRemoved', 'columnsAboutToBeInserted'):
          with self.assertRaises(ValueError):
            getattr(model, name).emit(QModelIndex(), first, last)
      for first, last, place in ((0, 0, 99), (-1, 0, 2), (1, 1, -3)):
        with self.assertRaises(ValueError):
          model.beginMoveRows(
              QModelIndex(), first, last, QModelIndex(), place)
        with self.assertRaises(ValueError):
          model.rowsMoved.emit(
              QModelIndex(), first, last, QModelIndex(), place)
      for first, last in ((5, -1), (-1, 0)):
        with self.assertRaises(ValueError):
          model.headerDataChanged.emit(
              Qt.Orientation.Vertical, first, last)
      with self.assertRaises(RuntimeError):
        model.endInsertRows()
      self.assertEqual(top.rowCount(), 2 if (
          kind is QTransposeProxyModel) else 4)

  def test_one_too_many(self) -> None:
    """A header told of past its end, and rows past the last one."""
    heard = []  # type: List[Any]
    for kind in KINDS:
      model = Table()
      model.headerDataChanged.connect(
          lambda way, first, last: heard.append((first, last)))

      def change() -> None:
        """What nobody notices with a plain view."""
        model.headerDataChanged.emit(
            Qt.Orientation.Horizontal, 0, model.columnCount())
        model.headerDataChanged.emit(Qt.Orientation.Vertical, 9, 12)
        model.beginInsertRows(QModelIndex(), 6, 7)
        model.rows.extend('xy')
        model.endInsertRows()

      shown = self._seen(model, kind, change)
      self.assertEqual(shown, 2 if kind is QTransposeProxyModel else 6)
      self.assertEqual(heard.pop(), (0, 1))
      self.assertEqual(heard, [])

  def test_all_at_once_and_told_one_by_one(self) -> None:
    """Rows put in together, or taken out, before a word of any."""
    for kind in KINDS:
      model = Table()

      def change() -> None:
        """Four come at the end and two at the front, and three go."""
        model.rows.extend('wxyz')
        for row in range(4, 8):
          model.beginInsertRows(QModelIndex(), row, row)
          model.endInsertRows()
        model.rows[:0] = ['1', '2']
        for row in (0, 1):
          model.beginInsertRows(QModelIndex(), row, row)
          model.endInsertRows()
        del model.rows[-3:]
        for row in (9, 8, 7):
          model.beginRemoveRows(QModelIndex(), row, row)
          model.endRemoveRows()

      shown = self._seen(model, kind, change)
      self.assertEqual(shown, 2 if kind is QTransposeProxyModel else 7)

  def test_a_layout_in_the_middle(self) -> None:
    """'layoutChanged' sent for good measure inside of an insertion, and a
    row that goes between the two signals of a layout."""
    for kind in KINDS:
      model = Table()

      def change() -> None:
        """One comes and one goes."""
        model.beginInsertRows(QModelIndex(), 4, 4)
        model.rows.append('new')
        model.layoutChanged.emit()
        model.endInsertRows()
        model.layoutAboutToBeChanged.emit()
        model.beginRemoveRows(QModelIndex(), 0, 0)
        model.rows.pop(0)
        model.endRemoveRows()
        model.layoutChanged.emit()

      shown = self._seen(model, kind, change)
      self.assertEqual(shown, 2 if kind is QTransposeProxyModel else 4)

  def test_a_filter_before_its_rows(self) -> None:
    """A model that makes its own filter before it has anything."""

    class Own(Table):
      """A table with a filter of its own."""

      def __init__(self) -> None:
        QAbstractTableModel.__init__(self)
        self.over = QSortFilterProxyModel()
        self.over.setSourceModel(self)
        self.rows = ['a', 'b']

    model = Own()
    self.assertEqual(model.over.rowCount(), 2)
    model.beginInsertRows(QModelIndex(), 2, 2)
    model.rows.append('c')
    model.endInsertRows()
    self.assertEqual(model.over.rowCount(), 3)

  def test_no_first_signal_for_a_view(self) -> None:
    """A view with all of many rows chosen would take long for it."""
    model, view, heard = Table('a' * 1500), QTableView(), []
    model.layoutAboutToBeChanged.connect(lambda *_: heard.append(1))
    view.setModel(model)
    view.selectAll()
    model.rows.append('b')
    model.layoutChanged.emit()
    self.assertEqual(heard, [])
    self.kept.append(self._over(model, QIdentityProxyModel))
    model.layoutChanged.emit()
    self.assertEqual(heard, [1])
    view.setModel(None)

  def test_numbers_that_can(self) -> None:
    """A change of nothing, and one told with the rows there already."""
    for kind in KINDS:
      model = Table()

      def change() -> None:
        """What programs do that Qt goes along with."""
        model.beginInsertRows(QModelIndex(), 4, 3)
        model.endInsertRows()
        model.beginRemoveRows(QModelIndex(), 0, -1)
        model.endRemoveRows()
        model.rows.append('new')
        model.beginInsertRows(QModelIndex(), 4, 4)
        model.endInsertRows()
        del model.rows[-2:]
        model.beginRemoveRows(QModelIndex(), 3, 4)
        model.endRemoveRows()
        model.headerDataChanged.emit(Qt.Orientation.Vertical, 0, 2)
        model.headerDataChanged.emit(Qt.Orientation.Horizontal, 0, -1)

      shown = self._seen(model, kind, change)
      self.assertEqual(shown, 2 if kind is QTransposeProxyModel else 3)

  def test_a_filter_that_was_not_told(self) -> None:
    """A model fills itself with its signals blocked, and goes on."""
    for grow in (True, False):
      model = QStandardItemModel(4, 2)
      top, view = self._over(model, QSortFilterProxyModel), QTableView()
      view.setModel(top)
      view.selectAll()
      model.blockSignals(True)
      if grow:
        for number in range(7):
          model.appendRow([QStandardItem('n%d' % number),
                           QStandardItem('x')])
      else:
        model.setRowCount(1)
      model.blockSignals(False)
      model.appendRow([QStandardItem('last'), QStandardItem('x')])
      self.app.processEvents()
      view.grab()
      self.assertEqual(top.rowCount(), 12 if grow else 2)
      view.selectAll()
      model.removeRow(0)
      self.assertEqual(top.rowCount(), 11 if grow else 1)
      self.assertEqual(
          len(view.selectedIndexes()), 2 * top.rowCount())
      view.setModel(None)
