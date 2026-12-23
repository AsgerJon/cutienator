"""
The ledger's P213: QSSGDebugDrawSystem, which draws lines, boxes and points
into a 3D scene of Qt Quick 3D, and QSSGBounds3, the box it takes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

try:
  from cutienator.QtQuick3DUtils import QSSGBounds3
  from cutienator.QtQuick3DRuntimeRender import QSSGDebugDrawSystem
  from cutienator.QtGui import QMatrix3x3, QMatrix4x4, QVector3D
  QSSGBounds3().isEmpty()
  _MISSING = ''
except (ImportError, OSError, NotImplementedError) as _error:
  _MISSING = 'no Qt Quick 3D here: %s' % _error


def _vector(x: float, y: float, z: float) -> Any:
  """A QVector3D."""
  return QVector3D(float(x), float(y), float(z))


@unittest.skipIf(_MISSING, _MISSING)
class TestBounds(unittest.TestCase):
  """The box."""

  def test_made_and_read(self) -> None:
    """Of nothing, of two corners, of eight points, of another; its corners
    are copies, and written whole."""
    empty = QSSGBounds3()
    self.assertTrue(empty.isEmpty())
    box = QSSGBounds3(_vector(-1, -2, -3), _vector(1, 2, 3))
    self.assertFalse(box.isEmpty())
    self.assertEqual(box.dimensions(), _vector(2, 4, 6))
    box.minimum.setX(-50.0)
    self.assertEqual(box.minimum, _vector(-1, -2, -3))
    box.minimum = _vector(-5, -2, -3)
    self.assertEqual((box.center(0), box.extents(0)), (-2.0, 3.0))
    self.assertEqual(box.center(), _vector(-2, 0, 0))
    corners = box.toQSSGBoxPoints()
    self.assertEqual(len({(p.x(), p.y(), p.z()) for p in corners}), 8)
    twin, other = QSSGBounds3(corners), copy.copy(box)
    self.assertEqual(twin.minimum, box.minimum)
    self.assertEqual(twin.maximum, box.maximum)
    other.setEmpty()
    self.assertFalse(box.isEmpty())
    self.assertEqual(empty.toQSSGBoxPointsNoEmptyCheck(),
                     [_vector(0, 0, 0)] * 8)

  def test_made_by_its_functions(self) -> None:
    """Two points in any order, a middle, a box that lies askew, and one
    turned: each against what is reckoned by hand."""
    box = QSSGBounds3.boundsOfPoints(_vector(3, -1, 0), _vector(1, 1, 5))
    self.assertEqual((box.minimum, box.maximum),
                     (_vector(1, -1, 0), _vector(3, 1, 5)))
    box = QSSGBounds3.centerExtents(_vector(1, 1, 1), _vector(1, 2, 3))
    self.assertEqual(box.maximum, _vector(2, 3, 4))
    #  Row by row: x and y change places, and y is made twice as large.
    basis = QMatrix3x3([0., 2., 0., 1., 0., 0., 0., 0., 1.])
    askew = QSSGBounds3.basisExtent(
        _vector(0, 0, 0), basis, _vector(1, 10, 100))
    self.assertEqual(askew.maximum, _vector(20, 1, 100))
    turned = QSSGBounds3.transform(
        basis, QSSGBounds3(_vector(-1, -10, -100), _vector(1, 10, 100)))
    self.assertEqual(turned.maximum, _vector(20, 1, 100))
    matrix = QMatrix4x4()
    matrix.translate(5.0, 0.0, 0.0)
    turned.transform(matrix)
    self.assertEqual(turned.maximum, _vector(25, 1, 100))

  def test_asked_and_changed(self) -> None:
    """What it holds, touches and is inside of, along one axis as well."""
    box = QSSGBounds3(_vector(0, 0, 0), _vector(2, 2, 2))
    beside = QSSGBounds3(_vector(3, 1, 1), _vector(4, 2, 2))
    self.assertTrue(box.contains(_vector(2, 1, 0)))
    self.assertFalse(box.contains(_vector(2.5, 1, 0)))
    self.assertFalse(box.intersects(beside))
    self.assertEqual([box.intersects1D(beside, axis) for axis in range(3)],
                     [False, True, True])
    box.include(_vector(3, 0, 0))
    self.assertTrue(box.intersects(beside))
    box.include(beside)
    self.assertTrue(beside.isInside(box))
    self.assertFalse(box.isInside(beside))
    self.assertEqual(box.getSupport(_vector(1, -1, 1)), _vector(4, 0, 2))
    box.scale(2.0)
    self.assertEqual(box.dimensions(), _vector(8, 4, 4))
    box.fatten(1)
    self.assertEqual(box.dimensions(), _vector(10, 6, 6))
    box.setInfinite()
    self.assertTrue(box.isFinite())
    box.minimum = QVector3D(float('nan'), 0.0, 0.0)
    self.assertFalse(box.isFinite())

  def test_what_is_refused(self) -> None:
    """An axis there is none of, corners that are not eight, and what is no
    QVector3D."""
    box = QSSGBounds3(_vector(0, 0, 0), _vector(2, 2, 2))
    for axis in (-1, 3, 2 ** 31):
      for call in (box.center, box.extents,
                   lambda n: box.intersects1D(box, n)):
        with self.assertRaises(ValueError):
          call(axis)
    with self.assertRaises(ValueError):
      QSSGBounds3([_vector(0, 0, 0)] * 7)
    with self.assertRaises(TypeException):
      QSSGBounds3([_vector(0, 0, 0)] * 7 + [None])
    with self.assertRaises(TypeException):
      box.minimum = (0, 0, 0)
    with self.assertRaises(TypeError):
      box.include((1.0, 2.0, 3.0))


@unittest.skipIf(_MISSING, _MISSING)
class TestDebugDrawing(unittest.TestCase):
  """Lines, boxes and points in a scene."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw through a QRhi of the Null
    backend; the scene is that of 'test_ledger_p197_render_extensions'."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    from cutienator.QtWidgets import QApplication
    import test_ledger_p197_render_extensions as drawing
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
    cls.Scene = drawing._Scene
    cls.Drawing, cls.Item = drawing._createClasses()

  def _draw(self, look: Any, count: int = 3) -> None:
    """Draws a scene with an extension whose 'prepareData' is 'look'."""
    scene = self.Scene()
    if scene.root is None:
      self.skipTest('QML has no scene here: %s' % scene.errors)
    item = self.Item(lambda: self.Drawing(prepareData=look))
    self.assertTrue(scene.listed.append(item))
    try:
      scene.draw(count)
    finally:
      scene.view.close()
      scene.remove(scene.view)
      scene.folder.cleanup()

  def test_drawn_in_one_frame(self) -> None:
    """What is drawn once is there until its frame is drawn, and gone in the
    next; it is drawn only once enabled."""
    seen, kept = [], []  # type: List[Any], List[Any]

    def look(drawing: Any, data: Any) -> bool:
      """Draws in the first frame, enables in the second."""
      debug = data.contextInterface().debugDrawSystem()
      self.assertIsInstance(debug, QSSGDebugDrawSystem)
      kept.append(debug)
      seen.append((debug.hasContent(), debug.isEnabled()))
      if len(seen) == 1:
        box = QSSGBounds3(_vector(-9, -9, -9), _vector(9, 9, 9))
        debug.drawLine(_vector(0, 0, 0), _vector(50, 0, 0), 'red')
        debug.drawBounds(box, 'blue')
        debug.drawBounds(QSSGBounds3(), 'blue')
        debug.drawPoint(_vector(0, 5, 0), 'green')
      if len(seen) == 2:
        debug.setEnabled(True)
      return False

    self._draw(look, 4)
    self.assertEqual(seen[:4], [(False, False), (True, False),
                                (False, True), (False, True)])
    for debug in kept:
      with self.assertRaises(RuntimeError):
        debug.hasContent()

  def test_drawn_in_every_frame(self) -> None:
    """What is persistent stays, and 'setEnabled(False)' stops Qt drawing
    it."""
    seen = []  # type: List[Any]

    def look(drawing: Any, data: Any) -> bool:
      """Draws in the first frame alone."""
      debug = data.contextInterface().debugDrawSystem()
      seen.append(debug.hasContent())
      if len(seen) == 1:
        debug.setEnabled(True)
        debug.drawLine(_vector(0, 0, 0), _vector(0, 9, 0), 'red', True)
        debug.drawPoint(_vector(0, 0, 0), 'red', isPersistent=True)
      debug.setEnabled(len(seen) < 3)
      return False

    self._draw(look, 4)
    self.assertEqual(seen[:4], [False, True, True, True])

  def test_made_by_qt_alone(self) -> None:
    """A program makes none, and what is no place or color is refused."""
    from cutienator.cute import EldritchError
    with self.assertRaises(EldritchError):
      QSSGDebugDrawSystem()
    raised = []  # type: List[str]

    def look(drawing: Any, data: Any) -> bool:
      """Hands over what is refused."""
      debug = data.contextInterface().debugDrawSystem()
      for call in (lambda: debug.drawLine(_vector(0, 0, 0), None, 'red'),
                   lambda: debug.drawPoint((0, 0, 0), 'red'),
                   lambda: debug.drawBounds(_vector(0, 0, 0), 'red'),
                   lambda: debug.setEnabled('yes')):
        try:
          call()
        except TypeError as error:
          raised.append(type(error).__name__)
      return False

    self._draw(look, 1)
    self.assertEqual(len(raised) % 4, 0)
    self.assertGreaterEqual(len(raised), 4)


if __name__ == '__main__':
  unittest.main()
