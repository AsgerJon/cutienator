"""
TestMarkers looks at the marks in the legend of a chart, one of each kind of
series. By hand: a chart alone makes them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCharts import QAreaLegendMarker, QAreaSeries
from cutienator.QtCharts import QBarLegendMarker, QBarSeries, QBarSet
from cutienator.QtCharts import QBoxPlotLegendMarker, QBoxPlotSeries, QBoxSet
from cutienator.QtCharts import QCandlestickLegendMarker, QCandlestickSeries
from cutienator.QtCharts import QCandlestickSet, QChart, QChartView
from cutienator.QtCharts import QLegend
from cutienator.QtCharts import QLegendMarker, QLineSeries, QPieLegendMarker
from cutienator.QtCharts import QPieSeries, QXYLegendMarker
from cutienator.QtGui import QBrush, QColor, QFont, QPen
from cutienator.QtWidgets import QApplication

from tests.kept_test import KeptTest

KIND = QLegendMarker.LegendMarkerType


class TestMarkers(KeptTest):
  """QLegendMarker and the six built on it."""

  @classmethod
  def setUpClass(cls) -> None:
    """A chart needs an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def series(self) -> List[Any]:
    """Gives one series of each kind, with the class of its mark, and what
    that is said to be."""
    line, below, pie = QLineSeries(), QLineSeries(), QPieSeries()
    for at in range(3):
      line.append(at, at + 1)
      below.append(at, 0)
    pie.append('a piece', 3)
    bars, first = QBarSeries(), QBarSet('of bars')
    first.append(4)
    bars.append(first)
    boxes, box = QBoxPlotSeries(), QBoxSet('box')
    for value in (1, 2, 3, 4, 5):
      box.append(value)
    boxes.append(box)
    candles = QCandlestickSeries()
    candles.append(QCandlestickSet(1, 4, 0, 3, 0))
    self.held = [below, first, box]
    return [
        (line, QXYLegendMarker, KIND.LegendMarkerTypeXY),
        (QAreaSeries(QLineSeries(), below), QAreaLegendMarker,
         KIND.LegendMarkerTypeArea),
        (pie, QPieLegendMarker, KIND.LegendMarkerTypePie),
        (bars, QBarLegendMarker, KIND.LegendMarkerTypeBar),
        (boxes, QBoxPlotLegendMarker, KIND.LegendMarkerTypeBoxPlot),
        (candles, QCandlestickLegendMarker,
         KIND.LegendMarkerTypeCandlestick)]

  def test_each_kind(self) -> None:
    """What it stands for, and how it looks."""
    for one, make, kind in self.series():
      with self.subTest(make=make.__name__):
        one.setName('hay')
        chart = QChart()
        chart.addSeries(one)
        marks = [*chart.legend().markers()]
        self.assertEqual(len(marks), 1)
        mark = marks[0]
        self.assertIs(type(mark), make)
        self.assertEqual(mark.type(), kind)
        self.assertEqual(QLegendMarker.type(mark), kind)
        self.assertIs(mark.series(), one)
        self.assertIs(QLegendMarker.series(mark), one)
        self.assertEqual(mark.metaObject().className(), make.__name__)
        if make is QPieLegendMarker:
          self.assertIs(mark.slice(), one.slices()[0])
          self.assertEqual(mark.label(), 'a piece')
        elif make is QBarLegendMarker:
          self.assertIs(mark.barset(), self.held[1])
          self.assertEqual(mark.label(), 'of bars')
        else:
          self.assertEqual(mark.label(), 'hay')
        font = QFont(mark.font())
        font.setPointSize(font.pointSize() + 4)
        #  Of these Qt tells only where the series has another one.
        for name, value in (
            ('label', 'other'), ('labelBrush', QBrush(QColor(1, 2, 3))),
            ('font', font), ('pen', QPen(QColor(4, 5, 6))),
            ('brush', QBrush(QColor(7, 8, 9)))):
          self.assertKept(mark, name, value, signal='none')
        view = QChartView(chart)
        view.show()
        self.assertKept(mark, 'visible', False, True, ask='isVisible',
                        signal='none')
        self.assertKept(
            mark, 'shape', QLegend.MarkerShape.MarkerShapeCircle,
            QLegend.MarkerShape.MarkerShapeRectangle)

  def test_told(self) -> None:
    """A mark tells that it is pressed, and that the mouse is over it."""
    chart, line = QChart(), QLineSeries()
    chart.addSeries(line)
    mark, heard = chart.legend().markers()[0], []
    mark.clicked.connect(lambda: heard.append('clicked'))
    mark.hovered.connect(heard.append)
    mark.labelChanged.connect(lambda: heard.append('label'))
    mark.clicked.emit()
    mark.hovered.emit(True)
    mark.hovered.emit(False)
    self.assertEqual(heard, ['clicked', True, False])
    line.setName('new')
    self.assertEqual(mark.label(), 'new')
    self.assertEqual(heard[3:], ['label'])

  def test_made_by_a_program(self) -> None:
    """One for a legend, as Qt's own classes of series make it."""
    chart = QChart()
    for one, make, kind in self.series():
      with self.subTest(make=make.__name__):
        chart.addSeries(one)
        inner = {QPieLegendMarker: lambda: (one.slices()[0],),
                 QBarLegendMarker: lambda: (self.held[1],)}.get(
                     make, lambda: ())()
        mark = make(one, *inner, chart.legend(), chart)
        self.assertEqual(mark.type(), kind)
        self.assertIs(mark.series(), one)
        self.assertIs(mark.parent(), chart)
