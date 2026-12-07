"""
TestLedgerByHandMixed1 tests the items of the ledger of group "mixed-1",
written by hand on 2026-12-07: QTextureData.d_func, the 'pick' and
'sortHits' of AbstractCollisionGathererFunctor, QHelpSearchEngine.hits,
QHelpContentModel.data with a role Qt names, QSplineSeries.getControlPoints
and QSurface3DSeries.setShading of QtGraphs, and the map of the
configurations of the points of QXYSeries of QtCharts. And it checks that
the two stubs of QGeometryView say why they stay: Qt defines the two
functions nowhere. They run against the real target files. Where a check
stands on a ritual the target files here do not have yet (one written by
hand on 2026-12-07), or on a part of Qt not installed here, it is skipped,
saying so: the four horsemen build them.

QtCharts and QtGraphs do not work in one process: each has classes of
the same names, as QLineSeries and QSplineSeries, and once the series of
one part are made, those of the other made after them are broken (seen
here and on gcheap on 2026-12-07; no item of this group). So the class of
QtCharts runs in a process of its own when QtGraphs is in this one: the
test 'test_charts_in_a_process_of_its_own' starts it there.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication where
  none is made yet, else the one there is."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


class _OrSkip:
  """The skip of a check that stands on a ritual the target files here do
  not have yet."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])


class TestLedgerByHandMixed1Core(_OrSkip, BaseTest):
  """The items of Qt3DCore, Qt3DRender and QtHelp, which want no more
  than a QCoreApplication."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def test_geometry_factory_stays(self) -> None:
    """The two stubs of QGeometryView raise, naming the line of Qt's
    header that declares what Qt defines nowhere."""
    from cutienator.Qt3DCore import Qt3DCore
    view = Qt3DCore.QGeometryView
    with self.assertRaises(NotImplementedError) as caught:
      view.geometryFactory()
    self.assertIn('qgeometryview.h, line 70', str(caught.exception))
    with self.assertRaises(NotImplementedError) as caught:
      view.setGeometryFactory(None)
    self.assertIn('qgeometryview.h, line 71', str(caught.exception))
    self.assertIn('defined nowhere', str(caught.exception))

  def test_texture_data_d_func(self) -> None:
    """'d_func' gives the address of the inside of the texture data: the
    same each time, another for another texture data."""
    from cutienator.Qt3DRender import Qt3DRender
    data = Qt3DRender.QTextureData()
    address = self._orSkip(lambda: data.d_func())
    self.assertIsInstance(address, int)
    self.assertNotEqual(address, 0)
    self.assertEqual(data.d_func(), address)
    other = Qt3DRender.QTextureData()
    self.assertNotEqual(other.d_func(), address)

  def _hit(self, distance: float) -> Any:
    """Gives a new hit at the distance."""
    from cutienator.Qt3DRender import Qt3DRender
    hit = Qt3DRender.RayCasting.QCollisionQueryResult.Hit()
    hit.m_distance = distance
    return hit

  def test_sort_hits(self) -> None:
    """'sortHits' sorts a Python list of hits in place, nearest first, by
    Qt's code, and leaves the hits it was given as they were."""
    from cutienator.Qt3DRender import Qt3DRender
    utils = Qt3DRender.Render.PickingUtils
    gatherer = utils.AbstractCollisionGathererFunctor
    far = self._orSkip(lambda: self._hit(3.0))
    hits = [far, self._hit(1.0), self._hit(2.0), self._hit(0.5)]
    self.assertIsNone(self._orSkip(lambda: gatherer.sortHits(hits)))
    self.assertEqual([hit.m_distance for hit in hits], [0.5, 1.0, 2.0, 3.0])
    self.assertEqual(far.m_distance, 3.0)
    empty = []
    gatherer.sortHits(empty)
    self.assertEqual(empty, [])
    with self.assertRaises(TypeException):
      gatherer.sortHits((self._hit(1.0),))
    kept = [self._hit(2.0), 7]
    with self.assertRaises(TypeException):
      gatherer.sortHits(kept)
    self.assertEqual(kept[1], 7)

  def test_pick(self) -> None:
    """'pick' gives the hit of the ray of a gatherer on the bounding
    sphere of an entity as a list, none where the ray misses, and refuses
    None."""
    from cutienator.QtGui import QVector3D
    from cutienator.Qt3DCore import Qt3DCore
    from cutienator.Qt3DRender import Qt3DRender
    render = Qt3DRender.Render
    gatherer = self._orSkip(
        lambda: render.PickingUtils.EntityCollisionGathererFunctor())
    self._orSkip(lambda: setattr(
        gatherer, 'm_ray', Qt3DRender.RayCasting.QRay3D(
            QVector3D(0.0, 0.0, -10.0), QVector3D(0.0, 0.0, 1.0), 100.0)))
    managers = render.NodeManagers()
    entity = render.Entity()
    entity.setNodeManagers(managers)
    #  Enabled before, so that the first synchronisation marks nothing
    #  dirty: there is no renderer to tell.
    entity.setEnabled(True)
    front = Qt3DCore.QEntity()
    entity.syncFromFrontEnd(front, True)
    sphere = entity.worldBoundingVolume()
    sphere.setCenter(QVector3D(0.0, 0.0, 0.0))
    sphere.setRadius(1.0)
    hits = self._orSkip(lambda: gatherer.pick(entity))
    self.assertIsInstance(hits, list)
    self.assertEqual(len(hits), 1)
    self.assertAlmostEqual(hits[0].m_distance, 9.0)
    hitType = Qt3DRender.RayCasting.QCollisionQueryResult.Hit.HitType
    self.assertIs(hits[0].m_type, hitType.Entity)
    sphere.setCenter(QVector3D(5.0, 5.0, 0.0))
    self.assertEqual(gatherer.pick(entity), [])
    triangles = render.PickingUtils.TriangleCollisionGathererFunctor()
    self.assertEqual(triangles.pick(entity), [])
    with self.assertRaises(TypeException):
      gatherer.pick(None)
    with self.assertRaises(TypeException):
      gatherer.pick(front)

  def test_charts_in_a_process_of_its_own(self) -> None:
    """Runs the class of QtCharts in a process of its own, where
    QtGraphs is not, and passes where it passes there."""
    if os.environ.get('CUTIE_MIXED_1_CHILD'):
      self.skipTest('this is the process of its own already')
    import cutienator
    #  The folder cutienator is found in, as this process found it, first
    #  on the path of the process of its own, whose folder is another.
    found = os.path.dirname(os.path.dirname(os.path.abspath(
        cutienator.__file__)))
    paths = [found] + [
        os.path.abspath(each)
        for each in os.environ.get('PYTHONPATH', '').split(os.pathsep)
        if each]
    env = dict(os.environ, CUTIE_MIXED_1_CHILD='1',
               PYTHONPATH=os.pathsep.join(paths))
    env.setdefault('QT_QPA_PLATFORM', 'offscreen')
    name = '%s.TestLedgerByHandMixed1XYCharts' % __name__
    done = subprocess.run(
        [sys.executable, '-B', '-m', 'unittest', '-v', name],
        cwd=os.path.dirname(os.path.abspath(__file__)), env=env,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True, timeout=600)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    self.assertIn('test_points_configuration_refused', done.stdout)
    self.assertIn('\nOK', done.stdout)
    #  A test skipped there, as where the target files lack the rituals
    #  written by hand, is a skip here too, not a pass.
    if 'skipped' in done.stdout:
      self.skipTest('the process of its own skipped: %s' % (
          done.stdout.strip().splitlines()[-1]))

  def _helpEngine(self) -> Any:
    """Gives a QHelpEngine of an empty collection file of its own."""
    from cutienator.QtHelp import QHelpEngine
    folder = tempfile.mkdtemp(prefix='cutie_mixed_1_')
    engine = QHelpEngine(os.path.join(folder, 'empty.qhc'))
    self.assertTrue(engine.setupData())
    return engine

  def test_search_hits(self) -> None:
    """'hits' gives a list of pairs; there are none before a search. A
    number C++'s 'int' does not hold is refused before C++."""
    searchEngine = self._helpEngine().searchEngine()
    hits = self._orSkip(lambda: searchEngine.hits(0, 10))
    self.assertEqual(hits, [])
    self.assertEqual(searchEngine.hits(5, 0), [])
    with self.assertRaises(OverflowError):
      searchEngine.hits(0, 2 ** 31)
    with self.assertRaises(OverflowError):
      searchEngine.hits(-2 ** 31 - 1, 0)
    with self.assertRaises(DispatchException):
      searchEngine.hits('0', 10)

  def test_content_model_data_role(self) -> None:
    """'data' takes a member of Qt.ItemDataRole, and a number as before;
    text and None are refused."""
    from cutienator.QtCore import Qt, QModelIndex, QVariant
    model = self._helpEngine().contentModel()
    shown = model.data(QModelIndex(), Qt.ItemDataRole.DisplayRole)
    self.assertIsInstance(shown, QVariant)
    #  The model is empty: no item at any index, so Qt gives an invalid
    #  QVariant for every role.
    self.assertFalse(shown.isValid())
    self.assertFalse(model.data(QModelIndex(), Qt.ToolTipRole).isValid())
    self.assertFalse(model.data(QModelIndex(), 0).isValid())
    self.assertFalse(model.data(QModelIndex(), 256).isValid())
    with self.assertRaises(DispatchException):
      model.data(QModelIndex(), 'display')
    with self.assertRaises(DispatchException):
      model.data(QModelIndex(), None)


class TestLedgerByHandMixed1Graphs(_OrSkip, BaseTest):
  """The items of QtGraphs, which want a QGuiApplication."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which QtGraphs wants as a QGuiApplication."""
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def test_control_points(self) -> None:
    """'getControlPoints' gives the list of the series itself: Qt's
    control points of the spline, and a change made through it is a
    change of the series."""
    from cutienator.QtCore import QPointF
    from cutienator.QtGraphs import QSplineSeries
    series = QSplineSeries()
    series.append(0.0, 0.0)
    series.append(3.0, 3.0)
    self.assertEqual(len(self._orSkip(lambda: series.getControlPoints())), 0)
    #  'setOptimized' has Qt compute the control points, in its two ways.
    series.setOptimized(True)
    series.setOptimized(False)
    points = series.getControlPoints()
    self.assertEqual(
        [(point.x(), point.y()) for point in points],
        [(0.75, 0.75), (1.875, 1.875)])
    points.append(QPointF(9.0, 9.0))
    self.assertEqual(len(series.getControlPoints()), 3)
    self.assertEqual(series.getControlPoints()[2].x(), 9.0)

  def test_set_shading(self) -> None:
    """'setShading' takes a member of QSurface3DSeries.Shading, and Qt
    emits 'shadingChanged' only on a change."""
    from cutienator.QtGraphs import QSurface3DSeries
    series = QSurface3DSeries()
    Shading = QSurface3DSeries.Shading
    self.assertIs(series.shading(), Shading.Flat)
    self._orSkip(lambda: series.setShading(Shading.Smooth))
    self.assertIs(series.shading(), Shading.Smooth)
    series.setShading(Shading.Flat)
    self.assertIs(series.shading(), Shading.Flat)
    with self.assertRaises(DispatchException):
      series.setShading(7)
    with self.assertRaises(DispatchException):
      series.setShading(None)


class TestLedgerByHandMixed1XYCharts(_OrSkip, BaseTest):
  """The map of the configurations of the points of QXYSeries of
  QtCharts, which wants a QApplication, in a process without QtGraphs;
  see the docstring of the file."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject of QtCharts wants."""
    if 'cutienator.QtGraphs' in sys.modules:
      raise unittest.SkipTest(
          'QtGraphs is in this process, and QtCharts does not work beside '
          'it; test_charts_in_a_process_of_its_own runs these tests')
    cls.app = _app()
    from cutienator.QtWidgets import QApplication
    if not isinstance(cls.app, QApplication):
      raise unittest.SkipTest(
          'these tests need a QApplication, and another '
          'application was made before them in this run')

  def _series(self) -> Any:
    """Gives a QLineSeries of three points."""
    from cutienator.QtCharts import QLineSeries
    series = QLineSeries()
    for x in range(3):
      series.append(float(x), float(x))
    return series

  def test_points_configuration(self) -> None:
    """'setPointsConfiguration' takes a dict of dicts or the map of Qt;
    'pointsConfiguration' gives it back; a function connected to
    'pointsConfigurationChanged' is handed the map."""
    from cutienator.QtCore import QHash, QVariant
    from cutienator.QtCharts import QXYSeries
    PC = QXYSeries.PointConfiguration
    kind = QHash[int, QHash[PC, QVariant]]
    series = self._series()
    given = []
    series.pointsConfigurationChanged.connect(
        lambda configuration: given.append(configuration))
    self.assertEqual(
        self._orSkip(lambda: len(series.pointsConfiguration())), 0)
    self.assertIsInstance(series.pointsConfiguration(), kind)
    self.assertIs(QXYSeries._cutePointsConfigurationHash(PC), kind)
    series.setPointsConfiguration({
        1: {PC.Size: QVariant(7.0)},
        2: QHash[PC, QVariant]({PC.Visibility: QVariant(False)}),
    })
    found = series.pointsConfiguration()
    self.assertEqual(sorted(found.keys()), [1, 2])
    self.assertEqual(found[1][PC.Size].toDouble(), (7.0, True))
    self.assertFalse(found[2][PC.Visibility].toBool())
    self.assertEqual(series.pointConfiguration(1).keys(), [PC.Size])
    self.assertEqual(len(given), 1)
    self.assertIsInstance(given[0], kind)
    self.assertEqual(sorted(given[0].keys()), [1, 2])
    series.setPointsConfiguration(kind())
    self.assertEqual(len(series.pointsConfiguration()), 0)
    self.assertEqual(len(given), 2)
    series.pointsConfigurationChanged.emit(found)
    self.assertEqual(sorted(given[2].keys()), [1, 2])

  def test_points_configuration_refused(self) -> None:
    """What Qt does not take is refused before C++."""
    from cutienator.QtCore import QHash, QVariant
    from cutienator.QtCharts import QXYSeries
    PC = QXYSeries.PointConfiguration
    series = self._series()
    self._orSkip(lambda: len(series.pointsConfiguration()))
    with self.assertRaises(OverflowError):
      series.setPointsConfiguration({2 ** 31: {}})
    with self.assertRaises(TypeError):
      series.setPointsConfiguration({'1': {}})
    with self.assertRaises(TypeError):
      series.setPointsConfiguration({1: {PC.Size: 7.0}})
    with self.assertRaises(TypeException):
      series.setPointsConfiguration(QHash[PC, QVariant]())
    with self.assertRaises(DispatchException):
      series.setPointsConfiguration(5)
    self.assertEqual(len(series.pointsConfiguration()), 0)
