"""
TestDataOfSeries changes what the series of QtDataVisualization show, writes
labels, and lets a program's classes stand in for those of Qt that handle
the mouse and place the lines of an axis. By hand: Charon had no series
behind its data, and no scene behind its handlers, and without them Qt ends
the program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QEvent, QList, QPoint, QPointF
from cutienator.QtCore import QSize, QStringList, Qt
from cutienator.QtDataVisualization import Q3DCamera, Q3DInputHandler
from cutienator.QtDataVisualization import Q3DScatter, Q3DScene, Q3DTheme
from cutienator.QtDataVisualization import QAbstract3DAxis
from cutienator.QtDataVisualization import QAbstract3DInputHandler
from cutienator.QtDataVisualization import QBar3DSeries, QBarDataItem
from cutienator.QtDataVisualization import QCategory3DAxis, QCustom3DLabel
from cutienator.QtDataVisualization import QLogValue3DAxisFormatter
from cutienator.QtDataVisualization import QScatter3DSeries
from cutienator.QtDataVisualization import QScatterDataItem
from cutienator.QtDataVisualization import QSurface3DSeries
from cutienator.QtDataVisualization import QSurfaceDataItem
from cutienator.QtDataVisualization import QTouch3DInputHandler
from cutienator.QtDataVisualization import QValue3DAxis
from cutienator.QtDataVisualization import QValue3DAxisFormatter
from cutienator.QtGui import QColor, QEventPoint, QFont, QGuiApplication
from cutienator.QtGui import QLinearGradient, QMouseEvent, QQuaternion
from cutienator.QtGui import QTouchEvent, QVector3D, QWheelEvent

from tests.handed_on import HandedOn
from tests.heard_test import HeardTest

FREE, BUTTON = Qt.KeyboardModifier.NoModifier, Qt.MouseButton
KIND, VIEW = QEvent.Type, QAbstract3DInputHandler.InputView


class TestDataOfSeries(HeardTest):
  """The data proxies, labels, handlers and formatters."""

  @classmethod
  def setUpClass(cls) -> None:
    """Colors, letters and signals need an application."""
    super().setUpClass()
    if 'QtDataVisualization' not in Rituals.getInstalledParts():
      raise SkipTest('QtDataVisualization is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_bars(self) -> None:
    """One bar is changed."""
    series = QBar3DSeries()
    one = series.dataProxy()
    for row in ((1., 2.), (3., 4.)):
      one.addRow([QBarDataItem(each) for each in row])
    told = self.listen(one.itemChanged)
    one.setItem(1, 0, QBarDataItem(5., 30.))
    one.setItem(QPoint(0, 1), QBarDataItem(6.))
    self.assertEqual(told, [(1, 0), (0, 1)])
    self.assertEqual([[one.itemAt(row, at).value() for at in range(2)]
                      for row in range(2)], [[1., 6.], [5., 4.]])
    self.assertEqual(one.itemAt(QPoint(1, 0)).rotation(), 30.)

  def test_points(self) -> None:
    """One point is changed, and some are put in between."""
    series = QScatter3DSeries()
    one = series.dataProxy()

    def points(*places: float) -> Any:
      """Gives points."""
      return QList[QScatterDataItem](
          [QScatterDataItem(QVector3D(each, 0., 0.)) for each in places])

    one.addItems(points(1., 2.))
    changed = self.listen(one.itemsChanged)
    inserted = self.listen(one.itemsInserted)
    one.setItem(1, QScatterDataItem(QVector3D(3., 4., 5.)))
    one.insertItems(1, points(6., 7.))
    self.assertEqual([one.itemAt(at).x() for at in range(4)],
                     [1., 6., 7., 3.])
    self.assertEqual(one.itemAt(3).position(), QVector3D(3., 4., 5.))
    self.assertEqual((changed, inserted), ([(1, 1)], [(1, 2)]))

  def test_surface(self) -> None:
    """One point of a surface is moved."""
    series = QSurface3DSeries()
    one = series.dataProxy()
    for z in (0., 1.):
      one.addRow([QSurfaceDataItem(QVector3D(x, 0., z)) for x in (0., 1.)])
    told = self.listen(one.itemChanged)
    one.setItem(QPoint(1, 0), QSurfaceDataItem(QVector3D(0., 5., 1.)))
    one.setItem(0, 1, QSurfaceDataItem(QVector3D(1., 6., 0.)))
    self.assertEqual(told, [(1, 0), (0, 1)])
    self.assertEqual([[one.itemAt(row, at).y() for at in range(2)]
                      for row in range(2)], [[0., 6.], [5., 0.]])

  def test_label(self) -> None:
    """A label in space: its words, its colors, its border."""
    self.graph()
    font = QFont('Arial', 13)
    font.setBold(True)
    one = QCustom3DLabel(
        'words', font, QVector3D(1., 2., 3.), QVector3D(4., 5., 6.),
        QQuaternion(.5, .5, .5, .5))
    self.assertEqual(one.text(), 'words')
    self.assertEqual(one.font(), font)
    self.assertEqual(one.position(), QVector3D(1., 2., 3.))
    self.assertEqual(one.scaling(), QVector3D(4., 5., 6.))
    self.assertEqual(one.rotation(), QQuaternion(.5, .5, .5, .5))
    red, blue = QColor(255, 0, 0), QColor(0, 0, 255, 128)
    for one in (one, QCustom3DLabel()):
      self.assertTrue(one.isBorderEnabled())
      self.assertTrue(one.isBackgroundEnabled())
      self.assertKept(one, 'textColor', red, blue)
      self.assertKept(one, 'backgroundColor', blue, red)
      self.assertEqual((one.textColor(), one.backgroundColor()), (blue, red))
      self.assertKept(
          one, 'borderEnabled', False, True, ask='isBorderEnabled')
      self.assertTrue(one.isBackgroundEnabled())
      self.assertKept(
          one, 'backgroundEnabled', False, True, ask='isBackgroundEnabled')
      self.assertHeard(one, 'textColorChanged', red, blue)
      self.assertHeard(one, 'backgroundColorChanged', red, blue)
      self.assertHeard(one, 'borderEnabledChanged', True, False)
      self.assertHeard(one, 'backgroundEnabledChanged', True, False)

  def test_colors_told(self) -> None:
    """Gradients come as they were sent."""
    red, blue = QLinearGradient(0., 0., 1., 2.), QLinearGradient()
    #  A series adds the colors of both ends where they are missing.
    for at in (0., .5, 1.):
      red.setColorAt(at, QColor(255, 0, 0))
      blue.setColorAt(at, QColor(0, int(255 * at), 255))
    theme = Q3DTheme()
    for one, names in (
        (theme, ('singleHighlightGradient', 'multiHighlightGradient')),
        (QBar3DSeries(), ('baseGradient', 'singleHighlightGradient',
                          'multiHighlightGradient'))):
      for name in names:
        self.assertKept(one, name, red, blue)
        self.assertHeard(one, name + 'Changed', red, blue)
    both = QList[QLinearGradient]([red, blue])
    self.assertHeard(theme, 'baseGradientsChanged', both)
    theme.setBaseGradients(both)
    self.assertEqual([*theme.baseGradients()], [red, blue])

  def test_words_of_an_axis(self) -> None:
    """Only an axis of words takes words; any other leaves them."""
    words = QStringList(['a', 'b'])
    one, other = QCategory3DAxis(), QValue3DAxis()
    before = [*other.labels()]
    for axis in (one, other):
      QAbstract3DAxis.setLabels(axis, words)
    self.assertEqual([*other.labels()], before)
    self.assertEqual([*one.labels()], [])
    one.setLabels(words)
    self.assertEqual([*one.labels()], ['a', 'b'])

  def test_formatters(self) -> None:
    """A program's class of a formatter hands on what Qt asks of it, and
    reckons the same."""
    base, found = QValue3DAxisFormatter, []  # type: Any, List[Any]
    own = HandedOn.handingOn(base, 'recalculate', 'populateCopy')
    for make in (base, own):
      axis, one = QValue3DAxis(), make()
      axis.setSegmentCount(4)
      axis.setSubSegmentCount(2)
      axis.setFormatter(one)
      self.assertEqual([*one.gridPositions()], [])
      one.recalculate()
      copy = base()
      one.populateCopy(copy)
      for each in (one, copy):
        self.assertEqual([*each.gridPositions()], [0., .25, .5, .75, 1.])
        self.assertEqual([*each.labelPositions()], [0., .25, .5, .75, 1.])
        self.assertEqual([*each.subGridPositions()],
                         [.125, .375, .625, .875])
    self.assertEqual(own.taken, ['recalculate', 'populateCopy'])

  def test_formatters_of_qt(self) -> None:
    """The one an axis has at first, which Qt made."""
    axis = QValue3DAxis()
    one, copy = axis.formatter(), QValue3DAxisFormatter()
    axis.setSegmentCount(2)
    one.recalculate()
    one.populateCopy(copy)
    self.assertEqual([*one.gridPositions()], [0., .5, 1.])
    self.assertEqual([*copy.gridPositions()], [0., .5, 1.])

  def test_formatter_of_a_graph(self) -> None:
    """A graph that draws has a program's class of a formatter reckon, and
    makes a copy of it."""
    graph = self.graph()
    for base, wanted in ((QValue3DAxisFormatter, [0., .5, 1.]),
                         (QLogValue3DAxisFormatter, [0., .5, 1.])):
      with self.subTest(base=base.__name__):
        own = HandedOn.handingOn(base, 'recalculate', 'populateCopy')
        axis, one = QValue3DAxis(), own()
        axis.setFormatter(one)
        axis.setSegmentCount(2)
        axis.setRange(1., 100.)
        graph.setAxisX(axis)
        graph.renderToImage(0, QSize(40, 30))
        self.assertEqual({*own.taken}, {'recalculate', 'populateCopy'})
        self.assertEqual([*one.gridPositions()], wanted)
        self.assertAlmostEqual(
            one.positionAt(10.), .5 if 'Log' in base.__name__ else 9. / 99.,
            places=6)
        copy = base()
        one.populateCopy(copy)
        self.assertEqual([*copy.gridPositions()], wanted)
        #  One more of the kind, which Qt makes, takes the place of it.
        made, copy = one.createNewInstance(), base()
        self.assertIs(type(made), base)
        axis.setFormatter(made)
        graph.renderToImage(0, QSize(40, 30))
        made.recalculate()
        made.populateCopy(copy)
        self.assertEqual([*made.gridPositions()], wanted)
        self.assertEqual([*copy.gridPositions()], wanted)

  def graph(self) -> Q3DScatter:
    """Gives a graph, where there is OpenGL to draw it with."""
    one = Q3DScatter()
    if not one.hasContext():
      self.skipTest('there is no OpenGL here')
    return one

  @staticmethod
  def scene() -> Q3DScene:
    """Gives a scene of 200 dots by 100."""
    one = Q3DScene()
    one.setActiveCamera(Q3DCamera())
    return one

  @staticmethod
  def mouse(kind: QEvent.Type, button: Any) -> QMouseEvent:
    """Gives an event of the mouse."""
    at = QPointF(30., 40.)
    return QMouseEvent(kind, at, at, button, button, FREE)

  def test_mouse(self) -> None:
    """A button pressed asks what lies there, or turns; the wheel comes
    nearer."""
    for own in (False, True):
      with self.subTest(own=own):
        names = ('mousePressEvent', 'mouseMoveEvent', 'wheelEvent')
        base = Q3DInputHandler
        make = HandedOn.handingOn(base, *names) if own else base
        one, scene = make(), self.scene()
        one.setScene(scene)
        one.setZoomAtTargetEnabled(False)
        one.mousePressEvent(
            self.mouse(KIND.MouseButtonPress, BUTTON.LeftButton),
            QPoint(30, 40))
        self.assertEqual(scene.selectionQueryPosition(), QPoint(30, 40))
        self.assertEqual(one.inputView(), VIEW.InputViewOnPrimary)
        one.mousePressEvent(
            self.mouse(KIND.MouseButtonPress, BUTTON.MiddleButton),
            QPoint(50, 60))
        self.assertEqual(one.inputPosition(), QPoint(0, 0))
        #  With the left button held nothing turns.
        turn = scene.activeCamera().xRotation()
        one.mouseMoveEvent(
            self.mouse(KIND.MouseMove, BUTTON.LeftButton), QPoint(90, 60))
        self.assertEqual(scene.activeCamera().xRotation(), turn)
        self.assertEqual(one.inputPosition(), QPoint(0, 0))
        near = scene.activeCamera().zoomLevel()
        self.assertEqual(near, 100.)
        for delta, wanted in ((120, 102.), (120, 112.), (-240, 92.)):
          at = QPointF(5., 5.)
          one.wheelEvent(QWheelEvent(
              at, at, QPoint(), QPoint(0, delta), BUTTON.NoButton, FREE,
              Qt.ScrollPhase.NoScrollPhase, False))
          self.assertEqual(scene.activeCamera().zoomLevel(), wanted)
        if own:
          self.assertEqual({*make.taken}, {*names})

  def test_handler_that_does_nothing(self) -> None:
    """The class all handlers are built on moves nothing itself."""
    own = HandedOn.handingOn(QAbstract3DInputHandler, 'mouseMoveEvent')
    one, scene = own(), self.scene()
    one.setScene(scene)
    one.setInputPosition(QPoint(3, 4))
    turn = scene.activeCamera().xRotation()
    one.mouseMoveEvent(
        self.mouse(KIND.MouseMove, BUTTON.RightButton), QPoint(90, 60))
    self.assertEqual(own.taken, ['mouseMoveEvent'])
    self.assertEqual(one.inputPosition(), QPoint(3, 4))
    self.assertEqual(scene.activeCamera().xRotation(), turn)

  def test_fingers(self) -> None:
    """One finger asks what lies there, two move the graph away."""
    screen, states = HandedOn.screen(), QEventPoint.State
    one, scene = QTouch3DInputHandler(), self.scene()
    one.setScene(scene)
    one.setZoomAtTargetEnabled(False)

    def touch(kind: QEvent.Type, count: int) -> QTouchEvent:
      """Gives fingers. Where each lies in its window, only the window says:
      without one each lies at its corner."""
      state = (states.Released if kind == KIND.TouchEnd else states.Pressed)
      return QTouchEvent(kind, screen, FREE, [
          QEventPoint(at, state, QPointF(9., 9.), QPointF(9., 9.))
          for at in range(count)])

    one.setInputPosition(QPoint(7, 8))
    one.touchEvent(touch(KIND.TouchBegin, 1))
    self.assertEqual(one.inputPosition(), QPoint(0, 0))
    self.assertEqual(one.inputView(), VIEW.InputViewOnPrimary)
    self.assertNotEqual(scene.selectionQueryPosition(), QPoint(0, 0))
    one.touchEvent(touch(KIND.TouchEnd, 1))
    self.assertEqual(one.inputView(), VIEW.InputViewNone)
    self.assertEqual(scene.selectionQueryPosition(), QPoint(0, 0))
    #  Two fingers that came nearer by less than a jitter do nothing.
    one.setPrevDistance(5)
    one.touchEvent(touch(KIND.TouchUpdate, 2))
    self.assertEqual(scene.activeCamera().zoomLevel(), 100.)
    self.assertEqual(one.prevDistance(), 5)
    one.setPrevDistance(50)
    one.touchEvent(touch(KIND.TouchUpdate, 2))
    self.assertEqual(one.prevDistance(), 0)
    #  By the fourth root of 100, cut to a whole number.
    self.assertEqual(scene.activeCamera().zoomLevel(), 96.)

  def test_camera(self) -> None:
    """One camera takes all that another has."""
    one, other = Q3DCamera(), Q3DCamera()
    other.setMaxZoomLevel(300.)
    other.setCameraPosition(20., 30., 150.)
    other.setWrapYRotation(True)
    other.setTarget(QVector3D(.25, .5, -.5))
    self.assertNotEqual(one.xRotation(), 20.)
    one.copyValuesFrom(other)
    self.assertEqual(
        (one.xRotation(), one.yRotation(), one.zoomLevel(),
         one.maxZoomLevel(), one.wrapYRotation(), one.target()),
        (20., 30., 150., 300., True, QVector3D(.25, .5, -.5)))
