"""
TestImplicitBounds tests that the bounds of a shape of Qt 3D are computed as
a program asks for them, and that nothing past the end of a buffer is read.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import struct
import sys
import unittest
from typing import Any, Sequence

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QByteArray  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA

POINTS = ((-1., -2., -3.), (4., 5., 6.), (0., 7., 1.), (2., 1., 8.))


class TestImplicitBounds(BaseTest):
  """The ledger's P286."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'Qt3DExtras' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('Qt3DExtras is not here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _volume(self, points: Sequence = POINTS, indexes: Any = None,
              form: str = 'H') -> Any:
    """A volume around points, each three floats, and the indexes of those
    that are used, where there are any."""
    from cutienator.Qt3DCore import QAttribute, QBoundingVolume, QBuffer
    from cutienator.Qt3DCore import QGeometry, QGeometryView
    volume, view, geometry = QBoundingVolume(), QGeometryView(), QGeometry()
    volume.setView(view)
    view.setGeometry(geometry)
    data = b''.join(struct.pack('<3f', *point) for point in points)
    self.place = QAttribute()
    buffer = QBuffer()
    buffer.setData(QByteArray(data))
    self.place.setName(QAttribute.defaultPositionAttributeName())
    self.place.setBuffer(buffer)
    self.place.setVertexBaseType(QAttribute.VertexBaseType.Float)
    self.place.setVertexSize(3)
    self.place.setCount(len(points))
    geometry.addAttribute(self.place)
    self.index = None
    if indexes is not None:
      self.index, held = QAttribute(), QBuffer()
      held.setData(QByteArray(
          struct.pack('<%d%s' % (len(indexes), form), *indexes)))
      self.index.setAttributeType(QAttribute.AttributeType.IndexAttribute)
      self.index.setVertexBaseType({
          'B': QAttribute.VertexBaseType.UnsignedByte,
          'H': QAttribute.VertexBaseType.UnsignedShort,
          'I': QAttribute.VertexBaseType.UnsignedInt}[form])
      self.index.setBuffer(held)
      self.index.setCount(len(indexes))
      geometry.addAttribute(self.index)
    return volume

  def _bounds(self, volume: Any) -> tuple:
    """The two corners."""
    low, high = volume.implicitMinPoint(), volume.implicitMaxPoint()
    return ((low.x(), low.y(), low.z()), (high.x(), high.y(), high.z()))

  def test_shapes_of_qt(self) -> None:
    """Each has the bounds it says it has."""
    from cutienator.Qt3DExtras import QCuboidMesh, QSphereMesh, QTorusMesh
    cube = QCuboidMesh()
    cube.setXExtent(2.)
    cube.setYExtent(4.)
    cube.setZExtent(6.)
    self.assertFalse(cube.areImplicitPointsValid())
    self.assertTrue(cube.updateImplicitBounds())
    self.assertTrue(cube.areImplicitPointsValid())
    self.assertEqual(self._bounds(cube), ((-1., -2., -3.), (1., 2., 3.)))
    ball = QSphereMesh()
    ball.setRadius(3.)
    self.assertTrue(ball.updateImplicitBounds())
    for corner, sign in zip(self._bounds(ball), (-1, 1)):
      for value in corner:
        self.assertAlmostEqual(value, 3. * sign, delta=.2)
    self.assertTrue(QTorusMesh().updateImplicitBounds())

  def test_points_of_a_program(self) -> None:
    """All of them, or those that are named."""
    volume = self._volume()
    self.assertTrue(volume.updateImplicitBounds())
    self.assertEqual(self._bounds(volume), ((-1., -2., -3.), (4., 7., 8.)))
    for form in 'BHI':
      with self.subTest(form=form):
        volume = self._volume(indexes=(0, 1, 2, 0), form=form)
        self.assertTrue(volume.updateImplicitBounds())
        self.assertEqual(
            self._bounds(volume), ((-1., -2., -3.), (4., 7., 6.)))

  def test_who_is_told(self) -> None:
    """The signals say so, once for each change."""
    volume, seen = self._volume(), []
    volume.implicitMinPointChanged.connect(lambda _: seen.append('low'))
    volume.implicitMaxPointChanged.connect(lambda _: seen.append('high'))
    volume.implicitPointsValidChanged.connect(seen.append)
    self.assertTrue(volume.updateImplicitBounds())
    self.assertTrue(volume.updateImplicitBounds())
    self.assertEqual(seen, ['low', 'high', True])

  def test_nothing_to_compute(self) -> None:
    """False, and nothing is read."""
    from cutienator.Qt3DCore import QBoundingVolume, QGeometry
    from cutienator.Qt3DCore import QGeometryView
    volume, view = QBoundingVolume(), QGeometryView()
    self.assertFalse(volume.updateImplicitBounds())
    volume.setView(view)
    self.assertFalse(volume.updateImplicitBounds())
    view.setGeometry(QGeometry())
    self.assertFalse(volume.updateImplicitBounds())
    self.assertFalse(self._volume(()).updateImplicitBounds())
    volume = self._volume()
    self.place.setVertexSize(2)
    self.assertFalse(volume.updateImplicitBounds())
    volume = self._volume()
    volume.view().setEnabled(False)
    self.assertFalse(volume.updateImplicitBounds())

  def test_past_the_end(self) -> None:
    """Refused, whatever says so."""
    def tooMany(volume: Any) -> None:
      """One more than there are."""
      self.place.setCount(5)

    def tooFar(volume: Any) -> None:
      """The last one ends behind the end."""
      self.place.setByteOffset(4)

    def tooWide(volume: Any) -> None:
      """Further apart than they are."""
      self.place.setByteStride(16)

    def tooMuch(volume: Any) -> None:
      """The view says one more."""
      volume.view().setVertexCount(5)

    def below(volume: Any) -> None:
      """A number that Qt reads as four billion."""
      volume.view().setVertexCount(-1)

    def shorter(volume: Any) -> None:
      """The buffer changes behind it."""
      self.place.buffer().setData(QByteArray(b'\0' * 40))

    for change in (tooMany, tooFar, tooWide, tooMuch, below, shorter):
      with self.subTest(change=change.__name__):
        volume = self._volume()
        change(volume)
        with self.assertRaises(ValueError):
          volume.updateImplicitBounds()
        self.assertFalse(volume.areImplicitPointsValid())

  def test_an_index_of_nothing(self) -> None:
    """So is an index of a point that is not there, but for the one that has
    a strip begin anew."""
    volume = self._volume(indexes=(0, 1, 4))
    with self.assertRaises(ValueError):
      volume.updateImplicitBounds()
    volume = self._volume(indexes=(0, 1, 65535, 2))
    with self.assertRaises(ValueError):
      volume.updateImplicitBounds()
    volume.view().setRestartIndexValue(65535)
    volume.view().setPrimitiveRestartEnabled(True)
    self.assertTrue(volume.updateImplicitBounds())
    self.assertEqual(self._bounds(volume), ((-1., -2., -3.), (4., 7., 6.)))
    volume = self._volume(indexes=(0, 1, 2))
    self.index.setCount(4)
    with self.assertRaises(ValueError):
      volume.updateImplicitBounds()

  def test_as_a_frame_has_them(self) -> None:
    """The same as Qt computes for a scene."""
    from cutienator.Qt3DCore import QAspectEngine, QCoreAspect, QEntity
    from cutienator.Qt3DExtras import QConeMesh
    engine, root = QAspectEngine(), QEntity()
    engine.setRunMode(QAspectEngine.RunMode.Manual)
    engine.registerAspect(QCoreAspect())
    meshes = [QConeMesh(), QConeMesh()]
    for mesh in meshes:
      mesh.setLength(5.)
    room = QEntity(root)
    room.addComponent(meshes[0])
    engine.setRootEntity(root)
    engine.processFrame()
    self.assertTrue(meshes[1].updateImplicitBounds())
    self.assertTrue(meshes[0].areImplicitPointsValid())
    self.assertEqual(self._bounds(meshes[0]), self._bounds(meshes[1]))


if __name__ == '__main__':
  unittest.main()
