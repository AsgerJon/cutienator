"""
TestLegendAndSeries sets what the legend of a chart and the series of a 3D
graph can be told, reads it back, and hears of it. By hand: a legend belongs
to a chart, and Charon makes none without.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator import QtDataVisualization, QtGraphs
from cutienator.QtCharts import QChart, QLegend, QPieSeries
from cutienator.QtCore import Qt
from cutienator.QtGui import QBrush, QColor, QFont, QLinearGradient, QPen
from cutienator.QtGui import QQuaternion, QVector3D
from cutienator.QtWidgets import QApplication

from tests.kept_test import KeptTest

ONE, TWO = QColor(1, 2, 3), QColor(200, 100, 50)


class TestLegendAndSeries(KeptTest):
  """QLegend, and QAbstract3DSeries of both parts."""

  @classmethod
  def setUpClass(cls) -> None:
    """Charts need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_legend(self) -> None:
    """Its looks, its place, and its markers."""
    chart, series = QChart(), QPieSeries()
    series.append('one', 1.)
    series.append('two', 2.)
    chart.addSeries(series)
    one = chart.legend()
    self.assertEqual([each.label() for each in one.markers()], [
        'one', 'two'])
    self.assertEqual(len(one.markers(series)), 2)
    font = QFont(one.font())
    font.setPointSize(font.pointSize() + 4)
    for name, values, ask in (
        ('color', (ONE, TWO), ''), ('borderColor', (ONE, TWO), ''),
        ('labelColor', (ONE, TWO), ''), ('font', (font,), ''),
        ('backgroundVisible', (True, False), 'isBackgroundVisible'),
        ('reverseMarkers', (True, False), ''),
        ('showToolTips', (True, False), ''),
        ('interactive', (True, False), 'isInteractive'),
        ('markerShape', (QLegend.MarkerShape.MarkerShapeCircle,
                         QLegend.MarkerShape.MarkerShapeRectangle), '')):
      self.assertKept(one, name, *values, ask=ask)
    for name, value in (('brush', QBrush(ONE)), ('pen', QPen(TWO, 3.)),
                        ('labelBrush', QBrush(TWO))):
      self.assertKept(one, name, value)
    one.setAlignment(Qt.AlignmentFlag.AlignRight)
    self.assertEqual(one.alignment(), Qt.AlignmentFlag.AlignRight)
    told = []
    one.attachedToChartChanged.connect(told.append)
    self.assertTrue(one.isAttachedToChart())
    one.detachFromChart()
    self.assertFalse(one.isAttachedToChart())
    one.attachToChart()
    self.assertTrue(one.isAttachedToChart())
    self.assertEqual(told, [False, True])

  def series(self, one: Any, styles: List[Any], meshes: List[Any]) -> None:
    """Sets all a series has."""
    gradients = []
    for color in (ONE, TWO):
      gradients.append(QLinearGradient(0., 0., 1., 100.))
      gradients[-1].setColorAt(0., color)
      gradients[-1].setColorAt(1., QColor(255, 255, 255))
    for name, values, ask in (
        ('itemLabelFormat', ('@xLabel', '@seriesName'), ''),
        ('visible', (False, True), 'isVisible'),
        ('mesh', meshes, ''),
        ('meshSmooth', (True, False), 'isMeshSmooth'),
        ('meshRotation', (QQuaternion(0., 1., 0., 0.),), ''),
        ('userDefinedMesh', ('a.obj', ''), ''),
        ('colorStyle', styles, ''),
        ('baseColor', (ONE, TWO), ''),
        ('singleHighlightColor', (ONE, TWO), ''),
        ('multiHighlightColor', (ONE, TWO), ''),
        ('baseGradient', gradients, ''),
        ('singleHighlightGradient', gradients, ''),
        ('multiHighlightGradient', gradients, ''),
        ('name', ('hay', 'stack'), ''),
        ('itemLabelVisible', (False, True), 'isItemLabelVisible')):
      signal = 'visibilityChanged' if name == 'visible' else (
          'itemLabelVisibilityChanged' if name == 'itemLabelVisible' else '')
      self.assertKept(one, name, *values, ask=ask, signal=signal)
    one.setMeshAxisAndAngle(QVector3D(0., 1., 0.), 90.)
    self.assertEqual(one.meshRotation(), QQuaternion.fromAxisAndAngle(
        QVector3D(0., 1., 0.), 90.))
    self.assertEqual(one.itemLabel(), '')

  def test_series(self) -> None:
    """Of bars, of points and of a surface, of both parts."""
    new, old = QtGraphs.QGraphsTheme, QtDataVisualization.Q3DTheme
    mesh = QtGraphs.QAbstract3DSeries.Mesh
    other = QtDataVisualization.QAbstract3DSeries
    for part, styles, meshes in (
        (QtGraphs, [new.ColorStyle.ObjectGradient, new.ColorStyle.Uniform],
         [mesh.Cube, mesh.Sphere]),
        (QtDataVisualization, [
            old.ColorStyle.ColorStyleObjectGradient,
            old.ColorStyle.ColorStyleUniform], [
                other.Mesh.MeshCube, other.Mesh.MeshSphere])):
      for name in ('QBar3DSeries', 'QScatter3DSeries', 'QSurface3DSeries'):
        with self.subTest(part=part.__name__, name=name):
          self.series(getattr(part, name)(), styles, meshes)
