"""
Ledger P260: Qt 3D and the graphs of QtDataVisualization where what they draw
by is missing: OpenGL, a frame graph, the functions of OpenGL 2.1. Each ended
the program, or waited for ever.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
from unittest import SkipTest, TestCase

from cutienator.occult import Rituals  # NOQA

START = '''
import sys
from cutienator.QtCore import QTimer
from cutienator.QtGui import QOpenGLContext, QOffscreenSurface
from cutienator.QtGui import QSurfaceFormat, QWindow, QSurface
from cutienator.QtWidgets import QApplication, QWidget
app = QApplication(['x'])
def spin(msec=150):
  QTimer.singleShot(msec, app.quit)
  app.exec()
def refused(call, *words):
  try:
    call()
  except RuntimeError as error:
    assert all(word in str(error) for word in words), str(error)
  else:
    raise AssertionError('not refused: %s' % (words,))
def hasOpenGL():
  surface, context = QOffscreenSurface(), QOpenGLContext()
  surface.create()
  return context.create() and context.makeCurrent(surface)
if NEEDS and not hasOpenGL():
  print('no OpenGL')
  sys.exit(0)
'''
SCENE = '''
from cutienator.Qt3DCore import QAspectEngine, QEntity
from cutienator.Qt3DRender import QCamera, QRenderAspect, QRenderSettings
from cutienator.Qt3DExtras import QForwardRenderer, Qt3DWindow, QTorusMesh
root = QEntity()
root.addComponent(QTorusMesh(root))
'''


class TestDrawingByNothing(TestCase):
  """Each in a program of its own."""

  def _run(self, script: str, needs: bool, *parts: str) -> str:
    """Runs a program, with no screen where it needs no OpenGL."""
    for part in parts:
      if part not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % part)
    env = {**os.environ}
    if not needs:
      env['QT_QPA_PLATFORM'] = 'offscreen'
      for name in ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY'):
        env.pop(name, None)
    env.setdefault('QT_QPA_PLATFORM', 'offscreen')
    out = subprocess.run(
        [sys.executable, '-B', '-c', 'NEEDS = %r\n%s%s' % (
            needs, START, script)], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=120, env=env)
    self.assertEqual(out.returncode, 0, out.stderr.decode()[-1500:])
    said = out.stdout.decode().strip()
    if said == 'no OpenGL':
      raise SkipTest('no OpenGL here')
    return said

  def test_a_window_with_no_opengl(self) -> None:
    """Whoever shows it; the program goes on."""
    said = self._run(SCENE + '''
view = Qt3DWindow()
view.setRootEntity(root)
for call in (view.show, view.showMaximized, view.show):
  refused(call, 'OpenGL')
  view.hide()
holder = QWidget()
inner = QWidget.createWindowContainer(Qt3DWindow(), holder)
refused(lambda: (holder.show(), app.processEvents()), 'OpenGL')
class Mine(Qt3DWindow):
  def showEvent(self, event):
    super().showEvent(event)
refused(Mine().show, 'OpenGL')
spin()
print('went on')
''', False, 'Qt3DExtras')
    self.assertEqual(said, 'went on')

  def test_an_engine(self) -> None:
    """With no OpenGL one goes on and draws nothing, but for a scene without
    settings, and for the renderer of a window; and with an aspect somebody
    else is to draw by Qt waited for ever."""
    said = self._run(SCENE + '''
def engineOf(*args):
  engine = QAspectEngine()
  engine.registerAspect(QRenderAspect(*args))
  return engine
engine = engineOf()
refused(lambda: engine.setRootEntity(root), 'QRenderSettings')
engine.setRootEntity(None)
assert engine.rootEntity() is None
root.addComponent(QRenderSettings(root))
engine.setRootEntity(root)
spin()
engine = engineOf()
engine.setRunMode(QAspectEngine.RunMode.Manual)
engine.setRootEntity(QEntity())
refused(engine.processFrame, 'QRenderSettings')
other = engineOf(QRenderAspect.SubmissionType.Manual)
refused(lambda: other.setRootEntity(QEntity()), 'Manual')
view = Qt3DWindow()
last, scene = engineOf(), QEntity()
scene.addComponent(QRenderSettings(scene))
refused(lambda: last.setRootEntity(scene), 'found no OpenGL')
print('went on')
''', False, 'Qt3DExtras')
    self.assertEqual(said, 'went on')

  def test_no_frame_graph(self) -> None:
    """None draws nothing: before, while it draws, and as the one in use
    goes."""
    said = self._run(SCENE + '''
settings = QRenderSettings()
assert settings.activeFrameGraph() is None
view = Qt3DWindow()
first = view.activeFrameGraph()
assert first is not None and first is view.defaultFrameGraph()
view.setRootEntity(root)
view.show()
spin()
told = []
view.renderSettings().activeFrameGraphChanged.connect(told.append)
view.setActiveFrameGraph(None)
assert view.activeFrameGraph() is None
assert view.renderSettings().activeFrameGraph() is None
assert told[-1] is None, told
spin()
view.setActiveFrameGraph(first)
assert view.activeFrameGraph() is first
spin()
other = QForwardRenderer()
view.setActiveFrameGraph(other)
spin()
other.deleteLater()
spin()
assert view.activeFrameGraph() is None
print('went on')
''', True, 'Qt3DExtras')
    self.assertEqual(said, 'went on')

  def test_a_texture_as_the_target(self) -> None:
    """A branch that names no surface draws into its texture: it takes the
    window, however the frame graph hangs together."""
    said = self._run(SCENE + '''
from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import (
    QCameraSelector, QRenderSurfaceSelector, QRenderTarget,
    QRenderTargetOutput, QRenderTargetSelector, QTexture2D, QViewport)
from cutienator.Qt3DExtras import QPhongMaterial
root.addComponent(QPhongMaterial(root))
view = Qt3DWindow()
view.setRootEntity(root)
view.show()
spin()
def into(parent):
  chosen = QRenderTargetSelector(parent)
  spin()
  target = QRenderTarget(chosen)
  output = QRenderTargetOutput(target)
  output.setAttachmentPoint(QRenderTargetOutput.AttachmentPoint.Color0)
  picture = QTexture2D(output)
  picture.setSize(32, 32)
  picture.setFormat(QTexture2D.TextureFormat.RGBA8_UNorm)
  output.setTexture(picture)
  target.addOutput(output)
  chosen.setTarget(target)
  spin()
into(view.defaultFrameGraph())
for holder in (None, root, QNode()):
  top = QViewport(holder)
  camera = QCameraSelector(top)
  camera.setCamera(view.camera())
  into(top)
  view.setActiveFrameGraph(top)
  assert view.activeFrameGraph() is top
  spin()
early, outside = Qt3DWindow(), QNode()
early.setActiveFrameGraph(QViewport(outside))
early.show()
spin()
print('went on')
''', True, 'Qt3DExtras')
    self.assertEqual(said, 'went on')

  def test_a_format_nobody_draws(self) -> None:
    """Qt looked for it for ever: refused where there is a window, and as
    one is shown."""
    said = self._run(SCENE + '''
from cutienator.Qt3DRender import QAbstractTexture, QTexture2D
Format = QAbstractTexture.TextureFormat
early, plain = QTexture2D(root), QTexture2D(root)
early.setFormat(Format.LuminanceAlphaFormat)
plain.setFormat(Format.RGBA8_UNorm)
view = Qt3DWindow()
view.setRootEntity(root)
def misses(call):
  try:
    call()
  except ValueError as error:
    assert 'LuminanceAlphaFormat' in str(error), str(error)
  else:
    raise AssertionError('not refused')
misses(view.show)
view.hide()
misses(lambda: plain.setFormat(Format.LuminanceAlphaFormat))
assert plain.format() == Format.RGBA8_UNorm
early.setFormat(Format.RGBA32F)
view.show()
spin()
print('went on')
''', True, 'Qt3DExtras')
    self.assertEqual(said, 'went on')

  def test_parts_with_nothing_in_them(self) -> None:
    """A skeleton with no joint and an armature with no skeleton, in a
    scene that is drawn."""
    said = self._run(SCENE + '''
from cutienator.Qt3DCore import QArmature, QJoint, QNode, QSkeleton
from cutienator.Qt3DCore import QTransform
view = Qt3DWindow()
view.setRootEntity(root)
view.show()
spin()
skeleton, armature = QSkeleton(root), QArmature()
assert skeleton.rootJoint() is None and armature.skeleton() is None
root.addComponent(armature)
spin()
refused(lambda: skeleton.setRootJoint(QJoint()), 'another QSkeleton')
joint, skeleton = QJoint(), QSkeleton()
skeleton.setRootJoint(joint)
armature.setSkeleton(skeleton)
assert skeleton.rootJoint() is joint and armature.skeleton() is skeleton
spin()
skeleton.setRootJoint(joint)
skeleton.setRootJoint(None)
spin()
armature.setSkeleton(None)
assert skeleton.rootJoint() is None and armature.skeleton() is None
spin()
bare = QSkeleton()
for given in (joint, None, QJoint()):
  bare.setRootJoint(given)
  assert bare.rootJoint() is given
for _ in range(6):
  holder = QNode()
  part = QTransform(holder)
  root.addComponent(part)
  del part
  holder = None
  waste = [QTransform() for _ in range(5)]
  spin(40)
engine = QAspectEngine()
refused(engine.processFrame, 'no scene')
engine.setRunMode(QAspectEngine.RunMode.Manual)
refused(engine.processFrame, 'no scene')
engine.setRootEntity(QEntity())
engine.processFrame()
print('went on')
''', True, 'Qt3DExtras')
    self.assertEqual(said, 'went on')

  def test_an_aspect_taken_out(self) -> None:
    """Not while it draws, and the engine gets no scene afterwards."""
    said = self._run(SCENE + '''
engine = QAspectEngine()
aspect = QRenderAspect()
engine.registerAspect(aspect)
root.addComponent(QRenderSettings(root))
engine.setRootEntity(root)
spin()
refused(lambda: engine.unregisterAspect(aspect), 'setRootEntity(None)')
engine.setRootEntity(None)
engine.unregisterAspect(QRenderAspect())
engine.unregisterAspect(aspect)
spin()
refused(lambda: engine.setRootEntity(QEntity()), 'another QAspectEngine')
spin()
print('went on')
''', True, 'Qt3DExtras')
    self.assertEqual(said, 'went on')

  def test_a_graph_of_the_core_profile(self) -> None:
    """The format says what the context lacks; others are taken."""
    said = self._run('''
from cutienator.QtDataVisualization import Q3DBars, Q3DScatter, Q3DSurface
core, plain = QSurfaceFormat(), QSurfaceFormat()
core.setVersion(3, 3)
core.setProfile(QSurfaceFormat.OpenGLContextProfile.CoreProfile)
for kind in (Q3DBars, Q3DScatter, Q3DSurface):
  refused(lambda: kind(core), 'CompatibilityProfile')
  refused(lambda: kind(core, None), 'CompatibilityProfile')
  if app.platformName() == 'offscreen':
    continue
  for made in (kind(), kind(None), kind(plain)):
    assert made.hasContext()
    made.resize(60, 60)
    made.show()
    spin(40)
    made.hide()
for kind in (Q3DScatter, Q3DSurface):
  if app.platformName() != 'offscreen':
    try:
      kind().addSeries(None)
    except TypeError:
      continue
    raise AssertionError('None was taken')
print('went on')
''', True, 'QtDataVisualization')
    self.assertEqual(said, 'went on')
