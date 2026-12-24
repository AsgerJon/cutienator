"""
TestTicksThatCanBeDrawn tests that the ticks of an axis neither take all
memory nor keep the program for ever.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import os
import sys
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QByteArray, Qt, QTimer, QUrl  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA

NOW = 1.7e12
QML = b'''import QtQuick
import QtGraphs
GraphsView { width: 300; height: 300; axisY: ValueAxis { max: 10 }
  axisX: ValueAxis { max: 10 }
  LineSeries { XYPoint { x: 0; y: 0 } XYPoint { x: 5; y: 9 } } }'''


class TestTicksThatCanBeDrawn(BaseTest):
  """The ledger's P299."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _needs(self, part: str) -> None:
    """Skips the test without a part of Qt."""
    if part not in Rituals.getInstalledParts():
      self.skipTest('%s is not here' % part)

  def _spin(self, msec: int = 60) -> None:
    """A frame or two."""
    QTimer.singleShot(msec, self.app.exit)
    self.app.exec()

  def _chart(self) -> tuple:
    """An axis with a tick each 10, its chart and the view of it."""
    from cutienator.QtCharts import (QChart, QChartView, QLineSeries,
                                     QValueAxis)
    axis, series, chart = QValueAxis(), QLineSeries(), QChart()
    series.append(0, 0)
    series.append(9, 100)
    chart.addSeries(series)
    chart.addAxis(axis, Qt.AlignmentFlag.AlignLeft)
    series.attachAxis(axis)
    axis.setRange(0, 100)
    axis.setTickType(QValueAxis.TickType.TicksDynamic)
    axis.setTickInterval(10)
    view = QChartView(chart)
    view.resize(300, 300)
    view.show()
    self._spin()
    return axis, chart, view

  def _lines(self, chart: Any) -> int:
    """How many objects a chart is drawn with."""
    return len(chart.childItems()) + sum(
        len(item.childItems()) for item in chart.childItems())

  def test_a_chart(self) -> None:
    """An interval too small for the range: no tick until it fits."""
    self._needs('QtCharts')
    axis, chart, view = self._chart()
    many = self._lines(chart)
    for change, back in (
        (lambda: axis.setTickInterval(1e-9),
         lambda: axis.setTickInterval(10)),
        (lambda: axis.setTickInterval(-1), lambda: axis.setTickInterval(10)),
        (lambda: axis.setRange(0, NOW), lambda: axis.setRange(0, 100)),
        (lambda: axis.setMax(NOW), lambda: axis.setMax(100)),
        (lambda: axis.setMin(-NOW), lambda: axis.setMin(0)),
        (lambda: axis.setMinorTickCount(5000),
         lambda: axis.setMinorTickCount(0)),
        (lambda: axis.setTickAnchor(1e20), lambda: axis.setTickAnchor(0)),
        (lambda: axis.setProperty('tickInterval', 1e-9),
         lambda: axis.setProperty('tickInterval', 10.0)),
        (lambda: chart.zoom(1e-6), chart.zoomReset)):
      change()
      self._spin(20)
      self.assertLess(self._lines(chart), many)
      back()
      self._spin(20)
      self.assertEqual(self._lines(chart), many)
      self.assertEqual(axis.tickInterval(), 10)
    self.assertFalse(view.grab().isNull())

  def test_the_interval_is_kept(self) -> None:
    """The program reads what it gave, and it holds for the next range."""
    self._needs('QtCharts')
    from cutienator.QtCharts import QValueAxis
    axis, chart, _ = self._chart()
    many = self._lines(chart)
    axis.setRange(0, NOW)
    self.assertEqual(axis.tickInterval(), 10)
    axis.setTickInterval(5)
    self.assertEqual(axis.tickInterval(), 5)
    axis.setRange(0, 50)
    self.assertEqual(axis.tickInterval(), 5)
    self._spin(20)
    self.assertEqual(self._lines(chart), many)
    axis.setTickInterval(1e-9)
    axis.setTickType(QValueAxis.TickType.TicksFixed)
    self.assertEqual(axis.tickInterval(), 1e-9)
    axis.setTickType(QValueAxis.TickType.TicksDynamic)
    self.assertEqual(axis.tickInterval(), 1e-9)
    axis.setRange(NOW, NOW + 100)
    axis.setTickInterval(25)
    self._spin(20)
    self.assertGreater(self._lines(chart), 0)

  def _graph(self) -> tuple:
    """An axis of a GraphsView, and the view."""
    from cutienator import QtGraphs
    from cutienator.QtGraphs import QValueAxis
    from cutienator.QtQml import QQmlComponent
    from cutienator.QtQuick import QQuickView
    self.assertTrue(QtGraphs)
    view = QQuickView()
    component = QQmlComponent(view.engine())
    component.setData(QByteArray(QML), QUrl())
    root = component.create()
    view.setContent(QUrl(), component, root)
    view.show()
    axis = QValueAxis()
    axis.setRange(0, 10)
    root.setProperty('axisX', axis)
    self._spin()
    return axis, view, root

  def test_a_graph_of_time_stamps(self) -> None:
    """Qt walked there from 0, one tick at a time."""
    self._needs('QtGraphs')
    axis, view, root = self._graph()
    for change in (
        lambda: axis.setRange(NOW, NOW + 100),
        lambda: axis.setTickInterval(7),
        lambda: axis.setRange(NOW * 1e6, NOW * 1e6 + 1),
        lambda: axis.setRange(NOW, NOW),
        lambda: axis.setRange(0, 10),
        lambda: axis.setZoom(0),
        lambda: axis.setZoom(1e-9),
        lambda: axis.setZoom(1),
        lambda: axis.setPan(NOW),
        lambda: axis.setPan(math.inf),
        lambda: axis.setPan(0),
        lambda: axis.setTickAnchor(-NOW),
        lambda: axis.setTickAnchor(math.inf),
        lambda: axis.setProperty('tickAnchor', NOW),
        lambda: axis.setProperty('zoom', 0.0),
        lambda: axis.setTickInterval(1e-9)):
      change()
      self._spin(30)
    self.assertTrue(root.isVisible() and view.isVisible())

  def test_the_same_ticks(self) -> None:
    """The anchor is moved by whole steps, and the program reads its own."""
    self._needs('QtGraphs')
    from cutienator.QtGraphs import QValueAxis
    axis = QValueAxis()

    def put() -> float:
      """The anchor Qt has."""
      return Rituals.callFrom('QtGraphs', 'ritual_cute_axis_anchor',
                              axis.uglySide.getAddress())

    axis.setTickAnchor(3)
    axis.setTickInterval(10)
    for low in (0, NOW, -NOW, 5, 123456789):
      axis.setRange(low, low + 100)
      self.assertEqual(axis.tickAnchor(), 3)
      self.assertEqual(axis.property('tickAnchor').value(), 3)
      self.assertEqual((put() - 3) % 10, 0)
      self.assertLessEqual(abs(put() - low), 10000)
    axis.setTickInterval(0)
    axis.setRange(NOW + 7, NOW + 107)
    axis.setTickAnchor(0)
    self.assertEqual(put() % 10, 0)
    self.assertGreater(put(), NOW - 10000)
    axis.setRange(0, 1)
    self.assertEqual(put(), 0)
    axis.setZoom(0)
    self.assertTrue(math.isnan(put()))
    self.assertEqual(axis.tickAnchor(), 0)
    axis.setZoom(2)
    self.assertEqual(put(), 0)

  def test_a_base_next_to_one(self) -> None:
    """Each power of it is a tick: there are millions, or below 1, in the
    3D parts, fewer than none."""
    seen = 0
    for part, name in (('QtCharts', 'QLogValueAxis'),
                       ('QtGraphs', 'QLogValue3DAxisFormatter'),
                       ('QtDataVisualization', 'QLogValue3DAxisFormatter')):
      if part not in Rituals.getInstalledParts():
        continue
      seen += 1
      module = __import__('cutienator.%s' % part, fromlist=[name])
      one = getattr(module, name)()
      one.setBase(2)
      for base in (1.0000001, 1.001, 0.9999, math.nan, math.inf):
        with self.subTest(part=part, base=base):
          with self.assertRaises(ValueError):
            one.setBase(base)
          with self.assertRaises(ValueError):
            one.setProperty('base', base)
      self.assertEqual(one.base(), 2)
      if part != 'QtCharts':
        for base in (0.5, 0.2):
          with self.assertRaises(ValueError):
            one.setBase(base)
        one.setBase(0)
        self.assertEqual(one.base(), 0)
      one.setBase(1.01)
      one.setProperty('base', 10.0)
      self.assertEqual(one.base(), 10)
    if not seen:
      self.skipTest('none of the three is here')


if __name__ == '__main__':
  unittest.main()
