"""
TestStubsByHandG02QtCanvasPainterMore tests the functions written by hand
on 2026-12-06 in place of their stubs: the numbers given by reference
into the object ('rx', 'ry' of QPoint and QPointF, 'rwidth', 'rheight'
of QSize and QSizeF, 'd_ref' of QtPrivate::QPropertyBindingData), the
pair and the bool of 'QXYSeries.bestFitLineEquation', and
'QCanvasOffscreenCanvas.detach'. They run against the real target files.
Where a check stands on a ritual the target files here do not have yet
(one written by hand on 2026-12-06), or on a part of Qt not installed
here, it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtWidgets import QApplication
  found = QApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestStubsByHandG02QtCanvasPainterMore(BaseTest):
  """The functions written by hand in place of their stubs."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject of QtCharts wants."""
    cls.app = _app()
    from cutienator.QtWidgets import QApplication
    if not isinstance(cls.app, QApplication):
      raise unittest.SkipTest(
          'these tests need a QApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def test_point_in_place(self) -> None:
    """QPoint.rx and QPoint.ry read and write the coordinates in place,
    and hold the point."""
    from cutienator.QtCore import QPoint
    point = QPoint(3, 4)
    x, y = point.rx(), point.ry()
    self.assertIsInstance(x, ctypes.c_int)
    self.assertIsInstance(y, ctypes.c_int)
    self.assertEqual((x.value, y.value), (3, 4))
    x.value += 5
    y.value = -7
    self.assertEqual((point.x(), point.y()), (8, -7))
    point.setX(11)
    self.assertEqual(x.value, 11)
    x.value = 2 ** 31 - 1
    y.value = -2 ** 31
    self.assertEqual((point.x(), point.y()), (2 ** 31 - 1, -2 ** 31))
    self.assertEqual(QPoint().rx().value, 0)
    held = QPoint(1, 2).ry()
    gc.collect()
    self.assertEqual(held.value, 2)
    held.value = 9
    self.assertEqual(held.__held_inside__.y(), 9)
    with self.assertRaises(TypeError):
      point.rx().value = 1.5

  def test_point_f_in_place(self) -> None:
    """QPointF.rx and QPointF.ry read and write the coordinates in place,
    and hold the point."""
    from cutienator.QtCore import QPointF
    point = QPointF(1.5, 2.5)
    x, y = point.rx(), point.ry()
    self.assertIsInstance(x, ctypes.c_double)
    self.assertEqual((x.value, y.value), (1.5, 2.5))
    x.value = 9.25
    y.value -= 5.0
    self.assertEqual((point.x(), point.y()), (9.25, -2.5))
    x.value = 1e300
    self.assertEqual(point.x(), 1e300)
    held = QPointF(0.5, -0.5).rx()
    gc.collect()
    self.assertEqual(held.value, 0.5)
    held.value = 3.0
    self.assertEqual(held.__held_inside__.x(), 3.0)

  def test_size_in_place(self) -> None:
    """QSize.rwidth and QSize.rheight read and write the sides in place,
    and hold the size."""
    from cutienator.QtCore import QSize
    size = QSize(3, 4)
    width, height = size.rwidth(), size.rheight()
    self.assertIsInstance(width, ctypes.c_int)
    self.assertEqual((width.value, height.value), (3, 4))
    width.value *= 10
    height.value += 1
    self.assertEqual((size.width(), size.height()), (30, 5))
    self.assertTrue(QSize().rwidth().value < 0)
    held = QSize(6, 7).rheight()
    gc.collect()
    self.assertEqual(held.value, 7)
    held.value = 0
    self.assertTrue(held.__held_inside__.isEmpty())

  def test_size_f_in_place(self) -> None:
    """QSizeF.rwidth and QSizeF.rheight read and write the sides in
    place, and hold the size."""
    from cutienator.QtCore import QSizeF
    size = QSizeF(1.0, 2.0)
    width, height = size.rwidth(), size.rheight()
    self.assertIsInstance(height, ctypes.c_double)
    width.value = 0.5
    height.value = -1.0
    self.assertEqual((size.width(), size.height()), (0.5, -1.0))
    self.assertFalse(size.isValid())
    held = QSizeF(4.0, 8.0).rwidth()
    gc.collect()
    self.assertEqual(held.value, 4.0)

  def test_property_binding_data_d_ref(self) -> None:
    """d_ref gives the number of the binding data in place."""
    from cutienator.QtCore import QtPrivate
    data = QtPrivate.QPropertyBindingData()
    number = data.d_ref()
    self.assertIsInstance(number, ctypes.c_size_t)
    self.assertEqual(number.value, 0)
    self.assertEqual(data.d(), 0)
    #  A number with neither of Qt's two low bits set: no binding, no
    #  proxy; nothing of Qt reads it as an address before it is put back.
    number.value = 8
    self.assertEqual(data.d_ptr, 8)
    self.assertEqual(data.d(), 8)
    data.d_ptr = 0
    self.assertEqual(number.value, 0)
    self.assertFalse(data.hasBinding())

  def test_best_fit_line_equation(self) -> None:
    """bestFitLineEquation gives the pair as a tuple and the bool Qt
    writes after it."""
    from cutienator.QtCharts import QLineSeries
    series = QLineSeries()
    self.assertEqual(series.bestFitLineEquation(), ((0.0, 0.0), False))
    series.append(0.0, 1.0)
    self.assertEqual(series.bestFitLineEquation(), ((0.0, 0.0), False))
    series.append(1.0, 3.0)
    series.append(2.0, 5.0)
    (a, b), ok = series.bestFitLineEquation()
    self.assertTrue(ok)
    self.assertAlmostEqual(a, 2.0)
    self.assertAlmostEqual(b, 1.0)
    upright = QLineSeries()
    upright.append(1.0, 1.0)
    upright.append(1.0, 2.0)
    self.assertEqual(upright.bestFitLineEquation(), ((0.0, 0.0), False))
    scattered = QLineSeries()
    for x, y in ((0.0, 0.0), (1.0, 1.0), (2.0, 1.0), (3.0, 2.0)):
      scattered.append(x, y)
    (a, b), ok = scattered.bestFitLineEquation()
    self.assertTrue(ok)
    self.assertAlmostEqual(a, 0.6)
    self.assertAlmostEqual(b, 0.1)
    with self.assertRaises(TypeError):
      series.bestFitLineEquation(True)

  def test_offscreen_canvas_detach(self) -> None:
    """detach gives a canvas data of its own where others share them,
    and does nothing where nobody does."""
    from cutienator.cute import CuteMixin
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas

    def dataOf(canvas: Any) -> int:
      """The address of the shared data: the canvas holds only 'd'."""
      address = CuteMixin._valueOf(canvas)
      return ctypes.c_void_p.from_address(address).value

    first = self._orSkip(QCanvasOffscreenCanvas)
    self._orSkip(first.isNull)
    second = QCanvasOffscreenCanvas(first)
    self.assertEqual(dataOf(first), dataOf(second))
    alone = dataOf(first)
    self._orSkip(second.detach)
    self.assertNotEqual(dataOf(first), dataOf(second))
    self.assertEqual(dataOf(first), alone)
    self.assertTrue(first == second)
    self.assertEqual(first.fillColor(), second.fillColor())
    own = dataOf(second)
    second.detach()
    self.assertEqual(dataOf(second), own)
    first.detach()
    self.assertEqual(dataOf(first), alone)
    self.assertTrue(second.isNull())
