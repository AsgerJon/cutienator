"""
Ledger P247: calls with plain arguments, 0, -1, an empty list or nothing set
up yet, that ended the program: in QtGraphs, its widgets and its twin
QtDataVisualization, in QtCanvasPainter, and in the animations and shapes of
Qt 3D.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import struct
import subprocess
import sys
from typing import Any, Callable, Tuple
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QByteArray, QPoint, QSize  # NOQA
from cutienator.QtGui import QColor, QImage, QRhi, QVector3D  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA
from cutienator.occult import Rituals  # NOQA

#  What each program below begins with: a model with a number in each cell,
#  a few turns of the loop, and what was removed is removed.
BEGINNING = '''
import gc
from cutienator.QtCore import QCoreApplication, QEvent, QSizeF
from cutienator.QtGui import QImage, QStandardItem, QStandardItemModel
from cutienator.QtWidgets import QApplication
app = QApplication([])


def turn():
  gc.collect()
  for _ in range(4):
    app.processEvents()
  QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


def fill(model):
  for row in range(model.rowCount()):
    for column in range(model.columnCount()):
      model.setItem(row, column, QStandardItem(str(10 * row + column)))
  return model


def filled(rows, columns):
  return fill(QStandardItemModel(rows, columns))


def refused(call):
  try:
    call()
  except RuntimeError:
    return True
  return False
'''


class _Parts(TestCase):
  """What the tests here share."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def _part(self, name: str) -> Any:
    """A part of Qt; the test is over where it is not here."""
    if name not in Rituals.getInstalledParts():
      self.skipTest('%s is not here' % name)
    return __import__('cutienator.%s' % name, fromlist=['x'])

  def _run(self, part: str, program: str) -> None:
    """Runs a program in a process of its own, which it may end, with memory
    that nobody has written to filled with a number."""
    self._part(part)
    text = '%s\nfrom cutienator import %s as part\n%s\nprint("end")\n' % (
        BEGINNING, part, program)
    ran = subprocess.run(
        [sys.executable, '-B', '-c', text], timeout=120,
        capture_output=True, text=True,
        env=dict(os.environ, MALLOC_PERTURB_='165'))
    self.assertEqual(ran.returncode, 0, ran.stderr[-1500:])
    self.assertEqual(ran.stdout.split()[-1:], ['end'], ran.stderr[-1500:])

  def _refuse(self, error: type, *calls: Callable[[], Any]) -> None:
    """Each call raises it."""
    for number, call in enumerate(calls):
      with self.subTest(call=number), self.assertRaises(error):
        call()


class TestProxiesOfAModel(_Parts):
  """The proxies that read a model, or a height map, a turn later."""

  def test_no_series_yet(self) -> None:
    """Set up first and given to a series later, as documented."""
    self._run('QtGraphs', '''
for name in ('Bar', 'Scatter', 'Surface'):
  make = getattr(part, 'QItemModel%sDataProxy' % name)
  model = filled(3, 1)
  proxy = make(model)
  if name == 'Scatter':
    proxy.setXPosRole('display')
  else:
    proxy.setUseModelCategories(True)
  turn()
  model.insertRow(3)
  model.setItem(3, 0, QStandardItem('30'))
  turn()
  series = getattr(part, 'Q%s3DSeries' % name)(proxy)
  turn()
  if name == 'Scatter':
    assert proxy.itemCount() == 4 and proxy.itemAt(3).x() == 30.0
  else:
    assert proxy.rowCount() == 4
  empty = make()
  turn()
''')

  def test_a_height_map_with_no_series(self) -> None:
    """Its numbers and its picture before the series."""
    self._run('QtGraphs', '''
image = QImage(4, 3, QImage.Format.Format_RGB32)
image.fill(0x202020)
proxy = part.QHeightMapSurfaceDataProxy(image)
proxy.setMaxXValue(8.0)
proxy.setValueRanges(0.0, 9.0, 0.0, 9.0)
proxy.setAutoScaleY(True)
proxy.setAutoScaleY(False)
turn()
assert refused(proxy.handlePendingResolve)
series = part.QSurface3DSeries()
series.setDataProxy(proxy)
turn()
assert (proxy.rowCount(), proxy.columnCount()) == (3, 4)
assert proxy.itemAt(1, 1).y() == 32.0 and proxy.itemAt(2, 3).x() == 9.0
''')

  def test_a_model_that_grows(self) -> None:
    """A column was written past the end of the rows, and a row gave the
    graph as many again."""
    self._run('QtGraphs', '''
model = filled(3, 2)
proxy = part.QItemModelBarDataProxy(model)
proxy.setUseModelCategories(True)
series = part.QBar3DSeries(proxy)
turn()
model.insertColumn(2)
model.setItem(0, 2, QStandardItem('7'))
turn()
assert [len(row) for row in series.dataArray()] == [3, 3, 3]
assert proxy.itemAt(0, 2).value() == 7.0
model.insertRow(0)
turn()
assert proxy.rowCount() == 4 and proxy.itemAt(1, 2).value() == 7.0
model.item(1, 2).setText('8')
assert proxy.itemAt(1, 2).value() == 8.0
model.removeColumns(0, 2)
model.removeRow(0)
turn()
assert [len(row) for row in series.dataArray()] == [1, 1, 1]
''')

  def _changes(self, part: str) -> None:
    """Another model, filled in the same turn; rows below an item; and rows
    the program took from the proxy itself."""
    self._run(part, '''
for name in ('Bar', 'Surface', 'Scatter'):
  columns = 1 if name == 'Scatter' else 2
  proxy = getattr(part, 'QItemModel%sDataProxy' % name)()
  if name == 'Scatter':
    proxy.setXPosRole('display')
  else:
    proxy.setUseModelCategories(True)
  series = getattr(part, 'Q%s3DSeries' % name)(proxy)
  turn()
  count = proxy.itemCount if name == 'Scatter' else proxy.rowCount
  for rows in (3, 9):
    model = QStandardItemModel(rows, columns)
    proxy.setItemModel(model)
    fill(model)
    turn()
    assert count() == rows, (name, count())
  model.item(0).appendRows([QStandardItem('1') for _ in range(20)])
  model.item(0).child(19).setText('2')
  turn()
  assert count() == rows, (name, count())
  if name == 'Scatter':
    proxy.removeItems(0, 5)
  else:
    proxy.removeRows(0, 5)
  model.item(rows - 1).setText('5')
  model.insertRow(rows)
  turn()
  assert count() == rows + 1, (name, count())
  model.item(1).setText('77')
  item = proxy.itemAt(1) if columns == 1 else proxy.itemAt(1, 0)
  got = item.x() if columns == 1 else (
      item.value() if name == 'Bar' else item.y())
  assert got == 77.0, (name, got)
''')

  def test_a_model_given_and_filled(self) -> None:
    """In QtGraphs."""
    self._changes('QtGraphs')

  def test_a_model_given_and_filled_in_the_twin(self) -> None:
    """In QtDataVisualization."""
    self._changes('QtDataVisualization')

  def test_from_roles_to_the_model_as_it_is(self) -> None:
    """And back, with a cell changed in between."""
    self._run('QtGraphs', '''
model = filled(4, 3)
proxy = part.QItemModelBarDataProxy(model, 'display', 'display', 'display')
series = part.QBar3DSeries(proxy)
turn()
proxy.setUseModelCategories(True)
model.item(3, 2).setText('70')
turn()
assert proxy.rowCount() == 4 and proxy.itemAt(3, 2).value() == 70.0
proxy.setUseModelCategories(False)
model.item(3, 2).setText('71')
turn()
assert proxy.rowCount() == 12, proxy.rowCount()
''')


class TestSeries(_Parts):
  """The series of QtGraphs."""

  def test_bars_replaced(self) -> None:
    """In no series, by a set that is there, and by sets of its own."""
    graphs = self._part('QtGraphs')
    series = graphs.QBarSeries()
    series.replace(-1, graphs.QBarSet('x'))
    self.assertEqual(series.count(), 0)
    sets = [graphs.QBarSet(name) for name in 'abc']
    for one in sets:
      series.append(one)
    series.replace(0, sets[0])
    series.replace(-1, sets[0])
    self.assertFalse(series.replace([sets[2], sets[0]]))
    self.assertEqual([one.label() for one in series.barSets()],
                     ['a', 'b', 'c'])
    series.replace(1, graphs.QBarSet('d'))
    series.replace(9, graphs.QBarSet('e'))
    self.assertEqual([one.label() for one in series.barSets()],
                     ['a', 'd', 'c'])
    self.assertTrue(series.replace([graphs.QBarSet('f')]))
    self.assertEqual([one.label() for one in series.barSets()], ['f'])

  def test_no_delegate_to_update(self) -> None:
    """Qt writes a property of it at once."""
    from cutienator.QtQuick import QQuickItem
    series = self._part('QtGraphs').QCustomSeries()
    series.append()
    self._refuse(TypeError, lambda: series.updateDelegate(None, 0))
    series.updateDelegate(QQuickItem(), 0)
    self._refuse(IndexError, lambda: series.updateDelegate(QQuickItem(), 1))


class TestGraphsInAWidget(_Parts):
  """The graphs of QtGraphsWidgets, which 'setWidget' makes."""

  def test_no_widget(self) -> None:
    """Every function that needs the graph says so, and no other."""
    package = self._part('QtGraphsWidgets')
    graphs = self._part('QtGraphs')
    bars, surface, scatter = (
        package.Q3DBarsWidgetItem(), package.Q3DSurfaceWidgetItem(),
        package.Q3DScatterWidgetItem())
    image = graphs.QtGraphs3D.SliceCaptureType.RowImage
    self._refuse(
        RuntimeError, bars.floorLevel, bars.seriesList, bars.axes,
        bars.scene, bars.activeTheme, bars.renderToImage,
        lambda: bars.setFloorLevel(1.0), lambda: bars.setBarThickness(1.0),
        lambda: bars.setBarSpacingRelative(True),
        lambda: bars.setMultiSeriesUniform(True),
        lambda: bars.renderSliceToImage(0, image),
        lambda: bars.addSeries(graphs.QBar3DSeries()),
        lambda: bars.addAxis(graphs.QValue3DAxis()),
        lambda: bars.setMeasureFps(True),
        lambda: scatter.addSeries(graphs.QScatter3DSeries()),
        lambda: surface.addSeries(graphs.QSurface3DSeries()),
        lambda: surface.setFlipHorizontalGrid(True),
        lambda: surface.renderSliceToImage(0, 0, image))
    self.assertIsNone(bars.widget())
    heard = []
    bars.floorLevelChanged.connect(heard.append)
    bars.floorLevelChanged.emit(2.0)
    self.assertEqual(heard, [2.0])

  def test_none_that_is_read_at_once(self) -> None:
    """A theme, an item, an axis: here, and in the twin."""
    bars = self._part('QtGraphsWidgets').Q3DBarsWidgetItem()
    self._refuse(TypeError, lambda: bars.addTheme(None),
                 lambda: bars.setActiveTheme(None),
                 lambda: bars.releaseCustomItem(None))
    package = self._part('QtDataVisualization')
    for make in (package.Q3DBars, package.Q3DScatter, package.Q3DSurface):
      with self.subTest(make.__name__):
        graph = make()
        self._refuse(TypeError, lambda: graph.addTheme(None),
                     lambda: graph.addInputHandler(None),
                     lambda: graph.addAxis(None))

  def test_a_widget_that_comes_and_goes(self) -> None:
    """Qt went on with the graph the widget had removed, and removed it
    again."""
    self._run('QtGraphsWidgets', '''
from cutienator.QtQuickWidgets import QQuickWidget
from cutienator.QtGraphs import QBar3DSeries
widget, bars = QQuickWidget(), part.Q3DBarsWidgetItem()
bars.setWidget(widget)
series = QBar3DSeries()
bars.addSeries(series)
bars.setFloorLevel(1.0)
assert bars.floorLevel() == 1.0 and len(bars.seriesList()) == 1
for index in (-1, 5):
  try:
    bars.insertSeries(index, QBar3DSeries())
  except IndexError:
    continue
  raise SystemExit(2)
bars.insertSeries(1, QBar3DSeries())
assert len(bars.seriesList()) == 2
widget.deleteLater()
del widget
turn()
assert bars.widget() is None and refused(bars.floorLevel)
bars.setWidget(QQuickWidget())
other = QQuickWidget()
bars.setWidget(other)
assert bars.floorLevel() == 0.0
other.deleteLater()
del other, bars
turn()
''')

  def test_a_slice_of_what_was_drawn(self) -> None:
    """Qt reads the bars, and the rows, it drew last."""
    self._run('QtGraphsWidgets', '''
from cutienator.QtGraphs import QBar3DSeries, QItemModelBarDataProxy
from cutienator.QtGraphs import QItemModelSurfaceDataProxy
from cutienator.QtGraphs import QSurface3DSeries, QtGraphs3D
from cutienator.QtQuick import QQuickRenderControl, QQuickWindow
from cutienator.QtQuick import QSGRendererInterface
from cutienator.QtQuickWidgets import QQuickWidget
QQuickWindow.setSceneGraphBackend('rhi')
QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
control = QQuickRenderControl()
window = QQuickWindow(control)
window.setGeometry(0, 0, 200, 200)
assert control.initialize()


def frame():
  app.processEvents()
  control.polishItems()
  control.beginFrame()
  control.sync()
  control.render()
  control.endFrame()


Kind = QtGraphs3D.SliceCaptureType
for name, make in (('Bars', QItemModelBarDataProxy),
                   ('Surface', QItemModelSurfaceDataProxy)):
  model = filled(4, 4)
  proxy = make(model)
  proxy.setUseModelCategories(True)
  series = (QBar3DSeries if name == 'Bars' else QSurface3DSeries)(proxy)
  widget, item = QQuickWidget(), getattr(part, 'Q3D%sWidgetItem' % name)()
  item.setWidget(widget)
  item.addSeries(series)
  first = () if name == 'Bars' else (0,)
  if name == 'Surface':
    assert refused(lambda: item.renderSliceToImage(0, 0, Kind.RowImage))
  turn()
  if name == 'Bars':
    assert refused(lambda: item.renderSliceToImage(0, Kind.RowImage))
  root = widget.rootObject()
  root.setParentItem(window.contentItem())
  root.setSize(QSizeF(200, 200))
  for _ in range(3):
    frame()
  for kind in (Kind.RowImage, Kind.ColumnImage, Kind.NoImage):
    for index in (0, 1, -1, 300):
      item.renderSliceToImage(*first, index, kind)
  model.removeRows(0, 2)
  model.removeColumns(0, 2)
  model.insertRows(0, 5)
  turn()
  try:
    item.renderSliceToImage(*first, 0, Kind.RowImage)
  except RuntimeError:
    pass
  for _ in range(3):
    frame()
  item.renderSliceToImage(*first, 0, Kind.RowImage)
''')


class TestCanvas(_Parts):
  """QtCanvasPainter."""

  def _drawing(self, canvas: Any, painter: Any) -> Tuple[Any, ...]:
    """All of a painter that needs something to draw with."""
    path = canvas.QCanvasPath()
    path.rect(1.0, 1.0, 5.0, 5.0)
    many = canvas.QCanvasLinearGradient(0.0, 0.0, 9.0, 9.0)
    for place in (0.0, 0.4, 0.7, 1.0):
      many.setColorAt(place, QColor(10, 20, 30))
    return (
        painter.fill, painter.stroke, painter.reset, painter.resetClipping,
        lambda: painter.fill(path), lambda: painter.stroke(path, 3),
        lambda: painter.fillRect(1.0, 1.0, 5.0, 5.0),
        lambda: painter.clearRect(1.0, 1.0, 5.0, 5.0),
        lambda: painter.strokeRect(1.0, 1.0, 5.0, 5.0),
        lambda: painter.setClipRect(1.0, 1.0, 5.0, 5.0),
        lambda: painter.setClipRect(0.0, 0.0, 0.0, 0.0),
        lambda: painter.drawBoxShadow(canvas.QCanvasBoxShadow()),
        lambda: painter.fillText('abc', 1.0, 9.0),
        lambda: painter.removePathGroup(300),
        lambda: painter.setWindingEnforce(True),
        lambda: painter.setHighQualityStroking(True),
        lambda: painter.setFillStyle(many),
        lambda: painter.setStrokeStyle(many))

  def test_a_painter_with_nothing_to_draw_with(self) -> None:
    """One made by the program, and one that comes from Qt."""
    canvas = self._part('QtCanvasPainter')
    painter = canvas.QCanvasPainter()
    self._refuse(RuntimeError, *self._drawing(canvas, painter))
    painter.beginPath()
    painter.moveTo(1.0, 2.0)
    painter.setFillStyle(canvas.QCanvasGridPattern())
    painter.setFillStyle(canvas.QCanvasLinearGradient())
    painter.translate(3.0, 4.0)
    self.assertEqual(painter.getTransform().dx(), 3.0)
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    factory = canvas.QCanvasPainterFactory()
    for call in self._drawing(canvas, factory.create(rhi)):
      call()

  def test_places_in_a_path(self) -> None:
    """Before the first command, and by a command with no point."""
    path = self._part('QtCanvasPainter').QCanvasPath()
    path.closePath()
    self.assertEqual(path.positionAt(0).x(), 0.0)
    self.assertEqual(path.sliced(0, 1).commandsSize(), 1)
    path.moveTo(1.0, 2.0)
    path.lineTo(3.0, 4.0)
    self.assertEqual(path.positionAt(0).x(), 0.0)
    self.assertEqual(path.positionAt(300).x(), 3.0)
    self.assertEqual(path.sliced(-300, 2).commandsSize(), 2)
    self.assertEqual(path.sliced(0, -300).commandsSize(), 0)
    self.assertEqual(path.sliced(1, 2).positionAt(1).y(), 4.0)

  def test_fewer_places_than_there_are_commands(self) -> None:
    """Qt took their place away and went on reading them."""
    canvas = self._part('QtCanvasPainter')
    path = canvas.QCanvasPath()
    path.moveTo(1.0, 2.0)
    path.bezierCurveTo(1.0, 2.0, 3.0, 4.0, 5.0, 6.0)
    path.reserve(0)
    path.reserve(1, 0)
    copy = canvas.QCanvasPath(path)
    self.assertEqual(copy.positionAt(1).y(), 6.0)
    path.reserve(40)
    self.assertEqual(path.commandsCapacity(), 40)
    self._refuse(ValueError, lambda: path.reserve(-1))


class TestAnimations(_Parts):
  """Qt3DAnimation."""

  def test_places_in_a_channel(self) -> None:
    """Of a clip, a channel and a component of one, and backwards."""
    package = self._part('Qt3DAnimation')
    clip, channel = package.QAnimationClipData(), package.QChannel('c')
    part = package.QChannelComponent('p')
    for held, insert, remove, one in (
        (clip, clip.insertChannel, clip.removeChannel, channel),
        (channel, channel.insertChannelComponent,
         channel.removeChannelComponent, part),
        (part, part.insertKeyFrame, part.removeKeyFrame,
         package.QKeyFrame())):
      with self.subTest(type(held).__name__):
        for place in (1, -1, 300):
          self._refuse(IndexError, lambda: insert(place, one),
                       lambda: remove(place))
        self._refuse(IndexError, lambda: remove(0))
        insert(0, one)
        insert(1, one)
        self.assertEqual(len(list(held)), 2)
        back = held.rbegin()
        self.assertEqual(len(list(back)), 2)
        self._refuse(IndexError, lambda: back[2], lambda: back[-1],
                     lambda: held.rend()[0])
        self.assertIsNotNone(back[1])
        remove(1)
        remove(0)
        self.assertEqual(len(list(held)), 0)
        self._refuse(IndexError, lambda: held.rbegin()[0])

  def test_groups_of_a_controller(self) -> None:
    """One that is not there, and None among them."""
    package = self._part('Qt3DAnimation')
    controller, group = package.QAnimationController(), None
    for place in (0, -1, 300):
      self._refuse(IndexError, lambda: controller.getGroup(place))
    self._refuse(TypeError, lambda: controller.addAnimationGroup(None),
                 lambda: package.QKeyframeAnimation().addKeyframe(None),
                 lambda: package.QVertexBlendAnimation().addMorphTarget(
                     None))
    group = package.QAnimationGroup()
    controller.addAnimationGroup(group)
    self.assertIs(controller.getGroup(0), group)

  def test_positions_and_weights(self) -> None:
    """None at all, and weights for a position that is not there."""
    package = self._part('Qt3DAnimation')
    morph = package.QMorphingAnimation()
    self._refuse(ValueError, lambda: morph.setMorphTargets([]),
                 lambda: morph.setTargetPositions([]))
    self._refuse(IndexError, lambda: morph.getWeights(0),
                 lambda: morph.setWeights(0, [1.0]))
    morph.setTargetPositions([0.0, 1.0])
    self._refuse(IndexError, lambda: morph.getWeights(2),
                 lambda: morph.setWeights(2, [1.0]),
                 lambda: morph.setWeights(-1, [1.0]))
    morph.setWeights(1, [0.5, 1.0])
    self.assertEqual(list(morph.getWeights(1)), [0.5, 1.0])
    blend = package.QVertexBlendAnimation()
    blend.setTargetPositions([])
    blend.setTargetPositions([0.0, 1.0])
    self._refuse(ValueError, lambda: blend.setTargetPositions([]))

  def test_a_position_with_nothing_to_show(self) -> None:
    """Qt read weights, morph targets and attributes that were not there."""
    self._run('Qt3DAnimation', '''
from cutienator import Qt3DCore, Qt3DRender
kept = []


def animation(make, positions, targets, weights):
  geometry, target = Qt3DCore.QGeometry(), Qt3DRender.QGeometryRenderer()
  target.setGeometry(geometry)
  made = make()
  for names in targets:
    one = part.QMorphTarget()
    for name in names:
      attribute = Qt3DCore.QAttribute()
      attribute.setName(name)
      one.addAttribute(attribute)
      kept.append(attribute)
    made.addMorphTarget(one)
    kept.append(one)
  if positions:
    made.setTargetPositions(positions)
  for place, row in enumerate(weights):
    made.setWeights(place, row)
  made.setTarget(target)
  kept.extend((geometry, target, made))
  return made, geometry


morph, blend = part.QMorphingAnimation, part.QVertexBlendAnimation
two = [['p', 'n'], ['p', 'n']]
for make, positions, targets, weights in (
    (morph, [], two, []), (morph, [0.0, 1.0], two, []),
    (morph, [0.0, 1.0], two[:1], [[0.0, 1.0]] * 2),
    (morph, [0.0, 1.0], [['p', 'n'], []], [[0.0, 1.0]] * 2),
    (blend, [], two, []), (blend, [1.0], two[:1], []),
    (blend, [0.0, 1.0, 2.0], two[:1], []),
    (blend, [0.0, 1.0], [['p', 'n'], []], [])):
  made, geometry = animation(make, positions, targets, weights)
  group = part.QAnimationGroup()
  group.addAnimation(made)
  for position in (0.5, 1.0, 3.0, -1.0):
    made.setPosition(position)
    group.setPosition(position)
made, geometry = animation(
    morph, [0.0, 1.0], two, [[1.0, 0.0], [0.0, 1.0]])
made.setPosition(1.0)
assert made.interpolator() == -1.0 and len(geometry.attributes()) == 2
made, geometry = animation(blend, [0.0, 1.0], two, [])
made.setPosition(0.25)
assert made.interpolator() == 0.25 and len(geometry.attributes()) == 4
made.setPosition(1.0)
assert made.interpolator() == 1.0
''')


class TestShapes(_Parts):
  """Qt3DExtras and Qt3DRender."""

  @staticmethod
  def _corners(geometry: Any) -> Tuple[int, int]:
    """The highest number of a corner, and how many there are."""
    numbers = bytes(geometry.indexAttribute().buffer().data())
    place = geometry.positionAttribute()
    size = len(bytes(place.buffer().data())) // place.byteStride()
    return max(struct.unpack('<%dH' % (len(numbers) // 2), numbers)), size

  def test_rings_and_slices(self) -> None:
    """Fewer than a shape can have."""
    package = self._part('Qt3DExtras')
    for shape, least in (('Sphere', 2), ('Cylinder', 1), ('Cone', 1),
                         ('Torus', 1)):
      for kind in ('Geometry', 'GeometryView', 'Mesh'):
        with self.subTest(shape + kind):
          one = getattr(package, 'Q%s%s' % (shape, kind))()
          for few in (least - 1, -1, -300):
            self._refuse(ValueError, lambda: one.setRings(few),
                         lambda: one.setSlices(min(few, 0)))
          one.setRings(least)
          one.setSlices(3)
          self.assertEqual((one.rings(), one.slices()), (least, 3))

  def test_corners_along_a_side(self) -> None:
    """Fewer than two."""
    package = self._part('Qt3DExtras')
    for kind in ('Geometry', 'GeometryView', 'Mesh'):
      plane = getattr(package, 'QPlane%s' % kind)()
      cuboid = getattr(package, 'QCuboid%s' % kind)()
      word = 'setResolution' if kind == 'Geometry' else 'setMeshResolution'
      for call in (getattr(plane, word), cuboid.setXYMeshResolution,
                   cuboid.setXZMeshResolution, cuboid.setYZMeshResolution):
        for size in (QSize(0, 0), QSize(-1, -1), QSize(1, 5)):
          self._refuse(ValueError, lambda: call(size))
        call(QSize(2, 5))

  def test_a_cone_with_one_cap(self) -> None:
    """Its corners are numbered as far as there are any."""
    package = self._part('Qt3DExtras')
    for kind in ('Geometry', 'GeometryView', 'Mesh'):
      for top in (True, False):
        for bottom in (True, False):
          with self.subTest(kind, top=top, bottom=bottom):
            one = getattr(package, 'QCone%s' % kind)()
            one.setHasTopEndcap(top)
            one.setHasBottomEndcap(bottom)
            shown = one if kind == 'Geometry' else (
                one.geometry() if kind == 'GeometryView'
                else one.view().geometry())
            self.assertLess(*self._corners(shown))
            one.setRings(3)
            one.setSlices(5)
            self.assertLess(*self._corners(shown))

  def test_a_shape_without_its_parts(self) -> None:
    """Another view, another geometry, or none."""
    package = self._part('Qt3DExtras')
    core = self._part('Qt3DCore')
    mesh, view = package.QConeMesh(), package.QConeGeometryView()
    for wrong in (None, core.QGeometryView(), package.QSphereGeometryView()):
      mesh.setView(wrong)
      self._refuse(RuntimeError, mesh.rings, lambda: mesh.setLength(2.0))
    mesh.setView(view)
    self.assertEqual(mesh.rings(), 16)
    for wrong in (None, core.QGeometry()):
      view.setGeometry(wrong)
      self._refuse(RuntimeError, mesh.rings, view.slices)
    view.setGeometry(package.QConeGeometry())
    self.assertEqual(mesh.slices(), 16)
    text = package.QExtrudedTextMesh()
    text.setText('a')
    self.assertEqual(text.text(), 'a')
    text.setGeometry(None)
    self._refuse(RuntimeError, text.text)

  def test_a_ray_with_no_scene(self) -> None:
    """There is nothing it could hit."""
    package = self._part('Qt3DRender')
    caster = package.QScreenRayCaster()
    self.assertEqual(len(caster.pick(QPoint(3, 4))), 0)
    self.assertEqual(caster.position(), QPoint(3, 4))
    ray = package.QRayCaster()
    self.assertEqual(len(ray.pick(
        QVector3D(0.0, 0.0, 1.0), QVector3D(0.0, 0.0, -1.0), 5.0)), 0)
    self.assertEqual(ray.length(), 5.0)

  def test_a_ray_before_the_first_frame(self) -> None:
    """An engine that has not looked at the scene yet."""
    self._run('Qt3DRender', '''
from cutienator import Qt3DCore
from cutienator.QtCore import QPoint
engine = Qt3DCore.QAspectEngine()
engine.setRunMode(Qt3DCore.QAspectEngine.RunMode.Manual)
aspect = part.QRenderAspect()
engine.registerAspect(aspect)
root, caster = Qt3DCore.QEntity(), part.QScreenRayCaster()
root.addComponent(caster)
engine.setRootEntity(root)
assert len(caster.pick(QPoint(1, 2))) == 0
turn()
assert len(caster.pick(QPoint(3, 2))) == 0
''')

  def test_a_copy_of_a_texture(self) -> None:
    """Both had the same data, which each removed."""
    self._run('Qt3DRender', '''
first = part.QTextureImageData()
first.setImage(QImage(4, 4, QImage.Format.Format_ARGB32))
second = part.QTextureImageData(first)
second.setHeight(2)
assert (first.height(), second.height()) == (4, 2)
del first
turn()
assert second.width() == 4 and len(second.data()) == 32
del second
turn()
''')

  def test_a_texture_with_fewer_bytes(self) -> None:
    """Than its numbers make."""
    image = self._part('Qt3DRender').QTextureImageData()
    image.setImage(QImage(4, 4, QImage.Format.Format_ARGB32))
    held = image.data()
    self.assertEqual(len(held), 64)
    image.setWidth(5)
    self._refuse(ValueError, image.data)
    image.setData(QByteArray(b'abc'), -4)
    self._refuse(ValueError, image.data)
    self.assertEqual(len(held), 64)
    self.assertEqual(len(image.data(0, 0, 3)), 0)
