"""
TestLedgerEldritchGraph tests QGraphsView of QtGraphs, the graph itself,
written by hand on 2026-12-16 (the ledger's P95): Qt declares it in a private
header and hands its objects to a program, an eldritch class. And it tests
what was found with it (P121): a series, an axis and the slices of a pie that
go while something of Qt's still reads them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import json
import os
import re
import subprocess
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List

#  The properties that are a number or a yes or no: what Qt has at first, and
#  the getter where its name is another.
_NUMBERS = {
    'marginTop': 20, 'marginBottom': 20, 'marginLeft': 20,
    'marginRight': 20, 'axisXSmoothing': 1, 'axisYSmoothing': 1,
    'gridSmoothing': 1, 'shadowBarWidth': 2, 'shadowXOffset': 0,
    'shadowYOffset': 0, 'shadowSmoothing': 4, 'zoomSensitivity': 0.05,
}
_CHOICES = {
    'clipPlotArea': True, 'shadowVisible': False, 'zoomAreaEnabled': False,
    'dynamicLabelMargins': False,
}

#  Every class of series, made in Python.
_SERIES = '''
def make(name):
  if name == 'area':
    edge = QLineSeries(); edge.append(0, 3); edge.append(4, 3)
    out = QAreaSeries(); out.setUpperSeries(edge)
  elif name == 'bars':
    one = QBarSet('a'); one.append(3.0)
    out = QBarSeries(); out.append(one)
  elif name == 'pie':
    out = QPieSeries(); out.append('a', 1.0)
  else:
    out = {'line': QLineSeries, 'scatter': QScatterSeries,
           'spline': QSplineSeries}[name]()
    for x in range(5):
      out.append(x, 2)
  out.setHoverable(True)
  return out

'''

#  A graph that is drawn, by Qt's own renderer for the processor, and over
#  which the mouse is moved: what 'acts' prints is looked at.
_DRAWN = '''
import gc
from cutienator.QtCore import (
    QCoreApplication, QEvent, QObject, QPoint, QPointF, Qt)
from cutienator.QtGui import (
    QColor, QGuiApplication, QMouseEvent, QWheelEvent)
from cutienator.QtQml import QQmlApplicationEngine
from cutienator.QtGraphs import (
    QAreaSeries, QBarSeries, QBarSet, QGraphsTheme, QGraphsView,
    QLineSeries, QPieSeries, QScatterSeries, QSplineSeries, QValueAxis)

app = QGuiApplication([])
engine = QQmlApplicationEngine()
engine.loadData(b"""
import QtQuick
import QtGraphs
Window {
  width: 400; height: 300; visible: true; color: "white"
  property var other: null
  onOtherChanged: graph.addSeries(other)
  GraphsView {
    id: graph
    objectName: "graph"
    anchors.fill: parent
    axisX: ValueAxis { max: 4 }
    axisY: ValueAxis { max: 4 }
  }
}
""")
window = engine.rootObjects()[0]
graph = window.findChild(QObject, 'graph')
none = Qt.KeyboardModifier.NoModifier

def line(color='#ff0000', y=2):
  out = QLineSeries()
  out.append(0, y); out.append(4, y)
  out.setColor(QColor(color)); out.setWidth(20)
  return out

def middle():
  at = graph.plotArea().center()
  return int(at.x()), int(at.y())

def settle():
  for _ in range(2):
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

def color():
  for _ in range(3):
    window.requestUpdate()
    app.processEvents()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
  return window.grabWindow().pixelColor(*middle()).name()

def move(x=0, y=0):
  at = QPointF(middle()[0] + x, middle()[1] + y)
  QCoreApplication.sendEvent(window, QMouseEvent(
      QEvent.Type.MouseMove, at, at, Qt.MouseButton.NoButton,
      Qt.MouseButton.NoButton, none))
  app.processEvents()
%s
empty = color()
%s
print('ends', flush=True)
'''


def _app() -> Any:
  """Gives the application of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchGraph(BaseTest):
  """Tests of the graph of QtGraphs."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application and the one engine of the tests."""
    for partName in ('QtQuick', 'QtGraphs', 'QtQml'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    cls.app = _app()
    from cutienator.QtQml import QQmlEngine
    cls.engine = QQmlEngine()
    cls._create('GraphsView { }')

  @classmethod
  def _component(cls, text: str) -> Any:
    """Gives a component of QML, with what a graph needs brought in."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent
    out = QQmlComponent(cls.engine)
    words = 'import QtQuick\nimport QtGraphs\n%s' % text
    out.setData(words.encode(), QUrl())
    return out

  @classmethod
  def _create(cls, text: str) -> Any:
    """Gives the object QML makes of a text."""
    component = cls._component(text)
    out = component.create()
    if out is None:
      raise SkipTest('QML of this Qt: %s' % component.errorString())
    return out

  def _graph(self, inside: str = '') -> Any:
    """Gives a graph with two axes."""
    return self._create(
        'GraphsView { width: 400; height: 300\n'
        'axisX: ValueAxis { max: 4 }\naxisY: ValueAxis { max: 4 }\n'
        '%s }' % inside)

  @staticmethod
  def _settle() -> None:
    """Has Qt remove what it was asked to."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def _noted(self, sender: Any, *names: str) -> List[Any]:
    """Gives a list each signal named writes its name into."""
    notes = []

    def noting(name: str) -> Callable:
      """Gives the function of one signal."""
      def note(*args: Any) -> None:
        """Writes the name down."""
        notes.append(name)
      return note

    for name in names:
      getattr(sender, name).connect(noting(name))
    return notes

  def _drawn(self, acts: str) -> List[str]:
    """Runs a program of its own that draws a graph, and gives what it
    prints before its last word."""
    environ = {key: value for key, value in os.environ.items()
               if key not in ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY')}
    environ.update(QT_QPA_PLATFORM='offscreen', QT_QUICK_BACKEND='software')
    done = subprocess.run(
        [sys.executable, '-B', '-c', _DRAWN % (_SERIES, acts)], env=environ,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    self.assertEqual(done.returncode, 0, done.stderr.decode()[-2000:])
    lines = done.stdout.decode().split('\n')
    self.assertEqual(lines[-2], 'ends')
    return lines[:-2]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FILES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_is_eldritch(self) -> None:
    """A program cannot make one by its name."""
    from cutienator import QtGraphs
    from cutienator.QtQuick import QQuickItem
    cls = QtGraphs.QGraphsView
    self.assertIn('QGraphsView', dir(QtGraphs))
    self.assertEqual(cls.__bases__[0], QQuickItem)
    for args in ((), (None,)):
      with self.assertRaises(EldritchError):
        cls(*args)

  def test_each_ritual_is_used(self) -> None:
    """The ritual file, its sigil file and the class file name the same
    rituals."""
    import cutienator
    here = os.path.dirname(cutienator.__file__)
    stem = os.path.join(
        here, 'occult', 'rituals', 'QtGraphsRituals', 'q_graphs_view')
    with open('%s.json' % stem) as file:
      sigils = {*json.load(file)['sigils']}
    with open('%s.cpp' % stem) as file:
      written = {*re.findall(r'\b(ritual_\w+)\(\n', file.read())}
    with open('%s.cpp' % stem) as file:
      written |= {*re.findall(r'\b(ritual_\w+)\(\w', file.read())}
    path = os.path.join(here, 'QtGraphs', '_q_graphs_view.py')
    with open(path) as file:
      named = {*re.findall(r"'(ritual_\w+)'", file.read())}
    self.assertEqual(len(sigils), 93)
    self.assertEqual(sigils, written)
    self.assertEqual(sigils, named)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE GRAPH  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_qml_hands_it_out(self) -> None:
    """What QML makes of 'GraphsView' is a QGraphsView, and a series of it
    gives it too."""
    from cutienator.QtGraphs import QGraphsView, QLineSeries
    graph = self._graph('LineSeries { objectName: "one" }')
    self.assertIs(type(graph), QGraphsView)
    series, = graph.getSeriesList()
    self.assertIs(type(series), QLineSeries)
    self.assertIs(series.graph(), graph)
    self.assertIsNone(QLineSeries().graph())
    self.assertEqual((graph.width(), graph.height()), (400, 300))

  def test_the_numbers(self) -> None:
    """Each is what Qt has at first, and set; its signal is sent for
    another one alone."""
    graph = self._graph()
    for name, first in _NUMBERS.items():
      with self.subTest(name=name):
        signal = '%sChanged' % name
        notes = self._noted(graph, signal)
        get = getattr(graph, name)
        put = getattr(graph, 'set%s%s' % (name[0].upper(), name[1:]))
        self.assertAlmostEqual(get(), first, 5)
        put(7)
        put(7.0)
        self.assertEqual(get(), 7.0)
        self.assertEqual(notes, [signal])
        for wrong in (None, 'a'):
          with self.assertRaises(DispatchException):
            put(wrong)

  def test_the_choices(self) -> None:
    """So is each yes or no."""
    graph = self._graph()
    for name, first in _CHOICES.items():
      with self.subTest(name=name):
        signal = '%sChanged' % name
        notes = self._noted(graph, signal)
        getter = {'shadowVisible': 'isShadowVisible'}.get(name, name)
        get = getattr(graph, getter)
        put = getattr(graph, 'set%s%s' % (name[0].upper(), name[1:]))
        self.assertIs(get(), first)
        put(not first)
        put(not first)
        self.assertIs(get(), not first)
        self.assertEqual(notes, [signal])
    graph.setUseCanvasPainter(graph.useCanvasPainter())
    self.assertIsInstance(graph.useCanvasPainter(), bool)

  def test_the_other_properties(self) -> None:
    """The color, the orientation and the two styles."""
    from cutienator.QtCore import Qt
    from cutienator.QtGraphs import QGraphsView
    graph = self._graph()
    notes = self._noted(
        graph, 'shadowColorChanged', 'orientationChanged',
        'zoomStyleChanged', 'panStyleChanged')
    self.assertEqual(graph.shadowColor().name(), '#000000')
    graph.setShadowColor('tomato')
    self.assertEqual(graph.shadowColor().name(), '#ff6347')
    self.assertIs(graph.orientation(), Qt.Orientation.Vertical)
    graph.setOrientation(Qt.Orientation.Horizontal)
    self.assertIs(graph.orientation(), Qt.Orientation.Horizontal)
    zoom, pan = QGraphsView.ZoomStyle, QGraphsView.PanStyle
    self.assertIs(graph.zoomStyle(), zoom.NULL)
    graph.setZoomStyle('Center')
    self.assertIs(graph.zoomStyle(), zoom.Center)
    self.assertIs(graph.panStyle(), pan.NULL)
    graph.setPanStyle(pan.Drag)
    self.assertIs(graph.panStyle(), pan.Drag)
    self.assertEqual([int(one) for one in (*zoom, *pan)], [0, 1, 0, 1])
    self.assertEqual(notes, [
        'shadowColorChanged', 'orientationChanged', 'zoomStyleChanged',
        'panStyleChanged'])
    with self.assertRaises(DispatchException):
      graph.setZoomStyle(None)

  def test_the_plot_area(self) -> None:
    """It is what the margins leave, and its signal says so."""
    graph = self._graph()
    notes = self._noted(graph, 'plotAreaChanged')
    before = graph.plotArea()
    graph.setMarginRight(graph.marginRight() + 100)
    self.assertEqual(graph.plotArea().width(), before.width() - 100)
    self.assertEqual(notes, ['plotAreaChanged'])

  def test_each_signal_is_emitted_by_a_program(self) -> None:
    """A program emits every one of the 29."""
    from cutienator.QtCore import QPointF
    from cutienator.QtGraphs import QGraphsView
    graph = self._graph()
    names = QGraphsView.__qt_signals__
    self.assertEqual(len(names), 29)
    given = dict()  # type: Dict[str, Any]
    for name in names:
      getattr(graph, name).connect(
          lambda *args, name=name: given.setdefault(name, args))
      count = {'hoverEnter': 3, 'hover': 3, 'hoverExit': 2}.get(name, 0)
      values = ('red', QPointF(1, 2), QPointF(3, 4))[:count]
      getattr(graph, name).emit(*values)
    self.assertEqual({*given}, {*names})
    name, position, value = given['hover']
    self.assertEqual((name, position.x(), value.y()), ('red', 1.0, 4.0))
    self.assertEqual(len(given['hoverExit']), 2)
    self.assertEqual(given['themeChanged'], ())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  ITS SERIES # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_series_of_python(self) -> None:
    """One is added, inserted, found and removed."""
    from cutienator.QtGraphs import QLineSeries
    graph = self._graph()
    one, two = QLineSeries(), QLineSeries()
    graph.addSeries(one)
    self.assertIs(one.graph(), graph)
    graph.insertSeries(0, two)
    self.assertEqual([*graph.getSeriesList()], [two, one])
    graph.addSeries(two)
    self.assertEqual([*graph.getSeriesList()], [one, two])
    self.assertTrue(graph.hasSeries(one))
    self.assertFalse(graph.hasSeries(graph))
    graph.removeSeries(one)
    self.assertIsNone(one.graph())
    for index in (-1, 1, 99):
      graph.removeSeries(index)
    self.assertEqual([*graph.getSeriesList()], [two])
    graph.removeSeries(0)
    self.assertEqual([*graph.getSeriesList()], [])
    graph.removeSeries(one)

  def test_the_list_of_qml(self) -> None:
    """'seriesList' is the same series, and changed by a program."""
    from cutienator.QtGraphs import QLineSeries
    graph = self._graph()
    one, two = QLineSeries(), QLineSeries()
    graph.addSeries(one)
    listed = graph.seriesList()
    listed.append(two)
    self.assertEqual([*listed], [one, two])
    for wrong in (None, graph):
      with self.assertRaises(TypeException):
        listed.append(wrong)
    listed.clear()
    self.assertEqual([*graph.getSeriesList()], [])
    self.assertIsNone(one.graph())

  def test_a_place_that_is_not_there(self) -> None:
    """Qt inserts past the end without looking, which ended the
    program."""
    from cutienator.QtGraphs import QLineSeries
    graph = self._graph()
    for index in (-1, 1, 99, 2 ** 70):
      with self.subTest(index=index):
        with self.assertRaises(IndexError):
          graph.insertSeries(index, QLineSeries())
    for wrong in (None, graph, 3):
      with self.assertRaises(DispatchException):
        graph.addSeries(wrong)

  def test_a_series_is_in_one_graph(self) -> None:
    """Adding it to another takes it out of the first, which else went on
    reading it once it was gone."""
    from cutienator.QtGraphs import QLineSeries
    first, second = self._graph(), self._graph()
    series = QLineSeries()
    first.addSeries(series)
    second.addSeries(series)
    self.assertFalse(first.hasSeries(series))
    self.assertIs(series.graph(), second)
    with self.assertRaises(ValueError):
      first.removeSeries(series)
    first.insertSeries(0, series)
    self.assertFalse(second.hasSeries(series))
    series.deleteLater()
    self._settle()
    self.assertEqual(len(first.getSeriesList()), 0)
    self.assertEqual(len(second.getSeriesList()), 0)

  def test_how_long_a_series_stays(self) -> None:
    """The graph keeps one nothing else holds until it is removed, or the
    graph is gone."""
    from cutienator.QtGraphs import QLineSeries
    graph, gone = self._graph(), []

    def noted(name: str) -> Any:
      """Gives a series that writes its name down as it goes."""
      out = QLineSeries()
      out.destroyed.connect(lambda *_: gone.append(name))
      return out

    graph.addSeries(noted('one'))
    graph.insertSeries(0, noted('two'))
    self._settle()
    self.assertEqual(gone, [])
    graph.removeSeries(0)
    self._settle()
    self.assertEqual(gone, ['two'])
    graph.deleteLater()
    self._settle()
    self._settle()
    self.assertEqual(gone, ['two', 'one'])
    with self.assertRaises(RuntimeError):
      graph.getSeriesList()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  ITS THEME, ITS AXES, ITS BOX # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_theme(self) -> None:
    """One is set, kept while it is set, and taken out as it goes: the
    graph has its own again."""
    from cutienator.QtGraphs import QGraphsTheme
    graph, gone = self._graph(), []
    own = graph.theme()
    self.assertIs(type(own), QGraphsTheme)
    self.assertIs(own.parent(), graph)
    with self.assertRaises(RuntimeError):
      own.deleteLater()
    theme = QGraphsTheme()
    theme.destroyed.connect(lambda *_: gone.append(1))
    notes = self._noted(graph, 'themeChanged')
    graph.setTheme(theme)
    self.assertIs(graph.theme(), theme)
    del theme
    self._settle()
    self.assertEqual(gone, [])
    graph.theme().deleteLater()
    self._settle()
    self.assertEqual(gone, [1])
    self.assertIs(graph.theme(), own)
    self.assertEqual(notes, ['themeChanged'] * 2)
    graph.setTheme(None)
    self.assertIs(graph.theme(), own)

  def test_a_theme_of_two_graphs(self) -> None:
    """Both let go of it."""
    from cutienator.QtGraphs import QGraphsTheme
    first, second, theme = self._graph(), self._graph(), QGraphsTheme()
    first.setTheme(theme)
    second.setTheme(theme)
    theme.deleteLater()
    self._settle()
    for graph in (first, second):
      self.assertIs(graph.theme().parent(), graph)

  def test_the_axes(self) -> None:
    """Each is given, set and taken out, and leaves the graph as it
    goes."""
    from cutienator.QtCore import Qt
    from cutienator.QtGraphs import QValueAxis
    graph = self._graph()
    self.assertIs(type(graph.axisX()), QValueAxis)
    self.assertEqual(graph.axisX().max(), 4.0)
    notes = self._noted(graph, 'axisXChanged', 'axisYChanged')
    axis = QValueAxis()
    graph.setAxisY(axis)
    self.assertIs(graph.axisY(), axis)
    self.assertEqual(axis.alignment(), Qt.AlignmentFlag.AlignLeft)
    graph.setAxisX(None)
    self.assertIsNone(graph.axisX())
    self.assertEqual(notes, ['axisYChanged', 'axisXChanged'])
    axis.deleteLater()
    self._settle()
    self.assertIsNone(graph.axisY())

  def test_an_axis_of_two_graphs(self) -> None:
    """Qt tells the last graph alone that it goes: the first went on
    reading it."""
    from cutienator.QtGraphs import QValueAxis
    first, second, axis = self._graph(), self._graph(), QValueAxis()
    first.setAxisX(axis)
    second.setAxisX(axis)
    second.deleteLater()
    self._settle()
    self.assertIs(first.axisX(), axis)
    axis.deleteLater()
    self._settle()
    self.assertIsNone(first.axisX())

  def test_the_axes_of_a_series(self) -> None:
    """A series in no graph lets go of an axis that goes too."""
    from cutienator.QtGraphs import QLineSeries, QValueAxis
    series, one, two = QLineSeries(), QValueAxis(), QValueAxis()
    series.setAxisX(one)
    series.setAxisY(two)
    self.assertIs(series.axisX(), one)
    one.deleteLater()
    self._settle()
    self.assertIsNone(series.axisX())
    self.assertIs(series.axisY(), two)
    self._graph().addSeries(series)
    two.deleteLater()
    self._settle()
    self.assertIsNone(series.axisY())

  def test_the_box(self) -> None:
    """A component that makes an item makes it, and any other is
    refused: it ended the program."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import QQmlComponent
    graph = self._graph()
    self.assertIsNone(graph.zoomAreaDelegate())
    for wrong in (
        QQmlComponent(self.engine), self._component('QtObject { }'),
        self._component('Rectangle { nothing: 1 }'),
        self._component('Rectangle { required property int there }')):
      with self.assertRaises(ValueError):
        graph.setZoomAreaDelegate(wrong)
    self.assertIsNone(graph.zoomAreaDelegate())
    right = self._component('Rectangle { objectName: "box" }')
    graph.setZoomAreaDelegate(right)
    self.assertIs(graph.zoomAreaDelegate(), right)
    self.assertIsNotNone(graph.findChild(QObject, 'box'))
    right.deleteLater()
    self._settle()
    self.assertIsNone(graph.zoomAreaDelegate())
    graph.setZoomAreaDelegate(None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PLACES AND VALUES  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_place_asked_too_early(self) -> None:
    """A series in no graph, and a graph that never had an axis: each
    ended the program."""
    from cutienator.QtGraphs import QCustomSeries, QLineSeries
    line, custom = QLineSeries(), QCustomSeries()
    with self.assertRaises(RuntimeError):
      line.dataPointCoordinatesAt(1, 1)
    self.assertEqual((custom.mapX(3), custom.mapY(4)), (3.0, 4.0))
    graph = self._create('GraphsView { }')
    for what in (graph.mapX, graph.mapY):
      with self.assertRaises(ValueError):
        what(custom, 1)
    graph.addSeries(line)
    graph.addSeries(custom)
    for what, args in (
        (line.dataPointCoordinatesAt, (1, 1)),
        (graph.getDataPointCoordinates, (line, 1, 1)),
        (graph.mapX, (custom, 1)), (graph.mapY, (custom, 1)),
        (custom.mapX, (1,)), (custom.mapY, (1,))):
      with self.subTest(what=what.__name__):
        with self.assertRaises(RuntimeError):
          what(*args)

  def test_places_and_values(self) -> None:
    """The middle of the graph is the middle of both axes."""
    from cutienator.QtCore import QMap, QVariant
    from cutienator.QtGraphs import QCustomSeries, QLineSeries
    graph, line, custom = self._graph(), QLineSeries(), QCustomSeries()
    graph.addSeries(line)
    custom.append(QMap[str, QVariant]({'x': QVariant(1)}))
    graph.addSeries(custom)
    graph.ensurePolished()
    area = graph.plotArea()
    point = line.dataPointCoordinatesAt(area.width() / 2, area.height() / 2)
    self.assertAlmostEqual(point.x(), 2.0, 4)
    self.assertAlmostEqual(point.y(), 2.0, 4)
    self.assertAlmostEqual(custom.mapX(2), area.width() / 2, 3)
    self.assertAlmostEqual(graph.mapY(custom, 2), area.height() / 2, 3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PIES # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_pie_leaves_its_graph(self) -> None:
    """Qt removes its slices then: the pie is empty, and filled again."""
    from cutienator.QtGraphs import QPieSeries
    graph, other, pie = self._graph(), self._graph(), QPieSeries()
    piece = pie.append('a', 1.0)
    graph.addSeries(pie)
    pie.append('b', 1.0)
    for what, args in ((other.addSeries, (pie,)),
                       (other.insertSeries, (0, pie))):
      with self.assertRaises(ValueError):
        what(*args)
    self.assertEqual(pie.count(), 2)
    graph.removeSeries(pie)
    self.assertEqual((pie.count(), len(pie.slices())), (0, 0))
    with self.assertRaises(RuntimeError):
      piece.label()
    pie.append('c', 1.0)
    other.addSeries(pie)
    self.assertEqual(pie.count(), 1)

  def test_the_graph_of_a_pie_goes(self) -> None:
    """The slices go with it, those of later too, and the pie stays."""
    from cutienator.QtGraphs import QPieSeries
    graph, pie = self._graph(), QPieSeries()
    pie.append('a', 1.0)
    graph.addSeries(pie)
    pie.append('b', 1.0)
    graph.deleteLater()
    self._settle()
    self.assertIsNone(pie.graph())
    self.assertEqual((pie.count(), len(pie.slices())), (0, 0))
    pie.append('c', 1.0)
    self.assertEqual(pie.count(), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DRAWN  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_graph_draws_a_series_of_python(self) -> None:
    """It is seen while it is in the graph."""
    lines = self._drawn("""
red, blue = line(), line('#0000ff')
graph.addSeries(red)
print(color())
graph.addSeries(blue)
blue.setZValue(3)
print(color())
graph.removeSeries(blue)
print(color())
graph.removeSeries(red)
print(color() == empty)
""")
    self.assertEqual(lines, ['#ff0000', '#0000ff', '#ff0000', 'True'])

  def test_each_class_of_series_is_drawn_twice(self) -> None:
    """Put in, taken out and put in again: a spline that Python made ended
    the program at once, and a pie the second time."""
    lines = self._drawn("""
for name in ('area', 'bars', 'scatter', 'spline', 'pie'):
  series = make(name)
  for _ in range(2):
    if name == 'pie' and not series.count():
      series.append('b', 1.0)
    graph.addSeries(series)
    print(name, color() != empty, flush=True)
    graph.removeSeries(series)
    print(name, color() == empty, flush=True)
""")
    self.assertEqual(lines, [
        '%s True' % name for name in (
            'area', 'bars', 'scatter', 'spline', 'pie') for _ in range(4)])

  def test_the_edge_of_an_area_is_a_spline_of_python(self) -> None:
    """Its curve is found before the area has it."""
    lines = self._drawn("""
area, edge = QAreaSeries(), QSplineSeries()
for x in range(5):
  edge.append(x, 3)
area.setColor(QColor('#00ff00'))
area.setUpperSeries(edge)
area.setLowerSeries(None)
graph.addSeries(area)
print(color(), len(edge.getControlPoints()))
""")
    self.assertEqual(lines, ['#00ff00 8'])

  def test_the_pointer_over_a_series(self) -> None:
    """The graph tells what the pointer is over, and the wheel zooms."""
    lines = self._drawn("""
graph.hoverEnter.connect(lambda name, at, value: print(
    'in', name, round(value.x()), round(value.y())))
graph.hoverExit.connect(lambda name, at: print('out', name))
series = line()
series.setName('red'); series.setHoverable(True)
graph.addSeries(series)
graph.setZoomStyle('Center')
color()
move(); move(0, -60)
before = graph.axisX().zoom()
at = QPointF(*middle())
QCoreApplication.sendEvent(window, QWheelEvent(
    at, at, QPoint(0, 0), QPoint(0, 120), Qt.MouseButton.NoButton, none,
    Qt.ScrollPhase.NoScrollPhase, False))
print(graph.axisX().zoom() != before)
""")
    self.assertEqual(lines, ['in red 2 2', 'out red', 'True'])

  def test_a_series_goes_under_the_pointer(self) -> None:
    """Qt tells what draws a series of its end too late: the next move of
    the mouse ended the program, for each of these six."""
    lines = self._drawn("""
for name in ('line', 'area', 'bars', 'scatter', 'spline', 'pie'):
  series = make(name)
  graph.addSeries(series)
  color()
  move(); move(1)
  series.deleteLater()
  del series
  settle()
  move(); move(1)
  print(name, color() == empty, len(graph.getSeriesList()), flush=True)
""")
    self.assertEqual(lines, ['%s True 0' % name for name in (
        'line', 'area', 'bars', 'scatter', 'spline', 'pie')])

  def test_a_series_goes_another_way(self) -> None:
    """With its parent; as Python lets go of one QML put in; and taken out
    under the pointer, and gone after."""
    lines = self._drawn("""
for name in ('line', 'bars', 'pie'):
  holder, series = QObject(), make(name)
  series.setParent(holder)
  graph.addSeries(series)
  color(); move()
  holder.deleteLater()
  settle()
  move(1)
  series = make(name)
  window.setProperty('other', series)
  print(name, series.graph() is graph, flush=True)
  color(); move()
  series = None
  settle()
  move(1)
  series = make(name)
  graph.addSeries(series)
  color(); move()
  graph.removeSeries(series)
  series.deleteLater()
  settle()
  move(1)
  print(name, color() == empty, len(graph.getSeriesList()), flush=True)
""")
    self.assertEqual(lines, [
        word % name for name in ('line', 'bars', 'pie')
        for word in ('%s True', '%s True 0')])

  def test_a_series_of_qml_goes(self) -> None:
    """One QML made has no class of cutienator's in C++: it leaves its
    graph as Qt removes it."""
    from cutienator.QtGraphs import QLineSeries
    graph = self._graph('LineSeries { }\nPieSeries { PieSlice { } }')
    line, pie = graph.getSeriesList()
    self.assertIs(type(line), QLineSeries)
    line.deleteLater()
    pie.deleteLater()
    self.assertEqual((len(graph.getSeriesList()), pie.count()), (2, 1))
    self._settle()
    self.assertEqual(len(graph.getSeriesList()), 0)

  def test_the_pointer_leaves_first(self) -> None:
    """A series taken out under the pointer is told so, its bars keep
    whether they can be hovered, and nobody hears of the step between."""
    lines = self._drawn("""
series = make('bars')
series.hoverableChanged.connect(lambda: print('hoverable'))
series.hoverExit.connect(lambda *_: print('left'))
graph.addSeries(series)
color(); move()
print(series.isHovered())
graph.removeSeries(series)
print(series.isHovered(), series.isHoverable(), series.count())
""")
    self.assertEqual(lines, ['True', 'left', 'False True 1'])
