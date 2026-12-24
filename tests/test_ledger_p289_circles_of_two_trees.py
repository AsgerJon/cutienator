"""
TestCirclesOfTwoTrees tests that nothing of a QGraphicsScene stands above
itself: neither by its items and its QObjects together, nor by its layouts.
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

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QObject  # NOQA
from cutienator.QtCore import Qt  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsItem  # NOQA
from cutienator.QtWidgets import QGraphicsAnchorLayout  # NOQA
from cutienator.QtWidgets import QGraphicsGridLayout  # NOQA
from cutienator.QtWidgets import QGraphicsItemGroup  # NOQA
from cutienator.QtWidgets import QGraphicsLinearLayout  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QGraphicsTextItem, QGraphicsView  # NOQA
from cutienator.QtWidgets import QGraphicsWidget  # NOQA


class TestCirclesOfTwoTrees(BaseTest):
  """The ledger's P289."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _goes(one: Any) -> None:
    """Qt removes it."""
    one.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def test_an_item_inside_as_the_parent(self) -> None:
    """Of the object it is inside of, straight or further down."""
    outer, inner = QGraphicsWidget(), QGraphicsTextItem('inside')
    between, plain = QGraphicsRectItem(), QObject()
    between.setParentItem(outer)
    inner.setParentItem(between)
    with self.assertRaises(ValueError):
      outer.setParent(inner)
    plain.setParent(inner)
    with self.assertRaises(ValueError):
      outer.setParent(plain)
    self._goes(outer)
    self.assertTrue(inner.uglySide.isGone())
    self.assertTrue(plain.uglySide.isGone())

  def test_an_object_inside_as_the_parent_item(self) -> None:
    """The other way round."""
    outer, inner = QGraphicsWidget(), QGraphicsTextItem('inside')
    inner.setParent(outer)
    with self.assertRaises(ValueError):
      outer.setParentItem(inner)
    plain, group = QObject(outer), QGraphicsItemGroup()
    other = QGraphicsWidget()
    other.setParent(plain)
    group.setParentItem(other)
    for call in (lambda: outer.setParentItem(group),
                 lambda: outer.setParentItem(other),
                 lambda: outer.setGroup(group)):
      with self.assertRaises(ValueError):
        call()
    self._goes(outer)
    self.assertTrue(inner.uglySide.isGone())

  def test_what_is_no_circle(self) -> None:
    """One parent in both trees, or one in each, is as ever."""
    scene, view = QGraphicsScene(), QGraphicsView()
    view.setScene(scene)
    outer, inner = QGraphicsWidget(), QGraphicsWidget()
    scene.addItem(outer)
    inner.setParent(outer)
    inner.setParentItem(outer)
    self.assertIs(inner.parent(), outer)
    self.assertIs(inner.parentItem(), outer)
    third = QGraphicsWidget(outer)
    third.setParent(inner)
    self.assertIs(third.parentItem(), outer)
    outer.setParent(scene)
    self.assertIsInstance(outer, QGraphicsItem)
    self._goes(outer)
    for each in (inner, third):
      self.assertTrue(each.uglySide.isGone())

  def test_layouts(self) -> None:
    """Nothing lies in itself, or in what lies in it."""
    widget, layout = QGraphicsWidget(), QGraphicsLinearLayout()
    inside, far = QGraphicsLinearLayout(), QGraphicsWidget()
    widget.setLayout(layout)
    layout.addItem(inside)
    inside.addItem(far)
    for one, parent in ((widget, layout), (widget, inside),
                        (layout, inside), (layout, layout)):
      with self.assertRaises(ValueError):
        one.setParentLayoutItem(parent)
    for call in (lambda: layout.addItem(widget),
                 lambda: layout.addItem(layout),
                 lambda: layout.insertItem(0, widget),
                 lambda: inside.addItem(layout),
                 lambda: inside.addItem(widget),
                 lambda: far.setLayout(layout),
                 lambda: far.setLayout(inside)):
      with self.assertRaises(ValueError):
        call()
    self.assertIs(far.parentLayoutItem(), inside)
    self.assertEqual((layout.count(), inside.count()), (1, 1))
    self._goes(widget)
    self.assertTrue(far.uglySide.isGone())

  def test_layouts_of_places_and_anchors(self) -> None:
    """The same for the two others, where an edge may be the layout's."""
    left = Qt.AnchorPoint.AnchorLeft
    corner = Qt.Corner.TopLeftCorner
    widget, grid = QGraphicsWidget(), QGraphicsGridLayout()
    anchors, one = QGraphicsAnchorLayout(), QGraphicsWidget()
    widget.setLayout(grid)
    grid.addItem(anchors, 0, 0)
    self.assertIsNotNone(anchors.addAnchor(one, left, anchors, left))
    anchors.addCornerAnchors(anchors, corner, one, corner)
    for call in (lambda: grid.addItem(widget, 0, 1),
                 lambda: grid.addItem(widget, 0, 1, 1, 1),
                 lambda: anchors.addAnchor(widget, left, anchors, left),
                 lambda: anchors.addCornerAnchors(
                     anchors, corner, grid, corner),
                 lambda: anchors.addAnchors(one, widget)):
      with self.assertRaises(ValueError):
        call()
    self.assertEqual((grid.count(), anchors.count()), (1, 1))
    self._goes(widget)
    self.assertTrue(one.uglySide.isGone())

  def test_a_layout_of_what_lies_in_it(self) -> None:
    """Before that layout has a widget."""
    widget, layout = QGraphicsWidget(), QGraphicsLinearLayout()
    layout.addItem(widget)
    with self.assertRaises(ValueError):
      widget.setLayout(layout)
    self.assertIsNone(widget.layout())
    self.assertIs(widget.parentLayoutItem(), layout)

  def test_what_one_has_without_being_its_parent(self) -> None:
    """The inner part of a session, and the device of a source of sound."""
    if 'QtMultimedia' not in Rituals.getInstalledParts():
      self.skipTest('QtMultimedia is not here')
    from cutienator.QtMultimedia import QAudioSink, QAudioSource
    from cutienator.QtMultimedia import QMediaCaptureSession
    kept = [(one, one.platformSession()) for one in (
        QMediaCaptureSession(),)]
    for kind in (QAudioSource, QAudioSink):
      one = kind()
      kept.append((one, one.start()))
    for one, part in kept:
      if part is None:
        continue
      with self.subTest(one=type(one).__name__):
        below = QObject(part)
        for parent in (part, below):
          with self.assertRaises(ValueError):
            one.setParent(parent)
        other = QObject()
        one.setParent(other)
        self.assertIs(one.parent(), other)
        self._goes(other)
        self.assertTrue(one.uglySide.isGone())

  def test_a_window_of_qt_3d(self) -> None:
    """Its camera, its settings and its frame graph are its own."""
    if 'Qt3DExtras' not in Rituals.getInstalledParts():
      self.skipTest('Qt3DExtras is not here')
    if os.environ.get('QT_QPA_PLATFORM') == 'offscreen':
      self.skipTest('there is no screen')
    from cutienator.Qt3DExtras import Qt3DWindow
    window = Qt3DWindow()
    for part in (window.camera(), window.renderSettings(),
                 window.activeFrameGraph(), window.defaultFrameGraph()):
      with self.subTest(part=type(part).__name__):
        with self.assertRaises(ValueError):
          window.setParent(part)
    self._goes(window)

  def test_a_graph(self) -> None:
    """Its theme, its input handler and its axes are inside of it."""
    if 'QtDataVisualization' not in Rituals.getInstalledParts():
      self.skipTest('QtDataVisualization is not here')
    from cutienator import QtDataVisualization
    for name in ('Q3DBars', 'Q3DScatter', 'Q3DSurface'):
      graph = getattr(QtDataVisualization, name)()
      if not graph.hasContext():
        self.skipTest('there is no OpenGL here')
      for part in (graph.activeTheme(), graph.activeInputHandler()):
        with self.subTest(name=name, part=type(part).__name__):
          with self.assertRaises(ValueError):
            graph.setParent(part)
      self._goes(graph)

  def test_a_chart(self) -> None:
    """Its title is an item inside of it."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      self.skipTest('QtCharts is not here')
    from cutienator.QtCharts import QChart, QPolarChart
    for kind in (QChart, QPolarChart):
      chart = kind()
      chart.setTitle('one')
      inside = [each for each in chart.childItems() if (
          isinstance(each, QGraphicsTextItem))]
      self.assertTrue(inside)
      with self.assertRaises(ValueError):
        chart.setParent(inside[0])
      with self.assertRaises(ValueError):
        chart.setParentLayoutItem(chart.layout())
      other = kind()
      with self.assertRaises(ValueError):
        chart.setParentLayoutItem(other.layout())
      self._goes(other)
      chart.updateGeometry()
      self._goes(chart)


if __name__ == '__main__':
  unittest.main()
