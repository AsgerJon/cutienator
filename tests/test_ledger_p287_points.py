"""
TestPoints tests that Qt 3D reads no point of a geometry that is not there:
one that names such points gives up its attributes until all of them are.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import struct
import sys
import unittest
from typing import Any, Callable, Sequence

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QByteArray, QCoreApplication, QEvent  # NOQA
from cutienator.QtCore import QTimer, qInstallMessageHandler  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA

POINTS = ((-1., -2., -3.), (4., 5., 6.), (0., 7., 1.), (2., 1., 8.))
BOUNDS = ((-1., -2., -3.), (4., 7., 8.))


class TestPoints(BaseTest):
  """The ledger's P287."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'Qt3DExtras' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('Qt3DExtras is not here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _data(points: Sequence) -> QByteArray:
    """Points as the bytes of a buffer."""
    return QByteArray(b''.join(struct.pack('<3f', *one) for one in points))

  def _index(self, indexes: Sequence) -> Any:
    """An attribute of indexes, two bytes each."""
    from cutienator.Qt3DCore import QAttribute, QBuffer
    index, held = QAttribute(), QBuffer()
    held.setData(QByteArray(struct.pack('<%dH' % len(indexes), *indexes)))
    index.setAttributeType(QAttribute.AttributeType.IndexAttribute)
    index.setVertexBaseType(QAttribute.VertexBaseType.UnsignedShort)
    index.setBuffer(held)
    index.setCount(len(indexes))
    return index

  def _makes(self, isDrawn: bool = False) -> None:
    """A geometry of four points, and what draws it: a view, or a
    QGeometryRenderer where that is asked for."""
    from cutienator.Qt3DCore import QAttribute, QBoundingVolume, QBuffer
    from cutienator.Qt3DCore import QGeometry, QGeometryView
    from cutienator.Qt3DRender import QGeometryRenderer
    self.geometry, self.place = QGeometry(), QAttribute()
    self.buffer = QBuffer(self.geometry)
    self.buffer.setData(self._data(POINTS))
    self.place.setName(QAttribute.defaultPositionAttributeName())
    self.place.setVertexBaseType(QAttribute.VertexBaseType.Float)
    self.place.setVertexSize(3)
    self.place.setBuffer(self.buffer)
    self.place.setCount(4)
    self.geometry.addAttribute(self.place)
    if isDrawn:
      self.user = self.volume = QGeometryRenderer()
    else:
      self.user, self.volume = QGeometryView(), QBoundingVolume()
      self.volume.setView(self.user)
    self.user.setGeometry(self.geometry)

  def _lacks(self, geometry: Any = None) -> bool:
    """Whether a geometry has given up its attributes."""
    geometry = geometry or self.geometry
    return Rituals.callFrom(
        'Qt3DCore', 'ritual_cute_lacks_points',
        geometry.uglySide.getAddress())

  def _goes(self, node: Any) -> None:
    """Qt removes a node."""
    node.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def _bounds(self) -> tuple:
    """The two corners a frame has found."""
    low, high = (self.volume.implicitMinPoint(),
                 self.volume.implicitMaxPoint())
    return ((low.x(), low.y(), low.z()), (high.x(), high.y(), high.z()))

  def _scene(self) -> Any:
    """An engine whose scene has the volume in it, and draws nothing."""
    from cutienator.Qt3DCore import QAspectEngine, QCoreAspect, QEntity
    engine, root = QAspectEngine(), QEntity()
    engine.setRunMode(QAspectEngine.RunMode.Manual)
    engine.registerAspect(QCoreAspect())
    QEntity(root).addComponent(self.volume)
    engine.setRootEntity(root)
    return engine

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT CHANGES # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _changes(self) -> Sequence:
    """What takes a point out of its buffer, and what puts it back."""
    from cutienator.Qt3DCore import QAttribute, QBuffer
    place, buffer, user = self.place, self.buffer, self.user
    kinds = QAttribute.VertexBaseType
    short, index = QBuffer(self.geometry), self._index((0, 1, 4))
    short.setData(self._data(POINTS[:3]))
    return (
        ('count', lambda: place.setCount(5), lambda: place.setCount(4)),
        ('offset', lambda: place.setByteOffset(4),
         lambda: place.setByteOffset(0)),
        ('stride', lambda: place.setByteStride(16),
         lambda: place.setByteStride(12)),
        ('size', lambda: place.setVertexSize(4),
         lambda: place.setVertexSize(3)),
        ('type', lambda: place.setVertexBaseType(kinds.Double),
         lambda: place.setVertexBaseType(kinds.Float)),
        ('data', lambda: buffer.setData(self._data(POINTS[:3])),
         lambda: buffer.setData(self._data(POINTS))),
        ('buffer', lambda: place.setBuffer(short),
         lambda: place.setBuffer(buffer)),
        ('drawn', lambda: user.setVertexCount(5),
         lambda: user.setVertexCount(0)),
        ('below', lambda: user.setVertexCount(-1),
         lambda: user.setVertexCount(2)),
        ('index', lambda: self.geometry.addAttribute(index),
         lambda: self.geometry.removeAttribute(index)))

  def test_each_change(self) -> None:
    """Looked at at once, whichever it is, and the program sees its own
    attributes all the time."""
    for isDrawn in (False, True):
      self._makes(isDrawn)
      self.assertFalse(self._lacks())
      for name, breaks, mends in self._changes():
        with self.subTest(isDrawn=isDrawn, name=name):
          breaks()
          self.assertTrue(self._lacks())
          self.assertIs(self.geometry.attributes()[0], self.place)
          mends()
          self.assertFalse(self._lacks())
          self.assertEqual(len(self.geometry.attributes()), 1)
          self.assertIs(self.geometry.attributes()[0], self.place)

  def test_no_buffer(self) -> None:
    """There is a small one of zeros, which nobody is told of (P280)."""
    self._makes()
    self.place.setBuffer(None)
    self.assertFalse(self._lacks())
    self.place.setCount(100)
    self.assertTrue(self._lacks())
    self.assertIsNone(self.place.buffer())

  def test_indexes(self) -> None:
    """Each of them, as many as are drawn."""
    self._makes()
    index = self._index((0, 1, 2, 3))
    self.geometry.addAttribute(index)
    self.assertFalse(self._lacks())
    held = index.buffer()
    for name, breaks, mends in (
        ('count', lambda: index.setCount(5), lambda: index.setCount(4)),
        ('offset', lambda: index.setByteOffset(2),
         lambda: index.setByteOffset(0)),
        ('drawn', lambda: self.user.setVertexCount(5),
         lambda: self.user.setVertexCount(3)),
        ('data', lambda: held.setData(QByteArray(b'\0\0\1\0\7\0\0\0')),
         lambda: held.setData(QByteArray(b'\0\0\1\0\3\0\0\0'))),
        ('part', lambda: held.updateData(2, QByteArray(b'\5\0')),
         lambda: held.updateData(2, QByteArray(b'\2\0'))),
        ('points', lambda: self.buffer.setData(self._data(POINTS[:2])),
         lambda: self.buffer.setData(self._data(POINTS)))):
      with self.subTest(name=name):
        breaks()
        self.assertTrue(self._lacks())
        self.assertEqual(
            [id(each) for each in self.geometry.attributes()],
            [id(self.place), id(index)])
        mends()
        self.assertFalse(self._lacks())
        self.assertEqual(
            [id(each) for each in self.geometry.attributes()],
            [id(self.place), id(index)])
    #  More points than there are, of which none is named.
    self.place.setCount(100)
    self.assertFalse(self._lacks())

  def test_a_part_of_a_buffer(self) -> None:
    """It lies inside of it."""
    self._makes()
    self.buffer.updateData(44, QByteArray(bytes(4)))
    self.buffer.updateData(48, QByteArray())
    for offset, size in ((-1, 2), (45, 4), (49, 0), (0, 49)):
      with self.subTest(offset=offset, size=size):
        with self.assertRaises(ValueError):
          self.buffer.updateData(offset, QByteArray(bytes(size)))
        self.assertEqual(self.buffer.data().size(), 48)

  def test_an_index_that_begins_anew(self) -> None:
    """It names no point, where what draws says so."""
    self._makes()
    self.geometry.addAttribute(self._index((0, 1, 65535, 2)))
    self.assertTrue(self._lacks())
    self.user.setRestartIndexValue(65535)
    self.assertTrue(self._lacks())
    self.user.setPrimitiveRestartEnabled(True)
    self.assertFalse(self._lacks())
    self.user.setPrimitiveRestartEnabled(False)
    self.assertTrue(self._lacks())

  def test_who_draws_it(self) -> None:
    """One who asks for too much, and goes, or draws another."""
    from cutienator.Qt3DCore import QGeometry, QGeometryView
    self._makes()
    for leaves in (self._goes, lambda view: view.setGeometry(QGeometry())):
      other = QGeometryView()
      other.setVertexCount(5)
      self.assertFalse(self._lacks())
      other.setGeometry(self.geometry)
      self.assertTrue(self._lacks())
      leaves(other)
      self.assertFalse(self._lacks())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHILE IT LACKS THEM  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_the_program_does_meanwhile(self) -> None:
    """It adds and takes out as ever."""
    from cutienator.Qt3DCore import QAttribute
    self._makes()
    first, second = QAttribute(), QAttribute()
    self.geometry.addAttribute(first)
    self.place.setCount(5)
    self.geometry.addAttribute(second)
    self.assertTrue(self._lacks())
    self.assertEqual([id(each) for each in self.geometry.attributes()],
                     [id(self.place), id(first), id(second)])
    self.geometry.removeAttribute(first)
    self.assertEqual([id(each) for each in self.geometry.attributes()],
                     [id(self.place), id(second)])
    self.place.setCount(4)
    self.assertFalse(self._lacks())
    self.assertEqual([id(each) for each in self.geometry.attributes()],
                     [id(self.place), id(second)])
    self.place.setCount(5)
    self._goes(second)
    self.assertEqual(len(self.geometry.attributes()), 1)
    self.geometry.removeAttribute(self.place)
    self.assertFalse(self._lacks())
    self.assertEqual(len(self.geometry.attributes()), 0)

  def test_the_one_bounds_are_from(self) -> None:
    """It is told as well, and nobody hears that it was away."""
    self._makes()
    seen = []
    self.geometry.boundingVolumePositionAttributeChanged.connect(
        seen.append)
    self.geometry.setBoundingVolumePositionAttribute(self.place)
    self.assertEqual(len(seen), 1)
    told = self.geometry.boundingVolumePositionAttribute
    self.place.setCount(5)
    self.assertTrue(self._lacks())
    self.assertIs(told(), self.place)
    self.place.setCount(4)
    self.assertFalse(self._lacks())
    self.assertIs(told(), self.place)
    self.assertEqual(len(seen), 1)
    self.place.setCount(5)
    self.geometry.setBoundingVolumePositionAttribute(None)
    self.assertIsNone(told())
    self.place.setCount(4)
    self.assertIsNone(told())

  def test_the_program_is_told_why(self) -> None:
    """Once, where it is still so as the events turn."""
    self._makes()
    said = []

    def hears(kind: Any, context: Any, text: str) -> None:
      """Notes what Qt says."""
      if 'buffers do not hold' in text:
        said.append(text)

    before = qInstallMessageHandler(hears)
    self.addCleanup(qInstallMessageHandler, before)
    self.place.setCount(5)
    self.place.setCount(4)
    self.app.processEvents()
    self.assertEqual(said, [])
    for _ in range(3):
      self.place.setCount(5)
      self.app.processEvents()
      self.place.setCount(4)
    self.assertEqual(len(said), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  FRAMES   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_bounds_of_a_frame(self) -> None:
    """None while a point is not there, and the right ones after."""
    self._makes()
    engine = self._scene()
    self.place.setCount(100000)
    engine.processFrame()
    self.assertFalse(self.volume.areImplicitPointsValid())
    with self.assertRaises(ValueError):
      self.volume.updateImplicitBounds()
    self.place.setCount(4)
    engine.processFrame()
    self.assertTrue(self.volume.areImplicitPointsValid())
    self.assertEqual(self._bounds(), BOUNDS)

  def test_the_one_bounds_are_from_goes(self) -> None:
    """Qt went on reading it."""
    self._makes()
    engine = self._scene()
    self.geometry.setBoundingVolumePositionAttribute(self.place)
    engine.processFrame()
    self.assertEqual(self._bounds(), BOUNDS)
    self._goes(self.place)
    self.assertIsNone(self.geometry.boundingVolumePositionAttribute())
    held = [bytes(b'\xa5' * size) for size in range(16, 600, 8)]
    self.buffer.setData(self._data(POINTS[::-1]))
    for _ in range(3):
      engine.processFrame()
    self.assertEqual(len(held), 73)

  def test_shapes_of_qt(self) -> None:
    """All of theirs are there, and one the program changes is looked at."""
    from cutienator import Qt3DExtras
    from cutienator.Qt3DCore import QAttribute
    for name in ('QTorusMesh', 'QSphereMesh', 'QCuboidMesh', 'QPlaneMesh',
                 'QConeMesh', 'QCylinderMesh'):
      with self.subTest(name=name):
        mesh = getattr(Qt3DExtras, name)()
        user = mesh.view() or mesh
        geometry = user.geometry()
        self.assertFalse(self._lacks(geometry))
        size = len(geometry.attributes())
        self.assertGreater(size, 1)
        for each in geometry.attributes():
          if each.attributeType() is QAttribute.AttributeType.IndexAttribute:
            count = each.count()
            each.setCount(count + 100000)
            self.assertTrue(self._lacks(geometry))
            self.assertEqual(len(geometry.attributes()), size)
            each.setCount(count)
        self.assertFalse(self._lacks(geometry))
        self.assertTrue(mesh.updateImplicitBounds())

  def _draws(self, change: Callable) -> None:
    """A window draws it, before and after a change."""
    from cutienator.Qt3DCore import QEntity
    from cutienator.Qt3DExtras import QPhongMaterial, Qt3DWindow
    window, root = Qt3DWindow(), QEntity()
    room = QEntity(root)
    room.addComponent(self.volume)
    room.addComponent(QPhongMaterial(root))
    window.setRootEntity(root)
    window.show()
    for step in (change, lambda: None):
      QTimer.singleShot(250, self.app.quit)
      self.app.exec()
      step()
    window.close()

  def test_drawn(self) -> None:
    """The program ended with the next frame."""
    if os.environ.get('QT_QPA_PLATFORM') == 'offscreen':
      self.skipTest('there is no screen')
    self._makes(True)
    index = self._index((0, 1, 2))
    self.geometry.addAttribute(index)
    found = []

    def breaks() -> None:
      """Names a million indexes, of which there are three."""
      found.append(self.geometry.maxExtent())
      index.setCount(1000000)

    self._draws(breaks)
    self.assertEqual(self.geometry.maxExtent(), found[0])
    self.assertTrue(self._lacks())


if __name__ == '__main__':
  unittest.main()
