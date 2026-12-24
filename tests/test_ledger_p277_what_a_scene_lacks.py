"""
TestWhatASceneLacks tests scenes of Qt 3D that lack what is drawn by:
skeletons outside of the scene, joints in no skeleton, and render targets
that nothing can be drawn into.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals
from cutienator.QtGui import QVector3D
from cutienator.QtWidgets import QApplication

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  A scene that is drawn, for the programs below.
START = '''
import sys
from cutienator import Qt3DCore as C, Qt3DExtras as X, Qt3DRender as R
from cutienator.QtCore import QTimer
from cutienator.QtGui import QVector3D
from cutienator.QtWidgets import QApplication
app = QApplication(sys.argv[:1])
def spin(seconds=.05):
  QTimer.singleShot(int(seconds * 1000), app.quit)
  app.exec()
root, view, held = C.QEntity(), X.Qt3DWindow(), []
body = C.QEntity(root)
for part in (X.QTorusMesh(body), X.QPhongMaterial(body)):
  body.addComponent(part)
view.resize(90, 60)
view.setRootEntity(root)
try:
  view.show()
except RuntimeError as error:
  print('no OpenGL' if 'OpenGL' in str(error) else error)
  sys.exit()
spin(.3)
'''
JOINTS = START + '''
def skeleton(parent=None):
  made = C.QSkeleton(parent)
  made.setRootJoint(C.QJoint())
  made.rootJoint().addChildJoint(C.QJoint())
  return made
#  A skeleton outside of the scene, one that leaves it, and one above that.
for way in range(4):
  armature, nowhere, above = C.QArmature(), C.QNode(), C.QNode(root)
  entity = C.QEntity(root)
  made = skeleton((nowhere, None, None, above)[way])
  armature.setSkeleton(made)
  entity.addComponent(armature)
  spin()
  if way == 1:
    made.setParent(None)
  if way == 2:
    made.setParent(nowhere)
  if way == 3:
    above.setParent(None)
  spin()
  assert armature.skeleton() is made and made.parentNode() is armature
  held.append((armature, nowhere, above, made))
#  Joints in no skeleton, which come, change, leave and go.
joints = []
for number in range(40):
  joint = C.QJoint(root if number % 2 else body)
  joints.append(joint)
  joint.setTranslation(QVector3D(number, 0, 0))
  if number % 5 == 4:
    joints.pop(0).deleteLater()
  if number % 7 == 6:
    joints.pop(0).setParent(None)
  spin(.02)
  joints[0].setTranslation(QVector3D(0, number, 0))
#  One of them is the root of a skeleton later on.
last = C.QSkeleton()
last.setRootJoint(joints[-1])
armature.setSkeleton(last)
spin()
joints[-1].setTranslation(QVector3D(1, 1, 1))
spin()
print('went on')
'''
TARGETS = START + '''
P = R.QRenderTargetOutput.AttachmentPoint
def drawn(change):
  graph = R.QViewport()
  pick = R.QRenderTargetSelector(graph)
  camera = R.QCameraSelector(pick)
  camera.setCamera(view.camera())
  clear = R.QClearBuffers(camera)
  clear.setBuffers(R.QClearBuffers.BufferType.ColorDepthBuffer)
  target, output = R.QRenderTarget(pick), R.QRenderTargetOutput()
  texture = R.QTexture2D()
  texture.setSize(32, 32)
  texture.setFormat(R.QAbstractTexture.TextureFormat.RGBA8_UNorm)
  output.setAttachmentPoint(P.Color0)
  output.setTexture(texture)
  target.addOutput(output)
  change(target, output, texture)
  pick.setTarget(target)
  view.setActiveFrameGraph(graph)
  held.append((graph, target, output, texture))
  spin(1.6)
def outside(target, output, texture):
  held.append(C.QNode())
  texture.setParent(held[-1])
for change in (
    lambda target, output, texture: target.removeOutput(output),
    lambda target, output, texture: output.setTexture(None),
    lambda target, output, texture: texture.setSize(0, 0),
    outside):
  drawn(change)
print('went on')
'''


class TestWhatASceneLacks(BaseTest):
  """The ledger's P277."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    for part in ('Qt3DCore', 'Qt3DRender', 'Qt3DLogic'):
      if part not in Rituals.getInstalledParts():
        raise unittest.SkipTest('%s is not installed here' % part)

  def _draws(self, script: str) -> None:
    """Runs a program that draws a scene, where there is OpenGL."""
    if 'Qt3DExtras' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('Qt3DExtras is not installed here')
    out = subprocess.run(
        [sys.executable, '-B', '-c', script], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, env={**os.environ}, timeout=100)
    said = out.stdout.decode().strip()
    if said == 'no OpenGL':
      raise unittest.SkipTest('there is no OpenGL here')
    self.assertEqual(
        (out.returncode, said), (0, 'went on'), out.stderr.decode()[-900:])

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

  def test_joints_drawn(self) -> None:
    """Each of these ended the program with the next frame."""
    self._draws(JOINTS)

  def test_targets_drawn(self) -> None:
    """Each of these ended the program after 64 frames."""
    self._draws(TARGETS)

  def test_the_armature_holds_its_skeleton(self) -> None:
    """Where that is outside of the scene, and nowhere else."""
    from cutienator.Qt3DCore import QArmature, QEntity, QJoint, QNode
    from cutienator.Qt3DCore import QSkeleton
    engine, root = self._scene()
    inside, nowhere = QSkeleton(root), QNode()
    outside = QSkeleton(nowhere)
    for skeleton in (inside, outside):
      skeleton.setRootJoint(QJoint())
    armature, room = QArmature(), QEntity()
    armature.setSkeleton(outside)
    room.addComponent(armature)
    self.assertIs(outside.parentNode(), nowhere)
    room.setParent(root)
    self.assertIs(outside.parentNode(), armature)
    armature.setSkeleton(inside)
    self.assertIs(inside.parentNode(), root)
    inside.setParent(None)
    self.assertIs(inside.parentNode(), armature)
    self.assertIs(armature.skeleton(), inside)
    engine.processFrame()

  def test_a_scene_set_later(self) -> None:
    """The engine gets a scene with such an armature in it."""
    from cutienator.Qt3DCore import QArmature, QAspectEngine, QEntity
    from cutienator.Qt3DCore import QJoint, QNode, QSkeleton
    root, nowhere, armature = QEntity(), QNode(), QArmature()
    skeleton = QSkeleton(nowhere)
    skeleton.setRootJoint(QJoint())
    armature.setSkeleton(skeleton)
    root.addComponent(armature)
    self.assertIs(skeleton.parentNode(), nowhere)
    engine = QAspectEngine()
    engine.setRootEntity(root)
    self.assertIs(skeleton.parentNode(), armature)

  def test_a_joint_too_late(self) -> None:
    """Qt reads the joints of a skeleton once."""
    from cutienator.Qt3DCore import QJoint, QSkeleton
    engine, root = self._scene()
    skeleton, first = QSkeleton(root), QJoint()
    skeleton.setRootJoint(first)
    child = QJoint()
    first.addChildJoint(child)
    engine.processFrame()
    with self.assertRaises(RuntimeError):
      first.addChildJoint(QJoint())
    with self.assertRaises(RuntimeError):
      child.addChildJoint(QJoint())
    first.addChildJoint(child)
    self.assertEqual([*first.childJoints()], [child])
    child.setTranslation(QVector3D(1, 2, 3))
    engine.processFrame()

  def test_what_a_target_says(self) -> None:
    """What a program gave it, and nothing else."""
    from cutienator.Qt3DRender import QRenderTarget, QRenderTargetOutput
    from cutienator.Qt3DRender import QTexture2D
    target, output, texture = (
        QRenderTarget(), QRenderTargetOutput(), QTexture2D())
    self.assertEqual([*target.outputs()], [])
    self.assertIsNone(output.texture())
    target.addOutput(output)
    self.assertEqual([*target.outputs()], [output])
    for width in (0, 20, 0, 30):
      texture.setSize(width, width)
      output.setTexture(texture)
      self.assertIs(output.texture(), texture)
      self.assertEqual(texture.width(), width)
    texture.setSize(0, 0)
    self.assertIs(output.texture(), texture)
    output.setTexture(None)
    self.assertIsNone(output.texture())
    target.removeOutput(output)
    self.assertEqual([*target.outputs()], [])

  def test_a_program_that_answers(self) -> None:
    """It hears of what is moved, and gives another one at once."""
    from cutienator.Qt3DCore import QArmature, QJoint, QNode, QSkeleton
    from cutienator.Qt3DRender import QRenderTargetOutput, QTexture2D
    engine, root = self._scene()
    nowhere = QNode()
    output, armature = QRenderTargetOutput(root), QArmature(root)
    textures = [QTexture2D(nowhere) for _ in range(2)]
    skeletons = [QSkeleton(nowhere) for _ in range(2)]
    for skeleton in skeletons:
      skeleton.setRootJoint(QJoint())
    textures[0].parentChanged.connect(
        lambda _: output.setTexture(textures[1]))
    skeletons[0].parentChanged.connect(
        lambda _: armature.setSkeleton(skeletons[1]))
    output.setTexture(textures[0])
    armature.setSkeleton(skeletons[0])
    self.assertIs(output.texture(), textures[1])
    self.assertIs(armature.skeleton(), skeletons[1])
    self.assertIs(textures[1].parentNode(), output)
    self.assertIs(skeletons[1].parentNode(), armature)
    engine.processFrame()


if __name__ == '__main__':
  unittest.main()
