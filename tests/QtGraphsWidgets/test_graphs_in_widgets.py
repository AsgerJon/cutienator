"""
TestGraphsInWidgets shows bars, points and surfaces in a QQuickWidget: what
belongs to them, what is picked, what a picture holds, and what the mouse
does. By hand: Charon has no graph in a widget, and without one Qt ends the
program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent, QPoint, QPointF
from cutienator.QtCore import QSize, QSizeF, Qt
from cutienator.QtGui import QColor, QEventPoint, QGuiApplication
from cutienator.QtGui import QMouseEvent, QTouchEvent, QVector3D
from cutienator.QtWidgets import QApplication

from tests.handed_on import HandedOn
from tests.heard_test import HeardTest

KIND, BUTTON = QEvent.Type, Qt.MouseButton


class TestGraphsInWidgets(HeardTest):
  """Q3DBarsWidgetItem, Q3DScatterWidgetItem, Q3DSurfaceWidgetItem."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application, and these two packages more."""
    super().setUpClass()
    here = Rituals.getInstalledParts()
    for part in ('QtGraphs', 'QtGraphsWidgets', 'QtQuickWidgets'):
      if part not in here:
        raise SkipTest('%s is not installed here' % part)
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def graph(self, make: Any) -> Any:
    """Gives a graph in a widget of its own."""
    from cutienator import QtGraphsWidgets
    from cutienator.QtQuickWidgets import QQuickWidget
    if isinstance(make, str):
      make = getattr(QtGraphsWidgets, 'Q3D%sWidgetItem' % make)
    widget, one = QQuickWidget(), make()
    widget.resize(200, 160)
    one.setWidget(widget)
    self.addCleanup(widget.hide)
    return one

  def shown(self, make: str) -> Any:
    """Gives one that is drawn on a screen."""
    if QGuiApplication.platformName() in ('offscreen', 'minimal'):
      self.skipTest('there is no screen here')
    one = self.graph(make)
    one.widget().show()
    self.until(one.widget().isVisible)
    self.until(lambda: not one.widget().grabFramebuffer().isNull())
    return one

  @staticmethod
  def bars() -> Any:
    """Gives a series of two rows, three bars in each."""
    from cutienator.QtGraphs import QBar3DSeries, QBarDataItem
    one = QBar3DSeries()
    for row in ((1., 2., 3.), (4., 5., 6.)):
      one.dataProxy().addRow([QBarDataItem(each) for each in row])
    return one

  @staticmethod
  def points() -> Any:
    """Gives a series of two points."""
    from cutienator.QtGraphs import QScatter3DSeries, QScatterDataItem
    one = QScatter3DSeries()
    for x in (0., 1.):
      one.dataProxy().addItem(QScatterDataItem(QVector3D(x, x, x)))
    return one

  @staticmethod
  def ground() -> Any:
    """Gives a surface of two rows, two points in each."""
    from cutienator.QtGraphs import QSurface3DSeries, QSurfaceDataItem
    one = QSurface3DSeries()
    for z in (0., 1.):
      one.dataProxy().addRow([
          QSurfaceDataItem(QVector3D(x, x + z, z)) for x in (0., 1.)])
    return one

  def test_settings(self) -> None:
    """What all three can be told."""
    from cutienator.QtGraphs import QtGraphs3D
    ways, hints = QtGraphs3D.TransparencyTechnique, (
        QtGraphs3D.OptimizationHint)
    for name in ('Bars', 'Scatter', 'Surface'):
      with self.subTest(name=name):
        one = self.graph(name)
        self.assertEqual(one.transparencyTechnique(), ways.Default)
        self.assertKept(one, 'transparencyTechnique', ways.Accurate,
                        ways.Approximate, ways.Default)
        self.assertEqual(one.optimizationHint(), hints.Default)
        self.assertKept(one, 'optimizationHint', hints.Legacy, hints.Default)
        self.assertEqual(one.cutoffMargin(), 0.)
        self.assertKept(one, 'cutoffMargin', .25, .5)
        self.assertFalse(one.measureFps())
        self.assertKept(one, 'measureFps', True, False)
        self.assertIs(one.scene(), one.scene())
        self.assertFalse(one.scene().isSlicingActive())
        self.assertEqual(one.queriedGraphPosition(), QVector3D())
        self.assertKept(one, 'msaaSamples', 2, 4, 8)
        #  Any other number is taken for 4.
        one.setMsaaSamples(3)
        self.assertEqual(one.msaaSamples(), 4)
        for button in (BUTTON.LeftButton, BUTTON.RightButton):
          self.assertHeard(
              one, 'tapped', (QEventPoint(3, QEventPoint.State.Pressed,
                                          QPointF(1., 2.), QPointF()),
                              button))
          self.assertHeard(
              one, 'doubleTapped', (QEventPoint(4), button))

  def test_bars(self) -> None:
    """How thick bars are, how far from each other, and whose names count."""
    one = self.graph('Bars')
    self.assertEqual(one.barThickness(), 1.)
    self.assertEqual(one.barSpacing(), QSizeF(1., 1.))
    self.assertTrue(one.isBarSpacingRelative())
    self.assertEqual(one.barSeriesMargin(), QSizeF(0., 0.))
    self.assertFalse(one.isMultiSeriesUniform())
    self.assertKept(one, 'barThickness', 2., .5)
    self.assertKept(one, 'barSpacing', QSizeF(.5, .25), QSizeF(2., 3.))
    self.assertKept(one, 'barSpacingRelative', False, True,
                    ask='isBarSpacingRelative')
    self.assertKept(one, 'barSeriesMargin', QSizeF(.25, .5), QSizeF(.5, 0.))
    self.assertKept(one, 'multiSeriesUniform', True, False,
                    ask='isMultiSeriesUniform')
    self.assertEqual(one.barThickness(), .5)
    self.assertEqual(one.barSpacing(), QSizeF(2., 3.))
    first, second = self.bars(), self.bars()
    self.assertIsNone(one.primarySeries())
    one.addSeries(first)
    self.assertIs(one.primarySeries(), first)
    one.insertSeries(0, second)
    self.assertIs(one.primarySeries(), first)
    one.setPrimarySeries(second)
    self.assertIs(one.primarySeries(), second)
    one.removeSeries(second)
    self.assertIs(one.primarySeries(), first)

  def test_series(self) -> None:
    """A series comes, has something selected in it, and goes."""
    for name, series, asked, where in (
        ('Bars', self.bars(), 'selectedBar', QPoint(1, 2)),
        ('Scatter', self.points(), 'selectedItem', 1),
        ('Surface', self.ground(), 'selectedPoint', QPoint(1, 0))):
      with self.subTest(name=name):
        one = self.graph(name)
        self.assertFalse(one.hasSeries(series))
        one.addSeries(series)
        self.assertTrue(one.hasSeries(series))
        self.assertEqual([*one.seriesList()], [series])
        self.assertIsNone(one.selectedSeries())
        getattr(series, 'set' + asked[0].upper() + asked[1:])(where)
        self.assertIs(one.selectedSeries(), series)
        one.clearSelection()
        self.assertIsNone(one.selectedSeries())
        one.removeSeries(series)
        self.assertEqual([*one.seriesList()], [])
        self.assertFalse(one.hasSeries(series))

  def test_axes(self) -> None:
    """An axis for each direction, and one that nobody uses."""
    from cutienator.QtGraphs import QValue3DAxis
    for make in ('Scatter', 'Surface'):
      one = self.graph(make)
      for name in ('axisX', 'axisY', 'axisZ'):
        with self.subTest(make=make, name=name):
          axis = QValue3DAxis()
          one.addAxis(axis)
          self.assertIn(axis, [*one.axes()])
          self.assertIsNot(getattr(one, name)(), axis)
          getattr(one, 'setA' + name[1:])(axis)
          self.assertIs(getattr(one, name)(), axis)
          for other in {'axisX', 'axisY', 'axisZ'} - {name}:
            self.assertIsNot(getattr(one, other)(), axis)
          one.releaseAxis(axis)
          self.assertNotIn(axis, [*one.axes()])
          self.assertIsNot(getattr(one, name)(), axis)
    one = self.graph('Surface')
    self.assertFalse(one.flipHorizontalGrid())
    #  Of this one Qt tells the item inside alone.
    self.assertKept(one, 'flipHorizontalGrid', True, False, signal='none')

  def test_things_of_a_program(self) -> None:
    """Things a program puts into a graph, and takes out by themselves or by
    where they stand."""
    from cutienator.QtGraphs import QCustom3DItem, QCustom3DLabel
    for make in ('Bars', 'Scatter', 'Surface'):
      with self.subTest(make=make):
        one, held = self.graph(make), []  # type: Any, List[Any]
        for at in range(4):
          item = QCustom3DLabel() if at % 2 else QCustom3DItem()
          item.setPosition(QVector3D(float(at), 0., 0.))
          self.assertEqual(one.addCustomItem(item), at)
          held.append(item)
        one.removeCustomItemAt(QVector3D(7., 0., 0.))
        self.assertEqual([*one.customItems()], held)
        one.removeCustomItemAt(QVector3D(1., 0., 0.))
        self.assertEqual([*one.customItems()], [held[0], held[2], held[3]])
        one.removeCustomItemAt(QVector3D(2., 0., 0.))
        self.assertEqual([*one.customItems()], [held[0], held[3]])
        one.removeCustomItem(held[0])
        self.assertEqual([*one.customItems()], [held[3]])
        one.removeCustomItem(held[3])
        self.assertEqual([*one.customItems()], [])

  @staticmethod
  def mouse(one: Any, kind: QEvent.Type, at: QPointF, button: Any,
            held: Any) -> None:
    """Sends an event of the mouse to the widget of a graph."""
    QCoreApplication.sendEvent(one.widget(), QMouseEvent(
        kind, at, at, button, held, Qt.KeyboardModifier.NoModifier))

  def drag(self, one: Any, button: Any) -> None:
    """Draws the mouse 60 dots to the right, a button held."""
    self.mouse(one, KIND.MouseButtonPress, QPointF(40., 80.), button, button)
    for x in range(50, 101, 10):
      self.mouse(one, KIND.MouseMove, QPointF(float(x), 80.),
                 BUTTON.NoButton, button)
    self.mouse(one, KIND.MouseButtonRelease, QPointF(100., 80.), button,
               BUTTON.NoButton)

  def test_buttons(self) -> None:
    """The button that turns a graph, and the one that shifts it."""
    one = self.graph('Scatter')
    one.widget().show()
    self.until(one.widget().isVisible)
    one.setCameraPosition(0., 0., 100.)
    self.drag(one, BUTTON.LeftButton)
    self.assertEqual(one.cameraXRotation(), 0.)
    one.setDragButton(BUTTON.LeftButton)
    self.drag(one, BUTTON.LeftButton)
    turned = one.cameraXRotation()
    self.assertGreater(turned, 0.)
    self.drag(one, BUTTON.RightButton)
    self.assertEqual(one.cameraXRotation(), turned)
    self.assertEqual(one.cameraTargetPosition(), QVector3D())
    one.setDragButton(BUTTON.MiddleButton)
    one.setPanButton(BUTTON.RightButton)
    one.setPanEnabled(True)
    self.drag(one, BUTTON.RightButton)
    self.assertNotEqual(one.cameraTargetPosition(), QVector3D())
    self.assertEqual(one.cameraXRotation(), turned)

  def test_tapped(self) -> None:
    """A click is told, with the place and the button."""
    one = self.graph('Bars')
    one.widget().show()
    self.until(one.widget().isVisible)
    told, twice = self.listen(one.tapped), self.listen(one.doubleTapped)
    at = QPointF(30., 40.)
    left, none = BUTTON.LeftButton, BUTTON.NoButton
    for kind, held in ((KIND.MouseButtonPress, left),
                       (KIND.MouseButtonRelease, none)):
      self.mouse(one, kind, at, left, held)
    self.assertEqual(len(told), 1)
    self.assertEqual(told[0][0].position(), at)
    self.assertEqual(told[0][1], left)
    self.assertEqual(twice, [])
    for kind, held in ((KIND.MouseButtonPress, left),
                       (KIND.MouseButtonRelease, none)):
      self.mouse(one, kind, at, left, held)
    self.assertEqual(len(twice), 1)
    self.assertEqual(twice[0][1], left)

  def test_picked(self) -> None:
    """What lies below a dot, and what a ray meets."""
    one, series = self.shown('Bars'), self.bars()
    one.addSeries(series)
    one.setCameraPosition(0., 90., 100.)
    one.widget().grabFramebuffer()
    self.app.processEvents()
    one.widget().grabFramebuffer()
    self.assertIsNone(one.selectedSeries())
    one.doPicking(QPoint(100, 70))
    self.assertIs(one.selectedSeries(), series)
    self.assertEqual(series.selectedBar(), QPoint(1, 1))
    one.doPicking(QPoint(2, 2))
    self.assertIsNone(one.selectedSeries())
    one.doPicking(QPoint(100, 90))
    self.assertEqual(series.selectedBar(), QPoint(0, 1))
    #  From before the graph into it, as C++ answers, and away from it.
    one.doRayPicking(QVector3D(0., 0., 20.), QVector3D(0., 0., -1.))
    self.assertIs(one.selectedSeries(), series)
    self.assertEqual(series.selectedBar(), QPoint(1, 1))
    one.doRayPicking(QVector3D(0., 0., 20.), QVector3D(0., 0., 1.))
    self.assertIsNone(one.selectedSeries())

  def test_picture(self) -> None:
    """A picture of the graph, as large as one asks, with its bars."""
    from cutienator.QtGraphs import QGraphsTheme
    one, series = self.shown('Bars'), self.bars()
    theme = QGraphsTheme()
    theme.setTheme(QGraphsTheme.Theme.UserDefined)
    theme.setColorStyle(QGraphsTheme.ColorStyle.Uniform)
    theme.setBackgroundVisible(True)
    theme.setBackgroundColor(QColor(0, 0, 255))
    theme.setPlotAreaBackgroundVisible(False)
    one.setActiveTheme(theme)
    series.setBaseColor(QColor(255, 0, 0))
    one.addSeries(series)
    for size in (QSize(120, 90), QSize()):
      with self.subTest(size=size):
        taken = one.renderToImage(size)
        done = self.listen(taken.ready)
        self.until(lambda: done or not taken.image().isNull())
        image = taken.image()
        wanted = QSize(120, 90) if size.isValid() else QSize(200, 160)
        self.assertEqual(image.size(), wanted)
        self.assertEqual(image.pixelColor(0, 0), QColor(0, 0, 255))
        red = sum(1 for x in range(image.width())
                  for y in range(image.height())
                  if image.pixelColor(x, y).red() > 60
                  and image.pixelColor(x, y).blue() < 60)
        self.assertGreater(red, 20)

  def test_handed_on(self) -> None:
    """A program's class takes an event and hands it on: a finger is taken,
    another event is not."""
    from cutienator import QtGraphsWidgets
    for make in ('Bars', 'Scatter', 'Surface'):
      with self.subTest(make=make):
        own = HandedOn.handingOn(getattr(
            QtGraphsWidgets, 'Q3D%sWidgetItem' % make), 'event')
        one, screen = self.graph(own), HandedOn.screen()
        del own.taken[:]
        at = QPointF(20., 15.)
        event = QTouchEvent(
            KIND.TouchBegin, screen, Qt.KeyboardModifier.NoModifier,
            [QEventPoint(1, QEventPoint.State.Pressed, at, at)])
        self.assertTrue(QCoreApplication.sendEvent(one, event))
        self.assertFalse(QCoreApplication.sendEvent(one, QEvent(KIND.Show)))
        self.assertEqual(own.taken, ['event', 'event'])
        #  The class all three are built on does it.
        base = QtGraphsWidgets.Q3DGraphsWidgetItem
        self.assertTrue(base.event(one, event))
        self.assertFalse(base.event(one, QEvent(KIND.Show)))
