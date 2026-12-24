"""
TestComponentsLeave tests how a component of Qt 3D leaves its entities and
its scene: not before a frame has read that it was taken out.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import time
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent
from cutienator.QtWidgets import QApplication

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  A scene that is drawn, and each way a component leaves it.
DRAWN = '''
import gc, sys, time
from cutienator.QtCore import QTimer
from cutienator.QtWidgets import QApplication
from cutienator.Qt3DCore import QEntity, QNode
from cutienator.Qt3DExtras import QPhongMaterial, Qt3DWindow, QTorusMesh
from cutienator.Qt3DRender import QDirectionalLight, QLayer, QLevelOfDetail
from cutienator.Qt3DRender import QPointLight, QShaderData
app = QApplication(sys.argv[:1])
def spin(seconds=.04):
  #  In a loop of Qt's own: 'processEvents' leaves what 'deleteLater' asked.
  QTimer.singleShot(int(seconds * 1000), app.quit)
  app.exec()
root, view = QEntity(), Qt3DWindow()
body = QEntity(root)
for part in (QTorusMesh(body), QPhongMaterial(body)):
  body.addComponent(part)
view.resize(90, 60)
view.setRootEntity(root)
try:
  view.show()
except RuntimeError as error:
  print('no OpenGL' if 'OpenGL' in str(error) else error)
  sys.exit()
spin(.3)
held = []
def later(room, other, one):
  one.deleteLater()
def removed(room, other, one):
  room.removeComponent(one)
  one.deleteLater()
def alone(room, other, one):
  one.setParent(None)
  held.append(one)
def dropped(room, other, one):
  room.removeComponent(one)
  one.setParent(None)
def moved(room, other, one):
  room.removeComponent(one)
  other.addComponent(one)
  room.deleteLater()
def shared(room, other, one):
  other.addComponent(one)
  spin()
  room.setParent(None)
  held.append(room)
def outside(room, other, one):
  held.append(QNode())
  one.setParent(held[-1])
for kind in (QPointLight, QDirectionalLight, QLayer, QLevelOfDetail,
             QShaderData, QPhongMaterial, QTorusMesh):
  for way in (later, removed, alone, dropped, moved, shared, outside):
    room, other, one = QEntity(root), QEntity(root), kind()
    room.addComponent(one)
    spin()
    way(room, other, one)
    room = other = one = None
    gc.collect()
    spin()
print('went on')
'''

#  A QRenderCapture leaves while its picture is on its way, in many moments.
CAPTURE = DRAWN[:DRAWN.index('held = []')] + '''
from cutienator.Qt3DRender import QCameraSelector, QClearBuffers
from cutienator.Qt3DRender import QRenderCapture, QViewport
held, gone, complete, asked = [], [], [], 0
def alone(up, one):
  one.setParent(None)
  held.append(one)
def removed(up, one):
  one.setParent(None)
  one.deleteLater()
def later(up, one):
  one.deleteLater()
def outside(up, one):
  held.append(QNode())
  one.setParent(held[-1])
def above(up, one):
  up.deleteLater()
def aboveAlone(up, one):
  up.setParent(None)
  held.append(up)
for way in (alone, removed, later, outside, above, aboveAlone):
  for moment in range(0, 24, 2):
    up = QViewport(view.activeFrameGraph())
    one = QRenderCapture(up)
    spin(.02)
    reply = one.requestCapture()
    reply.completed.connect(lambda: complete.append(1))
    one.destroyed.connect(lambda *_: gone.append(1))
    spin(.003 * moment)
    way(up, one)
    asked += 1 if way in (removed, later, above) else 0
    up = one = reply = None
    gc.collect()
    spin(.02)
#  One that is not drawn goes as well.
aside = QRenderCapture(root)
aside.requestCapture()
aside.destroyed.connect(lambda *_: gone.append(1))
aside.deleteLater()
end = time.time() + 20
while len(gone) <= asked and time.time() < end:
  spin()
print('went on' if len(gone) == asked + 1 and complete else (
    len(gone), asked, len(complete)))
'''

#  Two lights in one entity, one of which belongs to another.
QML = b'''
import QtQml
import Qt3D.Core
import Qt3D.Render
Entity {
  Entity {
    objectName: 'holder'
    PointLight { id: second; objectName: 'b' }
  }
  Entity {
    objectName: 'room'
    PointLight { id: first; objectName: 'a' }
    components: [first, second]
  }
}
'''


class TestComponentsLeave(BaseTest):
  """The ledger's P275."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    for part in ('Qt3DCore', 'Qt3DLogic'):
      if part not in Rituals.getInstalledParts():
        raise unittest.SkipTest('%s is not installed here' % part)

  def setUp(self) -> None:
    """A scene whose frames come as the test asks for them."""
    from cutienator.Qt3DCore import QAspectEngine, QEntity, QTransform
    from cutienator.Qt3DLogic import QLogicAspect
    self.engine, self.root = QAspectEngine(), QEntity()
    self.engine.registerAspect(QLogicAspect())
    self.engine.setRunMode(QAspectEngine.RunMode.Manual)
    self.engine.setRootEntity(self.root)
    self.room, self.other = QEntity(self.root), QEntity(self.root)
    self.one = QTransform()
    self.room.addComponent(self.one)
    self.engine.processFrame()

  def _settle(self) -> None:
    """Has Qt remove what waits for it, and gives it some time."""
    end = time.monotonic() + .08
    while time.monotonic() < end:
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
      QCoreApplication.processEvents()
      time.sleep(.004)

  def _wait(self, call: Callable) -> bool:
    """Whether something comes true soon."""
    end = time.monotonic() + 5
    while not call() and time.monotonic() < end:
      self._settle()
    return True if call() else False

  def _waitsForFrame(self, one: Any) -> None:
    """It is there until the next frame, and goes after it."""
    self._settle()
    self.assertFalse(one.uglySide.isGone())
    self.engine.processFrame()
    self.assertTrue(self._wait(one.uglySide.isGone))

  @staticmethod
  def _of(entity: Any) -> List[Any]:
    """The components of an entity."""
    return [*entity.components()]

  def test_removed_from_its_entity(self) -> None:
    """Qt noted it for the next frame, which looks for it."""
    self.room.removeComponent(self.one)
    self.one.deleteLater()
    self._waitsForFrame(self.one)
    self.assertEqual(self._of(self.room), [])

  def test_removed_while_its_entity_has_it(self) -> None:
    """It is taken out of it first."""
    self.one.deleteLater()
    self._waitsForFrame(self.one)
    self.assertEqual(self._of(self.room), [])

  def test_removed_with_no_parent(self) -> None:
    """As a program does that swaps one for another."""
    self.room.removeComponent(self.one)
    self.one.setParent(None)
    self.one.deleteLater()
    self._waitsForFrame(self.one)
    self.assertEqual(self._of(self.room), [])

  def test_no_parent(self) -> None:
    """It has none at once, and its entities have it no more."""
    told = []  # type: List[Any]
    self.one.parentChanged.connect(told.append)
    self.one.setParent(None)
    self.assertIsNone(self.one.parentNode())
    self.assertEqual(len(told), 1)
    self.assertEqual(self._of(self.room), [])
    self.engine.processFrame()
    self._settle()
    self.assertFalse(self.one.uglySide.isGone())
    self.assertEqual(len(told), 1)
    self.other.addComponent(self.one)
    self.assertIs(self.one.parentNode(), self.other)
    self.engine.processFrame()
    self.assertEqual(self._of(self.other), [self.one])

  def test_back_before_the_frame(self) -> None:
    """It stays in the scene then."""
    self.one.setParent(None)
    self.other.addComponent(self.one)
    self._settle()
    self.engine.processFrame()
    self._settle()
    self.assertIs(self.one.parentNode(), self.other)
    self.assertEqual(self._of(self.other), [self.one])
    self.one.deleteLater()
    self._waitsForFrame(self.one)

  def test_a_parent_outside(self) -> None:
    """A node of no scene, and one of another."""
    from cutienator.Qt3DCore import QAspectEngine, QEntity, QNode
    from cutienator.Qt3DLogic import QLogicAspect
    nowhere, second, top = QNode(), QAspectEngine(), QEntity()
    second.registerAspect(QLogicAspect())
    second.setRunMode(QAspectEngine.RunMode.Manual)
    second.setRootEntity(top)
    alone, told = QEntity(self.root), []  # type: Any, List[Any]
    for node in (self.one, alone):
      node.parentChanged.connect(told.append)
    for parent in (nowhere, self.other, top):
      alone.setParent(parent)
      self.one.setParent(parent)
      self.assertEqual(told, [parent, parent])
      told.clear()
      self.assertIs(self.one.parentNode(), parent)
      for engine in (self.engine, second):
        engine.processFrame()
      self._settle()
      self.assertIs(self.one.parentNode(), parent)
    top.addComponent(self.one)
    second.processFrame()
    self.one.deleteLater()
    self._settle()
    self.assertFalse(self.one.uglySide.isGone())
    second.processFrame()
    self.assertTrue(self._wait(self.one.uglySide.isGone))

  def test_a_new_parent_in_the_scene(self) -> None:
    """Its entity keeps it, whatever the age of the parent."""
    from cutienator.Qt3DCore import QEntity
    late = QEntity(self.root)
    self.one.setParent(late)
    self.assertEqual(self._of(self.room), [self.one])
    self.engine.processFrame()
    self._settle()
    self.assertIs(self.one.parentNode(), late)

  def test_moved_and_its_first_entity_goes(self) -> None:
    """That is its parent still, and takes it along."""
    self.room.removeComponent(self.one)
    self.other.addComponent(self.one)
    self.engine.processFrame()
    self.assertIs(self.one.parentNode(), self.room)
    self.room.deleteLater()
    self._settle()
    self.assertTrue(self.room.uglySide.isGone())
    self.assertEqual(self._of(self.other), [])
    self._waitsForFrame(self.one)

  def test_others_leave_as_one_does(self) -> None:
    """What a program does as it hears of one leaving: many more leave."""
    from cutienator.Qt3DCore import QEntity, QTransform
    rooms = [QEntity(self.root) for _ in range(40)]
    parts = [QTransform() for _ in rooms]
    for room, part in zip(rooms, parts):
      room.addComponent(part)
    self.engine.processFrame()
    heard = []  # type: List[Any]

    def hear(entity: Any) -> None:
      """The first one takes all the others along."""
      heard.append(entity)
      for number, part in enumerate(parts):
        part.deleteLater() if number % 2 else part.setParent(None)

    self.one.removedFromEntity.connect(hear)
    self.one.deleteLater()
    self._settle()
    self.assertEqual(len(heard), 1)
    self.engine.processFrame()
    self.assertTrue(self._wait(self.one.uglySide.isGone))
    self.engine.processFrame()
    self.assertTrue(self._wait(
        lambda: all(part.uglySide.isGone() for part in parts[1::2])))
    self.assertFalse(any(part.uglySide.isGone() for part in parts[::2]))
    self.assertFalse(any(self._of(room) for room in rooms))

  def test_both_entities_go(self) -> None:
    """No frame is waited for then."""
    self.other.addComponent(self.one)
    self.engine.processFrame()
    self.room.deleteLater()
    self.other.deleteLater()
    self._settle()
    self.assertTrue(self.one.uglySide.isGone())
    self.engine.processFrame()

  def test_the_scene_ends_first(self) -> None:
    """What waits for a frame that never comes goes on, and may go."""
    self.one.setParent(None)
    self.engine.deleteLater()
    self._settle()
    self.assertTrue(self.engine.uglySide.isGone())
    self.assertIsNone(self.one.parentNode())
    self.one.setEnabled(False)
    self.assertFalse(self.one.isEnabled())
    self.one.deleteLater()
    self.assertTrue(self._wait(self.one.uglySide.isGone))

  def test_made_by_qml(self) -> None:
    """What a program finds in a scene of QML leaves it so as well."""
    for part in ('QtQml', 'Qt3DRender'):
      if part not in Rituals.getInstalledParts():
        raise unittest.SkipTest('%s is not installed here' % part)
    from cutienator.Qt3DCore import QEntity
    from cutienator.Qt3DRender import QPointLight
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    from cutienator.QtCore import QUrl
    maker = QQmlEngine()
    text = QQmlComponent(maker)
    text.setData(QML, QUrl('qrc:/scene.qml'))
    scene = text.create()
    if scene is None:
      raise unittest.SkipTest('no Qt3D for QML: %s' % text.errorString())
    scene.setParent(self.root)
    self.engine.processFrame()
    first, second = [scene.findChild(QPointLight, n) for n in ('a', 'b')]
    room = scene.findChild(QEntity, 'room')
    first.deleteLater()
    self._waitsForFrame(first)
    self.assertEqual(self._of(room), [second])
    scene.findChild(QEntity, 'holder').deleteLater()
    self._waitsForFrame(second)
    self.assertEqual(self._of(room), [])

  def test_a_capture_with_no_scene(self) -> None:
    """No picture comes: it goes at once, and takes its reply along."""
    if 'Qt3DRender' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('Qt3DRender is not installed here')
    from cutienator.Qt3DRender import QRenderCapture
    capture = QRenderCapture()
    reply = capture.requestCapture()
    reply.deleteLater()
    self._settle()
    self.assertFalse(reply.uglySide.isGone())
    capture.deleteLater()
    self._settle()
    self.assertTrue(capture.uglySide.isGone())
    self.assertTrue(reply.uglySide.isGone())

  def test_a_frame_graph_that_leaves(self) -> None:
    """The settings hold the one they draw by, also where it leaves with a
    capture that waits for its picture."""
    if 'Qt3DRender' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('Qt3DRender is not installed here')
    from cutienator.Qt3DCore import QEntity
    from cutienator.Qt3DRender import QRenderCapture, QRenderSettings
    from cutienator.Qt3DRender import QViewport
    place, settings = QEntity(self.root), QRenderSettings()
    self.root.addComponent(settings)
    graph = QViewport(place)
    capture = QRenderCapture(graph)
    settings.setActiveFrameGraph(graph)
    self.engine.processFrame()
    reply = capture.requestCapture()
    place.setParent(None)
    self.assertIs(graph.parentNode(), settings)
    self.assertIs(capture.parentNode(), graph)
    self.assertFalse(reply.isComplete())
    for _ in range(3):
      self.engine.processFrame()
      self._settle()
    self.assertIs(graph.parentNode(), settings)

  def test_no_scene(self) -> None:
    """There is no frame to wait for."""
    from cutienator.Qt3DCore import QEntity, QTransform
    room, one = QEntity(), QTransform()
    room.addComponent(one)
    one.deleteLater()
    self._settle()
    self.assertTrue(one.uglySide.isGone())
    self.assertEqual(self._of(room), [])

  def test_drawn(self) -> None:
    """Seven ways of leaving a scene that is drawn, in a program of its
    own: each ended it for some of the seven classes."""
    self._draws(DRAWN)

  def test_a_capture(self) -> None:
    """Six ways a QRenderCapture leaves while its picture is on its way (the
    ledger's P276): five ended the program. It goes once the picture has
    come, or once none can come any more."""
    self._draws(CAPTURE)

  def _draws(self, script: str) -> None:
    """Runs a program that draws a scene, where there is OpenGL."""
    for part in ('Qt3DExtras', 'Qt3DRender'):
      if part not in Rituals.getInstalledParts():
        raise unittest.SkipTest('%s is not installed here' % part)
    out = subprocess.run(
        [sys.executable, '-B', '-c', script], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, env={**os.environ}, timeout=100)
    said = out.stdout.decode().strip()
    if said == 'no OpenGL':
      raise unittest.SkipTest('there is no OpenGL here')
    self.assertEqual(
        (out.returncode, said), (0, 'went on'), out.stderr.decode()[-900:])
