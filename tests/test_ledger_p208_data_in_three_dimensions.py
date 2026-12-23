"""
The ledger's P208: the graphs of three dimensions of QtDataVisualization and
QtGraphs, and the jobs, events and windows of Qt 3D. A row, an array of rows
and the bytes of a texture are taken as what they are, and no number as the
address of one; what Qt reads without a look is looked at first.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import importlib
import os
import subprocess
import sys
import time
import unittest
from array import array
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QEvent, QList, QPoint, QPointF, Qt  # NOQA
from cutienator.QtGui import QFont, QImage, QKeyEvent, QMouseEvent  # NOQA
from cutienator.QtGui import QQuaternion, QTouchEvent, QVector3D  # NOQA
from cutienator.QtGui import QWheelEvent  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  The largest int of C++.
F = 2 ** 31 - 1


def _part(name: str) -> Any:
  """Gives a package of cutienator, or skips the test where Qt has not the
  part here: the first use of its target file says so."""
  package = importlib.import_module('cutienator.%s' % name)
  try:
    getattr(package, {
        'QtDataVisualization': 'QBarDataItem',
        'QtGraphs': 'QBarDataItem', 'Qt3DExtras': 'QSphereMesh',
        'Qt3DInput': 'QMouseDevice', 'Qt3DCore': 'QEntity'}[name])()
  except NotImplementedError as missing:
    raise unittest.SkipTest(str(missing)[:120])
  return package


def _run(program: str) -> str:
  """Runs a program of its own, for what changes the whole program or wants
  none of its application, and gives what it printed."""
  done = subprocess.run(
      [sys.executable, '-B', '-c', program], stdout=subprocess.PIPE,
      stderr=subprocess.PIPE, timeout=120)
  if done.returncode:
    raise AssertionError('%d: %s' % (
        done.returncode, done.stderr.decode()[-1500:]))
  return done.stdout.decode().strip()


class TestDataInThreeDimensions(unittest.TestCase):
  """What a program hands a graph of three dimensions and Qt 3D."""

  @classmethod
  def setUpClass(cls) -> None:
    """A graph and its events need an application."""
    cls.app = QApplication.instance() or QApplication(['p208'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  BARS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _bars(*values: float) -> List[Any]:
    """A row of bars, as a list of Python."""
    from cutienator.QtDataVisualization import QBarDataItem
    return [QBarDataItem(value) for value in values]

  @staticmethod
  def _values(proxy: Any, *lengths: int) -> List[List[float]]:
    """The values of the bars of a proxy whose rows are so long."""
    return [[proxy.itemAt(row, column).value() for column in range(length)]
            for row, length in enumerate(lengths)]

  def test_one_row_of_bars(self) -> None:
    """A row of bars is a list, a tuple or a QBarDataRow, with a label and
    without."""
    package = _part('QtDataVisualization')
    proxy = package.QBarDataProxy()
    self.assertEqual(proxy.addRow(self._bars(1.0, 2.0)), 0)
    self.assertEqual(proxy.addRow(tuple(self._bars(3.0)), 'three'), 1)
    row = QList[package.QBarDataItem](self._bars(4.0, 5.0))
    self.assertEqual(proxy.addRow(row), 2)
    self.assertEqual(self._values(proxy, 2, 1, 2),
                     [[1.0, 2.0], [3.0], [4.0, 5.0]])
    proxy.insertRow(0, self._bars(0.0))
    proxy.insertRow(4, row, 'last')
    proxy.setRow(1, self._bars(9.0))
    proxy.setRow(2, row, 'set')
    self.assertEqual(self._values(proxy, 1, 1, 2, 2, 2), [
        [0.0], [9.0], [4.0, 5.0], [4.0, 5.0], [4.0, 5.0]])
    self.assertEqual(list(proxy.rowLabels()),
                     ['', 'three', 'set', '', 'last'])

  def test_a_row_handed_over_stays_the_programs(self) -> None:
    """Qt has a row of its own: the one handed over is written to and read
    after Qt removed that."""
    package = _part('QtDataVisualization')
    proxy = package.QBarDataProxy()
    row = QList[package.QBarDataItem](self._bars(1.0))
    proxy.addRow(row)
    proxy.addRow(row)
    row.append(self._bars(2.0)[0])
    with self.assertRaises(IndexError):
      proxy.itemAt(0, 1)
    proxy.removeRows(0, 2)
    self.assertEqual(proxy.rowCount(), 0)
    self.assertEqual([bar.value() for bar in row], [1.0, 2.0])
    proxy.resetArray([row, row])
    proxy.resetArray()
    self.assertEqual([bar.value() for bar in row], [1.0, 2.0])

  def test_a_whole_array_of_bars(self) -> None:
    """'resetArray' takes the rows, as Qt's documentation hands them."""
    package = _part('QtDataVisualization')
    proxy = package.QBarDataProxy()
    proxy.resetArray([self._bars(1.0), tuple(self._bars(2.0, 3.0))])
    self.assertEqual(self._values(proxy, 1, 2), [[1.0], [2.0, 3.0]])
    proxy.resetArray((self._bars(4.0),), ['row'], ['column'])
    self.assertEqual(self._values(proxy, 1), [[4.0]])
    self.assertEqual(list(proxy.rowLabels()), ['row'])
    self.assertEqual(list(proxy.columnLabels()), ['column'])
    kind = QList[QList[package.QBarDataItem]]
    rows = kind([QList[package.QBarDataItem](self._bars(5.0, 6.0))])
    proxy.resetArray(rows)
    self.assertEqual(self._values(proxy, 2), [[5.0, 6.0]])
    proxy.resetArray(None, [], [])
    self.assertEqual(proxy.rowCount(), 0)
    self.assertEqual(rows[0][1].value(), 6.0)

  def test_no_number_is_a_row(self) -> None:
    """No int is taken as the address of a row or of an array, and nothing
    else that holds no items of the graph."""
    package = _part('QtDataVisualization')
    bars, grid = package.QBarDataProxy(), package.QSurfaceDataProxy()
    points = package.QScatterDataProxy()
    bars.addRow(self._bars(1.0))
    wrong = (5, True, 0, 'row', ['a'], self._bars(1.0)[0])
    for given in wrong:
      for call in (
          lambda: bars.addRow(given), lambda: bars.addRow(given, 'a'),
          lambda: bars.insertRow(0, given), lambda: bars.setRow(0, given),
          lambda: bars.insertRow(0, given, 'a'),
          lambda: bars.setRow(0, given, 'a'),
          lambda: bars.resetArray(given),
          lambda: bars.resetArray(given, [], []),
          lambda: bars.resetArray([given]),
          lambda: grid.addRow(given), lambda: grid.insertRow(0, given),
          lambda: grid.resetArray(given), lambda: grid.resetArray([given]),
          lambda: points.resetArray(given)):
        with self.subTest(given=given):
          with self.assertRaises(TypeError):
            call()
    self.assertEqual(self._values(bars, 1), [[1.0]])
    self.assertEqual(grid.rowCount() + points.itemCount(), 0)

  def test_what_an_item_is_made_of(self) -> None:
    """In a list a number is a bar, and a QVector3D a point of a surface, as
    C++ makes the one of the other (the ledger's P212); a number alone is no
    row."""
    package = _part('QtDataVisualization')
    bars, grid = package.QBarDataProxy(), package.QSurfaceDataProxy()
    bars.addRow([1.0, 2])
    bars.insertRow(0, (3.0,), 'first')
    self.assertEqual(self._values(bars, 1, 2), [[3.0], [1.0, 2.0]])
    bars.resetArray([[4.0], [5.0]])
    self.assertEqual(self._values(bars, 1, 1), [[4.0], [5.0]])
    with self.assertRaises(TypeError):
      bars.resetArray([4.0])
    grid.addRow([QVector3D(1, 2, 3), QVector3D(4, 5, 6)])
    self.assertEqual(grid.itemAt(0, 1).position(), QVector3D(4, 5, 6))

  def test_places_of_bars(self) -> None:
    """A row or a bar there is none at is refused, and a row of None has
    no bars."""
    package = _part('QtDataVisualization')
    proxy, bar = package.QBarDataProxy(), self._bars(7.0)[0]
    proxy.addRow(self._bars(1.0, 2.0))
    proxy.addRow(None)
    for place in (2, -1, F):
      for call in (
          lambda: proxy.rowAt(place), lambda: proxy.itemAt(place, 0),
          lambda: proxy.itemAt(0, place),
          lambda: proxy.itemAt(QPoint(0, place)),
          lambda: proxy.setItem(place, 0, bar),
          lambda: proxy.setItem(0, place, bar),
          lambda: proxy.setItem(QPoint(place, 0), bar),
          lambda: proxy.setRow(place, [bar]),
          lambda: proxy.setRow(place, None, 'a')):
        with self.subTest(place=place):
          with self.assertRaises(IndexError):
            call()
    for place in (3, -1, F):
      with self.assertRaises(IndexError):
        proxy.insertRow(place, [bar])
    with self.assertRaises(IndexError):
      proxy.itemAt(1, 0)
    with self.assertRaises(IndexError):
      proxy.removeRows(-1, 1)
    proxy.setItem(QPoint(0, 1), bar)
    self.assertEqual(self._values(proxy, 2), [[1.0, 7.0]])
    proxy.removeRows(1, F)
    self.assertEqual(proxy.rowCount(), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SURFACES AND POINTS  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _heights(*heights: float) -> List[Any]:
    """A row of a surface, as a list of Python."""
    from cutienator.QtDataVisualization import QSurfaceDataItem
    return [QSurfaceDataItem(QVector3D(float(index), height, 0.0))
            for index, height in enumerate(heights)]

  def test_rows_of_a_surface(self) -> None:
    """A row of a surface and its whole array are taken as those of bars,
    each row as long as the others."""
    package = _part('QtDataVisualization')
    grid = package.QSurfaceDataProxy()
    self.assertEqual(grid.addRow(self._heights(1.0, 2.0)), 0)
    row = QList[package.QSurfaceDataItem](self._heights(3.0, 4.0))
    self.assertEqual(grid.addRow(row), 1)
    grid.insertRow(1, tuple(self._heights(5.0, 6.0)))
    grid.setRow(0, row)
    self.assertEqual([grid.itemAt(place, 1).y() for place in range(3)],
                     [4.0, 6.0, 4.0])
    for call in (lambda: grid.addRow(self._heights(1.0)),
                 lambda: grid.insertRow(0, self._heights(1.0, 2.0, 3.0)),
                 lambda: grid.setRow(0, []),
                 lambda: grid.resetArray([row, self._heights(1.0)])):
      with self.assertRaises(ValueError):
        call()
    for call in (lambda: grid.addRow(None), lambda: grid.setRow(0, None),
                 lambda: grid.insertRow(0, None)):
      with self.assertRaises(TypeError):
        call()
    self.assertEqual(grid.rowCount(), 3)
    grid.resetArray([self._heights(8.0, 9.0, 7.0)])
    self.assertEqual((grid.rowCount(), grid.columnCount()), (1, 3))
    self.assertEqual(grid.itemAt(QPoint(0, 2)).y(), 7.0)
    grid.resetArray(None)
    self.assertEqual(grid.rowCount(), 0)
    self.assertEqual(row[1].y(), 4.0)

  def test_places_of_a_surface(self) -> None:
    """A row or an item of a surface there is none at is refused."""
    package = _part('QtDataVisualization')
    grid = package.QSurfaceDataProxy()
    item = self._heights(7.0)[0]
    with self.assertRaises(IndexError):
      grid.itemAt(0, 0)
    grid.addRow(self._heights(1.0, 2.0))
    for place in (2, -1, F):
      for call in (
          lambda: grid.itemAt(place, 0), lambda: grid.itemAt(0, place),
          lambda: grid.itemAt(QPoint(0, place)),
          lambda: grid.setItem(place, 0, item),
          lambda: grid.setItem(QPoint(0, place), item),
          lambda: grid.setRow(place, [item, item]),
          lambda: grid.insertRow(place, [item, item])):
        with self.subTest(place=place):
          with self.assertRaises(IndexError):
            call()
    with self.assertRaises(IndexError):
      grid.removeRows(-1, 1)
    grid.setItem(0, 1, item)
    self.assertEqual(grid.itemAt(0, 1).y(), 7.0)

  def test_points(self) -> None:
    """The array of points is a list, and a point there is none at is
    refused."""
    package = _part('QtDataVisualization')
    points = package.QScatterDataProxy()
    made = [package.QScatterDataItem(QVector3D(place, 0, 0))
            for place in range(3)]
    points.resetArray(made)
    kept = QList[package.QScatterDataItem](made[:2])
    self.assertEqual(points.itemCount(), 3)
    points.resetArray(kept)
    self.assertEqual(points.itemAt(1).x(), 1.0)
    for place in (2, -1, F):
      for call in (
          lambda: points.itemAt(place),
          lambda: points.setItem(place, made[0]),
          lambda: points.setItems(place, made[:1])):
        with self.subTest(place=place):
          with self.assertRaises(IndexError):
            call()
    for place in (3, -1, F):
      with self.assertRaises(IndexError):
        points.insertItem(place, made[0])
      with self.assertRaises(IndexError):
        points.insertItems(place, made)
    with self.assertRaises(IndexError):
      points.removeItems(-1, 1)
    with self.assertRaises(ValueError):
      points.removeItems(0, -1)
    points.insertItem(2, made[2])
    points.setItems(0, made[1:])
    self.assertEqual([points.itemAt(place).x() for place in range(3)],
                     [1.0, 2.0, 2.0])
    points.resetArray(None)
    self.assertEqual(points.itemCount(), 0)
    self.assertEqual(len(kept), 2)

  def test_an_item_outlives_its_row(self) -> None:
    """An item a proxy gives is a copy of its own: it is what it was once
    the row or the array it lay in is gone, and other rows lie there."""
    package = _part('QtDataVisualization')
    bars, grid = package.QBarDataProxy(), package.QSurfaceDataProxy()
    points = package.QScatterDataProxy()
    point = package.QScatterDataItem(QVector3D(1, 2, 3))
    for _ in range(20):
      bars.resetArray([self._bars(4.0, 5.0)])
      grid.resetArray([self._heights(4.0, 5.0)])
      points.resetArray([point])
      kept = [bars.itemAt(0, 0), bars.itemAt(QPoint(0, 0)),
              grid.itemAt(0, 0), grid.itemAt(QPoint(0, 0)),
              points.itemAt(0)]
      bars.resetArray([self._bars(8.0, 8.0)])
      grid.resetArray([self._heights(8.0, 8.0)])
      points.resetArray([package.QScatterDataItem(QVector3D(8, 8, 8))])
      more = [QList[package.QBarDataItem](self._bars(9.0, 9.0)),
              QList[package.QSurfaceDataItem](self._heights(9.0, 9.0)),
              QList[package.QScatterDataItem]([points.itemAt(0)])]
      self.assertEqual([len(one) for one in more], [2, 2, 1])
      self.assertEqual([kept[0].value(), kept[1].value()], [4.0, 4.0])
      self.assertEqual([one.y() for one in kept[2:]], [4.0, 4.0, 2.0])
    kept[0].setValue(6.0)
    self.assertEqual(bars.itemAt(0, 0).value(), 8.0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  VOLUMES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_texture_of_a_volume(self) -> None:
    """The texture of a volume is the bytes of it, in both packages."""
    data = bytes(range(64))
    for name in ('QtDataVisualization', 'QtGraphs'):
      volume = _part(name).QCustom3DVolume()
      volume.setTextureDimensions(4, 2, 2)
      for given in (data, bytearray(data), memoryview(data), list(data),
                    tuple(data), array('B', data), QList['uchar'](data)):
        with self.subTest(package=name, given=type(given).__name__):
          volume.setTextureData(None)
          volume.setTextureData(given)
          image = volume.renderSlice(Qt.Axis.ZAxis, 1)
          self.assertEqual((image.width(), image.height()), (4, 2))
          #  The bytes of a pixel are blue, green, red and alpha.
          self.assertEqual(image.pixelColor(1, 0).blue(), 36)
          self.assertEqual(image.pixelColor(1, 1).alpha(), 55)

  def test_a_volume_made_with_its_texture(self) -> None:
    """The constructor takes the bytes too, with a parent and without."""
    grey = QImage.Format.Format_Indexed8
    colors = [0xff000000 + shade * 0x010101 for shade in range(256)]
    for name in ('QtDataVisualization', 'QtGraphs'):
      kind = _part(name).QCustom3DVolume
      sides = (QVector3D(), QVector3D(1, 1, 1), QQuaternion(), 4, 1, 2)
      for more in ((), (None,), (self.app,)):
        with self.subTest(package=name, more=len(more)):
          volume = kind(*sides, bytes(range(8)), grey, colors, *more)
          image = volume.renderSlice(Qt.Axis.ZAxis, 1)
          self.assertEqual(image.pixelColor(3, 0).red(), 7)
      empty = kind(*sides, None, grey, colors)
      self.assertIsNone(empty.textureData())
      with self.assertRaises(TypeError):
        kind(*sides, 5, grey, colors)
      for given in (bytes(7), QList['uchar']([0] * 7)):
        with self.assertRaises(ValueError):
          kind(*sides, given, grey, colors)

  def test_what_is_no_texture(self) -> None:
    """No number is the address of a texture, and a number too large for a
    byte is refused."""
    for name in ('QtDataVisualization', 'QtGraphs'):
      volume = _part(name).QCustom3DVolume()
      for given in (5, True, 0, 'text', ['a'], object()):
        with self.subTest(package=name, given=given):
          with self.assertRaises(TypeError):
            volume.setTextureData(given)
      for given in ([256], (-1,)):
        with self.assertRaises(ValueError):
          volume.setTextureData(given)
      self.assertIsNone(volume.textureData())

  def test_a_texture_smaller_than_its_sizes(self) -> None:
    """Qt reads a texture by its sizes, so one that holds less is refused
    where a slice of it is read or written."""
    image = QImage(4, 4, QImage.Format.Format_ARGB32)
    for name in ('QtDataVisualization', 'QtGraphs'):
      volume = _part(name).QCustom3DVolume()
      volume.setTextureDimensions(4, 4, 4)
      for given in (None, b'', bytes(255)):
        volume.setTextureData(given)
        for axis in (Qt.Axis.XAxis, Qt.Axis.YAxis, Qt.Axis.ZAxis):
          with self.subTest(package=name, given=given, axis=axis):
            with self.assertRaises(ValueError):
              volume.renderSlice(axis, 3)
            with self.assertRaises(ValueError):
              volume.setSubTextureData(axis, 3, bytes(64))
            with self.assertRaises(ValueError):
              volume.setSubTextureData(axis, 3, image)
            self.assertTrue(volume.renderSlice(axis, 4).isNull())
            self.assertTrue(volume.renderSlice(axis, -1).isNull())
      volume.setTextureData(bytes(256))
      volume.setSubTextureData(Qt.Axis.XAxis, 3, b'\x07' * 64)
      self.assertEqual(
          volume.renderSlice(Qt.Axis.YAxis, 0).pixelColor(3, 0).red(), 7)

  def test_a_slice_handed_as_an_image(self) -> None:
    """With one byte for a point Qt copies lines of 10 bytes for a width of
    7, and an image has lines of 8 there: refused. Any other image goes in
    as before, and one of another size is left alone, as Qt does."""
    grey = QImage.Format.Format_Indexed8
    colors = [0xff000000 + shade * 0x010101 for shade in range(256)]
    for name in ('QtDataVisualization', 'QtGraphs'):
      volume = _part(name).QCustom3DVolume()
      volume.setTextureFormat(grey)
      volume.setColorTable(colors)
      for width in (5, 6, 7, 8):
        volume.setTextureDimensions(width, 4, 4)
        volume.setTextureData(
            bytes(volume.textureDataWidth() * 4 * 4))
        image = QImage(width, 4, grey)
        image.fill(9)
        for axis in (Qt.Axis.YAxis, Qt.Axis.ZAxis):
          with self.subTest(package=name, width=width, axis=axis):
            if width == 7:
              with self.assertRaises(ValueError):
                volume.setSubTextureData(axis, 1, image)
              continue
            volume.setSubTextureData(axis, 1, image)
            made = volume.renderSlice(axis, 1)
            self.assertEqual(made.pixelColor(0, 0).red(), 9)
        across = QImage(4, 4, grey)
        across.fill(5)
        volume.setSubTextureData(Qt.Axis.XAxis, 1, across)
        made = volume.renderSlice(Qt.Axis.XAxis, 1)
        self.assertEqual(made.pixelColor(3, 3).red(), 5)
        volume.setSubTextureData(Qt.Axis.ZAxis, 1, QImage(3, 3, grey))

  def test_bytes_that_say_another_length(self) -> None:
    """Qt reads as many bytes as there are, whatever the class of a program
    built on 'bytes' says."""

    class Longer(bytes):
      """Bytes that say they are more than they are."""

      def __len__(self) -> int:
        """Too many."""
        return 10 ** 6

    grey = QImage.Format.Format_Indexed8
    for name in ('QtDataVisualization', 'QtGraphs'):
      kind = _part(name).QCustom3DVolume
      with self.assertRaises(ValueError):
        kind(QVector3D(), QVector3D(1, 1, 1), QQuaternion(), 8, 8, 8,
             Longer(b'ab'), grey, [])
      volume = kind()
      volume.setTextureDimensions(4, 4, 4)
      volume.setTextureData(Longer(b'ab'))
      with self.assertRaises(ValueError):
        volume.renderSlice(Qt.Axis.ZAxis, 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE MOUSE, LABELS AND SURFACES OF WINDOWS  # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _mouse(kind: QEvent.Type, button: Qt.MouseButton) -> QMouseEvent:
    """An event of the mouse at the point 1, 1."""
    return QMouseEvent(kind, QPointF(1, 1), QPointF(1, 1), button, button,
                       Qt.KeyboardModifier.NoModifier)

  def test_a_handler_with_no_scene(self) -> None:
    """A handler of the mouse or of touch in no graph has no scene, which
    Qt reads: an event it would read it for is refused, and no other."""
    package = _part('QtDataVisualization')
    press, move = QEvent.Type.MouseButtonPress, QEvent.Type.MouseMove
    left, right = Qt.MouseButton.LeftButton, Qt.MouseButton.RightButton
    spot = QPoint(1, 1)
    wheel = QWheelEvent(
        QPointF(1, 1), QPointF(1, 1), QPoint(0, 0), QPoint(0, 120),
        Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase, False)
    touch = QTouchEvent(QEvent.Type.TouchBegin)
    for kind in (package.Q3DInputHandler, package.QTouch3DInputHandler):
      with self.subTest(kind=kind.__name__):
        handler = kind()
        for button in (left, right):
          with self.assertRaises(ValueError):
            handler.mousePressEvent(self._mouse(press, button), spot)
        with self.assertRaises(ValueError):
          handler.wheelEvent(wheel)
        handler.mousePressEvent(
            self._mouse(press, Qt.MouseButton.MiddleButton), spot)
        handler.mouseReleaseEvent(self._mouse(press, left), spot)
        handler.setSelectionEnabled(False)
        handler.setZoomEnabled(False)
        handler.mousePressEvent(self._mouse(press, left), spot)
        handler.wheelEvent(wheel)
        handler.setZoomEnabled(True)
        handler.setScene(package.Q3DScene())
        handler.wheelEvent(wheel)
        #  The right button turns the graph from here on.
        handler.mousePressEvent(self._mouse(press, right), spot)
        handler.mouseMoveEvent(self._mouse(move, right), spot)
        handler.setScene(None)
        with self.assertRaises(ValueError):
          handler.mouseMoveEvent(self._mouse(move, right), spot)
        for call in (lambda: handler.mousePressEvent(None, spot),
                     lambda: handler.wheelEvent(None)):
          with self.assertRaises(TypeError):
            call()
    handler = package.QTouch3DInputHandler()
    with self.assertRaises(ValueError):
      handler.touchEvent(touch)
    with self.assertRaises(TypeError):
      handler.touchEvent(None)
    handler.setScene(package.Q3DScene())
    handler.touchEvent(touch)

  def test_a_label_where_there_is_no_opengl(self) -> None:
    """A label asks OpenGL how large an image may be: where the platform
    has none it is refused, and no program ends."""
    package = _part('QtDataVisualization')
    if QApplication.platformName() != 'offscreen':
      self.skipTest('this platform may have OpenGL')
    for given in ((), (None,), (
        'x', QFont('Arial'), QVector3D(), QVector3D(), QQuaternion())):
      with self.subTest(given=len(given)):
        with self.assertRaises(RuntimeError) as caught:
          package.QCustom3DLabel(*given)
        self.assertIn("'offscreen'", str(caught.exception))

  def test_the_format_of_a_graph(self) -> None:
    """'qDefaultSurfaceFormat' of both packages, a function of no class."""
    package = _part('QtDataVisualization')
    for smooth, samples in ((True, 8), (False, 0)):
      made = package.qDefaultSurfaceFormat(smooth)
      self.assertEqual(
          (made.depthBufferSize(), made.stencilBufferSize()), (24, 8))
      if made.version() == (2, 1):
        self.assertEqual(made.samples(), samples)
    graph = package.Q3DBars(package.qDefaultSurfaceFormat(True))
    self.assertEqual(graph.requestedFormat().depthBufferSize(), 24)
    with self.assertRaises(TypeError):
      package.qDefaultSurfaceFormat()
    graphs = _part('QtGraphs')
    self.assertIn('qDefaultSurfaceFormat', dir(graphs))
    made = graphs.qDefaultSurfaceFormat(True)
    self.assertEqual(
        (made.depthBufferSize(), made.stencilBufferSize()), (24, 8))

  def test_with_no_application(self) -> None:
    """What asks the platform is refused where there is none yet."""
    _part('QtDataVisualization')
    _part('QtGraphs')
    said = _run("""
from cutienator import QtDataVisualization, QtGraphs
from cutienator.QtCore import QCoreApplication
for app in (None, QCoreApplication(['p208'])):
  for call in (lambda: QtDataVisualization.qDefaultSurfaceFormat(True),
               lambda: QtGraphs.qDefaultSurfaceFormat(False),
               QtDataVisualization.QCustom3DLabel):
    try:
      call()
    except RuntimeError as error:
      print('make a QGuiApplication first' in str(error))
""")
    self.assertEqual(said.split(), ['True'] * 6)

  def test_a_window_for_qt3d(self) -> None:
    """'setupWindowSurface' makes any window ready, as Qt3DWindow is. It
    changes the formats of the whole program, so it has one of its own."""
    _part('Qt3DExtras')
    said = _run("""
import os
os.environ.pop('QSG_RHI_BACKEND', None)
from cutienator import Qt3DExtras, Qt3DRender
from cutienator.QtCore import qgetenv
from cutienator.QtGui import QGuiApplication, QSurface, QWindow
app = QGuiApplication(['p208'])
window = QWindow()
Qt3DExtras.setupWindowSurface(window, Qt3DRender.API.OpenGL)
made = window.requestedFormat()
print(window.surfaceType() is QSurface.SurfaceType.OpenGLSurface,
      made.depthBufferSize(), made.stencilBufferSize(), made.samples(),
      bytes(qgetenv('QSG_RHI_BACKEND')).decode())
for given in (None, 5):
  try:
    Qt3DExtras.setupWindowSurface(given, Qt3DRender.API.OpenGL)
  except TypeError:
    print('refused')
""")
    self.assertEqual(
        said.split(), ['True', '24', '8', '4', 'opengl', 'refused',
                       'refused'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  EVENTS AND JOBS OF QT 3D   # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_event_of_a_key(self) -> None:
    """The QKeyEvent of Qt 3D is made of the one of QtGui, a copy of it."""
    package = _part('Qt3DInput')
    given = QKeyEvent(QEvent.Type.KeyPress, 65,
                      Qt.KeyboardModifier.ShiftModifier, 'a', True, 3)
    made = package.QKeyEvent(given)
    del given
    gc.collect()
    self.assertEqual((made.key(), made.text(), made.count()), (65, 'a', 3))
    self.assertEqual(
        made.modifiers(), Qt.KeyboardModifier.ShiftModifier.value)
    self.assertTrue(made.isAutoRepeat())
    self.assertFalse(made.isAccepted())
    for wrong in (QEvent(QEvent.Type.User), None, 65):
      with self.assertRaises(TypeError):
        package.QKeyEvent(wrong)

  def _jobs(self) -> Any:
    """Gives a class of jobs that notes its runs, an aspect to run them by,
    and what runs a frame."""
    package = _part('Qt3DCore')
    ran = []  # type: List[str]

    class Job(package.QAspectJob):
      """A job that notes its name as it runs."""

      def __init__(self, name: str) -> None:
        """Keeps the name."""
        super().__init__()
        self.name = name

      def run(self) -> None:
        """Notes the name, on a thread of Qt."""
        ran.append(self.name)

    class Aspect(package.QAbstractAspect):
      """An aspect that runs what it is handed."""

    engine = package.QAspectEngine()
    engine.setRunMode(package.QAspectEngine.RunMode.Manual)
    aspect = Aspect()
    engine.registerAspect(aspect)
    engine.setRootEntity(package.QEntity())
    return Job, aspect, engine.processFrame, ran

  def test_a_job_waits_for_another(self) -> None:
    """A job of a program waits for another: Qt runs that one first, also
    where the program let go of both."""
    Job, aspect, frame, ran = self._jobs()
    for kept in (True, False) * 5:
      ran.clear()
      jobs = [Job(name) for name in 'abcdef']
      for place in range(5):
        jobs[place].addDependency(jobs[place + 1])
      self.assertIs(jobs[0].dependencies()[0], jobs[1])
      for place in range(6):
        aspect.scheduleSingleShotJob(jobs[place])
      if not kept:
        del jobs
        gc.collect()
      frame()
      self.assertEqual(ran, [*'fedcba'])

  def test_a_job_waits_no_more(self) -> None:
    """'removeDependency' finds the job again, and a job that is gone is
    waited for no more."""
    Job, aspect, frame, ran = self._jobs()
    first, second, third = Job('first'), Job('second'), Job('third')
    first.addDependency(second)
    first.addDependency(third)
    first.removeDependency(second)
    self.assertEqual(first.dependencies(), [third])
    del third
    gc.collect()
    self.assertEqual(first.dependencies(), [None])
    first.removeDependency(None)
    self.assertEqual(first.dependencies(), [])
    first.addDependency(second)
    aspect.scheduleSingleShotJob(first)
    frame()
    self.assertEqual(ran, ['first'])

  def test_jobs_that_wait_for_each_other(self) -> None:
    """Jobs in a circle never run, and a frame would never end: the one
    that closes it is refused."""
    Job, aspect, frame, ran = self._jobs()
    first, second, third = Job('first'), Job('second'), Job('third')
    with self.assertRaises(ValueError):
      first.addDependency(first)
    first.addDependency(second)
    second.addDependency(third)
    first.addDependency(third)
    for one in (first, second):
      with self.assertRaises(ValueError):
        third.addDependency(one)
    for one in (first, second, third):
      aspect.scheduleSingleShotJob(one)
    frame()
    self.assertEqual(ran, ['third', 'second', 'first'])

  def test_a_long_chain_of_jobs(self) -> None:
    """Each job made to wait for the one before costs as much as the first,
    not a walk through all of them; a circle at the end is found still."""
    Job, _, _, _ = self._jobs()
    begun = time.monotonic()
    jobs = [Job('0')]
    for place in range(1, 2000):
      jobs.append(Job(str(place)))
      jobs[place].addDependency(jobs[place - 1])
    self.assertLess(time.monotonic() - begun, 15.0)
    with self.assertRaises(ValueError):
      jobs[0].addDependency(jobs[-1])
    self.assertEqual(jobs[-1].dependencies(), [jobs[-2]])


if __name__ == '__main__':
  unittest.main()
