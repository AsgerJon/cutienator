"""
TestManyAtOnce has one shape drawn many times: a table of a program's own,
and the one Qt makes of a list in QML. By hand: Charon makes no class of a
program, and Qt keeps what reads the table to classes built on its own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
import sys
from typing import Any, List, Tuple
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QUrl
from cutienator.QtGui import QColor, QGuiApplication, QQuaternion
from cutienator.QtGui import QVector3D, QVector4D
from cutienator.QtQml import QQmlComponent, QQmlEngine
from cutienator.QtQuick3D import QQuick3DGeometry, QQuick3DInstancing

from tests.kept_test import KeptTest

RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)
LIST = b"""import QtQuick
import QtQuick3D
InstanceList {
  instances: [
    InstanceListEntry { position: Qt.vector3d(1, 2, 3); color: "red"
                        scale: Qt.vector3d(4, 5, 6)
                        customData: Qt.vector4d(7, 8, 9, 10) },
    InstanceListEntry { position: Qt.vector3d(11, 12, 13); color: "blue"
                        rotation: Qt.quaternion(0, 0, 0, 1) }
  ]
}
"""


class Table(QQuick3DInstancing):
  """Two of a shape: Qt reads the bytes, as a graphics card does."""

  def __init__(self) -> None:
    """Three rows of a matrix, a color, and four numbers, for each."""
    super().__init__()
    self.asked = 0
    self.data = b''.join(struct.pack('<20f', *row) for row in (
        (2., 0., 0., 10., 0., 3., 0., 20., 0., 0., 4., 30.,
         1., 0., 0., 1., 5., 6., 7., 8.),
        #  Turned by a quarter around the third axis.
        (0., -1., 0., 1., 1., 0., 0., 2., 0., 0., 1., 3.,
         0., 0., 1., 1., 0., 0., 0., 0.)))

  def getInstanceBuffer(self) -> Tuple[QByteArray, int]:
    """Gives both."""
    self.asked += 1
    return QByteArray(self.data), 2


class TestManyAtOnce(KeptTest):
  """QQuick3DInstancing, and the parts of a QQuick3DGeometry."""

  @classmethod
  def setUpClass(cls) -> None:
    """The objects of a scene need an application."""
    super().setUpClass()
    if 'QtQuick3D' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick3D is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def assertNear(self, one: Any, *wanted: float) -> None:
    """Asserts that something has these numbers, nearly."""
    names = ('x', 'y', 'z') if len(wanted) == 3 else ('x', 'y', 'z', 'w')
    for name, value in zip(names, wanted):
      self.assertAlmostEqual(getattr(one, name)(), value, places=5)

  def test_settings(self) -> None:
    """Each is read back, and tells of it."""
    one = Table()
    self.assertEqual(one.instanceCountOverride(), -1)
    self.assertKept(one, 'instanceCountOverride', 1, 5)
    self.assertFalse(one.hasTransparency())
    self.assertKept(one, 'hasTransparency', True, False,
                    ask='hasTransparency')
    self.assertFalse(one.depthSortingEnabled())
    self.assertKept(one, 'depthSortingEnabled', True, False)
    self.assertKept(one, 'shadowBoundsMinimum', QVector3D(1., 2., 3.),
                    QVector3D(-1., -2., -3.))
    self.assertKept(one, 'shadowBoundsMaximum', QVector3D(4., 5., 6.),
                    QVector3D(7., 8., 9.))
    self.assertEqual(one.shadowBoundsMinimum(), QVector3D(-1., -2., -3.))

  def test_told(self) -> None:
    """A program may tell of a change itself."""
    one = Table()
    for name in ('instanceTable', 'instanceCountOverride',
                 'hasTransparency', 'depthSortingEnabled',
                 'shadowBoundsMinimum', 'shadowBoundsMaximum'):
      heard = []  # type: List[str]
      signal = getattr(one, '%sChanged' % name)
      signal.connect(lambda: heard.append(name))
      signal.emit()
      self.assertEqual(heard, [name])

  def test_table(self) -> None:
    """Each of the two is read from the table."""
    one, told = Table(), []
    data, count = one.instanceBuffer()
    self.assertEqual((bytes(data), count), (one.data, 2))
    one.setInstanceCountOverride(1)
    self.assertEqual(one.instanceBuffer()[1], 1)
    one.setInstanceCountOverride(7)
    self.assertEqual(one.instanceBuffer()[1], 2)
    self.assertEqual(one.asked, 3)
    self.assertEqual(one.instancePosition(0), QVector3D(10., 20., 30.))
    self.assertEqual(one.instancePosition(1), QVector3D(1., 2., 3.))
    self.assertEqual(one.instanceScale(0), QVector3D(2., 3., 4.))
    self.assertEqual(one.instanceScale(1), QVector3D(1., 1., 1.))
    turned = one.instanceRotation(1)
    self.assertNear(turned, 0., 0., .5 ** .5)
    self.assertAlmostEqual(turned.scalar(), .5 ** .5, places=5)
    self.assertEqual(one.instanceRotation(0), QQuaternion())
    self.assertEqual(one.instanceColor(0), QColor.fromRgbF(1., 0., 0.))
    self.assertEqual(one.instanceColor(1), QColor.fromRgbF(0., 0., 1.))
    self.assertEqual(one.instanceCustomData(0), QVector4D(5., 6., 7., 8.))
    #  There is no third.
    self.assertEqual(one.instancePosition(2), QVector3D())
    self.assertFalse(one.instanceColor(2).isValid())
    one.instanceTableChanged.connect(lambda: told.append(1))
    one.markDirty()
    self.assertEqual(told, [1])

  def test_rows(self) -> None:
    """A row is reckoned from a place, a size, a turn and a color."""
    place, size = QVector3D(1., 2., 3.), QVector3D(4., 5., 6.)
    turn = QQuaternion.fromAxisAndAngle(QVector3D(0., 0., 1.), 90.)
    more = QVector4D(7., 8., 9., 10.)
    make = QQuick3DInstancing.calculateTableEntryFromQuaternion
    one = make(place, size, turn, RED, more)
    self.assertNear(one.getPosition(), 1., 2., 3.)
    self.assertNear(one.getScale(), 4., 5., 6.)
    self.assertNear(one.getRotation(), 0., 0., .5 ** .5)
    self.assertEqual(one.getColor(), QColor.fromRgbF(1., 0., 0.))
    copy = QQuick3DInstancing.InstanceTableEntry(one)
    self.assertNear(copy.getPosition(), 1., 2., 3.)
    self.assertNear(copy.getScale(), 4., 5., 6.)
    self.assertNear(copy.instanceData, 7., 8., 9., 10.)
    same = QQuick3DInstancing.calculateTableEntry(
        place, size, QVector3D(0., 0., 90.), RED, more)
    self.assertNear(same.getRotation(), 0., 0., .5 ** .5)
    empty = QQuick3DInstancing.InstanceTableEntry()
    self.assertEqual((empty.getPosition(), empty.instanceData),
                     (QVector3D(), QVector4D()))
    plain = make(place, size, QQuaternion(), BLUE)
    self.assertEqual(plain.instanceData, QVector4D())
    self.assertEqual(plain.getColor(), QColor.fromRgbF(0., 0., 1.))

  def test_list_of_qml(self) -> None:
    """The table Qt makes of a list."""
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(QByteArray(LIST), QUrl('file:///List.qml'))
    if component.isError():
      self.skipTest(component.errorString())
    one = component.create()
    self.assertIsInstance(one, QQuick3DInstancing)
    data, count = one.instanceBuffer()
    self.assertEqual(count, 2)
    self.assertEqual(data.size(), 160)
    same, number = one.getInstanceBuffer()
    self.assertEqual((bytes(same), number), (bytes(data), 2))
    self.assertEqual(one.instancePosition(0), QVector3D(1., 2., 3.))
    self.assertEqual(one.instancePosition(1), QVector3D(11., 12., 13.))
    self.assertEqual(one.instanceScale(0), QVector3D(4., 5., 6.))
    self.assertEqual(one.instanceCustomData(0), QVector4D(7., 8., 9., 10.))
    self.assertEqual(one.instanceColor(1), QColor.fromRgbF(0., 0., 1.))
    turned = one.instanceRotation(1)
    self.assertAlmostEqual(abs(turned.z()), 1., places=5)
    one.setInstanceCountOverride(1)
    self.assertEqual(one.instanceBuffer()[1], 1)

  def test_parts_of_a_shape(self) -> None:
    """What the bytes of a shape mean, handed over as one."""
    kinds = QQuick3DGeometry.Attribute
    one, part = QQuick3DGeometry(), kinds()
    part.semantic = kinds.Semantic.NormalSemantic
    part.offset = 12
    part.componentType = kinds.ComponentType.F32Type
    one.addAttribute(part)
    part.semantic = kinds.Semantic.PositionSemantic
    part.offset = 0
    one.addAttribute(kinds(part))
    self.assertEqual(one.attributeCount(), 2)
    self.assertEqual(
        [(one.attribute(number).semantic, one.attribute(number).offset)
         for number in (0, 1)],
        [(kinds.Semantic.NormalSemantic, 12),
         (kinds.Semantic.PositionSemantic, 0)])
    other = QQuick3DGeometry.TargetAttribute()
    other.targetId = 3
    other.attr = part
    other.stride = 24
    one.addTargetAttribute(other)
    self.assertEqual(one.targetAttributeCount(), 1)
    found = one.targetAttribute(0)
    self.assertEqual((found.targetId, found.stride), (3, 24))
    self.assertEqual(found.attr.semantic, kinds.Semantic.PositionSemantic)
