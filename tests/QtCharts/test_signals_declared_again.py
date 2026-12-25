"""
TestSignalsDeclaredAgain connects to signals a class declares although one it
is built on has them. By hand, on what Charon found on 2026-12-25 (the
ledger's P316).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals


class TestSignalsDeclaredAgain(BaseTest):
  """In Qt 6 QScatterSeries declares two signals of QXYSeries again."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application, where QtCharts is installed."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      raise SkipTest('QtCharts is not installed here')
    from cutienator.QtWidgets import QApplication
    cls.app = QApplication.instance() or QApplication([])

  def test_scatter_series(self) -> None:
    """The function hears of what is emitted, and of what Qt emits as the
    color and the size are set, each once."""
    from cutienator.QtCharts import QScatterSeries
    from cutienator.QtGui import QColor
    series, got = QScatterSeries(), []
    series.colorChanged.connect(got.append)
    series.markerSizeChanged.connect(got.append)
    series.colorChanged.emit(QColor(1, 2, 3))
    series.markerSizeChanged.emit(1.5)
    self.assertEqual(got, [QColor(1, 2, 3), 1.5])
    series.setColor(QColor(9, 8, 7))
    series.setMarkerSize(7.5)
    self.assertEqual(got[2:], [QColor(9, 8, 7), 7.5])
    series.colorChanged.disconnect(got.append)
    series.setColor(QColor(4, 5, 6))
    self.assertEqual(len(got), 4)

  def test_line_series(self) -> None:
    """One that declares none again goes by those of QXYSeries."""
    from cutienator.QtCharts import QLineSeries
    from cutienator.QtGui import QColor
    series, got = QLineSeries(), []
    series.colorChanged.connect(got.append)
    series.setColor(QColor(9, 8, 7))
    self.assertEqual(got, [QColor(9, 8, 7)])
