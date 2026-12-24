"""
TestShapesOfQuick3D tests that a geometry of a program that names what is not
there is not drawn by Qt Quick 3D, and that a click finds all others.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import struct
import sys
import unittest
from typing import Any, Callable

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QByteArray, QTimer, QUrl  # NOQA
from cutienator.QtCore import qInstallMessageHandler  # NOQA
from cutienator.QtGui import QVector3D  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA

SOURCE = b'''
import QtQuick
import QtQuick3D
import ShapesOfQuick3D
Item {
  width: 200; height: 200
  property Shape shape: Shape {}
  function hits() { return view.pickAll(100, 100).length }
  View3D {
    id: view
    anchors.fill: parent
    PerspectiveCamera { z: 300 }
    DirectionalLight {}
    Model {
      pickable: true
      geometry: shape
      materials: PrincipledMaterial { baseColor: "red" }
    }
  }
}'''


class TestShapesOfQuick3D(BaseTest):
  """The ledger's P291."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests, and one window."""
    if 'QtQuick3D' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtQuick3D is not here')
    if os.environ.get('QT_QPA_PLATFORM') == 'offscreen':
      raise unittest.SkipTest('there is no screen')
    from cutienator.QtQml import QQmlComponent, qmlRegisterType
    from cutienator.QtQuick import QQuickView
    from cutienator.QtQuick3D import QQuick3DGeometry
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    cls.kind = QQuick3DGeometry

    class Shape(QQuick3DGeometry):
      """A triangle in front of the camera."""

      def __init__(self, parent: Any = None) -> None:
        """Three points of three numbers, and one index of each."""
        super().__init__(parent)
        TestShapesOfQuick3D._fill(self)

    qmlRegisterType(Shape, 'ShapesOfQuick3D', 1, 0, 'Shape')
    cls.view = QQuickView()
    component = QQmlComponent(cls.view.engine())
    component.setData(QByteArray(SOURCE), QUrl())
    cls.root = component.create()
    if cls.root is None:
      raise unittest.SkipTest(component.errorString())
    cls.view.setContent(QUrl(), component, cls.root)
    cls.view.show()
    cls.shape = cls.root.property('shape').value()

  @classmethod
  def tearDownClass(cls) -> None:
    """The window goes."""
    cls.view.hide()

  @classmethod
  def _fill(cls, shape: Any, stride: int = 12, offset: int = 0,
            indexes: Any = (0, 1, 2), form: str = 'I') -> None:
    """Fills a shape anew."""
    parts = cls.kind.Attribute
    points = ((-90., -90., 0.), (90., -90., 0.), (0., 90., 0.))
    shape.clear()
    shape.setVertexData(QByteArray(
        b''.join(struct.pack('<3f', *one) for one in points)))
    shape.setStride(stride)
    shape.setBounds(QVector3D(-90, -90, -1), QVector3D(90, 90, 1))
    shape.setPrimitiveType(cls.kind.PrimitiveType.Triangles)
    shape.addAttribute(parts.Semantic.PositionSemantic, offset,
                       parts.ComponentType.F32Type)
    if indexes is not None:
      shape.setIndexData(QByteArray(
          struct.pack('<%d%s' % (len(indexes), form), *indexes)))
      shape.addAttribute(
          parts.Semantic.IndexSemantic, 0, parts.ComponentType.U32Type if (
              form == 'I') else parts.ComponentType.U16Type)

  def _hits(self) -> int:
    """How many models are under the middle, after a frame or two."""
    from cutienator.QtQml import QQmlEngine, QQmlExpression
    self.shape.update()
    QTimer.singleShot(120, self.app.exit)
    self.app.exec()
    asks = QQmlExpression(
        QQmlEngine.contextForObject(self.root), self.root, 'hits()')
    return asks.evaluate()[0].value()

  def _target(self, size: int, number: int = 0, offset: int = 0,
              stride: int = 12) -> None:
    """Gives the shape a target to change into, of so many bytes."""
    self.shape.setTargetData(QByteArray(bytes(size)))
    self.shape.addTargetAttribute(
        number, self.kind.Attribute.Semantic.PositionSemantic, offset,
        stride)

  def _both(self, breaks: Callable, words: str) -> None:
    """Breaks the shape, which is not there then, and Qt says why, and
    fills it anew, and it is there again."""
    said = []

    def hears(kind: Any, context: Any, text: str) -> None:
      """Notes what Qt says."""
      said.append(text)

    self._fill(self.shape)
    self.assertEqual(self._hits(), 1)
    before = qInstallMessageHandler(hears)
    try:
      breaks()
      held = (self.shape.vertexData(), self.shape.indexData(),
              self.shape.targetData(), self.shape.stride())
      self.assertEqual(self._hits(), 0)
    finally:
      qInstallMessageHandler(before)
    self.assertTrue([one for one in said if words in one], said)
    self.assertEqual(held, (
        self.shape.vertexData(), self.shape.indexData(),
        self.shape.targetData(), self.shape.stride()))
    self._fill(self.shape)
    self.assertEqual(self._hits(), 1)

  def test_what_is_there(self) -> None:
    """Each form of what is right is found."""
    for changes in (dict(indexes=None), dict(form='H'), dict(),
                    dict(indexes=(0, 1, 2, 2, 1, 0))):
      with self.subTest(changes=str(changes)):
        self._fill(self.shape, **changes)
        self.assertGreaterEqual(self._hits(), 1)
    self._fill(self.shape)
    self._target(36)
    self.assertEqual(self._hits(), 1)

  def test_no_stride(self) -> None:
    """A program that forgets it ended with the first click."""
    self._both(lambda: self._fill(self.shape, stride=0), 'setStride')

  def test_points_that_are_not_there(self) -> None:
    """By an index, by an offset, and by a stride."""
    for changes in (dict(indexes=(0, 1, 3)), dict(offset=-12),
                    dict(indexes=(0, 1, 100000000)), dict(offset=4),
                    dict(indexes=(0, 1, 9), form='H'), dict(stride=16)):
      with self.subTest(changes=str(changes)):
        self._both(lambda: self._fill(self.shape, **changes), 'vertex data')

  def test_targets(self) -> None:
    """What a shape changes into has as many points, and a first one."""
    for size, number, offset, stride, words in (
        (35, 0, 0, 12, 'target data'), (36, 0, 4, 12, 'target data'),
        (36, 0, 0, 100000000, 'target data'), (36, 1, 0, 12, 'id 0')):
      with self.subTest(size=size, number=number, offset=offset):
        self._both(lambda: self._target(size, number, offset, stride),
                   words)
    self._both(lambda: self.shape.setTargetData(QByteArray(bytes(36))),
               'id 0')

  def test_nothing_yet(self) -> None:
    """One the program fills later is no fault, and nothing is said."""
    said = []
    before = qInstallMessageHandler(
        lambda kind, context, text: said.append(text))
    try:
      self.shape.clear()
      self.assertEqual(self._hits(), 0)
    finally:
      qInstallMessageHandler(before)
    self.assertEqual([one for one in said if 'not drawn' in one], [])

  def test_rows_of_instances(self) -> None:
    """As many as the table has, whatever its count says."""
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    from cutienator.QtQml import QQmlExpression, qmlRegisterType
    from cutienator.QtQuick import QQuickView
    from cutienator.QtQuick3D import QQuick3DInstancing
    from cutienator.QtGui import QColor
    says, said = [1], []
    entry = QQuick3DInstancing.calculateTableEntry(
        QVector3D(0, 0, 0), QVector3D(1, 1, 1), QVector3D(0, 0, 0),
        QColor('red'))
    numbers = [getattr(row, name)() for row in (
        entry.row0, entry.row1, entry.row2, entry.color,
        entry.instanceData) for name in 'xyzw']
    table = struct.pack('<20f', *numbers)

    class Rows(QQuick3DInstancing):
      """One row, or two."""

      def getInstanceBuffer(self) -> Any:
        """Asked by Qt."""
        return QByteArray(table * min(max(says[0], 1), 2)), says[0]

    qmlRegisterType(Rows, 'RowsOfQuick3D', 1, 0, 'Rows')
    source = SOURCE.replace(
        b'import ShapesOfQuick3D', b'import RowsOfQuick3D').replace(
        b'  property Shape shape: Shape {}\n', b'').replace(
        b'geometry: shape', b'source: "#Cube"; instancing: Rows {}')
    before = qInstallMessageHandler(
        lambda kind, context, text: said.append(text))
    try:
      for much, hits, count in ((1, 1, 0), (1000000, 1, 1), (-1, 0, 0)):
        with self.subTest(much=much):
          del said[:]
          says[0] = much
          view = QQuickView()
          component = QQmlComponent(view.engine())
          component.setData(QByteArray(source), QUrl())
          root = component.create()
          self.assertIsNotNone(root, component.errorString())
          view.setContent(QUrl(), component, root)
          view.show()
          QTimer.singleShot(200, self.app.exit)
          self.app.exec()
          asks = QQmlExpression(
              QQmlEngine.contextForObject(root), root, 'hits()')
          found = asks.evaluate()[0].value()
          self.assertGreaterEqual(found, hits)
          self.assertLessEqual(found, 2 * hits)
          told = [one for one in said if 'getInstanceBuffer' in one]
          self.assertEqual(min(len(told), 1), count, said)
          view.hide()
    finally:
      qInstallMessageHandler(before)


if __name__ == '__main__':
  unittest.main()
