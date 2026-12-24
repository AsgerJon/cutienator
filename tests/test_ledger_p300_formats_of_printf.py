"""
TestFormatsOfPrintf tests that the format of a label reads the one number Qt
hands to 'printf', and nothing else that lies in memory.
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

from cutienator.cute import CuteMixin  # NOQA
from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QLocale, Qt, QTimer  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA

BAD = ('%s', '%n', '%d%s', '%.1f %n', '%d%d', '%5s', '%*d', '%.*f', '%Lf',
       '%p', '%9999999d', '%.99999f', '%.0f % of all')
FINE = ('', 'f', '%', '%%', 'abc', '%.2f', '%5.1f kg', '%.0f%%', '%.0f %',
        '%+g', '%08.3f', '%lf', '100 %% of %g')


class TestFormatsOfPrintf(BaseTest):
  """The ledger's P300."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _spin(self) -> None:
    """A frame or two."""
    QTimer.singleShot(60, self.app.exit)
    self.app.exec()

  @staticmethod
  def _axes() -> list:
    """An axis of each class that takes such a format."""
    found = []
    for part, names in (('QtCharts', ('QValueAxis', 'QLogValueAxis')),
                        ('QtGraphs', ('QValueAxis', 'QLogValueAxis',
                                      'QValue3DAxis')),
                        ('QtDataVisualization', ('QValue3DAxis',))):
      if part in Rituals.getInstalledParts():
        module = __import__('cutienator.%s' % part, fromlist=list(names))
        found.extend((part, getattr(module, name)()) for name in names)
    return found

  def test_the_look(self) -> None:
    """What is let through, and what is made of a whole number."""
    look = CuteMixin._checkPrintf
    for text in FINE:
      with self.subTest(text=text):
        self.assertEqual(look('x', text), text)
        self.assertEqual(look('x', text, True), text)
    for text in BAD:
      with self.subTest(text=text):
        for isReal in (False, True):
          with self.assertRaises(ValueError):
            look('x', text, isReal)
    for text, real in (('%d', '%.0f'), ('%5i m', '%5.0f m'),
                       ('%+05ld', '%+05.0f'), ('%.3u%%', '%.0f%%')):
      self.assertEqual(look('x', text), text)
      self.assertEqual(look('x', text, True), real)
    self.assertEqual(look('x', '%x'), '%x')
    with self.assertRaises(ValueError):
      look('x', '%x', True)

  def test_each_axis(self) -> None:
    """Refused by its function and by the name of the property."""
    axes = self._axes()
    if not axes:
      self.skipTest('no part with such an axis is here')
    for part, axis in axes:
      with self.subTest(part=part, axis=type(axis).__name__):
        for text in ('%.2f', '%.1f kg'):
          axis.setLabelFormat(text)
          self.assertEqual(axis.labelFormat(), text)
        for text in BAD:
          with self.assertRaises(ValueError):
            axis.setLabelFormat(text)
        with self.assertRaises(ValueError):
          axis.setProperty('labelFormat', '%s')
        self.assertEqual(axis.labelFormat(), '%.1f kg')
        axis.setLabelFormat('%d')

  def test_a_formatter(self) -> None:
    """The one of the 3D parts prints a number for a program too."""
    seen = 0
    for part in ('QtGraphs', 'QtDataVisualization'):
      if part not in Rituals.getInstalledParts():
        continue
      seen += 1
      module = __import__('cutienator.%s' % part, fromlist=['x'])
      for name in ('QValue3DAxisFormatter', 'QLogValue3DAxisFormatter'):
        one = getattr(module, name)()
        self.assertEqual(one.stringForValue(5.0, '%d m'), '5 m')
        with self.assertRaises(ValueError):
          one.stringForValue(5.0, '%d%s')
    if not seen:
      self.skipTest('neither is here')

  def _labels(self, chart: Any) -> list:
    """The texts a chart is drawn with."""
    from cutienator.QtWidgets import QGraphicsTextItem
    found, todo = [], [*chart.childItems()]
    while todo:
      item = todo.pop()
      todo.extend(item.childItems())
      if isinstance(item, QGraphicsTextItem):
        found.append(item.toPlainText())
    return found

  def test_drawn(self) -> None:
    """A chart prints whole numbers as before."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      self.skipTest('QtCharts is not here')
    from cutienator.QtCharts import (QChart, QChartView, QLineSeries,
                                     QValueAxis)
    axis, series, chart = QValueAxis(), QLineSeries(), QChart()
    series.append(0, 0)
    chart.addSeries(series)
    chart.addAxis(axis, Qt.AlignmentFlag.AlignLeft)
    axis.setRange(0, 100)
    axis.setLabelFormat('%d m')
    chart.setLocale(QLocale.c())
    view = QChartView(chart)
    view.resize(400, 400)
    view.show()
    self._spin()
    self.assertIn('100 m', self._labels(chart))


if __name__ == '__main__':
  unittest.main()
