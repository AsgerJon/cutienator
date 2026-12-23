"""
Ledger P237: a program keeps a QModelIndex, and its row goes, or what the
model had inside of its rows. Qt would read through what is gone; the program
is told so, and every index whose row is there goes on.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import tempfile
import threading
from typing import Any, Callable, List
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QAbstractItemModel  # NOQA
from cutienator.QtCore import QConcatenateTablesProxyModel  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QEventLoop  # NOQA
from cutienator.QtCore import QIdentityProxyModel, QList  # NOQA
from cutienator.QtCore import QModelIndex, QPersistentModelIndex  # NOQA
from cutienator.QtCore import QSortFilterProxyModel  # NOQA
from cutienator.QtCore import QStringListModel, Qt, QTimer  # NOQA
from cutienator.QtCore import QTransposeProxyModel, QVariant  # NOQA
from cutienator.QtGui import QFileSystemModel, QStandardItem  # NOQA
from cutienator.QtGui import QStandardItemModel  # NOQA
from cutienator.QtWidgets import QAbstractItemView, QApplication  # NOQA
from cutienator.QtWidgets import QListWidget, QTreeWidget  # NOQA
from cutienator.QtWidgets import QTreeWidgetItem  # NOQA

GONE = 'gone'


def said(function: Callable) -> Any:
  """What a function gives, as Python has it, or that it is gone."""
  try:
    out = function()
  except RuntimeError as error:
    assert 'QModelIndex' in str(error), str(error)
    return GONE
  return out.value() if isinstance(out, QVariant) else out


class TestKeptIndexes(TestCase):
  """What an index says once its row went."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def setUp(self) -> None:
    """Holds what a test makes, and what fills freed memory again."""
    self.kept = []  # type: List[Any]

  def _items(self, rows: int = 4) -> QStandardItemModel:
    """A model with rows that have three children each."""
    model = QStandardItemModel()
    for row in range(rows):
      item = QStandardItem('row%d' % row)
      model.appendRow(item)
      for child in range(3):
        item.appendRow(QStandardItem('child%d%d' % (row, child)))
    self.kept.append(model)
    return model

  def _tree(self, rows: int = 4) -> QTreeWidget:
    """The same in a tree of its own model."""
    tree = QTreeWidget()
    tree.setColumnCount(2)
    for row in range(rows):
      top = QTreeWidgetItem(tree, ['row%d' % row, 'more'])
      for child in range(3):
        QTreeWidgetItem(top, ['child%d%d' % (row, child), 'more'])
    self.kept.append(tree)
    return tree

  def _over(self, source: Any, kind: type = QSortFilterProxyModel) -> Any:
    """A proxy on a model."""
    proxy = kind()
    proxy.setSourceModel(source)
    self.kept.append(proxy)
    return proxy

  def _fill(self) -> None:
    """Takes the memory that was freed."""
    gc.collect()
    for _ in range(20):
      self.kept.append([QStandardItem('x%d' % each) for each in range(20)])
      self.kept.append([bytes(200 + each) for each in range(50)])

  def _spin(self, isDone: Callable, limit: int = 3000) -> None:
    """Runs Qt's loop until something is so, or for a while."""
    loop, looks = QEventLoop(), QTimer()
    looks.timeout.connect(lambda: loop.quit() if isDone() else None)
    looks.start(10)
    QTimer.singleShot(limit, loop.quit)
    loop.exec()

  def _assertGone(self, index: QModelIndex) -> None:
    """All that reads through it is refused, and nothing else."""
    self._fill()
    row, column = index.row(), index.column()
    for asks in (index.data, index.flags, index.parent,
                 lambda: index.sibling(0, 0), lambda: index.siblingAtRow(0),
                 lambda: index.siblingAtColumn(0),
                 lambda: index.model().data(index),
                 lambda: QPersistentModelIndex(index).row()):
      self.assertEqual(said(asks), GONE)
    self.assertIsNotNone(index.model())
    self.assertTrue(index.isValid())
    self.assertEqual((index.row(), index.column()), (row, column))
    self.assertTrue(index == QModelIndex(index))
    self.assertIn('QModelIndex(%d,%d' % (row, column), repr(index))

  def test_rows_of_items(self) -> None:
    """A QStandardItemModel has the parent of the item in each index."""
    for name, change in (
        ('clear', lambda model: model.clear()),
        ('removeRow', lambda model: model.removeRow(2)),
        ('setItem', lambda model: model.setItem(2, 0, QStandardItem('n'))),
        ('takeRow', lambda model: model.takeRow(2) and None),
        ('setRowCount', lambda model: model.setRowCount(0)),
        ('blocked', lambda model: (
            model.blockSignals(True), model.clear(),
            model.blockSignals(False)))):
      with self.subTest(name=name):
        model = self._items()
        index = model.index(1, 0, model.index(2, 0))
        self.assertEqual(said(index.data), 'child21')
        change(model)
        self._assertGone(index)

  def test_a_row_of_a_model_that_is_cleared(self) -> None:
    """A row at the top has the root of the model inside, which 'clear'
    makes anew; the rows after one taken out move up, as in C++."""
    model = self._items()
    index = model.index(2, 0)
    model.removeRow(2)
    self.assertEqual(said(index.data), 'row3')
    model.removeRows(0, 3)
    self.assertIsNone(said(index.data))
    model.appendRow(QStandardItem('again'))
    model.clear()
    self._assertGone(index)

  def test_rows_of_a_tree(self) -> None:
    """A QTreeWidget has the item itself in each index."""
    for name, change in (
        ('clear', lambda tree: tree.clear()),
        ('take', lambda tree: tree.takeTopLevelItem(2) and None),
        ('removeRow', lambda tree: tree.model().removeRow(2) and None)):
      with self.subTest(name=name):
        tree = self._tree()
        model = tree.model()
        top, child = model.index(2, 1), model.index(1, 0, model.index(2, 0))
        other = model.index(0, 0, model.index(1, 0))
        change(tree)
        self._assertGone(top)
        self._assertGone(child)
        if name != 'clear':
          self.assertEqual(said(other.data), 'child10')

  def test_an_item_that_is_taken_out_and_held(self) -> None:
    """Its index reads the item, as in C++, for as long as that is there."""
    tree = self._tree()
    index = tree.model().index(1, 0)
    item = tree.takeTopLevelItem(1)
    self.assertEqual(said(index.data), 'row1')
    tree.insertTopLevelItem(3, item)
    self.assertEqual(said(index.data), 'row1')
    tree.clear()
    self._assertGone(index)

  def test_rows_that_move(self) -> None:
    """A sort leaves each index with its item, or with its parent."""
    tree, model = self._tree(), self._items()
    top = tree.model().index(0, 0)
    child = model.index(1, 0, model.index(3, 0))
    tree.sortItems(0, Qt.SortOrder.DescendingOrder)
    model.sort(0, Qt.SortOrder.DescendingOrder)
    self.assertEqual(said(top.data), 'row0')
    self.assertEqual(said(child.data), 'child31')
    self.assertEqual(child.parent().row(), 0)

  def test_rows_with_nothing_inside(self) -> None:
    """There an index is a row and a column, and says what is there now."""
    model, view = QStringListModel(['a', 'b', 'c']), QListWidget()
    view.addItems(['a', 'b', 'c'])
    self.kept.append(view)
    first, second = model.index(1, 0), view.model().index(1, 0)
    model.setStringList(['d', 'e'])
    view.takeItem(1)
    self.assertEqual((said(first.data), said(second.data)), ('e', 'c'))
    model.setStringList([])
    view.clear()
    self.assertEqual((said(first.data), said(second.data)), (None, None))

  def test_a_filter(self) -> None:
    """An index of it is a row of a parent: it is given the new address
    where the proxy makes its rows anew, and is refused where the parent
    went."""
    source = self._items()
    proxy = self._over(source)
    top, child = proxy.index(1, 0), proxy.index(1, 0, proxy.index(2, 0))
    proxy.invalidate()
    self._fill()
    self.assertEqual((said(top.data), said(child.data)), ('row1', 'child21'))
    self.assertTrue(top == proxy.index(1, 0))
    proxy.sort(0, Qt.SortOrder.DescendingOrder)
    self.assertEqual((said(top.data), said(child.data)), ('row2', 'child21'))
    proxy.sort(-1)
    proxy.setFilterFixedString('row1')
    self.assertIsNone(said(top.data))
    self._assertGone(child)
    proxy.setFilterFixedString('')
    self.assertEqual(said(top.data), 'row1')
    proxy.setSourceModel(self._items(3))
    self.assertEqual(said(top.data), 'row1')
    source.clear()
    self.assertEqual(said(top.data), 'row1')
    proxy.sourceModel().clear()
    self._assertGone(top)

  def test_a_filter_read_by_its_own_signals(self) -> None:
    """Functions connected before ours, and after, find each index right."""
    source, seen, made = self._items(), [], []
    proxy = self._over(source)

    def look(*_: Any) -> None:
      """Reads one kept from before and makes one."""
      seen.append(said(top.data))
      made.append(proxy.index(0, 0))

    signals = (proxy.layoutAboutToBeChanged, proxy.layoutChanged,
               proxy.modelAboutToBeReset, proxy.modelReset)
    for signal in signals:
      signal.connect(look)
    top = proxy.index(1, 0)
    for signal in signals:
      signal.connect(look)
    proxy.invalidate()
    proxy.setSourceModel(self._items())
    self._fill()
    self.assertEqual(seen, ['row1'] * 8)
    self.assertEqual([said(each.data) for each in made], ['row0'] * 8)

  def test_a_filter_whose_signals_are_blocked(self) -> None:
    """It follows its source all the same."""
    source = self._items()
    proxy = self._over(source)
    first = proxy.index(2, 0)
    proxy.blockSignals(True)
    proxy.invalidate()
    self._fill()
    self.assertEqual(said(first.data), 'row2')
    second = proxy.index(1, 0)
    source.sort(0, Qt.SortOrder.DescendingOrder)
    self._fill()
    self.assertEqual(said(second.data), 'row2')
    source.clear()
    self._assertGone(first)

  def test_proxies_on_proxies(self) -> None:
    """One that hands on what its source has inside asks that."""
    source = self._items()
    inner = self._over(source, QIdentityProxyModel)
    between = self._over(inner)
    outer = self._over(between, QIdentityProxyModel)
    turned = self._over(outer, QTransposeProxyModel)
    child = outer.index(1, 0, outer.index(2, 0))
    top = turned.index(0, 1)
    between.invalidate()
    self._fill()
    self.assertEqual((said(child.data), said(top.data)), ('child21', 'row1'))
    self.assertTrue(top == turned.index(0, 1))
    source.removeRow(2)
    self._assertGone(child)
    self.assertEqual(said(top.data), 'row1')
    outer.setSourceModel(self._tree().model())
    self._assertGone(top)

  def test_tables_one_after_the_other(self) -> None:
    """'flags' of the proxy reads through nothing for a row that went."""
    source, proxy = self._items(), QConcatenateTablesProxyModel()
    proxy.addSourceModel(source)
    index = proxy.index(2, 0)
    self.assertEqual(said(index.data), 'row2')
    source.removeRow(0)
    self.assertEqual(said(index.data), 'row3')
    source.clear()
    self._assertGone(index)

  def test_files(self) -> None:
    """A QFileSystemModel follows the folder."""
    folder = tempfile.mkdtemp()
    names = [os.path.join(folder, name) for name in ('a', 'b', 'c')]
    for name in names:
      with open(name, 'w'):
        pass
    self.addCleanup(lambda: (
        [os.remove(name) for name in names if os.path.exists(name)],
        os.rmdir(folder)))
    model = QFileSystemModel()
    model.setRootPath(folder)
    root = model.index(folder)
    self._spin(lambda: model.rowCount(root) == 3)
    first, last = model.index(names[0]), model.index(names[2])
    self.assertEqual((said(first.data), said(last.data)), ('a', 'c'))
    os.remove(names[0])
    self._spin(lambda: model.rowCount(root) == 2)
    if model.rowCount(root) == 2:
      self._assertGone(first)
    self.assertEqual(said(last.data), 'c')

  def test_copies(self) -> None:
    """What is known of an index is known of each copy, made whenever."""
    tree = self._tree()
    index = tree.model().index(2, 0)
    early = QModelIndex(index), copy.copy(index)
    early[0].row()
    tree.clear()
    self._fill()
    for each in (index, *early, QModelIndex(early[0]),
                 copy.deepcopy(early[1])):
      self.assertEqual(said(each.data), GONE)

  def test_lists(self) -> None:
    """So it is of one in a list, that Qt gave or the program made."""
    tree = self._tree()
    model = tree.model()
    mine = QList[QModelIndex]([model.index(0, 0, model.index(1, 0))])
    mine.append(model.index(3, 0))
    mine.insert(0, model.index(0, 0))
    mine.append(model.index(3, 0))
    mine[3] = model.index(1, 0)
    tree.setSelectionMode(QAbstractItemView.SelectionMode.ExtendedSelection)
    tree.expandAll()
    tree.selectAll()
    given = tree.selectedIndexes()
    self.assertEqual(len(given), 32)
    self.assertIsNotNone(model.mimeData(mine))
    tree.takeTopLevelItem(1)
    self._fill()
    self.assertEqual([said(each.data) for each in mine],
                     ['row0', GONE, 'row3', GONE])
    self.assertEqual(sum(said(each.data) == GONE for each in given), 8)
    for refused in (mine, given):
      self.assertEqual(said(lambda: model.mimeData(refused)), GONE)
    self.assertEqual(len([*mine]), 4)

  def test_a_list_of_a_filter(self) -> None:
    """Qt is handed the new addresses."""
    proxy = self._over(self._items())
    mine = QList[QModelIndex]([proxy.index(row, 0) for row in range(3)])
    proxy.invalidate()
    self._fill()
    self.assertIsNotNone(proxy.mimeData(mine))
    self.assertEqual([said(each.data) for each in mine],
                     ['row0', 'row1', 'row2'])

  def test_variants(self) -> None:
    """One out of a QVariant is looked for in its model, before it is read
    and not sooner."""
    tree = self._tree()
    model = tree.model()
    held = [QVariant(model.index(1, 0, model.index(row, 0)))
            for row in (0, 2)] + [QVariant(model.index(0, 1))]
    tree.takeTopLevelItem(2)
    self._fill()
    self.assertEqual([said(each.value().data) for each in held],
                     ['child01', GONE, 'more'])
    self.assertEqual([said(each.toModelIndex().data) for each in held],
                     ['child01', GONE, 'more'])
    self.assertEqual(held[1].value().row(), 1)
    self.assertEqual(said(held[1].toPersistentModelIndex), GONE)

  def test_queued_signals(self) -> None:
    """One on its way is noted as the signal is emitted."""
    tree, seen = self._tree(), []
    model = tree.model()
    tree.clicked.connect(
        lambda index: seen.append((index.row(), said(index.data))),
        Qt.ConnectionType.QueuedConnection)
    tree.clicked.emit(model.index(1, 0, model.index(2, 0)))
    tree.clicked.emit(model.index(0, 0))
    tree.takeTopLevelItem(2)
    self._fill()
    self.app.processEvents()
    self.assertEqual(seen, [(1, GONE), (0, 'row0')])

  def test_the_model_of_a_view_that_went(self) -> None:
    """No cute object ever stood for it."""
    view = QListWidget()
    view.addItems(['a', 'b'])
    index = view.model().index(1, 0)
    held = QVariant(index), QList[QModelIndex]([index])
    view.deleteLater()
    del view
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
    self._fill()
    self.assertEqual(said(index.data), GONE)
    self.assertEqual(said(index.model), GONE)
    self.assertEqual(said(lambda: held[0].value().data()), GONE)
    self.assertEqual(said(lambda: held[1][0].data()), GONE)
    self.assertIn('whose model is gone', repr(index))

  def test_what_a_program_has_inside(self) -> None:
    """Qt does not read that, and nobody looks at it."""

    class Nodes(QAbstractItemModel):
      """Has a list of Python in each index."""

      nodes = [['a'], ['b']]

      def rowCount(self, parent: Any = QModelIndex()) -> int:
        """Asked by Qt."""
        return 0 if parent.isValid() else len(self.nodes)

      def columnCount(self, parent: Any = QModelIndex()) -> int:
        """Asked by Qt."""
        return 1

      def parent(self, index: Any = None) -> Any:
        """Asked by Qt."""
        return QModelIndex()

      def index(self, row: int, column: int, parent: Any = None) -> Any:
        """Asked by Qt."""
        if 0 <= row < len(self.nodes):
          return self.createIndex(row, column, self.nodes[row])
        return QModelIndex()

      def data(self, index: Any, role: int = 0) -> Any:
        """Asked by Qt."""
        return index.internalPointer()[0] if role == 0 else None

    class Marks(QStandardItemModel):
      """Makes an index with itself inside."""

      def mark(self) -> QModelIndex:
        """One no function of Qt gave."""
        return self.createIndex(0, 0, self)

    model, marks = Nodes(), Marks(2, 1)
    index, mark = model.index(1, 0), marks.mark()
    model.beginResetModel()
    old, Nodes.nodes = Nodes.nodes, []
    model.endResetModel()
    self.assertEqual(said(index.data), old[1][0])
    self.assertIs(mark.internalPointer(), marks)
    self.assertIsNone(said(marks.index(0, 0).data))

  def test_let_go_of_by_other_threads(self) -> None:
    """While the thread of the models goes on changing them."""
    tree, source = self._tree(100), self._items(100)
    proxy, model = self._over(source), tree.model()
    failed = []

    def drop() -> None:
      """Lets go of one after the other."""
      try:
        while held:
          held.pop()
      except IndexError:
        pass
      except BaseException as error:
        failed.append(error)

    for _ in range(3):
      held = [model.index(row, 0) for row in range(60)]
      held += [proxy.index(1, 0, proxy.index(row, 0)) for row in range(60)]
      threads = [threading.Thread(target=drop) for _ in range(3)]
      for thread in threads:
        thread.start()
      for _ in range(10):
        tree.takeTopLevelItem(0)
        source.removeRow(0)
        proxy.index(0, 0).data()
      for thread in threads:
        thread.join()
    self.assertEqual(failed, [])
    self.assertEqual((model.rowCount(), proxy.rowCount()), (70, 70))

  def test_a_variant_of_a_model_of_a_program(self) -> None:
    """Nothing is asked of the program for one that went into the QVariant,
    nor is one looked for without end."""

    class Endless(QAbstractItemModel):
      """Makes its rows as they are asked for."""

      asked = 0

      def __init__(self) -> None:
        super().__init__()
        self.nodes = {0: None}

      def rowCount(self, parent: Any = QModelIndex()) -> int:
        """Asked by Qt."""
        Endless.asked += 1
        return 3

      def columnCount(self, parent: Any = QModelIndex()) -> int:
        """Asked by Qt."""
        return 1

      def index(self, row: int, column: int, parent: Any = None) -> Any:
        """Asked by Qt."""
        Endless.asked += 1
        up = parent.internalId() if parent and parent.isValid() else 0
        node = up * 3 + row + 1
        self.nodes[node] = up
        return self.createIndex(row, column, node)

      def parent(self, index: Any = None) -> Any:
        """Asked by Qt."""
        up = self.nodes[index.internalId()] if index.isValid() else 0
        return self.createIndex((up - 1) % 3, 0, up) if up else QModelIndex()

      def data(self, index: Any, role: int = 0) -> Any:
        """Asked by Qt."""
        return 'n%d' % index.internalId() if role == 0 else None

    model = Endless()
    for kind in (QIdentityProxyModel, QSortFilterProxyModel):
      with self.subTest(kind=kind.__name__):
        proxy = self._over(model, kind)
        index = proxy.index(1, 0, proxy.index(2, 0))
        held = QVariant(index)
        self.assertEqual(said(index.data), 'n11')
        before = Endless.asked
        self.assertEqual(said(held.value().data), 'n11')
        self.assertLess(Endless.asked - before, 20)
        #  One nobody knows: more have gone into a QVariant since.
        other = QStringListModel(['a'] * 1100)
        for row in range(1100):
          QVariant(other.index(row, 0))
        self.assertEqual(said(held.value().data), 'n11')
        self.assertLess(Endless.asked - before, 20000)

  def test_disconnected_models(self) -> None:
    """'disconnect()' with nothing named takes nothing from what is known:
    not of the next model where one was, nor of a filter."""
    for _ in range(30):
      model = QStandardItemModel(2, 1)
      index = model.index(1, 0)
      self.assertIsNone(said(index.data))
      model.disconnect()
      model.deleteLater()
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete.value)
      self.assertEqual(said(index.data), GONE)
    source = self._items()
    proxy = self._over(source)
    first = proxy.index(2, 0)
    self.assertEqual(said(first.data), 'row2')
    proxy.disconnect()
    proxy.invalidate()
    self._fill()
    self.assertEqual(said(first.data), 'row2')
    second = proxy.index(1, 0)
    proxy.invalidate()
    self._fill()
    self.assertEqual(said(second.data), 'row1')

  def test_the_source_of_a_filter_goes(self) -> None:
    """The filter stays, with no rows."""
    source = self._items()
    self.kept.remove(source)
    proxy = self._over(source)
    top, child = proxy.index(1, 0), proxy.index(1, 0, proxy.index(1, 0))
    source.deleteLater()
    del source
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
    self._fill()
    self.assertEqual((said(top.data), said(child.data)), (GONE, GONE))

  def test_a_filter_with_its_source_there_and_back(self) -> None:
    """While its signals are blocked."""
    source, other = self._items(), self._items()
    proxy = self._over(source)
    index = proxy.index(1, 0)
    proxy.blockSignals(True)
    proxy.setSourceModel(other)
    proxy.setSourceModel(source)
    proxy.blockSignals(False)
    self._fill()
    self.assertEqual(said(index.data), 'row1')

  def test_a_program_that_writes_index_anew(self) -> None:
    """What 'super().index()' gives has inside what Qt put there; what
    'createIndex' gives has not."""

    class Filter(QSortFilterProxyModel):
      """Changes nothing."""

      def index(self, row: int, column: int, parent: Any = None) -> Any:
        """Asked by Qt."""
        return super().index(row, column, parent or QModelIndex())

    class Flat(QSortFilterProxyModel):
      """Has nothing inside."""

      def index(self, row: int, column: int, parent: Any = None) -> Any:
        """Asked by Qt."""
        return self.createIndex(row, column)

      def parent(self, index: Any = None) -> Any:
        """Asked by Qt."""
        return QModelIndex()

      def data(self, index: Any, role: int = 0) -> Any:
        """Asked by Qt."""
        return self.sourceModel().index(index.row(), 0).data(role)

    source = self._items()
    proxy, flat = self._over(source, Filter), self._over(source, Flat)
    index, own = proxy.index(1, 0), flat.index(1, 0)
    proxy.invalidate()
    flat.invalidate()
    self._fill()
    self.assertEqual((said(index.data), said(own.data)), ('row1', 'row1'))
    source.clear()
    self._assertGone(index)

  def test_a_list_filled_again_and_again(self) -> None:
    """What is known of its indexes does not pile up, and is right."""
    tree = self._tree()
    model, mine = tree.model(), QList[QModelIndex]()
    for turn in range(200):
      mine.clear()
      for row in range(4):
        mine.append(model.index(turn % 3, 0, model.index(row, 0)))
    tree.takeTopLevelItem(1)
    self._fill()
    self.assertEqual([said(each.data) for each in mine],
                     ['child01', GONE, 'child21', 'child31'])
