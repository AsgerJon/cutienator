"""
Ledger P246: calls that ended the program each by itself, found by the walks
of P244 and P245 on their way.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any, List
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QModelIndex, Qt  # NOQA
from cutienator.QtGui import QAction, QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QColumnView  # NOQA
from cutienator.QtWidgets import QLCDNumber, QMenu, QWidget  # NOQA
from cutienator.occult import Rituals  # NOQA


class TestCallsThatEndedIt(TestCase):
  """What each says now, or does."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def _part(self, name: str) -> Any:
    """A part of Qt; the test is over where it is not here."""
    if name not in Rituals.getInstalledParts():
      self.skipTest('%s is not here' % name)
    return __import__('cutienator.%s' % name, fromlist=['x'])

  def test_widgets(self) -> None:
    """A number with no digits, a column with no model, a window with no
    flags, and something else for a menu."""
    with self.assertRaises(ValueError):
      QLCDNumber(0)
    self.assertEqual(QLCDNumber(3).digitCount(), 3)
    view = QColumnView()
    with self.assertRaises(RuntimeError):
      view.createColumn(QModelIndex())
    view.setPreviewColumnVisible(False)
    self.assertFalse(view.isPreviewColumnVisible())
    self.assertIsNone(view.model())
    view.setModel(QStandardItemModel(2, 1))
    self.assertFalse(view.isPreviewColumnVisible())
    self.assertIsNotNone(view.createColumn(QModelIndex()))
    widget = QWidget()
    widget.overrideWindowFlags(Qt.WindowType.Widget)
    widget.show()
    self.assertTrue(widget.isWindow() and widget.isVisible())
    action, menu = QAction('a'), QMenu('m')
    for wrong in (QModelIndex(), QWidget(), 'text'):  # type: Any
      with self.assertRaises(TypeError):
        action.setMenu(wrong)
    action.setMenu(menu)
    self.assertIs(action.menu(), menu)
    action.setMenu(None)
    self.assertIsNone(action.menu())

  def test_an_engine_with_no_interceptor(self) -> None:
    """There is none, and that is said."""
    self.assertIsNone(self._part('QtQml').QQmlEngine().urlInterceptor())

  def test_a_chart_of_no_kind(self) -> None:
    """Neither cartesian nor polar."""
    chart = self._part('QtCharts').QChart
    with self.assertRaises(ValueError):
      chart(chart.ChartType.ChartTypeUndefined, None,
            Qt.WindowType.Widget)

  def test_no_samples(self) -> None:
    """An audio engine of 0 samples a second."""
    engine = self._part('QtSpatialAudio').QAudioEngine
    for rate in (0, -1):
      with self.assertRaises(ValueError):
        engine(rate)

  def test_formatters_with_no_axis(self) -> None:
    """Of both parts that have them."""
    for name in ('QtGraphs', 'QtDataVisualization'):
      with self.subTest(name):
        package = self._part(name)
        for kind in (package.QValue3DAxisFormatter,
                     package.QLogValue3DAxisFormatter):
          with self.assertRaises(RuntimeError):
            kind().recalculate()
        log = package.QLogValue3DAxisFormatter()
        with self.assertRaises(TypeError):
          log.populateCopy(package.QValue3DAxisFormatter())
        log.populateCopy(package.QLogValue3DAxisFormatter())

  def test_what_its_own_parts_call(self) -> None:
    """Functions of QtGraphs that ask who calls them."""
    package = self._part('QtGraphs')
    theme, mapper = package.QGraphsTheme(), package.QPieModelMapper()
    calls = [
        theme.handleBaseColorUpdate, theme.handleBaseGradientUpdate,
        mapper.onSliceLabelChanged,
        mapper.onSliceValueChanged]  # type: List[Any]
    for call in calls:
      with self.assertRaises(RuntimeError):
        call()

  def test_a_light_for_a_camera(self) -> None:
    """Qt read any object of a scene as a camera."""
    package = self._part('QtDataVisualization')
    camera = package.Q3DCamera()
    camera.copyValuesFrom(package.Q3DCamera())
    with self.assertRaises(TypeError):
      camera.copyValuesFrom(package.Q3DLight())

  def test_no_link_of_a_document(self) -> None:
    """All a model says of no row at all."""
    model = self._part('QtPdf').QPdfLinkModel()
    self.assertEqual(len(model.itemData(QModelIndex())), 0)

  def test_a_graph_in_no_widget(self) -> None:
    """An axis before 'setWidget'."""
    package = self._part('QtGraphsWidgets')
    axis = self._part('QtGraphs').QValue3DAxis()
    with self.assertRaises(RuntimeError):
      package.Q3DBarsWidgetItem().setValueAxis(axis)
    with self.assertRaises(RuntimeError):
      package.Q3DScatterWidgetItem().setAxisX(None)
