"""
TestSettingsOfGraphs sets what the 3D graphs of QtGraphsWidgets and those of
QtDataVisualization can be told, reads it back, and hears of it. By hand:
Charon makes no graph, as each draws.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Tuple

from cutienator import QtDataVisualization, QtGraphs
from cutienator.QtCore import QLocale
from cutienator.QtGraphs import QtGraphs3D
from cutienator.QtGraphsWidgets import Q3DBarsWidgetItem
from cutienator.QtGraphsWidgets import Q3DScatterWidgetItem
from cutienator.QtGraphsWidgets import Q3DSurfaceWidgetItem
from cutienator.QtGui import QColor, QVector3D
from cutienator.QtQuickWidgets import QQuickWidget
from cutienator.QtWidgets import QApplication

from tests.kept_test import KeptTest

#  A setting, two values, and the function that gives it where that is not
#  the name alone.
BOTH = (
    ('orthoProjection', (True, False), 'isOrthoProjection'),
    ('aspectRatio', (1.5, 3.0), ''), ('polar', (True, False), 'isPolar'),
    ('radialLabelOffset', (.25, .75), ''),
    ('horizontalAspectRatio', (1.5, .5), ''),
    ('locale', (QLocale('da_DK'), QLocale('en_US')), ''),
    ('margin', (.25, .5), ''))
OF_ITEMS = (
    ('labelMargin', (.25, .5), ''), ('cameraZoomLevel', (150., 90.), ''),
    ('minCameraZoomLevel', (20., 30.), ''),
    ('maxCameraZoomLevel', (300., 400.), ''),
    ('cameraXRotation', (25., -30.), ''), ('cameraYRotation', (45., 5.), ''),
    ('minCameraXRotation', (-90., -100.), ''),
    ('maxCameraXRotation', (90., 100.), ''),
    ('minCameraYRotation', (-10., 0.), ''),
    ('maxCameraYRotation', (60., 80.), ''),
    ('wrapCameraXRotation', (False, True), ''),
    ('wrapCameraYRotation', (True, False), ''),
    ('zoomEnabled', (False, True), 'isZoomEnabled'),
    ('zoomAtTargetEnabled', (False, True), 'isZoomAtTargetEnabled'),
    ('rotationEnabled', (False, True), 'isRotationEnabled'),
    ('selectionEnabled', (False, True), 'isSelectionEnabled'),
    ('cameraPreset', (QtGraphs3D.CameraPreset.Front,
                      QtGraphs3D.CameraPreset.Left), ''),
    ('ambientLightStrength', (.5, .25), ''),
    ('lightStrength', (4., 5.), ''), ('shadowStrength', (30., 25.), ''),
    ('lightColor', (QColor(1, 2, 3), QColor(255, 255, 255)), ''),
    ('selectionMode', (
        QtGraphs3D.SelectionFlags(QtGraphs3D.SelectionFlag.NULL),
        QtGraphs3D.SelectionFlags(QtGraphs3D.SelectionFlag.Item)), ''))


class TestSettingsOfGraphs(KeptTest):
  """Both kinds, each setting set twice."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def setAll(self, one: Any, rows: Tuple) -> None:
    """Sets each to both of its values."""
    for name, values, ask in rows:
      self.assertKept(one, name, *values, ask=ask)

  def test_items_of_widgets(self) -> None:
    """Those a QQuickWidget shows."""
    for make in (Q3DBarsWidgetItem, Q3DScatterWidgetItem,
                 Q3DSurfaceWidgetItem):
      with self.subTest(make=make.__name__):
        widget, one = QQuickWidget(), make()
        one.setWidget(widget)
        self.assertIs(one.widget(), widget)
        self.setAll(one, BOTH)
        self.setAll(one, OF_ITEMS)
        #  Of these two Qt tells the item inside alone.
        self.assertKept(one, 'panEnabled', False, True, ask='isPanEnabled',
                        signal='none')
        self.assertKept(one, 'dragMode', QtGraphs3D.DragMode.Pan,
                        QtGraphs3D.DragMode.Rotate, signal='none')
        one.setCameraTargetPosition(QVector3D(.5, 0., -.5))
        self.assertEqual(
            one.cameraTargetPosition(), QVector3D(.5, 0., -.5))
        one.setCameraPosition(10., 20., 130.)
        self.assertEqual(
            (one.cameraXRotation(), one.cameraYRotation(),
             one.cameraZoomLevel()), (10., 20., 130.))
        theme = QtGraphs.QGraphsTheme()
        one.addTheme(theme)
        one.setActiveTheme(theme)
        self.assertIs(one.activeTheme(), theme)
        self.assertIn(theme, [*one.themes()])
        #  Nothing is measured.
        self.assertEqual(one.currentFps(), -1)
        self.assertEqual(one.selectedLabelIndex(), -1)
        self.assertEqual(one.selectedCustomItemIndex(), -1)
        self.assertIsNone(one.selectedCustomItem())
        self.assertIsNone(one.selectedAxis())
        self.assertEqual(
            one.selectedElement(), QtGraphs3D.ElementType.NULL)
        item = QtGraphs.QCustom3DItem()
        self.assertEqual(one.addCustomItem(item), 0)
        self.assertEqual(one.addCustomItem(QtGraphs.QCustom3DLabel()), 1)
        self.assertEqual(len(one.customItems()), 2)
        self.assertIs(one.customItems()[0], item)
        one.releaseCustomItem(item)
        self.assertEqual(len(one.customItems()), 1)
        one.addCustomItem(item)
        one.removeCustomItems()
        self.assertEqual(len(one.customItems()), 0)
        one.clearSelection()
        for name in ('', 'Tap', 'Drag', 'Wheel', 'Pinch'):
          getattr(one, 'unsetDefault%sHandler' % (name or 'Input'))()
        one.setDefaultInputHandler()

  def test_windows(self) -> None:
    """Those of QtDataVisualization."""
    kind = QtDataVisualization.QAbstract3DGraph
    for make in (QtDataVisualization.Q3DBars, QtDataVisualization.Q3DScatter,
                 QtDataVisualization.Q3DSurface):
      with self.subTest(make=make.__name__):
        one = make()
        if not one.hasContext():
          self.skipTest('there is no OpenGL here')
        self.setAll(one, BOTH)
        self.setAll(one, (
            ('reflection', (True, False), 'isReflection'),
            ('reflectivity', (.25, .75), ''),
            ('selectionMode', (
                kind.SelectionFlags(kind.SelectionFlag.SelectionNone),
                kind.SelectionFlags(kind.SelectionFlag.SelectionItem)), '')))
        theme = QtDataVisualization.Q3DTheme()
        one.addTheme(theme)
        one.setActiveTheme(theme)
        self.assertIs(one.activeTheme(), theme)
        self.assertIn(theme, [*one.themes()])
        handler = QtDataVisualization.QTouch3DInputHandler()
        one.addInputHandler(handler)
        one.setActiveInputHandler(handler)
        self.assertIs(one.activeInputHandler(), handler)
        one.setActiveInputHandler(None)
        self.assertIsNone(one.activeInputHandler())
        self.assertEqual(one.selectedLabelIndex(), -1)
        self.assertIsNone(one.selectedAxis())
        self.assertIsNone(one.selectedCustomItem())
        item = QtDataVisualization.QCustom3DLabel()
        self.assertEqual(one.addCustomItem(item), 0)
        self.assertEqual(len(one.customItems()), 1)
        one.removeCustomItems()
        self.assertEqual(len(one.customItems()), 0)
        one.clearSelection()
