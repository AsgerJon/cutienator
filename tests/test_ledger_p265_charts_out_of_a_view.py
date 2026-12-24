"""
TestChartsOutOfAView tests charts with a box plot or candlesticks that leave
the scene they were drawn in.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import unittest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.occult import Rituals
from cutienator.QtWidgets import QApplication, QGraphicsScene

SCRIPT = '''
import gc, sys, time
from cutienator.QtCore import QCoreApplication, QEvent
from cutienator.QtWidgets import QApplication
from cutienator import QtCharts
app = QApplication(['x'])
kind, how = getattr(QtCharts, sys.argv[1]), sys.argv[2]
def spin(msec=15):
  end = time.time() + msec / 1000.
  while time.time() < end:
    app.processEvents()
    time.sleep(0.002)
first = QtCharts.QChart()
view = QtCharts.QChartView(first)
view.resize(240, 180)
view.show()
spin(40)
for _ in range(8):
  chart = QtCharts.QChart()
  view.setChart(chart)
  series = kind()
  chart.addSeries(series)
  spin()
  chart.createDefaultAxes()
  spin()
  if how == 'series':
    chart.removeSeries(series)
  else:
    view.setChart(first)
  del chart, series
  gc.collect()
  QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
  spin()
print('went on')
'''


class TestChartsOutOfAView(BaseTest):
  """The ledger's P265."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtCharts is not installed here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _runs(self, *args: str) -> None:
    """Runs the script, with what was freed overwritten, where the system
    does that."""
    out = subprocess.run(
        [sys.executable, '-B', '-c', SCRIPT, *args], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=120,
        env={**os.environ, 'MALLOC_PERTURB_': '165'})
    self.assertEqual(out.returncode, 0, out.stderr.decode()[-1500:])
    self.assertEqual(out.stdout.decode().split()[-2:], ['went', 'on'])

  def test_another_chart(self) -> None:
    """Another chart takes its place, and the first one goes."""
    for name in ('QBoxPlotSeries', 'QCandlestickSeries', 'QLineSeries'):
      with self.subTest(series=name):
        self._runs(name, 'chart')

  def test_a_series_that_goes(self) -> None:
    """The series alone goes."""
    for name in ('QBoxPlotSeries', 'QCandlestickSeries'):
      with self.subTest(series=name):
        self._runs(name, 'series')

  def test_which_scenes(self) -> None:
    """A scene with such a chart has no index, however the two come together,
    and every other keeps its own."""
    from cutienator import QtCharts
    bare = QGraphicsScene.ItemIndexMethod.NoIndex
    tree = QGraphicsScene.ItemIndexMethod.BspTreeIndex
    scene, chart = QGraphicsScene(), QtCharts.QChart()
    chart.addSeries(QtCharts.QLineSeries())
    scene.addItem(chart)
    self.assertEqual(scene.itemIndexMethod(), tree)
    chart.addSeries(QtCharts.QBoxPlotSeries())
    self.assertEqual(scene.itemIndexMethod(), bare)
    other = QGraphicsScene()
    other.addItem(chart)
    self.assertEqual(other.itemIndexMethod(), bare)
    #  A polar chart takes no box plot.
    round_, last = QtCharts.QPolarChart(), QGraphicsScene()
    last.addItem(round_)
    round_.addSeries(QtCharts.QBoxPlotSeries())
    self.assertEqual(len(round_.series()), 0)
    self.assertEqual(last.itemIndexMethod(), tree)
    view = QtCharts.QChartView()
    self.assertEqual(view.scene().itemIndexMethod(), tree)
    view.chart().addSeries(QtCharts.QCandlestickSeries())
    self.assertEqual(view.scene().itemIndexMethod(), bare)

  def test_no_axis(self) -> None:
    """None is no axis."""
    from cutienator import QtCharts
    chart, series = QtCharts.QChart(), QtCharts.QLineSeries()
    chart.addSeries(series)
    for function in (series.attachAxis, series.detachAxis):
      with self.assertRaises(DispatchException):
        function(None)


if __name__ == '__main__':
  unittest.main()
