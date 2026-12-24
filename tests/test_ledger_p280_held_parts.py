"""
TestHeldParts tests that whoever names a part in a scene of Qt 3D has it in
that scene, wherever the program puts it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import unittest
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QObject  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  A scene that is drawn, with parts that are outside of it, leave it and go.
DRAWN = '''
import sys
from cutienator import Qt3DCore as C, Qt3DExtras as X, Qt3DInput as I
from cutienator import Qt3DRender as R
from cutienator.QtCore import QByteArray, QTimer
from cutienator.QtWidgets import QApplication
app = QApplication(sys.argv[:1])
def spin(seconds=.08):
  QTimer.singleShot(int(seconds * 1000), app.quit)
  app.exec()
root, view, held = C.QEntity(), X.Qt3DWindow(), []
body = C.QEntity(root)
mesh, material = X.QTorusMesh(body), X.QPhongMaterial(body)
device = I.QLogicalDevice(root)
body.addComponent(mesh)
body.addComponent(material)
root.addComponent(device)
view.resize(90, 60)
view.setRootEntity(root)
try:
  view.show()
except RuntimeError as error:
  print('no OpenGL' if 'OpenGL' in str(error) else error)
  sys.exit()
spin(.4)
effect = material.effect()
technique = list(effect.techniques())[0]
action, axis = I.QAction(), I.QAxis()
point = [one for one in mesh.view().geometry().attributes()][0]
def buffer():
  one = C.QBuffer()
  one.setData(QByteArray(bytes(200000)))
  return one
device.addAction(action)
device.addAxis(axis)
for user, add, make in (
    (material, material.addParameter, lambda: R.QParameter('p', 1.)),
    (effect, effect.addParameter, lambda: R.QParameter('q', 1.)),
    (effect, effect.addTechnique, R.QTechnique),
    (technique, technique.addParameter, lambda: R.QParameter('r', 1.)),
    (mesh.view().geometry(), mesh.view().geometry().addAttribute,
     C.QAttribute),
    (point, point.setBuffer, buffer),
    (device, device.addAction, I.QAction),
    (device, device.addAxis, I.QAxis),
    (action, action.addInput, I.QActionInput),
    (axis, axis.addInput, I.QAnalogAxisInput)):
  for way in range(3):
    part, outside = make(), C.QNode()
    if way == 0:
      part.setParent(outside)
    if way == 2:
      outside.setParent(root)
      part.setParent(outside)
    add(part)
    spin()
    if way == 1:
      part.setParent(outside)
    if way == 2:
      outside.setParent(None)
    mesh.setRings(8 + way)
    spin()
    assert part.parentNode() is user, (user, way, part.parentNode())
    outside.deleteLater()
    spin()
    held.append(part)
point.setBuffer(None)
spin()
for shape in (C.QGeometryView(), mesh.view()):
  bare, room = X.QTorusMesh(), C.QEntity(root)
  room.addComponent(bare)
  room.addComponent(X.QPhongMaterial())
  bare.setView(shape)
  shape.setGeometry(None)
  held.append((bare, room))
  spin()
assert point.buffer() is None
print('went on')
'''


class TestHeldParts(BaseTest):
  """The ledger's P280."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    for part in ('Qt3DCore', 'Qt3DRender', 'Qt3DLogic'):
      if part not in Rituals.getInstalledParts():
        raise unittest.SkipTest('%s is not installed here' % part)

  @staticmethod
  def _scene() -> Any:
    """An engine with a scene, whose frames come as a test asks for them."""
    from cutienator.Qt3DCore import QAspectEngine, QEntity
    from cutienator.Qt3DLogic import QLogicAspect
    engine, root = QAspectEngine(), QEntity()
    engine.registerAspect(QLogicAspect())
    engine.setRunMode(QAspectEngine.RunMode.Manual)
    engine.setRootEntity(root)
    return engine, root

  def test_drawn(self) -> None:
    """Each of these ended the program with the next frame."""
    for part in ('Qt3DExtras', 'Qt3DInput'):
      if part not in Rituals.getInstalledParts():
        raise unittest.SkipTest('%s is not installed here' % part)
    out = subprocess.run(
        [sys.executable, '-B', '-c', DRAWN], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, env={**os.environ}, timeout=100)
    said = out.stdout.decode().strip()
    if said == 'no OpenGL':
      raise unittest.SkipTest('there is no OpenGL here')
    self.assertEqual(
        (out.returncode, said), (0, 'went on'), out.stderr.decode()[-900:])

  def test_who_has_it(self) -> None:
    """The one that names it, in a scene and for as long as it does."""
    from cutienator.Qt3DCore import QNode
    from cutienator.Qt3DRender import QMaterial, QParameter
    engine, root = self._scene()
    material, nowhere = QMaterial(), QNode()
    part = QParameter('p', 1.0)
    part.setParent(nowhere)
    material.addParameter(part)
    self.assertIs(part.parentNode(), nowhere)
    material.setParent(root)
    self.assertIs(part.parentNode(), material)
    engine.processFrame()
    part.setParent(None)
    self.assertIs(part.parentNode(), material)
    #  Anywhere else in the scene it stays where the program has it.
    room = QNode(root)
    part.setParent(room)
    self.assertIs(part.parentNode(), room)
    engine.processFrame()
    room.setParent(None)
    self.assertIs(part.parentNode(), material)
    engine.processFrame()
    material.removeParameter(part)
    part.setParent(nowhere)
    self.assertIs(part.parentNode(), nowhere)
    engine.processFrame()

  def test_a_scene_set_later(self) -> None:
    """The engine gets a scene with such a material in it."""
    from cutienator.Qt3DCore import QAspectEngine, QEntity, QNode
    from cutienator.Qt3DRender import QMaterial, QParameter
    root, nowhere, material = QEntity(), QNode(), QMaterial()
    part = QParameter('p', 1.0)
    part.setParent(nowhere)
    material.addParameter(part)
    root.addComponent(material)
    engine = QAspectEngine()
    engine.setRunMode(QAspectEngine.RunMode.Manual)
    engine.setRootEntity(root)
    self.assertIs(part.parentNode(), material)
    engine.processFrame()

  def test_the_buffer_of_an_attribute(self) -> None:
    """It is held as well; and one with none says so."""
    from cutienator.Qt3DCore import QAttribute, QBuffer, QGeometry, QNode
    engine, root = self._scene()
    geometry, attribute = QGeometry(root), QAttribute()
    self.assertIsNone(attribute.buffer())
    geometry.addAttribute(attribute)
    self.assertIsNone(attribute.buffer())
    nowhere, buffer, other = QNode(), QBuffer(), QBuffer()
    buffer.setParent(nowhere)
    attribute.setBuffer(buffer)
    self.assertIs(attribute.buffer(), buffer)
    self.assertIs(buffer.parentNode(), attribute)
    engine.processFrame()
    attribute.setBuffer(other)
    buffer.setParent(nowhere)
    self.assertIs(buffer.parentNode(), nowhere)
    other.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertIsNone(attribute.buffer())
    engine.processFrame()

  def test_the_geometry_of_a_view(self) -> None:
    """It is held as well; and a view with none says so."""
    from cutienator.Qt3DCore import QBoundingVolume, QGeometry
    from cutienator.Qt3DCore import QGeometryView, QNode
    engine, root = self._scene()
    volume, view, nowhere = QBoundingVolume(), QGeometryView(), QNode()
    root.addComponent(volume)
    view.setParent(nowhere)
    volume.setView(view)
    self.assertIs(view.parentNode(), volume)
    self.assertIsNone(view.geometry())
    engine.processFrame()
    geometry = QGeometry(nowhere)
    view.setGeometry(geometry)
    self.assertIs(view.geometry(), geometry)
    self.assertIs(geometry.parentNode(), view)
    engine.processFrame()
    view.setGeometry(None)
    self.assertIsNone(view.geometry())
    geometry.setParent(nowhere)
    self.assertIs(geometry.parentNode(), nowhere)
    volume.setView(None)
    self.assertIsNone(volume.view())
    engine.processFrame()

  def test_connections_a_program_ends(self) -> None:
    """Of a node to itself, and what is held is held on (P283)."""
    from cutienator.Qt3DCore import QArmature, QAttribute, QEntity, QJoint
    from cutienator.Qt3DCore import QGeometryView, QSkeleton
    engine, root = self._scene()
    for make in (QArmature, QAttribute, QGeometryView, QSkeleton, QJoint):
      with self.subTest(make=make.__name__):
        node, room = make(), QEntity(root)
        if make is QArmature:
          room.addComponent(node)
        else:
          node.setParent(room)
        if make is QAttribute:
          node.setBuffer(None)
        if make is QGeometryView:
          node.setGeometry(None)
        QObject.disconnect(node, None, node, None)
        engine.processFrame()
        node.deleteLater()
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        other = QArmature()
        room.addComponent(other)
        self.assertGreater(len(other.childNodes()), 0)
        engine.processFrame()

  def test_one_that_goes(self) -> None:
    """Either of the two, and both with a node above them."""
    from cutienator.Qt3DCore import QNode
    from cutienator.Qt3DRender import QMaterial, QParameter
    engine, root = self._scene()
    for way in range(3):
      with self.subTest(way=way):
        room = QNode(root)
        material, part = QMaterial(room), QParameter('p', 1.0)
        material.addParameter(part)
        engine.processFrame()
        (part, material, room)[way].deleteLater()
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        engine.processFrame()
        self.app.processEvents()
        if way == 0:
          self.assertEqual(len(material.parameters()), 0)


if __name__ == '__main__':
  unittest.main()
