"""
TestLedgerByHandQtDataVisualization1 tests the functions of
QtDataVisualization written by hand on 2026-12-07 in the place of their
stubs: 'addRows', 'insertRows' and 'setRows' of QBarDataProxy and
QSurfaceDataProxy, which take Qt's QBarDataArray and QSurfaceDataArray, and
'gridPositions', 'subGridPositions', 'labelPositions' and 'labelStrings' of
QValue3DAxisFormatter, which give Qt's own lists. They run against the real
target files. Where a check stands on a ritual the target files here do not
have, the lists of rows written by hand on 2026-12-07 or QtDataVisualization
itself where it is not installed, it is skipped, saying so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerByHandQtDataVisualization1(BaseTest):
  """The items of group qtdatavisualization-1, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs a target file this machine does not have: %s'
                    % str(missing)[:120])

  @staticmethod
  def _barValues(proxy: Any) -> List[List[float]]:
    """Gives the values of every bar of the proxy, row by row."""
    return [[item.value() for item in row] for row in proxy.array()]

  @staticmethod
  def _surfaceValues(proxy: Any) -> List[List[float]]:
    """Gives the height of every item of the proxy, row by row."""
    return [[proxy.itemAt(row, column).y()
             for column in range(proxy.columnCount())]
            for row in range(proxy.rowCount())]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QValue3DAxisFormatter  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _checkFormatterLists(self) -> None:
    """The lists of an axis's formatter after 'recalculate'."""
    from cutienator.QtCore import QList, QStringList
    from cutienator.QtDataVisualization import QValue3DAxis
    axis = QValue3DAxis()
    axis.setRange(0.0, 10.0)
    axis.setSegmentCount(5)
    axis.setSubSegmentCount(2)
    formatter = axis.formatter()
    formatter.recalculate()
    grid = formatter.gridPositions()
    self.assertIsInstance(grid, QList['float'])
    self.assertEqual(len(grid), 6)
    for found, wanted in zip(grid, (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)):
      self.assertAlmostEqual(found, wanted, places=6)
    self.assertEqual(len(formatter.subGridPositions()), 5)
    self.assertAlmostEqual(formatter.subGridPositions()[0], 0.1, places=6)
    self.assertEqual(len(formatter.labelPositions()), 6)
    self.assertAlmostEqual(formatter.labelPositions()[5], 1.0, places=6)
    labels = formatter.labelStrings()
    self.assertIsInstance(labels, QStringList)
    self.assertEqual(len(labels), 6)

  def test_formatter_lists_of_an_axis(self) -> None:
    """Qt's lists of the formatter, filled by 'recalculate'."""
    self._orSkip(self._checkFormatterLists)

  def _checkFormatterListsAreQts(self) -> None:
    """A change made through a list given is made in Qt's list."""
    from cutienator.QtDataVisualization import QValue3DAxisFormatter
    formatter = QValue3DAxisFormatter()
    self.assertEqual(len(formatter.gridPositions()), 0)
    formatter.gridPositions().append(0.25)
    formatter.gridPositions().append(0.75)
    self.assertEqual(list(formatter.gridPositions()), [0.25, 0.75])
    formatter.subGridPositions().append(0.5)
    self.assertEqual(list(formatter.subGridPositions()), [0.5])
    formatter.labelPositions().append(1.0)
    self.assertEqual(list(formatter.labelPositions()), [1.0])
    formatter.labelStrings().append('one')
    self.assertEqual(list(formatter.labelStrings()), ['one'])
    with self.assertRaises(TypeError):
      formatter.gridPositions().append('one')
    #  A list given holds its formatter, which no name holds here.
    grid = QValue3DAxisFormatter().gridPositions()
    grid.append(0.5)
    self.assertEqual(list(grid), [0.5])

  def test_formatter_lists_are_qts_own(self) -> None:
    """Appending through the list given reaches Qt's list."""
    self._orSkip(self._checkFormatterListsAreQts)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QBarDataProxy  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _checkBarAddRows(self) -> None:
    """Rows of Python, with labels and without."""
    from cutienator.QtDataVisualization import QBarDataItem, QBarDataProxy
    proxy = QBarDataProxy()
    first = proxy.addRows([[QBarDataItem(1.0), QBarDataItem(2.0)],
                           (QBarDataItem(3.0),)])
    self.assertEqual(first, 0)
    self.assertEqual(self._barValues(proxy), [[1.0, 2.0], [3.0]])
    self.assertEqual(proxy.addRows([], []), 2)
    later = proxy.addRows(([QBarDataItem(4.0)],), ['four'])
    self.assertEqual(later, 2)
    self.assertEqual(proxy.rowCount(), 3)
    self.assertEqual(list(proxy.rowLabels()), ['', '', 'four'])

  def test_bar_add_rows(self) -> None:
    """QBarDataProxy.addRows, both forms."""
    self._orSkip(self._checkBarAddRows)

  def _checkBarInsertAndSetRows(self) -> None:
    """Rows inserted and set, as lists of Python and as the cute lists."""
    from cutienator.QtCore import QList
    from cutienator.QtDataVisualization import QBarDataItem, QBarDataProxy
    proxy = QBarDataProxy()
    proxy.addRows([[QBarDataItem(1.0)], [QBarDataItem(2.0)]])
    proxy.insertRows(1, [[QBarDataItem(1.5)]])
    self.assertEqual(self._barValues(proxy), [[1.0], [1.5], [2.0]])
    proxy.insertRows(3, [[QBarDataItem(3.0)]], ['three'])
    self.assertEqual(proxy.rowLabels()[3], 'three')
    Row = QList[QBarDataItem]
    Array = QList[QList[QBarDataItem]]
    self.assertEqual(Row.__name__, 'QBarDataRow')
    self.assertEqual(Array.__name__, 'QBarDataArray')
    proxy.setRows(0, Array([Row([QBarDataItem(7.0), QBarDataItem(8.0)])]))
    self.assertEqual(self._barValues(proxy)[0], [7.0, 8.0])
    proxy.setRows(1, [[QBarDataItem(5.0)], [QBarDataItem(6.0)]],
                  ['five', 'six'])
    self.assertEqual(self._barValues(proxy),
                     [[7.0, 8.0], [5.0], [6.0], [3.0]])
    self.assertEqual(list(proxy.rowLabels())[1:], ['five', 'six', 'three'])
    proxy.setRows(4, [])
    row = Row([QBarDataItem(9.0)])
    proxy.insertRows(0, [row])
    row.append(QBarDataItem(10.0))
    self.assertEqual(self._barValues(proxy)[0], [9.0, 10.0])
    proxy.setRows(0, [row])
    self.assertEqual(proxy.rowCount(), 5)

  def test_bar_insert_and_set_rows(self) -> None:
    """QBarDataProxy.insertRows and setRows, both forms each."""
    self._orSkip(self._checkBarInsertAndSetRows)

  def _checkBarRefusals(self) -> None:
    """What Qt only asserts or crashes on is refused before Qt."""
    from cutienator.QtCore import QList
    from cutienator.QtDataVisualization import QBarDataItem, QBarDataProxy
    proxy = QBarDataProxy()
    proxy.addRows([[QBarDataItem(1.0)], [QBarDataItem(2.0)]])
    with self.assertRaises(IndexError):
      proxy.insertRows(3, [[QBarDataItem(1.0)]])
    with self.assertRaises(IndexError):
      proxy.insertRows(-1, [[QBarDataItem(1.0)]])
    with self.assertRaises(IndexError):
      proxy.setRows(1, [[QBarDataItem(1.0)], [QBarDataItem(1.0)]])
    #  A number is a QBarDataItem by itself, as in C++ (P212); a text none.
    self.assertEqual(proxy.addRows([[1.5]]), 2)
    self.assertEqual(proxy.itemAt(2, 0).value(), 1.5)
    proxy.removeRows(2, 1)
    with self.assertRaises(TypeError):
      proxy.addRows([['1.0']])
    with self.assertRaises(TypeException):
      proxy.addRows([None])
    with self.assertRaises(TypeException):
      proxy.addRows(QBarDataItem(1.0))
    with self.assertRaises(DispatchException):
      proxy.addRows(7)
    row = QList[QBarDataItem]([QBarDataItem(5.0)])
    with self.assertRaises(ValueError):
      proxy.addRows([row, row])
    proxy.addRows([row])
    with self.assertRaises(ValueError):
      proxy.insertRows(0, [row])
    with self.assertRaises(ValueError):
      proxy.setRows(0, [row])
    self.assertEqual(self._barValues(proxy), [[1.0], [2.0], [5.0]])

  def test_bar_refusals(self) -> None:
    """Wrong rows and places, refused before Qt."""
    self._orSkip(self._checkBarRefusals)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QSurfaceDataProxy  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _surfaceRow(*heights: float) -> List[Any]:
    """Gives a row of Python of surface items at the heights given."""
    from cutienator.QtDataVisualization import QSurfaceDataItem
    from cutienator.QtGui import QVector3D
    return [QSurfaceDataItem(QVector3D(float(index), height, 0.0))
            for index, height in enumerate(heights)]

  def _checkSurfaceRows(self) -> None:
    """addRows, insertRows and setRows of a surface."""
    from cutienator.QtCore import QList
    from cutienator.QtDataVisualization import (QSurfaceDataItem,
                                                QSurfaceDataProxy)
    proxy = QSurfaceDataProxy()
    self.assertEqual(proxy.addRows([self._surfaceRow(1.0, 2.0)]), 0)
    self.assertEqual(proxy.addRows((self._surfaceRow(3.0, 4.0),)), 1)
    proxy.insertRows(1, [self._surfaceRow(5.0, 6.0)])
    self.assertEqual(self._surfaceValues(proxy),
                     [[1.0, 2.0], [5.0, 6.0], [3.0, 4.0]])
    Row = QList[QSurfaceDataItem]
    Array = QList[QList[QSurfaceDataItem]]
    self.assertEqual(Row.__name__, 'QSurfaceDataRow')
    self.assertEqual(Array.__name__, 'QSurfaceDataArray')
    proxy.setRows(2, Array([Row(self._surfaceRow(7.0, 8.0))]))
    self.assertEqual(self._surfaceValues(proxy)[2], [7.0, 8.0])
    self.assertEqual(proxy.columnCount(), 2)

  def test_surface_rows(self) -> None:
    """QSurfaceDataProxy.addRows, insertRows and setRows."""
    self._orSkip(self._checkSurfaceRows)

  def _checkSurfaceRefusals(self) -> None:
    """Rows of another length, places with no room, rows twice."""
    from cutienator.QtCore import QList
    from cutienator.QtDataVisualization import (QSurfaceDataItem,
                                                QSurfaceDataProxy)
    proxy = QSurfaceDataProxy()
    with self.assertRaises(ValueError):
      proxy.addRows([self._surfaceRow(1.0, 2.0), self._surfaceRow(3.0)])
    self.assertEqual(proxy.rowCount(), 0)
    proxy.addRows([self._surfaceRow(1.0, 2.0)])
    with self.assertRaises(ValueError):
      proxy.addRows([self._surfaceRow(1.0, 2.0, 3.0)])
    with self.assertRaises(ValueError):
      proxy.setRows(0, [self._surfaceRow(1.0)])
    with self.assertRaises(IndexError):
      proxy.insertRows(2, [self._surfaceRow(1.0, 2.0)])
    with self.assertRaises(IndexError):
      proxy.setRows(1, [self._surfaceRow(1.0, 2.0)])
    with self.assertRaises(TypeError):
      proxy.addRows([[1.0, 2.0]])
    with self.assertRaises(TypeException):
      proxy.insertRows(0, ['row'])
    row = QList[QSurfaceDataItem](self._surfaceRow(5.0, 6.0))
    with self.assertRaises(ValueError):
      proxy.insertRows(0, (row, row))
    self.assertEqual(self._surfaceValues(proxy), [[1.0, 2.0]])

  def test_surface_refusals(self) -> None:
    """Wrong rows and places of a surface, refused before Qt."""
    self._orSkip(self._checkSurfaceRefusals)
