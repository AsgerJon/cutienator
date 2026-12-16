"""
TestLedgerEldritchGradient tests the gradients of Qt Quick, written by hand
on 2026-12-16 (the ledger's P95): QQuickGradientStop and QQuickGradient of
QtQuick, QQuickShapeGradient and the three built on it of QtQuickShapes, and
the functions of QAreaSeries of QtGraphs that give and take them. Qt declares
the six in private headers and hands their objects to a program: eldritch
classes. And it tests what was found with them (P119): an object of a class
whose name two packages have is of the class of its own package.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import importlib
import json
import os
import re
import subprocess
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest, mock

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import CuteMixin, EldritchError
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  Where each class is, and its ritual file.
_CLASSES = (
    ('QtQuick', 'QQuickGradientStop', 'q_quick_gradient_stop', 4),
    ('QtQuick', 'QQuickGradient', 'q_quick_gradient', 8),
    ('QtQuickShapes', 'QQuickShapeGradient', 'q_quick_shape_gradient', 3),
    ('QtQuickShapes', 'QQuickShapeLinearGradient',
     'q_quick_shape_linear_gradient', 12),
    ('QtQuickShapes', 'QQuickShapeRadialGradient',
     'q_quick_shape_radial_gradient', 18),
    ('QtQuickShapes', 'QQuickShapeConicalGradient',
     'q_quick_shape_conical_gradient', 9),
)

#  The numbers of each gradient a program meets, in the order Qt has them.
_NUMBERS = {
    'LinearGradient': ('x1', 'y1', 'x2', 'y2'),
    'RadialGradient': (
        'centerX', 'centerY', 'centerRadius', 'focalX', 'focalY',
        'focalRadius'),
    'ConicalGradient': ('centerX', 'centerY', 'angle'),
}

#  The two stops most tests use, the later one first.
_STOPS = ('GradientStop { position: 1.0; color: "#0000ff" }\n'
          'GradientStop { position: 0.25; color: "#ff0000" }\n')

#  A graph that is drawn, by Qt's own renderer for the processor: two areas,
#  one above the other, the first filled with a gradient. Each of 'acts' is
#  run and the color at a place in each area printed after it.
_DRAWN = '''
import gc
from cutienator.QtCore import QCoreApplication, QEvent, QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtQml import QQmlApplicationEngine

app = QGuiApplication([])
engine = QQmlApplicationEngine()
engine.loadData(b"""
import QtQuick
import QtQuick.Shapes
import QtGraphs
Window {
  width: 400; height: 300; visible: true; color: "white"
  property bool dropped: false
  onDroppedChanged: graph.removeSeries(one)
  GraphsView {
    id: graph
    anchors.fill: parent
    axisX: ValueAxis { max: 4 }
    axisY: ValueAxis { max: 4 }
    AreaSeries {
      id: one
      objectName: "one"
      gradient: LinearGradient {
        y2: 300
        GradientStop { position: 0; color: "red" }
        GradientStop { position: 1; color: "red" }
      }
      upperSeries: LineSeries {
        XYPoint { x: 0; y: 4 } XYPoint { x: 4; y: 4 }
      }
    }
    AreaSeries {
      objectName: "two"
      upperSeries: LineSeries {
        XYPoint { x: 0; y: 1 } XYPoint { x: 4; y: 1 }
      }
    }
  }
}
""")
window = engine.rootObjects()[0]
one = window.findChild(QObject, 'one')
two = window.findChild(QObject, 'two')

def draw():
  for _ in range(3):
    window.requestUpdate()
    app.processEvents()
  picture = window.grabWindow()
  print(picture.pixelColor(200, 60).name(),
        picture.pixelColor(200, 235).name(), flush=True)

def settle():
  for _ in range(2):
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

draw()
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


class TestLedgerEldritchGradient(BaseTest):
  """Tests of the gradients of Qt Quick."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application and the one engine of the tests."""
    for partName in ('QtQuick', 'QtQuickShapes', 'QtGraphs', 'QtQml'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    cls.app = _app()
    from cutienator.QtQml import QQmlEngine
    cls.engine = QQmlEngine()
    cls._create('import QtQuick.Shapes\nimport QtGraphs\nLineSeries { }')

  @classmethod
  def _create(cls, text: str) -> Any:
    """Gives the object QML makes of a text."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent
    component = QQmlComponent(cls.engine)
    component.setData(text.encode(), QUrl())
    out = component.create()
    if out is None:
      raise SkipTest('QML of this Qt: %s' % component.errorString())
    return out

  def _make(self, text: str) -> Any:
    """Gives the object QML makes of one element, with what a gradient and
    a series need brought in."""
    return self._create('import QtQuick\nimport QtQuick.Shapes\n'
                        'import QtGraphs\n%s' % text)

  def _linear(self) -> Any:
    """Gives a linear gradient of two colors."""
    return self._make('LinearGradient { x1: 1; y1: 2; x2: 30; y2: 40\n'
                      '%s}' % _STOPS)

  def _area(self) -> Any:
    """Gives an area series with a gradient written inside of it."""
    return self._make('AreaSeries { gradient: LinearGradient { %s } }'
                      % _STOPS)

  @staticmethod
  def _settle() -> None:
    """Has Qt remove what it was asked to."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _seen(gradient: Any) -> List[Tuple[float, str]]:
    """Gives where each color is and its name."""
    return [(at, color.name()) for at, color in gradient.gradientStops()]

  def _noted(self, sender: Any, *names: str) -> List[str]:
    """Gives a list each signal named writes its name into."""
    notes = []

    def noting(name: str) -> Callable:
      """Gives the function of one signal."""
      def note() -> None:
        """Writes the name down."""
        notes.append(name)
      return note

    for name in names:
      getattr(sender, name).connect(noting(name))
    return notes

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FILES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_class_is_eldritch(self) -> None:
    """A program cannot make one by its name."""
    for partName, name, _, __ in _CLASSES:
      with self.subTest(name=name):
        package = importlib.import_module('cutienator.%s' % partName)
        cls = getattr(package, name)
        self.assertIn(name, dir(package))
        self.assertEqual(cls.__name__, name)
        for args in ((), (None,)):
          with self.assertRaises(EldritchError):
            cls(*args)

  def test_each_is_built_on_what_qt_builds_it_on(self) -> None:
    """The order of the classes is that of Qt."""
    from cutienator.QtCore import QObject
    from cutienator.QtQuick import QQuickGradient, QQuickGradientStop
    from cutienator import QtQuickShapes
    self.assertEqual(QQuickGradientStop.__bases__[0], QObject)
    self.assertEqual(QQuickGradient.__bases__[0], QObject)
    shape = QtQuickShapes.QQuickShapeGradient
    self.assertEqual(shape.__bases__[0], QQuickGradient)
    for name in ('Linear', 'Radial', 'Conical'):
      cls = getattr(QtQuickShapes, 'QQuickShape%sGradient' % name)
      self.assertEqual(cls.__bases__[0], shape)

  def test_each_ritual_is_used(self) -> None:
    """A ritual file, its sigil file and its class file name the same
    rituals."""
    import cutienator
    here = os.path.dirname(cutienator.__file__)
    for partName, name, stem, count in _CLASSES:
      with self.subTest(name=name):
        folder = os.path.join(
            here, 'occult', 'rituals', '%sRituals' % partName)
        with open(os.path.join(folder, '%s.json' % stem)) as file:
          sigils = {*json.load(file)['sigils']}
        with open(os.path.join(folder, '%s.cpp' % stem)) as file:
          written = {*re.findall(r'\b(ritual_\w+)\(', file.read())}
        with open(os.path.join(here, partName, '_%s.py' % stem)) as file:
          named = {*re.findall(r"'(ritual_\w+)'", file.read())}
        self.assertEqual(len(sigils), count)
        self.assertEqual(sigils, written)
        self.assertEqual(sigils, named)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE GRADIENTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_series_gives_the_gradient_qml_made(self) -> None:
    """It is of the class QML made it of, and one object each time."""
    from cutienator.QtGraphs import QAreaSeries
    from cutienator.QtQuickShapes import QQuickShapeLinearGradient
    series = self._area()
    self.assertIs(type(series), QAreaSeries)
    gradient = series.gradient()
    self.assertIs(type(gradient), QQuickShapeLinearGradient)
    self.assertIs(series.gradient(), gradient)
    self.assertIs(gradient.parent(), series)
    self.assertIsNone(series.selectedGradient())

  def test_the_numbers_of_each(self) -> None:
    """Each number is given as QML set it, and set; its signal and
    'updated' are sent for another number alone."""
    for element, names in _NUMBERS.items():
      written = '; '.join(
          '%s: %d' % (name, at + 1) for at, name in enumerate(names))
      gradient = self._make('%s { %s }' % (element, written))
      self.assertEqual(
          type(gradient).__name__, 'QQuickShape%s' % element)
      for at, name in enumerate(names):
        with self.subTest(element=element, name=name):
          changed = '%sChanged' % name
          notes = self._noted(gradient, changed, 'updated')
          put = getattr(gradient, 'set%s%s' % (name[0].upper(), name[1:]))
          self.assertEqual(getattr(gradient, name)(), at + 1.0)
          put(at + 50.5)
          self.assertEqual(getattr(gradient, name)(), at + 50.5)
          self.assertEqual(notes, [changed, 'updated'])
          put(at + 50.5)
          self.assertEqual(notes, [changed, 'updated'])
          getattr(gradient, changed).emit()
          self.assertEqual(notes, [changed, 'updated', changed])
          for wrong in (None, '7', gradient):
            with self.assertRaises(DispatchException):
              put(wrong)

  def test_the_spread(self) -> None:
    """What is drawn past the colors, a member of 'SpreadMode'."""
    from cutienator.QtQuickShapes import QQuickShapeGradient
    modes = QQuickShapeGradient.SpreadMode
    self.assertEqual(
        [(one.name, one.value) for one in modes],
        [('PadSpread', 0), ('ReflectSpread', 1), ('RepeatSpread', 2)])
    self.assertIs(QQuickShapeGradient.PadSpread, modes.PadSpread)
    gradient = self._linear()
    self.assertIs(gradient.spread(), modes.PadSpread)
    notes = self._noted(gradient, 'spreadChanged', 'updated')
    gradient.setSpread(modes.ReflectSpread)
    gradient.setSpread(modes.ReflectSpread)
    self.assertIs(gradient.spread(), modes.ReflectSpread)
    self.assertEqual(notes, ['spreadChanged', 'updated'])
    gradient.spreadChanged.emit()
    self.assertEqual(notes, ['spreadChanged', 'updated', 'spreadChanged'])
    for wrong in (None, 7, 'no'):
      with self.assertRaises(DispatchException):
        gradient.setSpread(wrong)

  def test_the_orientation(self) -> None:
    """Which way the colors of a Rectangle go, a member of
    'Orientation', with the numbers of 'Qt.Orientation'."""
    from cutienator.QtCore import Qt
    from cutienator.QtQuick import QQuickGradient
    rectangle = self._make(
        'Rectangle { gradient: Gradient { objectName: "it"\n'
        'orientation: Gradient.Horizontal\n%s } }' % _STOPS)
    gradient = rectangle.children()[0]
    self.assertIs(type(gradient), QQuickGradient)
    ways = QQuickGradient.Orientation
    self.assertIs(gradient.orientation(), ways.Horizontal)
    self.assertIs(QQuickGradient.Vertical, ways.Vertical)
    self.assertEqual(ways.Vertical.value, Qt.Orientation.Vertical.value)
    self.assertEqual(
        ways.Horizontal.value, Qt.Orientation.Horizontal.value)
    notes = self._noted(gradient, 'orientationChanged', 'updated')
    gradient.setOrientation(ways.Vertical)
    gradient.setOrientation(ways.Vertical)
    self.assertIs(gradient.orientation(), ways.Vertical)
    self.assertEqual(notes, ['orientationChanged', 'updated'])
    gradient.orientationChanged.emit()
    self.assertEqual(notes[2:], ['orientationChanged'])
    with self.assertRaises(DispatchException):
      gradient.setOrientation(None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE STOPS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_colors_in_their_order(self) -> None:
    """'gradientStops' has the lowest position first, 'stops' the order
    they were put in."""
    gradient = self._linear()
    self.assertEqual(
        self._seen(gradient), [(0.25, '#ff0000'), (1.0, '#0000ff')])
    stops = gradient.stops()
    self.assertEqual([stop.position() for stop in stops], [1.0, 0.25])
    #  A color given is a copy.
    gradient.gradientStops()[0][1].setRed(0)
    self.assertEqual(self._seen(gradient)[0], (0.25, '#ff0000'))

  def test_a_stop_is_changed(self) -> None:
    """Its gradient says that it is to be drawn anew."""
    from cutienator.QtGui import QColor
    from cutienator.QtQuick import QQuickGradientStop
    gradient = self._linear()
    stop = gradient.stops()[0]
    self.assertIs(type(stop), QQuickGradientStop)
    self.assertIs(stop.parent(), gradient)
    notes = self._noted(gradient, 'updated')
    stop.setColor(QColor(1, 2, 3))
    self.assertEqual(stop.color().name(), '#010203')
    stop.setColor('lime')
    self.assertEqual(stop.color().name(), '#00ff00')
    stop.setPosition(0.5)
    self.assertEqual(stop.position(), 0.5)
    self.assertEqual(notes, ['updated'] * 3)
    for call in (stop.setColor, stop.setPosition):
      with self.assertRaises(DispatchException):
        call(None)

  def test_the_list_of_stops_is_changed(self) -> None:
    """A stop QML made for the program is put in, and stays."""
    gradient = self._linear()
    stops = gradient.stops()
    stops.append(self._make('GradientStop { position: 0.5; color: "lime" }'))
    self._settle()
    self.assertEqual(self._seen(gradient), [
        (0.25, '#ff0000'), (0.5, '#00ff00'), (1.0, '#0000ff')])
    stops.replace(0, stops[2])
    self.assertEqual(len(stops), 3)
    self.assertIs(stops[0], stops[2])
    stops.clear()
    self.assertEqual(gradient.gradientStops(), [])

  def test_a_stop_is_never_none(self) -> None:
    """Qt reads every stop without looking."""
    gradient = self._linear()
    stops = gradient.stops()
    for call in (lambda: stops.append(None),
                 lambda: stops.replace(0, None),
                 lambda: stops.append(gradient)):
      with self.assertRaises(TypeException):
        call()
    self.assertEqual(len(stops), 2)

  def test_a_stop_goes_with_its_gradient(self) -> None:
    """One of another gradient is taken out of the list as it goes. Both
    ended the program before the cure, as Qt went on reading it."""
    gradient, other = self._linear(), self._area()
    stops = gradient.stops()
    for stop in other.gradient().stops():
      stops.append(stop)
    stops.append(stops[2])
    self.assertEqual(len(gradient.gradientStops()), 5)
    notes = self._noted(gradient, 'updated')
    del stop
    other.deleteLater()
    self._settle()
    self.assertEqual(len(stops), 2)
    self.assertEqual(
        self._seen(gradient), [(0.25, '#ff0000'), (1.0, '#0000ff')])
    self.assertEqual(notes, ['updated'] * 2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE SERIES # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_gradient_is_set(self) -> None:
    """The two signals hand the gradient over, or None."""
    from cutienator.QtGraphs import QAreaSeries
    gradient = self._linear()
    for get, put, told in (
        ('gradient', 'setGradient', 'gradientChanged'),
        ('selectedGradient', 'setSelectedGradient',
         'selectedGradientChanged')):
      with self.subTest(get=get):
        series, notes = QAreaSeries(), []
        getattr(series, told).connect(notes.append)
        self.assertIsNone(getattr(series, get)())
        getattr(series, put)(gradient)
        self.assertIs(getattr(series, get)(), gradient)
        getattr(series, put)(None)
        self.assertIsNone(getattr(series, get)())
        getattr(series, told).emit(gradient)
        getattr(series, told).emit(None)
        self.assertEqual(len(notes), 4)
        for note, wanted in zip(notes, (gradient, None, gradient, None)):
          self.assertIs(note, wanted)
        for wrong in ('red', series, self._make('Gradient { }')):
          with self.assertRaises(DispatchException):
            getattr(series, put)(wrong)

  def test_a_gradient_nothing_else_holds_stays(self) -> None:
    """The series goes on using it."""
    from cutienator.QtGraphs import QAreaSeries
    series = QAreaSeries()
    series.setGradient(self._linear())
    self._settle()
    self.assertEqual(series.gradient().x2(), 30.0)

  def test_it_goes_with_its_series(self) -> None:
    """Every call raises RuntimeError then."""
    from cutienator.QtGraphs import QAreaSeries
    series = self._area()
    gradient = series.gradient()
    stops, stop = gradient.stops(), gradient.stops()[0]
    series.deleteLater()
    self._settle()
    for call in (gradient.x1, gradient.gradientStops, gradient.stops,
                 stop.color, stop.position, stops.count,
                 lambda: QAreaSeries().setGradient(gradient)):
      with self.assertRaises(RuntimeError):
        call()

  def test_a_program_does_not_remove_one(self) -> None:
    """Qt goes on using it and removes it itself."""
    gradient = self._area().gradient()
    with self.assertRaises(RuntimeError) as caught:
      gradient.deleteLater()
    self.assertIn('QAreaSeries', str(caught.exception))
    with self.assertRaises(RuntimeError) as caught:
      gradient.stops()[0].deleteLater()
    self.assertIn('its gradient', str(caught.exception))

  def test_a_shared_gradient_goes_with_the_series_it_was_made_in(
      self) -> None:
    """The other series has none then. 'gradient()' ended the program
    before the cure."""
    from cutienator.QtGraphs import QAreaSeries
    first, second, notes = self._area(), QAreaSeries(), []
    second.setGradient(first.gradient())
    second.setSelectedGradient(first.gradient())
    second.gradientChanged.connect(notes.append)
    first.deleteLater()
    self._settle()
    self.assertEqual(notes, [None])
    self.assertIsNone(second.gradient())
    self.assertIsNone(second.selectedGradient())

  def _drawn(self, acts: str) -> List[str]:
    """Gives what a program of its own prints that draws the graph and
    does something with it; it has to end well."""
    environ = {key: value for key, value in os.environ.items()
               if key not in ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY')}
    environ.update(QT_QPA_PLATFORM='offscreen', QT_QUICK_BACKEND='software')
    done = subprocess.run(
        [sys.executable, '-B', '-c', _DRAWN % acts], env=environ,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    self.assertEqual(done.returncode, 0, done.stderr.decode())
    lines = done.stdout.decode().split('\n')
    self.assertEqual(lines[-2], 'ends')
    return lines[:-2]

  def test_the_graph_draws_it(self) -> None:
    """Another color is seen with the next frame, and no gradient is the
    plain color of the series."""
    lines = self._drawn("""
for stop in one.gradient().stops():
  stop.setColor('lime')
draw()
two.setGradient(one.gradient())
draw()
one.setGradient(None)
draw()
""")
    self.assertEqual(len(lines), 4)
    plain = lines[0].split()[1]
    self.assertNotIn(plain, ('#ff0000', '#00ff00'))
    self.assertEqual(lines[:3], [
        '#ff0000 %s' % plain, '#00ff00 %s' % plain, '#00ff00 #00ff00'])
    self.assertNotEqual(lines[3].split()[0], '#00ff00')
    self.assertEqual(lines[3].split()[1], '#00ff00')

  def test_a_gradient_in_use_goes(self) -> None:
    """What draws the graph lets go of it as well: it ended the program
    before the cure."""
    lines = self._drawn("""
two.setGradient(one.gradient())
draw()
window.setProperty('dropped', True)
one.deleteLater()
settle()
print(two.gradient(), flush=True)
draw()
""")
    self.assertEqual(lines[1], '#ff0000 #ff0000')
    self.assertEqual(lines[2], 'None')
    self.assertNotIn('#ff0000', lines[3])
    #  One QML wrote, taken out, and gone before the next frame.
    lines = self._drawn("""
holder = QObject()
gradient = one.gradient()
gradient.setParent(holder)
one.setGradient(None)
holder.deleteLater()
settle()
draw()
""")
    self.assertNotIn('#ff0000', lines[1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A NAME TWO PACKAGES HAVE # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_qml_makes_is_of_its_own_package(self) -> None:
    """QtCharts and QtGraphs both have a 'QAreaSeries'. The one of QtGraphs
    was handed out as that of QtCharts, and 'color' ended the program."""
    from cutienator import QtGraphs
    series = self._make(
        'AreaSeries { color: "#112233"; borderWidth: 3\n'
        'upperSeries: LineSeries { XYPoint { x: 1; y: 2 } } }')
    self.assertIs(type(series), QtGraphs.QAreaSeries)
    self.assertEqual(series.color().name(), '#112233')
    self.assertEqual(series.borderWidth(), 3.0)
    line = series.children()[0]
    self.assertIs(type(line), QtGraphs.QLineSeries)
    self.assertEqual(line.count(), 1)

  def test_each_class_of_a_name_two_packages_have(self) -> None:
    """An object of each, whichever package is asked first."""
    from cutienator.QtCore import QObject
    parts = [name for name in ('QtGraphs', 'QtCharts')
             if name in Rituals.getInstalledParts()]
    if len(parts) < 2:
      self.skipTest('one of the two packages is not installed here')
    packages = [importlib.import_module('cutienator.%s' % name)
                for name in parts]
    for name in ('QAreaSeries', 'QLineSeries', 'QSplineSeries',
                 'QScatterSeries', 'QPieSeries', 'QPieSlice', 'QBarSeries',
                 'QValueAxis', 'QBarCategoryAxis', 'QDateTimeAxis'):
      for package in packages:
        with self.subTest(name=name, package=package.__name__):
          cls = getattr(package, name)
          made = cls()
          address = made.uglySide.getAddress()
          self.assertIs(QObject._findRealClass(address), cls)

  def test_a_package_that_is_not_here(self) -> None:
    """No object Python meets is of a class whose package is not installed
    or has no target file."""
    from cutienator.QtCore import QObject
    from cutienator.QtGraphs import QAreaSeries
    meta = Rituals.callFrom('QtGraphs', 'ritual_method_list_QAreaSeries')
    self.assertTrue(CuteMixin._isClassOf(QAreaSeries, meta))
    self.assertFalse(CuteMixin._isClassOf(QAreaSeries, meta + 8))
    #  A name one package alone has settles it.
    self.assertTrue(CuteMixin._isClassOf(QObject, meta))
    with mock.patch.object(Rituals, 'getInstalledParts',
                           return_value=('QtCore',)):
      self.assertFalse(CuteMixin._isClassOf(QAreaSeries, meta))
    with mock.patch.object(Rituals, 'callFrom',
                           side_effect=NotImplementedError):
      self.assertFalse(CuteMixin._isClassOf(QAreaSeries, meta))
