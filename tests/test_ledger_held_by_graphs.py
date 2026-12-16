"""
TestLedgerHeldByGraphs tests what the classes of QtGraphs go on reading
after it is gone (the ledger's P122, 2026-12-16): the edges of an area, a bar
set, a slice, the component of a delegate and the model of a model mapper. A
program that removed one of them, with nothing wrong in it, ended at the next
use. Each is let go of as it goes now.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple

#  A graph drawn by Qt's own renderer for the processor, with the mouse moved
#  over the whole of it. A program of its own runs it: a fault ends it.
_DRAWN = '''
import gc
from cutienator.QtCore import (
    QCoreApplication, QEvent, QObject, QPointF, Qt, QUrl, QVariant)
from cutienator.QtGui import QColor, QGuiApplication, QMouseEvent
from cutienator.QtQml import QQmlApplicationEngine, QQmlComponent
from cutienator.QtGraphs import (
    QAreaSeries, QBarSeries, QBarSet, QCustomSeries, QLineSeries, QPieSeries,
    QPieSlice, QScatterSeries)

app = QGuiApplication([])
engine = QQmlApplicationEngine()
engine.loadData(b"""
import QtQuick
import QtGraphs
Window {
  width: 400; height: 300; visible: true; color: "white"
  GraphsView {
    objectName: "graph"
    anchors.fill: parent
    axisX: ValueAxis { max: 4 }
    axisY: ValueAxis { max: 4 }
  }
}
""")
window = engine.rootObjects()[0]
graph = window.findChild(QObject, 'graph')

def component(text='Rectangle { property var data; color: "red" }'):
  out = QQmlComponent(engine)
  out.setData(b'import QtQuick\\n' + text.encode(), QUrl())
  return out

def line(y):
  out = QLineSeries()
  out.append(0, y); out.append(4, y)
  return out

def use():
  gc.collect()
  for _ in range(2):
    window.requestUpdate()
    app.processEvents()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
  window.grabWindow()
  for x in range(20, 400, 40):
    for y in range(40, 290, 50):
      at = QPointF(x, y)
      QCoreApplication.sendEvent(window, QMouseEvent(
          QEvent.Type.MouseMove, at, at, Qt.MouseButton.NoButton,
          Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier))
  app.processEvents()

def put(series):
  series.setHoverable(True)
  graph.addSeries(series)
  use()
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


class TestLedgerHeldByGraphs(BaseTest):
  """Tests of what QtGraphs reads after it is gone."""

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

  def _component(self, text: str = 'Item { }') -> Any:
    """Gives a component of QML."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent
    out = QQmlComponent(self.engine)
    out.setData(('import QtQuick\nimport QtGraphs\n%s' % text).encode(),
                QUrl())
    return out

  def _create(self, text: str) -> Any:
    """Gives the object QML makes of a text."""
    component = self._component(text)
    out = component.create()
    if out is None:
      raise SkipTest('QML of this Qt: %s' % component.errorString())
    return out

  @staticmethod
  def _settle() -> None:
    """Has Qt remove what it was asked to."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def _drawn(self, acts: str) -> List[str]:
    """Runs a program of its own that draws a graph, and gives what it
    prints before its last word."""
    environ = {key: value for key, value in os.environ.items()
               if key not in ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY')}
    environ.update(QT_QPA_PLATFORM='offscreen', QT_QUICK_BACKEND='software')
    done = subprocess.run(
        [sys.executable, '-B', '-c', _DRAWN % acts], env=environ,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    self.assertEqual(done.returncode, 0, done.stderr.decode()[-2000:])
    lines = done.stdout.decode().split('\n')
    self.assertEqual(lines[-2], 'ends')
    return lines[:-2]

  @staticmethod
  def _model() -> Any:
    """Gives a model of four rows and four columns of numbers."""
    from cutienator.QtGui import QStandardItemModel
    out = QStandardItemModel(4, 4)
    for row in range(4):
      for column in range(4):
        out.setData(out.index(row, column), float(row + column + 1))
    return out

  @staticmethod
  def _mapped(name: str) -> Tuple[Any, Any, Any]:
    """Gives a mapper, its kind of series, and a function adding one thing to
    a series of that kind."""
    from cutienator import QtGraphs
    from cutienator.QtCore import QPointF
    if name == 'bar':
      mapper = QtGraphs.QBarModelMapper()
      mapper.setFirstBarSetSection(0)
      mapper.setLastBarSetSection(2)
      return mapper, QtGraphs.QBarSeries, (
          lambda series: series.append(QtGraphs.QBarSet('new')))
    if name == 'pie':
      mapper = QtGraphs.QPieModelMapper()
      mapper.setValuesSection(0)
      mapper.setLabelsSection(1)
      return mapper, QtGraphs.QPieSeries, (
          lambda series: series.append('new', 1.0))
    mapper = QtGraphs.QXYModelMapper()
    mapper.setXSection(0)
    mapper.setYSection(1)
    return mapper, QtGraphs.QLineSeries, (
        lambda series: series.append(QPointF(1.0, 1.0)))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE EDGES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_edge_goes(self) -> None:
    """The area has none then, and says so once; another edge is taken after
    it, and one that was replaced before takes nothing away."""
    from cutienator.QtGraphs import QAreaSeries, QLineSeries
    for name in ('upper', 'lower'):
      with self.subTest(name=name):
        area, edge = QAreaSeries(), QLineSeries()
        other = QAreaSeries()
        get = getattr(area, '%sSeries' % name)
        put = getattr(area, 'set%sSeries' % name.capitalize())
        other.setUpperSeries(edge)
        put(edge)
        notes = []
        getattr(area, '%sSeriesChanged' % name).connect(
            lambda found=get: notes.append(found()))
        edge.deleteLater()
        self.assertIs(get(), edge)
        self._settle()
        self.assertIsNone(get())
        self.assertEqual(notes, [None])
        self.assertIsNone(other.upperSeries())
        first, second = QLineSeries(), QLineSeries()
        put(first)
        put(second)
        first.deleteLater()
        self._settle()
        self.assertIs(get(), second)

  def test_an_edge_put_in_again(self) -> None:
    """A function told of the change that hands the same edge over again has
    it taken out once more as it is gone."""
    from cutienator.QtGraphs import QAreaSeries, QLineSeries
    area, edge, notes = QAreaSeries(), QLineSeries(), []

    def again() -> None:
      """Hands the edge over a second time."""
      notes.append(area.upperSeries())
      if len(notes) == 2:
        area.setUpperSeries(edge)

    area.upperSeriesChanged.connect(again)
    area.setUpperSeries(edge)
    edge.deleteLater()
    self._settle()
    self.assertIsNone(area.upperSeries())
    self.assertEqual(notes, [edge, None, edge, None])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE SETS AND THE SLICES  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_bar_set_goes(self) -> None:
    """The series has the others left, and says which one left it."""
    from cutienator.QtCore import QObject
    from cutienator.QtGraphs import QBarSeries, QBarSet
    for how in ('one', 'list', 'insert', 'parent'):
      with self.subTest(how=how):
        bars, notes = QBarSeries(), []
        sets = [QBarSet(name) for name in 'abc']
        if how == 'list':
          bars.append(sets)
        else:
          for at, one in enumerate(sets):
            bars.insert(at, one) if how == 'insert' else bars.append(one)
        bars.barsetsRemoved.connect(lambda gone: notes.append(len(gone)))
        if how == 'parent':
          #  Removed with another object: no 'deleteLater' of its own.
          holder = QObject()
          sets[1].setParent(holder)
          holder.deleteLater()
          del holder
        else:
          sets[1].deleteLater()
        self._settle()
        self.assertEqual([one.label() for one in bars.barSets()], ['a', 'c'])
        self.assertEqual((bars.count(), notes), (2, [1]))

  def test_a_place_that_is_not_there(self) -> None:
    """Qt wrote outside of its list."""
    from cutienator.QtGraphs import QBarSeries, QBarSet
    bars = QBarSeries()
    for wrong in (-1, 1, 99):
      with self.assertRaises(IndexError):
        bars.insert(wrong, QBarSet('a'))
    self.assertTrue(bars.insert(0, QBarSet('a')))
    self.assertTrue(bars.insert(1, QBarSet('b')))
    self.assertEqual([one.label() for one in bars.barSets()], ['a', 'b'])

  def test_a_slice_goes(self) -> None:
    """The pie has the others left and their sum; so has a slice that holds
    slices."""
    from cutienator.QtGraphs import QPieSeries, QPieSlice
    for make, slices in (
        (QPieSeries, 'slices'), (lambda: QPieSlice('o', 1.0), 'subSlices')):
      for how in ('one', 'list', 'insert', 'label'):
        with self.subTest(how=how, slices=slices):
          pie = make()
          held = [QPieSlice(name, 1.0) for name in 'abc']
          if how == 'list':
            pie.append(held)
          elif how == 'label':
            held = [pie.append(name, 1.0) for name in 'abc']
          else:
            for at, one in enumerate(held):
              pie.insert(at, one) if how == 'insert' else pie.append(one)
          held[1].deleteLater()
          self._settle()
          found = getattr(pie, slices)()
          self.assertEqual([one.label() for one in found], ['a', 'c'])
          total = pie.sum() if slices == 'slices' else pie.subSlicesSum()
          self.assertEqual(total, 2.0)

  def test_a_slice_is_replaced(self) -> None:
    """Qt removes the old one first and gives its place away after: nobody
    takes it out in between. The new one is let go of as it goes."""
    from cutienator.QtGraphs import QPieSeries, QPieSlice
    for make, slices in (
        (QPieSeries, 'slices'), (lambda: QPieSlice('o', 1.0), 'subSlices')):
      for how, want in (('at', 'nbc'), ('one', 'anc'), ('all', 'nm')):
        with self.subTest(how=how, slices=slices):
          pie, new = make(), QPieSlice('n', 1.0)
          for name in 'abc':
            pie.append(name, 1.0)
          if how == 'at':
            done = pie.replace(0, new)
          elif how == 'one':
            done = pie.replace(pie.at(1), new)
          else:
            put = pie.replace if slices == 'slices' else pie.replaceAll
            done = put([new, QPieSlice('m', 1.0)])
          self.assertTrue(done)
          names = [one.label() for one in getattr(pie, slices)()]
          self.assertEqual(''.join(names), want)
          new.deleteLater()
          self._settle()
          names = [one.label() for one in getattr(pie, slices)()]
          self.assertEqual(''.join(names), want.replace('n', ''))

  def test_a_pie_filled_by_numbers(self) -> None:
    """Qt takes no slice out of one: 'deleteLater' says so. Other numbers
    remove it."""
    from cutienator.QtGraphs import QPieSeries
    pie = QPieSeries()
    pie.setSliceData([1.0, 2.0, 3.0])
    one = pie.at(2)
    with self.assertRaises(RuntimeError) as caught:
      one.deleteLater()
    self.assertIn('setSliceData', str(caught.exception))
    self._settle()
    self.assertEqual((pie.count(), one.value()), (3, 3.0))
    pie.setSliceData([1.0])
    with self.assertRaises(RuntimeError):
      one.value()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE DELEGATES  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_component_goes(self) -> None:
    """Each class that has one has none then."""
    from cutienator import QtGraphs
    for name, stem in (
        ('QBarSeries', 'barDelegate'), ('QLineSeries', 'pointDelegate'),
        ('QScatterSeries', 'pointDelegate'),
        ('QSplineSeries', 'pointDelegate'), ('QCustomSeries', 'delegate'),
        ('QValueAxis', 'labelDelegate')):
      with self.subTest(name=name):
        one, given = getattr(QtGraphs, name)(), self._component()
        put = getattr(one, 'set%s%s' % (stem[0].upper(), stem[1:]))
        put(given)
        self.assertIs(getattr(one, stem)(), given)
        given.deleteLater()
        self._settle()
        self.assertIsNone(getattr(one, stem)())
        put(self._component())
        self.assertIsNotNone(getattr(one, stem)())

  def test_what_qml_made(self) -> None:
    """Of a series QML made too, where a function handed it out."""
    area = self._create(
        'AreaSeries { upperSeries: LineSeries { XYPoint { y: 1 } } }')
    area.upperSeries().deleteLater()
    bars = self._create('BarSeries { barDelegate: Component { Item { } }\n'
                        'BarSet { label: "a" } BarSet { label: "b" } }')
    bars.barSets()[0].deleteLater()
    bars.barDelegate().deleteLater()
    pie = self._create('PieSeries { PieSlice { label: "a" }\n'
                       'PieSlice { label: "b"; PieSlice { } } }')
    pie.slices()[0].deleteLater()
    inner = pie.slices()[1].subSlices()[0]
    inner.deleteLater()
    self._settle()
    self.assertIsNone(area.upperSeries())
    self.assertIsNone(bars.barDelegate())
    self.assertEqual([one.label() for one in bars.barSets()], ['b'])
    self.assertEqual([one.label() for one in pie.slices()], ['b'])
    self.assertEqual(pie.slices()[0].subSlicesCount(), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE MODEL MAPPERS  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_mapper_with_no_model(self) -> None:
    """A series may be added to while its mapper has no model yet, and after
    the model is gone; the next model is told of changes again."""
    for name in ('bar', 'pie', 'xy'):
      with self.subTest(name=name):
        mapper, kind, add = self._mapped(name)
        series, model = kind(), self._model()
        mapper.setSeries(series)
        add(series)
        self.assertEqual(series.count(), 1)
        mapper.setModel(model)
        count = series.count()
        self.assertEqual(count, 3 if name == 'bar' else 4)
        model.deleteLater()
        self._settle()
        self.assertIsNone(mapper.model())
        add(series)
        self.assertEqual(series.count(), count + 1)
        model = self._model()
        size = model.rowCount() + model.columnCount()
        mapper.setModel(model)
        self.assertEqual(series.count(), count)
        add(series)
        self.assertEqual(model.rowCount() + model.columnCount(), size + 1)

  def test_a_mapper_lets_go_of_its_series(self) -> None:
    """'setSeries(None)' takes it away, and says so once; a change of it
    changes the model no more, and nothing reads it after it is gone."""
    for name in ('bar', 'pie', 'xy'):
      with self.subTest(name=name):
        mapper, kind, add = self._mapped(name)
        series, model, notes = kind(), self._model(), []
        mapper.setModel(model)
        mapper.setSeries(series)
        mapper.seriesChanged.connect(lambda: notes.append('series'))
        mapper.setSeries(None)
        self.assertIsNone(mapper.series())
        self.assertEqual(notes, ['series'])
        add(series)
        self.assertEqual((model.rowCount(), model.columnCount()), (4, 4))
        series.deleteLater()
        self._settle()
        self.assertIsNone(mapper.series())
        model.setData(model.index(1, 1), 9.0)
        other = kind()
        mapper.setSeries(other)
        self.assertGreater(other.count(), 0)

  def test_the_sets_of_a_mapped_series(self) -> None:
    """Qt makes all of them anew with each change of one: a set asked for
    before changes nothing then, where the program ended."""
    mapper, kind, _ = self._mapped('bar')
    series, model = kind(), self._model()
    mapper.setModel(model)
    mapper.setSeries(series)
    for one in series.barSets():
      one.setLabel('z')
    self.assertEqual(series.at(0).label(), 'z')
    one = series.at(0)
    one.append(5.0)
    one.append(6.0)
    self.assertEqual((series.count(), series.at(0).count()), (3, 5))
    self._settle()
    with self.assertRaises(RuntimeError):
      one.label()
    other = kind()
    old = series.at(0)
    mapper.setSeries(other)
    old.append(1.0)
    self.assertEqual((old.count(), other.at(0).count()), (6, 5))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHILE THEY ARE DRAWN # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_area_is_drawn(self) -> None:
    """Each of its edges goes, with the mouse over the graph."""
    lines = self._drawn("""
for name in ('Upper', 'Lower'):
  area = QAreaSeries()
  area.setUpperSeries(line(3)); area.setLowerSeries(line(1))
  put(area)
  getattr(area, name.lower() + 'Series')().deleteLater()
  use()
  print(getattr(area, name.lower() + 'Series')())
  getattr(area, 'set%sSeries' % name)(line(2))
  use()
  graph.removeSeries(area)
""")
    self.assertEqual(lines, ['None', 'None'])

  def test_a_component_is_drawn(self) -> None:
    """Each goes, and more is added after: a graph went on making the items
    of a QCustomSeries by a component that was gone."""
    lines = self._drawn("""
for name in ('bars', 'points', 'custom', 'taken', 'axis'):
  given = component()
  if name == 'bars':
    one = QBarSeries(); one.setBarDelegate(given); ask = one.barDelegate
    add = lambda: one.append(QBarSet('b'))
  elif name == 'axis':
    one = line(2); graph.axisY().setLabelDelegate(given)
    ask = graph.axisY().labelDelegate
    add = lambda: graph.axisY().setMax(40.0)
  elif name == 'points':
    one = QScatterSeries(); one.setPointDelegate(given)
    ask, add = one.pointDelegate, lambda: one.append(2, 2)
  else:
    one = QCustomSeries(); one.setDelegate(given)
    ask, add = one.delegate, lambda: one.append({'x': QVariant(1.0)})
  add()
  put(one)
  if name == 'taken':
    one.setDelegate(None); use()
  given.deleteLater(); del given
  use()
  add(); one.update.emit(); use()
  print(name, ask())
  graph.removeSeries(one); use()
""")
    self.assertEqual(lines, ['%s None' % name for name in (
        'bars', 'points', 'custom', 'taken', 'axis')])

  def test_a_slice_is_drawn(self) -> None:
    """The graph goes on with the others, whichever way it went, those inside
    of a slice too, which Qt tells a graph nothing of."""
    lines = self._drawn("""
def make():
  pie = QPieSeries()
  for name in 'abc':
    outer = pie.append(name, 1.0)
    outer.append('in', 1.0); outer.append('on', 1.0)
  put(pie)
  return pie

ways = {
    'later': lambda pie: pie.at(0).deleteLater(),
    'replace': lambda pie: pie.replace(0, QPieSlice('n', 1.0)),
    'remove': lambda pie: pie.remove(0),
    'in later': lambda pie: pie.at(0).at(0).deleteLater(),
    'in remove': lambda pie: pie.at(0).remove(0),
    'in many': lambda pie: pie.at(0).removeMultiple(0, 2),
    'in clear': lambda pie: pie.at(0).clear(),
    'in replace': lambda pie: pie.at(0).replace(0, QPieSlice('n', 1.0)),
    'in all': lambda pie: pie.at(0).replaceAll([QPieSlice('n', 1.0)]),
}
for name, way in ways.items():
  pie = make()
  way(pie)
  use()
  print(name, ''.join(one.label() for one in pie.slices()),
        pie.at(0).subSlicesCount())
  graph.removeSeries(pie)
  use()
""")
    self.assertEqual(lines, [
        'later bc 2', 'replace nbc 0', 'remove bc 2', 'in later abc 1',
        'in remove abc 1', 'in many abc 0', 'in clear abc 0',
        'in replace abc 2', 'in all abc 1'])

  def test_a_slice_is_taken(self) -> None:
    """Not out of a pie in a graph, which removes a part of the slice; out of
    another one it is, and may be put back."""
    lines = self._drawn("""
pie = QPieSeries()
outer = pie.append('a', 1.0); inner = outer.append('b', 1.0)
print(pie.take(outer), pie.append(outer), outer.take(inner),
      outer.append(inner))
put(pie)
for holder, one in ((pie, outer), (outer, inner)):
  try:
    holder.take(one)
  except RuntimeError as error:
    print('refused')
  print(holder.take(QPieSlice('c', 1.0)))
use()
print(pie.count(), outer.subSlicesCount())
""")
    self.assertEqual(lines, [
        'True True True True', 'refused', 'False', 'refused', 'False',
        '1 1'])
