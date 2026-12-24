"""
TestRowsOfASurface tests that each row of a surface of QtGraphs is as long as
the others, as Qt takes for granted.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtGui import QVector3D  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA


class TestRowsOfASurface(BaseTest):
  """The ledger's P292."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtGraphs' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtGraphs is not here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _rows(*sizes: int) -> list:
    """Rows of so many items each."""
    from cutienator.QtGraphs import QSurfaceDataItem
    return [[QSurfaceDataItem(QVector3D(column, 1, row))
             for column in range(size)] for row, size in enumerate(sizes)]

  def _made(self, *sizes: int) -> tuple:
    """A series and its proxy, with rows of these sizes."""
    from cutienator.QtGraphs import QSurface3DSeries, QSurfaceDataProxy
    proxy = QSurfaceDataProxy()
    series = QSurface3DSeries(proxy)
    if sizes:
      proxy.resetArray(self._rows(*sizes))
    return series, proxy

  def _size(self, proxy: Any) -> tuple:
    """How many rows and columns there are."""
    return proxy.rowCount(), proxy.columnCount()

  def test_rows_that_fit(self) -> None:
    """Each function takes them."""
    series, proxy = self._made()
    proxy.resetArray(self._rows(4, 4))
    proxy.addRow(self._rows(4)[0])
    proxy.addRows(self._rows(4, 4))
    proxy.insertRow(0, self._rows(4)[0])
    proxy.insertRows(1, self._rows(4, 4))
    proxy.setRow(2, self._rows(4)[0])
    proxy.setRows(3, self._rows(4, 4))
    self.assertEqual(self._size(proxy), (8, 4))
    #  All of them anew, of another length.
    proxy.setRows(0, self._rows(*(3,) * 8))
    self.assertEqual(self._size(proxy), (8, 3))
    series.setDataArray(self._rows(2, 2))
    self.assertEqual(self._size(proxy), (2, 2))
    proxy.resetArray([])
    self.assertEqual(proxy.rowCount(), 0)
    proxy.addRow(self._rows(7)[0])
    proxy.setRow(0, self._rows(5)[0])
    self.assertEqual(self._size(proxy), (1, 5))

  def test_rows_of_another_length(self) -> None:
    """Refused by each, and nothing is changed."""
    series, proxy = self._made(4, 4, 4)
    for sizes in ((4, 3), (4, 5), (4, 0), (0, 4), (0,), (0, 0)):
      for call in (proxy.resetArray, series.setDataArray):
        with self.subTest(sizes=sizes, call=call.__name__):
          with self.assertRaises(ValueError):
            call(self._rows(*sizes))
    for size in (3, 5, 0):
      row, rows = self._rows(size)[0], self._rows(size, size)
      for number, call in enumerate((
          lambda: proxy.addRow(row), lambda: proxy.addRows(rows),
          lambda: proxy.insertRow(1, row), lambda: proxy.insertRows(1, rows),
          lambda: proxy.setRow(1, row), lambda: proxy.setRows(1, rows))):
        with self.subTest(size=size, number=number):
          with self.assertRaises(ValueError):
            call()
    self.assertEqual(self._size(proxy), (3, 4))
    self.assertEqual([len(row) for row in series.dataArray()], [4, 4, 4])

  def test_drawn(self) -> None:
    """The program ended as such a surface was drawn."""
    if os.environ.get('QT_QPA_PLATFORM') == 'offscreen':
      self.skipTest('there is no screen')
    from cutienator.QtCore import QTimer
    from cutienator.QtGraphsWidgets import Q3DSurfaceWidgetItem
    from cutienator.QtQuickWidgets import QQuickWidget
    series, proxy = self._made()
    graph, view = Q3DSurfaceWidgetItem(), QQuickWidget()
    graph.setWidget(view)
    graph.addSeries(series)
    view.resize(200, 200)
    view.show()
    for sizes, fits in (((9, 9, 9), True), ((9, 0, 9), False),
                        ((0, 0), False), ((0, 9), False), ((2, 2), True)):
      if fits:
        proxy.resetArray(self._rows(*sizes))
      else:
        with self.assertRaises(ValueError):
          proxy.resetArray(self._rows(*sizes))
      QTimer.singleShot(150, self.app.exit)
      self.app.exec()
    self.assertEqual(self._size(proxy), (2, 2))
    view.hide()


if __name__ == '__main__':
  unittest.main()
