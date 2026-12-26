"""
TestGraphsInWindows shows bars, points and surfaces in windows: which series
and axes they have, what is selected, what a picture of them holds, and what
the mouse does. By hand: Charon makes no graph, as each draws.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent, QLocale, QPoint
from cutienator.QtCore import QPointF, QSize, QSizeF, Qt
from cutienator.QtDataVisualization import Q3DBars, Q3DCamera
from cutienator.QtDataVisualization import Q3DInputHandler, Q3DScatter
from cutienator.QtDataVisualization import Q3DSurface, Q3DTheme
from cutienator.QtDataVisualization import QAbstract3DGraph
from cutienator.QtDataVisualization import QAbstract3DInputHandler
from cutienator.QtDataVisualization import QBar3DSeries, QBarDataItem
from cutienator.QtDataVisualization import QCategory3DAxis
from cutienator.QtDataVisualization import QCustom3DLabel, QScatter3DSeries
from cutienator.QtDataVisualization import QScatterDataItem
from cutienator.QtDataVisualization import QSurface3DSeries
from cutienator.QtDataVisualization import QSurfaceDataItem
from cutienator.QtDataVisualization import QTouch3DInputHandler
from cutienator.QtDataVisualization import QValue3DAxis
from cutienator.QtDataVisualization import QValue3DAxisFormatter
from cutienator.QtGui import QColor, QEventPoint, QExposeEvent
from cutienator.QtGui import QMouseEvent, QRegion, QTouchEvent
from cutienator.QtGui import QVector3D, QWheelEvent
from cutienator.QtWidgets import QApplication

from tests.handed_on import HandedOn
from tests.heard_test import HeardTest

ALL = (Q3DBars, Q3DScatter, Q3DSurface)
FLAG = QAbstract3DGraph.SelectionFlag
HINT = QAbstract3DGraph.OptimizationHint
KIND = QEvent.Type
SHADOW = QAbstract3DGraph.ShadowQuality
ELEMENT = QAbstract3DGraph.ElementType
TAKEN = ('event', 'resizeEvent', 'exposeEvent', 'mouseDoubleClickEvent',
         'touchEvent', 'mousePressEvent', 'mouseReleaseEvent',
         'mouseMoveEvent', 'wheelEvent', 'shadowsSupported')


class TestGraphsInWindows(HeardTest):
  """Q3DBars, Q3DScatter, Q3DSurface and what all three have."""

  @classmethod
  def setUpClass(cls) -> None:
    """A window needs an application."""
    super().setUpClass()
    if 'QtDataVisualization' not in Rituals.getInstalledParts():
      raise SkipTest('QtDataVisualization is not installed here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def graph(self, make: type) -> Any:
    """Gives a graph, where there is OpenGL to draw it with."""
    one = make()
    if not one.hasContext():
      self.skipTest('there is no OpenGL here')
    self.addCleanup(one.hide)
    return one

  @staticmethod
  def bars() -> QBar3DSeries:
    """Gives a series of two rows, three bars in each."""
    one = QBar3DSeries()
    for row in ((1., 2., 3.), (4., 5., 6.)):
      one.dataProxy().addRow([QBarDataItem(each) for each in row])
    return one

  @staticmethod
  def points() -> QScatter3DSeries:
    """Gives a series of two points."""
    one = QScatter3DSeries()
    for x in (0., 1.):
      one.dataProxy().addItem(QScatterDataItem(QVector3D(x, x, x)))
    return one

  @staticmethod
  def ground() -> QSurface3DSeries:
    """Gives a surface of two rows, two points in each."""
    one = QSurface3DSeries()
    for z in (0., 1.):
      one.dataProxy().addRow([
          QSurfaceDataItem(QVector3D(x, x + z, z)) for x in (0., 1.)])
    return one

  def test_bars(self) -> None:
    """How thick bars are, and how far from each other."""
    one = self.graph(Q3DBars)
    self.assertEqual(one.barThickness(), 1.)
    self.assertEqual(one.barSpacing(), QSizeF(1., 1.))
    self.assertTrue(one.isBarSpacingRelative())
    self.assertFalse(one.isMultiSeriesUniform())
    self.assertEqual(one.floorLevel(), 0.)
    self.assertKept(one, 'barThickness', 2., .5)
    self.assertKept(one, 'barSpacing', QSizeF(.5, .25), QSizeF(2., 3.))
    self.assertKept(one, 'barSpacingRelative', False, True,
                    ask='isBarSpacingRelative')
    self.assertKept(one, 'barSeriesMargin', QSizeF(.25, .5), QSizeF(.5, 0.))
    self.assertKept(one, 'multiSeriesUniform', True, False,
                    ask='isMultiSeriesUniform')
    self.assertKept(one, 'floorLevel', 1.5, -2.)
    #  One setting leaves the others as they are.
    self.assertEqual(one.barThickness(), .5)
    self.assertEqual(one.barSpacing(), QSizeF(2., 3.))
    for name, value in (
        ('multiSeriesUniformChanged', True), ('barThicknessChanged', .25),
        ('barSpacingChanged', QSizeF(1., 2.)),
        ('barSpacingRelativeChanged', False), ('floorLevelChanged', 2.5),
        ('barSeriesMarginChanged', QSizeF(.25, .5)),
        ('primarySeriesChanged', self.bars()),
        ('selectedSeriesChanged', self.bars()),
        ('rowAxisChanged', QCategory3DAxis()),
        ('columnAxisChanged', QCategory3DAxis()),
        ('valueAxisChanged', QValue3DAxis())):
      self.assertHeard(one, name, value)

  def test_first_series(self) -> None:
    """Which series of bars gives the names, and where each stands."""
    one, first, second = self.graph(Q3DBars), self.bars(), self.bars()
    primary = self.listen(one.primarySeriesChanged)
    self.assertIsNone(one.primarySeries())
    one.addSeries(first)
    self.assertIs(one.primarySeries(), first)
    one.insertSeries(0, second)
    self.assertEqual([*one.seriesList()], [second, first])
    self.assertIs(one.primarySeries(), first)
    one.setPrimarySeries(second)
    self.assertIs(one.primarySeries(), second)
    #  One it has already is moved.
    one.insertSeries(0, first)
    self.assertEqual([*one.seriesList()], [first, second])
    self.assertTrue(one.hasSeries(second))
    one.removeSeries(second)
    self.assertFalse(one.hasSeries(second))
    self.assertIs(one.primarySeries(), first)
    self.assertEqual(primary, [(first,), (second,), (first,)])

  def test_series(self) -> None:
    """A series comes, has something selected in it, and goes."""
    for make, series, name, where, nowhere in (
        (Q3DBars, self.bars(), 'selectedBar', QPoint(1, 2), QPoint(-1, -1)),
        (Q3DScatter, self.points(), 'selectedItem', 1, -1),
        (Q3DSurface, self.ground(), 'selectedPoint', QPoint(1, 0),
         QPoint(-1, -1))):
      with self.subTest(make=make.__name__):
        one = self.graph(make)
        told = self.listen(one.selectedSeriesChanged)
        self.assertFalse(one.hasSeries(series))
        one.addSeries(series)
        self.assertTrue(one.hasSeries(series))
        self.assertEqual([*one.seriesList()], [series])
        self.assertIsNone(one.selectedSeries())
        getattr(series, 'set' + name[0].upper() + name[1:])(where)
        self.assertIs(one.selectedSeries(), series)
        one.clearSelection()
        self.assertIsNone(one.selectedSeries())
        self.assertEqual(getattr(series, name)(), nowhere)
        self.assertEqual(told, [(series,), (None,)])
        one.removeSeries(series)
        self.assertEqual([*one.seriesList()], [])
        self.assertFalse(one.hasSeries(series))
        self.assertHeard(one, 'selectedSeriesChanged', series)

  def test_axes(self) -> None:
    """An axis for each direction, and one that nobody uses."""
    for make, names in (
        (Q3DBars, ('rowAxis', 'columnAxis', 'valueAxis')),
        (Q3DScatter, ('axisX', 'axisY', 'axisZ')),
        (Q3DSurface, ('axisX', 'axisY', 'axisZ'))):
      one = self.graph(make)
      for name in names:
        with self.subTest(make=make.__name__, name=name):
          kind = QValue3DAxis if make is not Q3DBars or (
              name == 'valueAxis') else QCategory3DAxis
          axis, told = kind(), self.listen(getattr(one, name + 'Changed'))
          one.addAxis(axis)
          self.assertIn(axis, [*one.axes()])
          self.assertIsNot(getattr(one, name)(), axis)
          getattr(one, 'set' + name[0].upper() + name[1:])(axis)
          self.assertIs(getattr(one, name)(), axis)
          self.assertEqual(told, [(axis,)])
          for other in names:
            if other != name:
              self.assertIsNot(getattr(one, other)(), axis)
          one.releaseAxis(axis)
          self.assertNotIn(axis, [*one.axes()])
          self.assertIsNot(getattr(one, name)(), axis)
          self.assertHeard(one, name + 'Changed', axis)

  def test_grid_of_a_surface(self) -> None:
    """The grid below lies above."""
    one = self.graph(Q3DSurface)
    self.assertFalse(one.flipHorizontalGrid())
    self.assertKept(one, 'flipHorizontalGrid', True, False)
    self.assertHeard(one, 'flipHorizontalGridChanged', True, False)

  def test_settings_of_all(self) -> None:
    """Shadows and hints, and the signals all three have."""
    for make in ALL:
      with self.subTest(make=make.__name__):
        one = self.graph(make)
        self.assertEqual(one.shadowQuality(), SHADOW.ShadowQualityMedium)
        self.assertKept(one, 'shadowQuality', SHADOW.ShadowQualityLow,
                        SHADOW.ShadowQualityNone, SHADOW.ShadowQualityHigh)
        self.assertKept(
            one, 'optimizationHints',
            one.OptimizationHints(HINT.OptimizationStatic),
            one.OptimizationHints(HINT.OptimizationDefault))
        #  What lies parallel throws no shadow.
        one.setOrthoProjection(True)
        self.assertEqual(one.shadowQuality(), SHADOW.ShadowQualityNone)
        one.setShadowQuality(SHADOW.ShadowQualityLow)
        self.assertEqual(one.shadowQuality(), SHADOW.ShadowQualityNone)
        for name, value in (
            ('activeInputHandlerChanged', Q3DInputHandler()),
            ('activeThemeChanged', Q3DTheme()),
            ('selectionModeChanged', one.SelectionFlags(FLAG.SelectionItem)),
            ('shadowQualityChanged', SHADOW.ShadowQualitySoftLow),
            ('selectedElementChanged', ELEMENT.ElementAxisYLabel),
            ('measureFpsChanged', True), ('currentFpsChanged', 24.5),
            ('orthoProjectionChanged', True), ('aspectRatioChanged', 2.5),
            ('optimizationHintsChanged',
             one.OptimizationHints(HINT.OptimizationStatic)),
            ('polarChanged', True), ('radialLabelOffsetChanged', .75),
            ('horizontalAspectRatioChanged', 1.25),
            ('reflectionChanged', True), ('reflectivityChanged', .25),
            ('localeChanged', QLocale('da_DK')),
            ('queriedGraphPositionChanged', QVector3D(1., 2., 3.)),
            ('marginChanged', .125)):
          self.assertHeard(one, name, value)

  def test_things_of_a_program(self) -> None:
    """Labels a program puts into a graph, and takes out by themselves or by
    where they stand."""
    for make in ALL:
      with self.subTest(make=make.__name__):
        one, labels = self.graph(make), []  # type: Any, List[Any]
        for at in range(3):
          label = QCustom3DLabel()
          label.setPosition(QVector3D(float(at), 0., 0.))
          self.assertEqual(one.addCustomItem(label), at)
          labels.append(label)
        self.assertEqual(one.selectedCustomItemIndex(), -1)
        one.removeCustomItemAt(QVector3D(7., 0., 0.))
        self.assertEqual([*one.customItems()], labels)
        one.removeCustomItemAt(QVector3D(1., 0., 0.))
        self.assertEqual([*one.customItems()], [labels[0], labels[2]])
        one.removeCustomItem(labels[0])
        self.assertEqual([*one.customItems()], [labels[2]])

  def test_picture(self) -> None:
    """A picture has the color behind it, and the bars."""
    for make, series in ((Q3DBars, self.bars()), (Q3DScatter, self.points()),
                         (Q3DSurface, self.ground())):
      with self.subTest(make=make.__name__):
        one = self.graph(make)
        theme = Q3DTheme(Q3DTheme.Theme.ThemeUserDefined)
        theme.setWindowColor(QColor(0, 0, 255))
        theme.setBackgroundEnabled(False)
        one.setActiveTheme(theme)
        one.setShadowQuality(SHADOW.ShadowQualityNone)
        before = one.renderToImage(0, QSize(120, 90))
        self.assertEqual(before.size(), QSize(120, 90))
        self.assertEqual(before.pixelColor(0, 0), QColor(0, 0, 255))
        series.setBaseColor(QColor(255, 0, 0))
        one.addSeries(series)
        after = one.renderToImage(4, QSize(120, 90))
        self.assertEqual(after.pixelColor(0, 0), QColor(0, 0, 255))
        red = sum(1 for x in range(120) for y in range(90)
                  if after.pixelColor(x, y).red() > 60
                  and after.pixelColor(x, y).blue() < 60)
        self.assertGreater(red, 5)
        #  Left out, it is as large as the window.
        one.resize(64, 48)
        self.assertEqual(one.renderToImage().size(), QSize(64, 48))

  def test_pictures_in_a_second(self) -> None:
    """How often it draws is counted while a program wants it."""
    one = self.graph(Q3DBars)
    self.assertFalse(one.measureFps())
    self.assertKept(one, 'measureFps', True, False, True)
    self.assertEqual(one.currentFps(), 0.)
    told = self.listen(one.currentFpsChanged)
    one.resize(80, 60)
    one.show()
    self.until(lambda: told)
    self.assertGreater(told[0][0], 0.)
    self.assertEqual(one.currentFps(), told[-1][0])

  def mouse(self, kind: QEvent.Type, at: QPointF, button: Any,
            held: Any) -> QMouseEvent:
    """Gives an event of the mouse."""
    return QMouseEvent(
        kind, at, at, button, held, Qt.KeyboardModifier.NoModifier)

  def test_mouse(self) -> None:
    """A press selects the bar below it, and tells what it is; the right
    button turns the graph, and the wheel brings it nearer."""
    kinds, buttons = QEvent.Type, Qt.MouseButton
    one, series = self.graph(Q3DBars), self.bars()
    #  The handler is one of a program that hands all of it on.
    names = 'mousePressEvent', 'mouseMoveEvent', 'wheelEvent'
    own = HandedOn.handingOn(Q3DInputHandler, *names)
    one.setActiveInputHandler(own())
    one.activeInputHandler().setZoomAtTargetEnabled(False)
    one.addSeries(series)
    one.resize(200, 160)
    one.show()
    self.until(one.isExposed)
    camera = one.scene().activeCamera()
    camera.setCameraPosition(0., 90., 100.)
    told = self.listen(one.selectedElementChanged)
    self.assertEqual(one.selectedElement(), ELEMENT.ElementNone)
    middle = QPointF(100., 70.)
    self.assertTrue(QCoreApplication.sendEvent(one, self.mouse(
        kinds.MouseButtonPress, middle, buttons.LeftButton,
        buttons.LeftButton)))
    self.assertEqual(one.scene().selectionQueryPosition(), QPoint(100, 70))
    self.until(lambda: told)
    self.assertEqual(told[-1], (ELEMENT.ElementSeries,))
    self.assertEqual(one.selectedElement(), ELEMENT.ElementSeries)
    self.assertIs(one.selectedSeries(), series)
    #  Seen from above, the second row lies in the upper half.
    self.assertEqual(series.selectedBar(), QPoint(1, 1))
    QCoreApplication.sendEvent(one, self.mouse(
        kinds.MouseButtonRelease, middle, buttons.LeftButton,
        buttons.NoButton))
    for kind, x in ((kinds.MouseButtonPress, 100.), (kinds.MouseMove, 120.)):
      QCoreApplication.sendEvent(one, self.mouse(
          kind, QPointF(x, 80.), buttons.RightButton, buttons.RightButton))
    #  20 of 200 dots, at 100 degrees for the whole width.
    self.assertAlmostEqual(camera.xRotation(), 10., places=3)
    near = camera.zoomLevel()
    QCoreApplication.sendEvent(one, QWheelEvent(
        middle, middle, QPoint(), QPoint(0, 120), buttons.NoButton,
        Qt.KeyboardModifier.NoModifier, Qt.ScrollPhase.NoScrollPhase, False))
    self.assertGreater(camera.zoomLevel(), near)
    self.assertEqual({*own.taken}, {*names})

  def test_where_one_asked(self) -> None:
    """The place in the graph that lies below a dot of the window."""
    one = self.graph(Q3DScatter)
    one.addSeries(self.points())
    one.setActiveInputHandler(None)
    one.resize(200, 160)
    one.show()
    self.until(one.isExposed)
    one.scene().activeCamera().setCameraPosition(0., 0., 100.)
    told = self.listen(one.queriedGraphPositionChanged)
    one.scene().setGraphPositionQuery(QPoint(100, 80))
    self.until(lambda: told)
    self.assertEqual(one.queriedGraphPosition(), told[-1][0])
    #  Seen from the front, the middle of the window is that of the graph.
    self.assertLess(abs(one.queriedGraphPosition().x()), .1)
    self.assertLess(abs(one.queriedGraphPosition().y()), .1)

  def test_handed_on(self) -> None:
    """A program's class takes each event and hands it on: the handler of
    the graph gets it all the same, and what is laid bare is drawn."""
    for make in ALL:
      with self.subTest(make=make.__name__):
        own = HandedOn.handingOn(make, *TAKEN)
        one = self.graph(own)
        self.assertTrue(one.shadowsSupported())
        noted = self.noting()
        one.setActiveInputHandler(noted)
        one.resize(90, 70)
        one.show()
        self.until(one.isExposed)
        self.until(lambda: 'exposeEvent' in own.taken)
        self.until(lambda: one.scene().viewport().width() == one.width())
        self.assertIn('resizeEvent', own.taken)
        self.send(one)
        self.assertEqual(noted.notes, [
            ('press', QPoint(20, 15)), ('move', QPoint(20, 15)),
            ('release', QPoint(20, 15)), 'twice', 'wheel', 'touch',
            'touch'])
        #  A finger comes to 'event', which hands it to no other function;
        #  called, that one hands it to the handler as well.
        for name in TAKEN:
          if name != 'touchEvent':
            self.assertIn(name, own.taken)
        self.assertNotIn('touchEvent', own.taken)
        del noted.notes[:]
        one.touchEvent(self.finger(KIND.TouchBegin))
        self.assertEqual(noted.notes, ['touch'])
        self.assertIn('touchEvent', own.taken)
        #  As it draws, it takes what an axis has reckoned.
        axis, kind = QValue3DAxis(), HandedOn.handingOn(
            QValue3DAxisFormatter, 'populateCopy')
        axis.setFormatter(kind())
        getattr(one, 'setValueAxis' if make is Q3DBars else 'setAxisY')(axis)
        self.assertEqual(kind.taken, [])
        self.assertTrue(QCoreApplication.sendEvent(
            one, QExposeEvent(QRegion(0, 0, 9, 9))))
        self.assertEqual(kind.taken, ['populateCopy'])

  @staticmethod
  def noting() -> Any:
    """Gives a handler that notes what comes to it."""

    class Noting(Q3DInputHandler):
      """Does nothing else."""

      def __init__(self) -> None:
        """Nothing came yet."""
        super().__init__()
        self.notes = []  # type: List[Any]

      def mousePressEvent(self, event: Any, at: QPoint) -> None:
        """Pressed."""
        self.notes.append(('press', QPoint(at)))

      def mouseMoveEvent(self, event: Any, at: QPoint) -> None:
        """Moved."""
        self.notes.append(('move', QPoint(at)))

      def mouseReleaseEvent(self, event: Any, at: QPoint) -> None:
        """Let go."""
        self.notes.append(('release', QPoint(at)))

      def mouseDoubleClickEvent(self, event: Any) -> None:
        """Pressed twice."""
        self.notes.append('twice')

      def wheelEvent(self, event: Any) -> None:
        """Turned."""
        self.notes.append('wheel')

      def touchEvent(self, event: Any) -> None:
        """Touched."""
        self.notes.append('touch')

    return Noting()

  def send(self, one: Any) -> None:
    """Sends an event of each kind."""
    kinds, buttons = QEvent.Type, Qt.MouseButton
    at, free = QPointF(20., 15.), Qt.KeyboardModifier.NoModifier
    left, none = buttons.LeftButton, buttons.NoButton
    events = [
        self.mouse(kinds.MouseButtonPress, at, left, left),
        self.mouse(kinds.MouseMove, at, none, left),
        self.mouse(kinds.MouseButtonRelease, at, left, none),
        self.mouse(kinds.MouseButtonDblClick, at, left, left),
        QWheelEvent(at, at, QPoint(), QPoint(0, 120), none, free,
                    Qt.ScrollPhase.NoScrollPhase, False)]
    events.extend((self.finger(kinds.TouchBegin),
                   self.finger(kinds.TouchEnd)))
    for event in events:
      self.assertTrue(QCoreApplication.sendEvent(one, event))

  def finger(self, kind: QEvent.Type) -> QTouchEvent:
    """Gives an event of a finger."""
    at, screen, states = QPointF(20., 15.), HandedOn.screen(), (
        QEventPoint.State)
    self.addCleanup(lambda: screen)
    how = states.Pressed if kind == KIND.TouchBegin else states.Released
    return QTouchEvent(kind, screen, Qt.KeyboardModifier.NoModifier,
                       [QEventPoint(1, how, at, at)])

  def test_handler_of_qt(self) -> None:
    """The handler a graph has at first, which Qt made, and its camera."""
    one, buttons = self.graph(Q3DBars), Qt.MouseButton
    handler, scene = one.activeInputHandler(), one.scene()
    self.assertIsInstance(handler, QTouch3DInputHandler)
    self.assertIs(handler.scene(), scene)
    camera, at = scene.activeCamera(), QPointF(30., 40.)
    other, view = Q3DCamera(), QAbstract3DInputHandler.InputView
    other.setCameraPosition(20., 30., 150.)
    other.setTarget(QVector3D(.25, .5, -.5))
    camera.copyValuesFrom(other)
    self.assertEqual(
        (camera.xRotation(), camera.yRotation(), camera.zoomLevel(),
         camera.target()), (20., 30., 150., QVector3D(.25, .5, -.5)))
    one.resize(200, 160)
    handler.setZoomAtTargetEnabled(False)
    handler.mousePressEvent(self.mouse(
        KIND.MouseButtonPress, at, buttons.LeftButton, buttons.LeftButton),
        QPoint(30, 40))
    self.assertEqual(scene.selectionQueryPosition(), QPoint(30, 40))
    self.assertEqual(handler.inputView(), view.InputViewOnPrimary)
    handler.mousePressEvent(self.mouse(
        KIND.MouseButtonPress, at, buttons.RightButton,
        buttons.RightButton), QPoint(30, 40))
    move = self.mouse(
        KIND.MouseMove, at, buttons.NoButton, buttons.RightButton)
    #  The class all are built on moves nothing.
    QAbstract3DInputHandler.mouseMoveEvent(handler, move, QPoint(30, 40))
    self.assertEqual(camera.xRotation(), 20.)
    width = scene.viewport().width()
    handler.mouseMoveEvent(move, QPoint(40, 40))
    self.assertAlmostEqual(
        camera.xRotation(), 20. + 100. * 10. / width, places=3)
    handler.wheelEvent(QWheelEvent(
        at, at, QPoint(), QPoint(0, 120), buttons.NoButton,
        Qt.KeyboardModifier.NoModifier, Qt.ScrollPhase.NoScrollPhase,
        False))
    #  Nearer than 100, a turn of the wheel is worth ten.
    self.assertEqual(camera.zoomLevel(), 160.)
    handler.touchEvent(self.finger(KIND.TouchBegin))
    self.assertEqual(handler.inputView(), view.InputViewOnPrimary)
    handler.touchEvent(self.finger(KIND.TouchEnd))
    self.assertEqual(handler.inputView(), view.InputViewNone)
