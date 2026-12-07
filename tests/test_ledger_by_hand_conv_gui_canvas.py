"""
TestLedgerByHandConvGuiCanvas tests the items of the ledger of group
"conv-gui-canvas" written by hand on 2026-12-07: the conversion operators
of QCanvasBoxShadow, QCanvasCustomBrush, QCanvasGradient,
QCanvasGridPattern and QCanvasImagePattern to QCanvasBrush, of
QPainterPath::Element to QPointF, of QRgba64 to a whole number and the
'operator!' of QPixmap, and QCanvasCustomBrush.detach, whose ritual holds
Qt's own code copied by hand. They run against the real target files.
Where a check stands on a ritual the target files here do not have (the
rituals of QtCanvasPainter, which is not installed on every machine, and
the ritual written by hand on 2026-12-07), it is skipped, saying so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the application of the tests, made once: a QGuiApplication
  where none was made before, as a QPixmap and a QCanvasPainter want."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtGui import QGuiApplication
    found = QGuiApplication(sys.argv[:1])
  return found


class _OrSkip(BaseTest):
  """The skipping both classes of tests share."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs target files with the ritual: %s'
                    % str(missing)[:120])


class TestLedgerByHandConvGuiCanvas(_OrSkip):
  """The items of group conv-gui-canvas that need no QGuiApplication."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application of the run."""
    cls.app = _app()

  #  QCanvasBrush made of the brushes of other classes

  def test_canvas_brush_of_each_class(self) -> None:
    """Each brush of another class makes the QCanvasBrush of its type,
    a gradient built on QCanvasGradient as well."""
    from cutienator.QtCanvasPainter import QCanvasBrush
    from cutienator.QtCanvasPainter import QCanvasBoxGradient
    from cutienator.QtCanvasPainter import QCanvasBoxShadow
    from cutienator.QtCanvasPainter import QCanvasConicalGradient
    from cutienator.QtCanvasPainter import QCanvasCustomBrush
    from cutienator.QtCanvasPainter import QCanvasGridPattern
    from cutienator.QtCanvasPainter import QCanvasImagePattern
    from cutienator.QtCanvasPainter import QCanvasLinearGradient
    from cutienator.QtCanvasPainter import QCanvasRadialGradient
    Type = QCanvasBrush.BrushType
    made = [
        (lambda: QCanvasBoxShadow(0.0, 0.0, 5.0, 5.0), Type.BoxShadow),
        (lambda: QCanvasCustomBrush(), Type.Custom),
        (lambda: QCanvasGridPattern(), Type.GridPattern),
        (lambda: QCanvasImagePattern(), Type.ImagePattern),
        (lambda: QCanvasLinearGradient(0.0, 0.0, 10.0, 10.0),
         Type.LinearGradient),
        (lambda: QCanvasRadialGradient(), Type.RadialGradient),
        (lambda: QCanvasConicalGradient(), Type.ConicalGradient),
        (lambda: QCanvasBoxGradient(), Type.BoxGradient),
    ]
    for make, expected in made:
      brush = self._orSkip(lambda: QCanvasBrush(make()))
      self.assertIsInstance(brush, QCanvasBrush)
      self.assertIs(brush.type(), expected)

  def test_canvas_brush_made_at_once(self) -> None:
    """The brush is made when it is asked for: a later change of the
    gradient is not in it, and it gives the gradient back."""
    from cutienator.QtCanvasPainter import QCanvasBrush
    from cutienator.QtCanvasPainter import QCanvasLinearGradient
    from cutienator.QtGui import QColor
    gradient = self._orSkip(
        lambda: QCanvasLinearGradient(0.0, 0.0, 10.0, 10.0))
    brush = self._orSkip(lambda: QCanvasBrush(gradient))
    self.assertTrue(brush == QCanvasBrush(gradient))
    gradient.setStartColor(QColor(255, 0, 0))
    self.assertFalse(brush == QCanvasBrush(gradient))
    back = QCanvasLinearGradient(brush)
    self.assertTrue(
        back == QCanvasLinearGradient(0.0, 0.0, 10.0, 10.0))

  def test_canvas_brush_refuses_others(self) -> None:
    """A QCanvasBrush is made of nothing else."""
    from cutienator.QtCanvasPainter import QCanvasBrush
    from cutienator.QtGui import QColor
    for wrong in (5, 'brush', QColor(1, 2, 3), None):
      with self.assertRaises(Exception) as caught:
        QCanvasBrush(wrong)
      self.assertNotIsInstance(caught.exception, NotImplementedError)

  def test_canvas_brush_implicit(self) -> None:
    """Where a QCanvasBrush is taken, a brush of another class is made
    one, as C++ calls its 'operator QCanvasBrush()'."""
    from cutienator.cute._cute_space import CuteSpace
    from cutienator.QtCanvasPainter import QCanvasBrush
    from cutienator.QtCanvasPainter import QCanvasGridPattern
    pattern = self._orSkip(lambda: QCanvasGridPattern())
    fitting = self._orSkip(
        lambda: CuteSpace._fitImplicit(QCanvasBrush, pattern))
    self.assertIsInstance(fitting[0], QCanvasBrush)
    self.assertTrue(fitting[1])
    self.assertIs(fitting[0].type(),
                  QCanvasBrush.BrushType.GridPattern)
    self.assertIsNone(CuteSpace._fitImplicit(QCanvasBrush, 7))

  #  QCanvasCustomBrush.detach

  def test_custom_brush_detach(self) -> None:
    """A copy shares the data of the brush until 'detach' gives it a
    copy of its own, equal to the first; a brush alone keeps its own."""
    from cutienator.QtCanvasPainter import QCanvasCustomBrush

    def dataOf(brush: Any) -> int:
      """The address of the data the brush holds, its one member."""
      address = brush.uglySide.getAddress()
      return ctypes.c_void_p.from_address(address).value

    first = QCanvasCustomBrush()
    second = QCanvasCustomBrush(first)
    shared = self._orSkip(lambda: dataOf(second))
    self.assertEqual(shared, dataOf(first))
    self._orSkip(lambda: second.detach())
    self.assertNotEqual(dataOf(second), dataOf(first))
    self.assertTrue(first == second)
    own = dataOf(second)
    second.detach()
    self.assertEqual(dataOf(second), own)
    alone = QCanvasCustomBrush()
    before = dataOf(alone)
    alone.detach()
    self.assertEqual(dataOf(alone), before)

  #  QPointF made of a QPainterPath::Element

  def test_point_of_element(self) -> None:
    """QPointF(element) gives the point the element stands at, made at
    once."""
    from cutienator.QtCore import QPointF
    from cutienator.QtGui import QPainterPath
    path = QPainterPath()
    path.moveTo(1.5, 2.5)
    path.lineTo(3.0, -4.25)
    element = path.elementAt(1)
    point = self._orSkip(lambda: QPointF(element))
    self.assertIsInstance(point, QPointF)
    self.assertEqual((point.x(), point.y()), (3.0, -4.25))
    element.x = 9.0
    self.assertEqual(point.x(), 3.0)
    self.assertEqual(QPointF(element).x(), 9.0)

  def test_point_of_element_implicit(self) -> None:
    """Every function taking a QPointF takes an element."""
    from cutienator.QtCore import QPointF
    from cutienator.QtGui import QPainterPath
    path = QPainterPath()
    path.moveTo(1.5, 2.5)
    path.lineTo(3.0, 4.0)
    self._orSkip(lambda: path.lineTo(path.elementAt(0)))
    self.assertEqual(path.elementCount(), 3)
    here = path.currentPosition()
    self.assertEqual((here.x(), here.y()), (1.5, 2.5))
    product = QPointF.dotProduct(path.elementAt(1), QPointF(1.0, 2.0))
    self.assertEqual(product, 11.0)

  def test_point_refuses_others(self) -> None:
    """A QPointF is made of no other element-like thing."""
    from cutienator.QtCore import QPointF
    from cutienator.QtGui import QPainterPath
    with self.assertRaises(Exception):
      QPointF('point')
    with self.assertRaises(Exception):
      QPointF(QPainterPath())

  #  QRgba64 as a whole number

  def test_rgba64_int(self) -> None:
    """A QRgba64 is its 64 bits wherever Python takes a whole number."""
    from cutienator.QtGui import QRgba64
    color = QRgba64.fromRgba64(0x1111, 0x2222, 0x3333, 0x4444)
    number = self._orSkip(lambda: int(color))
    shifts = QRgba64.Shifts
    expected = ((0x1111 << shifts.RedShift.value)
                | (0x2222 << shifts.GreenShift.value)
                | (0x3333 << shifts.BlueShift.value)
                | (0x4444 << shifts.AlphaShift.value))
    self.assertEqual(number, expected)
    self.assertEqual(hex(color), hex(expected))
    self.assertEqual(color.__index__(), expected)
    self.assertEqual([10, 20, 30][QRgba64.fromRgba64(1)], 20)

  def test_rgba64_int_edges(self) -> None:
    """The smallest and the largest number a quint64 holds."""
    from cutienator.QtGui import QRgba64
    self.assertEqual(int(QRgba64.fromRgba64(0)), 0)
    largest = 2 ** 64 - 1
    self.assertEqual(int(QRgba64.fromRgba64(largest)), largest)
    self.assertEqual(int(QRgba64.fromRgba64(0, 0, 0, 0xFFFF)),
                     0xFFFF << QRgba64.Shifts.AlphaShift.value)


class TestLedgerByHandConvGuiCanvasPixmap(_OrSkip):
  """The items of group conv-gui-canvas that need a QGuiApplication."""

  @classmethod
  def setUpClass(cls) -> None:
    """The QGuiApplication, which a QPixmap and a QCanvasPainter want."""
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def test_pixmap_bool(self) -> None:
    """'not pixmap' is Qt's '!pixmap': whether the pixmap is null."""
    from cutienator.QtGui import QBitmap, QPixmap
    null = QPixmap()
    self.assertIs(self._orSkip(lambda: bool(null)), False)
    self.assertTrue(not null)
    self.assertIs(bool(QPixmap(4, 3)), True)
    self.assertIs(bool(QPixmap(0, 3)), False)
    self.assertIs(bool(QBitmap(2, 2)), True)
    self.assertIs(bool(QBitmap()), False)
    self.assertEqual(bool(QPixmap(4, 3)), not QPixmap(4, 3).isNull())

  def test_painter_takes_brushes(self) -> None:
    """QCanvasPainter.setFillStyle and setStrokeStyle take a brush of
    another class, as Qt's documentation writes it."""
    from cutienator.QtCanvasPainter import QCanvasBoxShadow
    from cutienator.QtCanvasPainter import QCanvasCustomBrush
    from cutienator.QtCanvasPainter import QCanvasGridPattern
    from cutienator.QtCanvasPainter import QCanvasLinearGradient
    from cutienator.QtCanvasPainter import QCanvasPainter
    painter = QCanvasPainter()
    self._orSkip(lambda: painter.setFillStyle(QCanvasGridPattern()))
    painter.setStrokeStyle(QCanvasBoxShadow(0.0, 0.0, 5.0, 5.0))
    painter.setFillStyle(QCanvasLinearGradient(0.0, 0.0, 10.0, 10.0))
    painter.setFillStyle(QCanvasCustomBrush())
