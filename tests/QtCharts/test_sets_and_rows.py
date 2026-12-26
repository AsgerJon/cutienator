"""
TestSetsAndRows adds sets to the series of a chart and takes them away, and
hears of each; reads candles out of a table by a class of a program; and
sets how one point of a line looks. By hand: Charon had no words for a list
of objects that a signal brings, nor for a class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QHash, QList, QPointF, QStringList, Qt
from cutienator.QtCore import QVariant
from cutienator.QtGui import QColor, QLinearGradient, QStandardItem
from cutienator.QtGui import QStandardItemModel
from cutienator.QtWidgets import QApplication

from tests.heard_test import HeardTest


class TestSetsAndRows(HeardTest):
  """Bars, boxes, candles, slices, axes of words and marks."""

  @classmethod
  def setUpClass(cls) -> None:
    """A chart needs an application."""
    super().setUpClass()
    if 'QtCharts' not in Rituals.getInstalledParts():
      raise SkipTest('QtCharts is not installed here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_sets(self) -> None:
    """Sets come one by one and together, and go."""
    from cutienator.QtCharts import QBarSeries, QBarSet, QBoxPlotSeries
    from cutienator.QtCharts import QBoxSet, QCandlestickSeries
    from cutienator.QtCharts import QCandlestickSet, QPieSeries, QPieSlice
    for make, part, added, removed in (
        (QBarSeries, QBarSet, 'barsetsAdded', 'barsetsRemoved'),
        (QBoxPlotSeries, QBoxSet, 'boxsetsAdded', 'boxsetsRemoved'),
        (QCandlestickSeries, QCandlestickSet, 'candlestickSetsAdded',
         'candlestickSetsRemoved'),
        (QPieSeries, QPieSlice, 'added', 'removed')):
      with self.subTest(make=make.__name__):
        one, told = make(), []  # type: Any, List[Any]
        if part is QCandlestickSet:
          sets = [part(float(at)) for at in range(4)]
        elif part is QPieSlice:
          sets = [part(each, 1.) for each in 'abcd']
        else:
          sets = [part(each) for each in 'abcd']
        for name in (added, removed):
          getattr(one, name).connect(
              lambda given, name=name: told.append((name, [*given])))
        self.assertTrue(one.append(QList[part](sets[:2])))
        self.assertTrue(one.append(sets[2]))
        self.assertTrue(one.insert(0, sets[3]))
        self.assertTrue(one.take(sets[0]))
        self.assertEqual(told, [
            (added, sets[:2]), (added, [sets[2]]), (added, [sets[3]]),
            (removed, [sets[0]])])
        del told[:]
        given = QList[part]([sets[2], sets[1]])
        for name in (added, removed):
          getattr(one, name).emit(given)
        self.assertEqual(told, [
            (name, [sets[2], sets[1]]) for name in (added, removed)])

  def test_candles_of_a_table(self) -> None:
    """A program's class says how a table lies, and Qt reads it so."""
    from cutienator.QtCharts import QCandlestickModelMapper
    from cutienator.QtCharts import QCandlestickSeries

    class Own(QCandlestickModelMapper):
      """Has a candle in each row of the table, or in each column."""

      way = Qt.Orientation.Horizontal

      def orientation(self) -> Qt.Orientation:
        """How it lies."""
        return self.way

    rows = ((1., 10., 40., 5., 20.), (2., 20., 50., 15., 30.))
    names = ('timestamp', 'open', 'high', 'low', 'close')
    for way in (Qt.Orientation.Horizontal, Qt.Orientation.Vertical):
      with self.subTest(way=way):
        lies = way == Qt.Orientation.Horizontal
        table = QStandardItemModel(*((2, 5) if lies else (5, 2)))
        for at, row in enumerate(rows):
          for part, value in enumerate(row):
            item = QStandardItem()
            item.setData(QVariant(value), Qt.ItemDataRole.DisplayRole)
            table.setItem(*((at, part) if lies else (part, at)), item)
        one, series = Own(), QCandlestickSeries()
        one.way = way
        self.assertEqual(one.orientation(), way)
        for part, name in enumerate(names):
          getattr(one, 'set' + name.title())(part)
          self.assertEqual(getattr(one, name)(), part)
        one.setFirstSetSection(0)
        one.setLastSetSection(1)
        one.setModel(table)
        one.setSeries(series)
        self.assertEqual(
            [tuple(getattr(each, name)() for name in names)
             for each in series.sets()], [*rows])

  def test_words_of_axes(self) -> None:
    """Words of an axis, each with where it begins."""
    from cutienator.QtCharts import QBarCategoryAxis, QCategoryAxis
    from cutienator.QtCharts import QColorAxis
    one = QCategoryAxis()
    one.setStartValue(1.)
    for word, end in (('low', 5.), ('middle', 9.), ('high', 20.)):
      one.append(word, end)
    self.assertEqual([one.startValue(each) for each in (
        '', 'low', 'middle', 'high')], [1., 1., 5., 9.])
    #  What follows one that goes begins where that began.
    one.remove('middle')
    self.assertEqual([*one.categoriesLabels()], ['low', 'high'])
    self.assertEqual(one.startValue('high'), 5.)
    one.remove('none')
    self.assertEqual([*one.categoriesLabels()], ['low', 'high'])
    one = QBarCategoryAxis()
    one.append(QStringList(['a', 'b', 'c']))
    told = self.listen(one.countChanged)
    one.remove('c')
    one.remove('none')
    self.assertEqual([*one.categories()], ['a', 'b'])
    self.assertEqual((one.max(), told), ('b', [()]))
    red, axis = QLinearGradient(0., 0., 1., 2.), QColorAxis()
    red.setColorAt(.5, QColor(255, 0, 0))
    self.assertKept(axis, 'gradient', red)
    self.assertHeard(axis, 'gradientChanged', red)

  def test_points(self) -> None:
    """One point of a line is moved, and looks other than the rest."""
    from cutienator.QtCharts import QLineSeries, QXYSeries
    one, kinds = QLineSeries(), QXYSeries.PointConfiguration
    for at in range(3):
      one.append(float(at), float(at))
    moved = self.listen(one.pointReplaced)
    one.replace(1, 5., 7.)
    self.assertEqual([one.at(at) for at in range(3)],
                     [QPointF(0., 0.), QPointF(5., 7.), QPointF(2., 2.)])
    self.assertEqual(moved, [(1,)])
    told = self.listen(one.pointsConfigurationChanged)
    looks = QHash[kinds, QVariant]({
        kinds.Size: QVariant(9.), kinds.Visibility: QVariant(False)})
    one.setPointConfiguration(1, looks)
    one.setPointConfiguration(1, looks)
    self.assertEqual(len(told), 1)
    found = one.pointConfiguration(1)
    self.assertEqual({*found}, {kinds.Size, kinds.Visibility})
    self.assertEqual(found[kinds.Size].toDouble()[0], 9.)
    self.assertFalse(found[kinds.Visibility].toBool())
    self.assertEqual(len(one.pointConfiguration(0)), 0)

  def test_marks(self) -> None:
    """A mark of a legend tells of each change by a signal of its own."""
    from cutienator.QtCharts import QChart, QLineSeries
    chart, line = QChart(), QLineSeries()
    chart.addSeries(line)
    mark = chart.legend().markers()[0]
    names = ('label', 'labelBrush', 'font', 'pen', 'brush', 'visible',
             'shape')
    told = []  # type: List[str]
    for name in names:
      getattr(mark, name + 'Changed').connect(
          lambda name=name: told.append(name))
    for name in names:
      getattr(mark, name + 'Changed').emit()
    self.assertEqual(told, [*names])
    del told[:]
    line.setName('new')
    line.setColor(QColor(1, 2, 3))
    self.assertIn('label', told)
    self.assertIn('brush', told)
