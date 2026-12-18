"""
TestLedgerP183WidgetsReach tests the functions of QtWidgets that took a
number Qt reads as a place or a count without a look: a row, column or tab
there is none at is refused with IndexError, as is a row below 0 where Qt
would write before its list; a place Qt grows its lists to, counting one
more in an int, with OverflowError where that overflows, and with
MemoryError where the system has no room; the cells of a table or a grid,
which Qt counts in an int, with OverflowError. Cured by hand on 2026-12-18
(the ledger's P183).
What each test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QRectF, Qt
from cutienator.QtGui import QStandardItem, QStandardItemModel
from cutienator.QtWidgets import QApplication, QFormLayout
from cutienator.QtWidgets import QGraphicsGridLayout, QGraphicsLinearLayout
from cutienator.QtWidgets import QGraphicsScene, QGraphicsWidget
from cutienator.QtWidgets import QGridLayout, QLabel, QLineEdit, QSpacerItem
from cutienator.QtWidgets import QSplitter, QTabBar, QTableView
from cutienator.QtWidgets import QTableWidget, QTreeWidget, QTreeWidgetItem
from cutienator.QtWidgets import QVBoxLayout, QWidget

#  The largest int, where Qt's count of one more overflows.
F = 2 ** 31 - 1


class TestLedgerP183WidgetsReach(BaseTest):
  """Tests of places and counts of QtWidgets Qt reads without a look."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _grid() -> tuple:
    """A widget with a grid of 2 by 2 labels on it."""
    host = QWidget()
    grid = QGridLayout(host)
    for row in range(2):
      for column in range(2):
        grid.addWidget(QLabel('%d%d' % (row, column)), row, column)
    return host, grid

  @staticmethod
  def _form() -> tuple:
    """A widget with a form of two rows on it."""
    host = QWidget()
    form = QFormLayout(host)
    form.addRow('a', QLineEdit())
    form.addRow('b', QLineEdit())
    return host, form

  @staticmethod
  def _graphics(kind: type) -> tuple:
    """A graphics widget with a layout of two items on it."""
    host = QGraphicsWidget()
    layout = kind()
    host.setLayout(layout)
    if kind is QGraphicsGridLayout:
      layout.addItem(QGraphicsWidget(), 0, 0)
      layout.addItem(QGraphicsWidget(), 1, 1)
    else:
      layout.addItem(QGraphicsWidget())
      layout.addItem(QGraphicsWidget())
    return host, layout

  @staticmethod
  def _view() -> tuple:
    """A table view of a model of 2 by 2."""
    model = QStandardItemModel(2, 2)
    for row in range(2):
      for column in range(2):
        model.setItem(row, column, QStandardItem('%d%d' % (row, column)))
    view = QTableView()
    view.setModel(model)
    view.resize(200, 200)
    return model, view

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  FORMS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_form_rows_not_there(self) -> None:
    """A row a form has not is refused, where Qt read past its rows."""
    host, form = self._form()
    for row in (2, -1, F):
      with self.assertRaises(IndexError):
        form.isRowVisible(row)
      with self.assertRaises(IndexError):
        form.setRowVisible(row, False)
    self.assertTrue(form.isRowVisible(1))
    form.setRowVisible(1, False)
    self.assertFalse(form.isRowVisible(1))

  def test_form_far_rows(self) -> None:
    """A row past what Qt counts in an int is refused; one near is made."""
    host, form = self._form()
    with self.assertRaises(OverflowError):
      form.setWidget(F, QFormLayout.ItemRole.FieldRole, QLabel('f'))
    with self.assertRaises(OverflowError):
      form.setLayout(F, QFormLayout.ItemRole.FieldRole, QVBoxLayout())
    with self.assertRaises(OverflowError):
      form.setItem(F, QFormLayout.ItemRole.FieldRole, QSpacerItem(1, 1))
    form.setWidget(4, QFormLayout.ItemRole.FieldRole, QLabel('c'))
    self.assertEqual(form.rowCount(), 5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GRID LAYOUTS # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_grid_rows_not_there(self) -> None:
    """A row or column a grid has not is not read."""
    host, grid = self._grid()
    for place in (2, -1, F):
      with self.assertRaises(IndexError):
        grid.rowStretch(place)
      with self.assertRaises(IndexError):
        grid.columnStretch(place)
      with self.assertRaises(IndexError):
        grid.rowMinimumHeight(place)
      with self.assertRaises(IndexError):
        grid.columnMinimumWidth(place)
    grid.setRowStretch(1, 3)
    self.assertEqual(grid.rowStretch(1), 3)

  def test_grid_rows_below_zero(self) -> None:
    """A row or column below 0 is refused where Qt wrote before its list."""
    host, grid = self._grid()
    with self.assertRaises(IndexError):
      grid.setRowStretch(-1, 5)
    with self.assertRaises(IndexError):
      grid.setColumnStretch(-1, 5)
    with self.assertRaises(IndexError):
      grid.setRowMinimumHeight(-1, 5)
    with self.assertRaises(IndexError):
      grid.setColumnMinimumWidth(-1, 5)
    with self.assertRaises(IndexError):
      grid.addItem(QSpacerItem(1, 1), -1, 0)
    with self.assertRaises(IndexError):
      grid.addLayout(QVBoxLayout(), -1, 0)
    with self.assertRaises(IndexError):
      grid.addWidget(QLabel('f'), 0, -1, 1, 1)
    self.assertEqual(grid.count(), 4)

  def test_grid_far_rows(self) -> None:
    """A row past what Qt counts in an int is refused."""
    host, grid = self._grid()
    with self.assertRaises(OverflowError):
      grid.setRowStretch(F, 1)
    with self.assertRaises(OverflowError):
      grid.setColumnMinimumWidth(F, 1)
    with self.assertRaises(OverflowError):
      grid.addWidget(QLabel('f'), F, 0)
    with self.assertRaises(OverflowError):
      grid.addWidget(QLabel('f'), 1, 1, F, 1)
    with self.assertRaises(OverflowError):
      grid.addLayout(QVBoxLayout(), 0, F)
    with self.assertRaises(OverflowError):
      grid.addItem(QSpacerItem(1, 1), 1, 1, 1, F)

  def test_grid_rows_as_before(self) -> None:
    """Rows, spans and positions there is room for do as before."""
    host, grid = self._grid()
    grid.addWidget(QLabel('f'), 5, 0)
    grid.addWidget(QLabel('g'), 1, 1, -1, -1)
    grid.setDefaultPositioning(3, Qt.Orientation.Horizontal)
    self.assertEqual(grid.rowCount(), 6)
    grid.addWidget(QLabel('h'), 0, -1)
    host.resize(200, 200)
    self.assertEqual(host.grab().width(), 200)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GRAPHICS LAYOUTS # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_graphics_grid_below_zero(self) -> None:
    """A row or column below 0 is refused where Qt wrote before its list."""
    host, grid = self._graphics(QGraphicsGridLayout)
    with self.assertRaises(IndexError):
      grid.setRowSpacing(-1, 2.0)
    with self.assertRaises(IndexError):
      grid.setColumnStretchFactor(-1, 1)
    with self.assertRaises(IndexError):
      grid.setRowAlignment(-1, Qt.AlignmentFlag.AlignLeft)
    with self.assertRaises(IndexError):
      grid.setColumnFixedWidth(-1, 3.0)

  def test_graphics_grid_far(self) -> None:
    """A row past what Qt counts in an int is refused, and a grid of more
    cells than an int holds."""
    host, grid = self._graphics(QGraphicsGridLayout)
    with self.assertRaises(OverflowError):
      grid.setRowSpacing(F, 2.0)
    with self.assertRaises(OverflowError):
      grid.setRowMinimumHeight(F, 1.0)
    with self.assertRaises(OverflowError):
      grid.setColumnPreferredWidth(F, 1.0)
    with self.assertRaises(OverflowError):
      grid.addItem(QGraphicsWidget(), F, 0)
    with self.assertRaises(OverflowError):
      grid.addItem(QGraphicsWidget(), 1, 1, F, 1)
    grid.setColumnStretchFactor(4095, 1)
    with self.assertRaises(OverflowError):
      grid.setRowStretchFactor(2 ** 20, 1)
    self.assertEqual(grid.rowStretchFactor(2 ** 20), 0)

  def test_graphics_grid_grown_both_ways(self) -> None:
    """A grid grown in columns and then in rows past what Qt counts in an
    int is refused, though the rows and columns holding an item are few."""
    host, grid = self._graphics(QGraphicsGridLayout)
    grid.setColumnStretchFactor(46341, 1)
    self.assertEqual(grid.columnCount(), 2)
    with self.assertRaises(OverflowError):
      grid.setRowStretchFactor(46341, 1)
    with self.assertRaises(OverflowError):
      grid.addItem(QGraphicsWidget(), 46341, 0)
    grid.setRowStretchFactor(5, 1)
    self.assertEqual(grid.rowStretchFactor(5), 1)

  def test_graphics_grid_as_before(self) -> None:
    """Rows and spacings there is room for do as before."""
    host, grid = self._graphics(QGraphicsGridLayout)
    grid.setRowSpacing(1, 3.0)
    self.assertEqual(grid.rowSpacing(1), 3.0)
    grid.setRowStretchFactor(3, 2)
    self.assertEqual(grid.rowStretchFactor(3), 2)
    grid.addItem(QGraphicsWidget(), 4, 0)
    self.assertEqual(grid.rowCount(), 5)

  def test_linear_spacing(self) -> None:
    """The spacing after an item below 0 or at the largest int is refused."""
    host, line = self._graphics(QGraphicsLinearLayout)
    with self.assertRaises(IndexError):
      line.setItemSpacing(-1, 1.0)
    with self.assertRaises(OverflowError):
      line.setItemSpacing(F, 1.0)
    line.setItemSpacing(1, 4.0)
    self.assertEqual(line.itemSpacing(1), 4.0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HEADERS, SPLITTERS AND TABS  # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_header_sections(self) -> None:
    """Sections from below 0, or fewer than the model has, are refused."""
    model, view = self._view()
    header = view.horizontalHeader()
    with self.assertRaises(IndexError):
      header.initializeSections(-1, 5)
    with self.assertRaises(ValueError):
      header.initializeSections(0, 0)
    with self.assertRaises(OverflowError):
      header.initializeSections(0, F)
    header.initializeSections(0, 1)
    self.assertEqual(header.count(), 2)
    self.assertEqual(view.grab().width(), 200)

  def test_splitter_and_tabs(self) -> None:
    """A handle or tab there is none of is not read."""
    splitter = QSplitter()
    splitter.addWidget(QLabel('a'))
    splitter.addWidget(QLabel('b'))
    for index in (2, -1, F):
      with self.assertRaises(IndexError):
        splitter.moveSplitter(10, index)
    splitter.moveSplitter(10, 1)
    bar = QTabBar()
    bar.addTab('a')
    bar.addTab('b')
    for index in (2, -1, F):
      with self.assertRaises(IndexError):
        bar.minimumTabSizeHint(index)
    self.assertTrue(bar.minimumTabSizeHint(1).isValid())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TABLES AND TREES # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_table_counts(self) -> None:
    """A table of rows or columns below 0, or of more cells than an int
    holds, is refused."""
    with self.assertRaises(ValueError):
      QTableWidget(-1, 2)
    with self.assertRaises(ValueError):
      QTableWidget(2, -1)
    with self.assertRaises(OverflowError):
      QTableWidget(F, 2)
    with self.assertRaises(OverflowError):
      QTableWidget(2, F)
    table = QTableWidget(2, 2)
    with self.assertRaises(OverflowError):
      table.setRowCount(F)
    with self.assertRaises(OverflowError):
      table.setColumnCount(F)
    table.setRowCount(5)
    table.setColumnCount(3)
    self.assertEqual((table.rowCount(), table.columnCount()), (5, 3))

  def test_tree_item_far_columns(self) -> None:
    """A column past what Qt counts in an int is refused; below 0 Qt does
    nothing, as before."""
    tree = QTreeWidget()
    tree.setColumnCount(2)
    item = QTreeWidgetItem(tree)
    with self.assertRaises(OverflowError):
      item.setText(F, 'x')
    with self.assertRaises(OverflowError):
      item.setData(F, Qt.ItemDataRole.DisplayRole, 'x')
    with self.assertRaises(OverflowError):
      item.setCheckState(F, Qt.CheckState.Checked)
    item.setText(-1, 'x')
    item.setText(3, 'y')
    self.assertEqual(item.columnCount(), 4)
    self.assertEqual(item.text(3), 'y')
    tree.headerItem().setText(5, 'z')
    self.assertEqual(tree.columnCount(), 6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SCENES # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_scene_tree_depth(self) -> None:
    """A depth of the tree of a scene Qt cannot count is refused."""
    scene = QGraphicsScene()
    scene.addRect(0, 0, 10, 10)
    scene.addRect(20, 20, 10, 10)
    with self.assertRaises(OverflowError):
      scene.setBspTreeDepth(30)
    with self.assertRaises(OverflowError):
      scene.setBspTreeDepth(F)
    scene.setBspTreeDepth(8)
    self.assertEqual(scene.bspTreeDepth(), 8)
    self.assertEqual(len(scene.items(QRectF(0, 0, 50, 50))), 2)
