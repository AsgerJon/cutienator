"""
Ledger P248: rows that go while the signals of their model are blocked. A
view kept where they were, inside of items that are gone, and read there as
it drew next.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
from typing import Any, Callable, List, Optional
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QAbstractListModel, QModelIndex  # NOQA
from cutienator.QtCore import QIdentityProxyModel  # NOQA
from cutienator.QtCore import QItemSelectionModel, QSignalBlocker  # NOQA
from cutienator.QtCore import QPoint  # NOQA
from cutienator.QtCore import QSortFilterProxyModel  # NOQA
from cutienator.QtCore import QTransposeProxyModel  # NOQA
from cutienator.QtGui import QStandardItem, QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QTableView  # NOQA
from cutienator.QtWidgets import QTreeView, QTreeWidget  # NOQA
from cutienator.QtWidgets import QTreeWidgetItem  # NOQA


class TestRowsInSilence(TestCase):
  """The views hear of it as the signals are open again."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  @staticmethod
  def _makeModel() -> QStandardItemModel:
    """Four rows, each with three more inside."""
    model = QStandardItemModel(0, 1)
    for row in range(4):
      item = QStandardItem('row %d' % row)
      item.appendRows([QStandardItem('in %d' % k) for k in range(3)])
      model.appendRow(item)
    return model

  def _show(self, model: Any, kind: Any = QTreeView) -> Any:
    """A view of it, drawn, all open and something chosen."""
    view = kind()
    view.setModel(model)
    view.resize(300, 300)
    if kind is QTreeView:
      view.expandAll()
    view.show()
    chosen = QItemSelectionModel.SelectionFlag.Select
    view.selectionModel().setCurrentIndex(model.index(2, 0), chosen)
    self.app.processEvents()
    view.grab()
    return view

  def _look(self, view: Any) -> List[Optional[str]]:
    """Draws it, and gives the texts it shows."""
    self.app.processEvents()
    view.grab()
    model = view.model()
    return [model.index(k, 0).data().value()
            for k in range(model.rowCount())]

  def _ways(self, model: QStandardItemModel) -> List[Callable[[], Any]]:
    """The ways to take the second row out."""
    return [
        lambda: model.removeRow(1), lambda: model.removeRows(1, 1),
        lambda: model.takeRow(1),
        lambda: model.invisibleRootItem().removeRow(1),
        lambda: model.invisibleRootItem().takeRow(1),
    ]

  def test_one_row(self) -> None:
    """What is chosen and what is open stays."""
    for way in range(5):
      with self.subTest(way=way):
        model = self._makeModel()
        view = self._show(model)
        model.blockSignals(True)
        self._ways(model)[way]()
        self.assertTrue(model.signalsBlocked())
        self.assertTrue(model.blockSignals(False))
        self.assertEqual(self._look(view), ['row 0', 'row 2', 'row 3'])
        current = view.currentIndex()
        self.assertEqual(current.row(), 1)
        self.assertEqual(current.data().value(), 'row 2')
        self.assertTrue(view.isExpanded(current))

  def test_all_rows(self) -> None:
    """Cleared and filled anew, under each proxy and in each view."""
    for proxy in (None, QIdentityProxyModel, QSortFilterProxyModel,
                  QTransposeProxyModel):
      for kind in (QTreeView, QTableView):
        with self.subTest(proxy=proxy, kind=kind.__name__):
          model, shown = self._makeModel(), None  # type: Any, Any
          if proxy is not None:
            shown = proxy()
            shown.setSourceModel(model)
          view = self._show(shown or model, kind)
          with QSignalBlocker(model):
            model.clear()
            model.appendRow(QStandardItem('new'))
          self.assertFalse(model.signalsBlocked())
          self.assertEqual(self._look(view), ['new'])

  def test_blocked_for_good(self) -> None:
    """They hear of it in the loop too, and the signals stay blocked."""
    model = self._makeModel()
    view = self._show(model)
    model.blockSignals(True)
    model.clear()
    self.assertEqual(self._look(view), [])
    self.assertTrue(model.signalsBlocked())

  def test_a_model_that_goes(self) -> None:
    """The model goes before anybody hears of it."""
    model = self._makeModel()
    view = self._show(model)
    model.blockSignals(True)
    model.removeRow(1)
    view.setModel(None)
    model.deleteLater()
    del model
    self.app.processEvents()
    view.grab()

  def test_what_is_told(self) -> None:
    """The views, and none of the functions of the program, which blocked the
    signals; a proxy tells its own the same way."""
    model, heard = self._makeModel(), []  # type: Any, List[str]
    model.layoutAboutToBeChanged.connect(lambda *_: heard.append('will'))
    model.layoutChanged.connect(lambda *_: heard.append('changed'))
    model.rowsRemoved.connect(lambda *_: heard.append('removed'))
    view = self._show(model)
    model.blockSignals(True)
    for _ in range(2):
      model.removeRow(0)
    model.item(0).takeRow(0)
    model.blockSignals(False)
    self.app.processEvents()
    self.assertEqual(heard, [])
    self.assertEqual(len(self._look(view)), model.rowCount())
    model.removeRow(0)
    self.assertEqual(heard, ['removed'])
    model.layoutAboutToBeChanged.emit()
    model.layoutChanged.emit()
    self.assertEqual(heard, ['removed', 'will', 'changed'])

  def test_a_function_that_would_call_itself(self) -> None:
    """It blocks the signals so that it does not."""
    model, calls = QStandardItemModel(), []  # type: Any, List[int]
    for name in ('pear', 'apple', 'fig'):
      model.appendRow([QStandardItem(), QStandardItem(name)])
    view = self._show(model, QTableView)

    def number(*_: Any) -> None:
      """Numbers the rows anew after each sort."""
      calls.append(1)
      if len(calls) > 9:
        return
      model.blockSignals(True)
      names = [model.item(row, 1).text() for row in range(model.rowCount())]
      model.setRowCount(0)
      for row, name in enumerate(names):
        model.appendRow([QStandardItem(str(row)), QStandardItem(name)])
      model.blockSignals(False)

    model.layoutChanged.connect(number)
    model.sort(1)
    self.app.processEvents()
    self.assertEqual(calls, [1])
    self.assertEqual(model.item(2, 0).text(), '2')
    view.grab()

  def test_one_cell_that_goes(self) -> None:
    """No row goes, and the columns stay as they are."""
    model = QStandardItemModel()
    for row in range(5):
      model.appendRow([QStandardItem('%d' % row) for _ in range(4)])
    view = self._show(model, QTableView)
    view.setColumnHidden(0, True)
    view.setColumnWidth(1, 77)
    with QSignalBlocker(model):
      model.takeItem(0, 0)
      model.takeItem(0, 1)
      model.setItem(0, 1, QStandardItem('new'))
      model.setRowCount(9)
    self.assertTrue(view.isColumnHidden(0))
    self.assertEqual(view.columnWidth(1), 77)

  def test_a_view_asked_meanwhile(self) -> None:
    """Before the signals are open, and by a blocker that ends with its
    function."""
    for inside in (False, True):
      for use in (lambda view: view.resizeColumnToContents(0),
                  lambda view: view.grab(),
                  lambda view: view.indexAt(QPoint(30, 60)).data()):
        with self.subTest(inside=inside):
          model = self._makeModel()
          view = self._show(model)

          def refill() -> None:
            """As in C++, without 'with'."""
            blocker = QSignalBlocker(model)
            model.clear()
            model.appendRow(QStandardItem('new'))
            if inside:
              use(view)
            model.appendRow(QStandardItem('newer'))
            del blocker

          refill()
          use(view)
          self.assertEqual(self._look(view), ['new', 'newer'])

  def test_a_proxy_that_is_blocked(self) -> None:
    """Its filter is set, its source changes or is another."""
    other = QStandardItemModel()
    other.appendRow(QStandardItem('other'))

    def filters(model: Any, proxy: Any) -> None:
      """Two settings that take effect at once."""
      proxy.setFilterKeyColumn(0)
      proxy.setFilterFixedString('1')

    for change in (filters, lambda model, proxy: proxy.invalidate(),
                   lambda model, proxy: proxy.setSourceModel(other),
                   lambda model, proxy: model.removeRows(0, 2)):
      for block in (QSignalBlocker, None):
        with self.subTest(change=str(change), block=block):
          model, proxy = self._makeModel(), QSortFilterProxyModel()
          proxy.setSourceModel(model)
          view = self._show(proxy)
          if block is None:
            proxy.blockSignals(True)
            change(model, proxy)
            proxy.blockSignals(False)
          else:
            with block(proxy):
              change(model, proxy)
          self.assertEqual(len(self._look(view)), proxy.rowCount())

  def test_the_model_of_a_tree_widget(self) -> None:
    """The tree is emptied while the model inside of it is blocked."""
    for way in ('clear', 'take', 'child', 'children'):
      with self.subTest(way=way):
        tree = QTreeWidget()
        for row in range(9):
          item = QTreeWidgetItem(['r%d' % row])
          tree.addTopLevelItem(item)
          for part in range(3):
            item.addChild(QTreeWidgetItem(['%d.%d' % (row, part)]))
        del item
        tree.expandAll()
        tree.show()
        self.app.processEvents()
        with QSignalBlocker(tree.model()):
          if way == 'clear':
            tree.clear()
          for row in range(tree.topLevelItemCount()):
            top = tree.topLevelItem(0 if way == 'take' else row)
            if way == 'take':
              tree.takeTopLevelItem(0)
            elif way == 'children':
              top.takeChildren()
            else:
              top.removeChild(top.child(0))
          del row
          top = None
          gc.collect()
          tree.addTopLevelItem(QTreeWidgetItem(['new']))
        self.app.processEvents()
        tree.grab()
        last = tree.topLevelItem(tree.topLevelItemCount() - 1)
        self.assertEqual(last.text(0), 'new')

  def test_a_model_of_the_program(self) -> None:
    """One that takes its rows out by 'beginRemoveRows'."""

    class Mine(QAbstractListModel):
      """Rows of its own."""

      rows = ['a', 'b', 'c', 'd']

      def rowCount(self, parent: Any = QModelIndex()) -> int:
        """As many as there are."""
        return 0 if parent.isValid() else len(self.rows)

      def data(self, index: Any, role: int = 0) -> Any:
        """The name of the row."""
        return self.rows[index.row()] if role == 0 else None

      def cut(self, count: int) -> None:
        """Takes the first rows out."""
        self.beginRemoveRows(QModelIndex(), 0, count - 1)
        self.rows = self.rows[count:]
        self.endRemoveRows()

    model = Mine()
    view = self._show(model, QTableView)
    view.setCurrentIndex(model.index(0, 0))
    with QSignalBlocker(model):
      model.cut(3)
    self.assertEqual(self._look(view), ['d'])
    self.assertFalse(view.currentIndex().isValid())
