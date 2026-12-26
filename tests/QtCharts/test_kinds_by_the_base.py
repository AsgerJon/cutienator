"""
TestKindsByTheBase asks axes, series and mappers of what kind they are by
the class all of them are built on, which leaves the answer open. By hand:
Charon has no object of a class that is all abstract.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import sys
from typing import Any, Dict, List

from cutienator.occult import Rituals
from cutienator.QtCore import Qt
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest

#  By package: each class of an axis with its kind, and each of a series.
#  The names of the kinds are those of Qt's headers.
AXES = {
    'QtCharts': {
        'QValueAxis': 'Value', 'QBarCategoryAxis': 'BarCategory',
        'QCategoryAxis': 'Category', 'QDateTimeAxis': 'DateTime',
        'QLogValueAxis': 'LogValue', 'QColorAxis': 'Color'},
    'QtGraphs': {
        'QValueAxis': 'Value', 'QBarCategoryAxis': 'BarCategory',
        'QDateTimeAxis': 'DateTime', 'QLogValueAxis': 'LogValue'},
}  # type: Dict[str, Dict[str, str]]
SERIES = {
    'QtCharts': {
        'QLineSeries': 'Line', 'QAreaSeries': 'Area', 'QBarSeries': 'Bar',
        'QStackedBarSeries': 'StackedBar',
        'QPercentBarSeries': 'PercentBar', 'QPieSeries': 'Pie',
        'QScatterSeries': 'Scatter', 'QSplineSeries': 'Spline',
        'QHorizontalBarSeries': 'HorizontalBar',
        'QHorizontalStackedBarSeries': 'HorizontalStackedBar',
        'QHorizontalPercentBarSeries': 'HorizontalPercentBar',
        'QBoxPlotSeries': 'BoxPlot', 'QCandlestickSeries': 'Candlestick'},
    'QtGraphs': {
        'QLineSeries': 'Line', 'QAreaSeries': 'Area', 'QBarSeries': 'Bar',
        'QPieSeries': 'Pie', 'QScatterSeries': 'Scatter',
        'QSplineSeries': 'Spline', 'QCustomSeries': 'Custom'}}


class TestKindsByTheBase(CharonTest):
  """QAbstractAxis and QAbstractSeries of QtCharts and of QtGraphs, and
  QCandlestickModelMapper."""

  @classmethod
  def setUpClass(cls) -> None:
    """Charts need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def assertKinds(self, table: Dict[str, Dict[str, str]], base: str,
                  known: str) -> None:
    """
    Asserts that each class of a table answers with the kind it stands for.

    Parameters
    ----------

    table : Dict[str, Dict[str, str]]
      The classes and their kinds, by package.

    base : str
      The class all of them are built on.

    known : str
      The enumerating class of the kinds, inside of 'base'. Its name stands
      before that of each member in QtCharts, and not in QtGraphs.
    """
    for part, kinds in table.items():
      if part not in Rituals.getInstalledParts():
        continue
      package = importlib.import_module('cutienator.' + part)
      above, found = getattr(package, base), []  # type: Any, List[Any]
      before = known if part == 'QtCharts' else ''
      for name, kind in kinds.items():
        with self.subTest(part=part, name=name):
          wanted = getattr(getattr(above, known), before + kind)
          one = getattr(package, name)()
          self.takeForQts(one)
          self.assertIs(above.type(one), wanted)
          self.assertIs(one.type(), wanted)
          found.append(wanted)
      #  No two of them are the same.
      self.assertEqual(len({each.value for each in found}), len(kinds))

  def test_axes(self) -> None:
    """The kind of each axis."""
    self.assertKinds(AXES, 'QAbstractAxis', 'AxisType')

  def test_series(self) -> None:
    """The kind of each series."""
    self.assertKinds(SERIES, 'QAbstractSeries', 'SeriesType')

  def test_mappers(self) -> None:
    """One reads the rows of a model, the other its columns."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      self.skipTest('QtCharts is not installed here')
    from cutienator.QtCharts import QCandlestickModelMapper
    from cutienator.QtCharts import QHCandlestickModelMapper
    from cutienator.QtCharts import QVCandlestickModelMapper
    for kind, wanted in (
        (QHCandlestickModelMapper, Qt.Orientation.Horizontal),
        (QVCandlestickModelMapper, Qt.Orientation.Vertical)):
      with self.subTest(kind=kind.__name__):
        one = kind()
        self.takeForQts(one)
        self.assertEqual(
            QCandlestickModelMapper.orientation(one), wanted)
        self.assertEqual(one.orientation(), wanted)
