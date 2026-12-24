"""
Ledger P261: windows, items and functions of OpenGL on a screen that is
there, where each ended the program: a child window shown in one that never
was, a renderer that was not given, a frame painted outside of a frame, a
drawing command read from no memory, and a painter shared too late.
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
import array, gc, sys, time
from cutienator.QtCore import QCoreApplication, QEvent
from cutienator.QtGui import QOffscreenSurface, QOpenGLContext, QWindow
from cutienator.QtWidgets import QApplication
app = QApplication(['x'])
def spin(msec=60):
  until = time.monotonic() + msec / 1000
  while time.monotonic() < until:
    app.processEvents()
    time.sleep(.002)
def refused(error, call, *words):
  try:
    call()
  except error as caught:
    assert all(word in str(caught) for word in words), str(caught)
  else:
    raise AssertionError('not refused: %s' % (words,))
surface, context = QOffscreenSurface(), QOpenGLContext()
surface.create()
if not (context.create() and context.makeCurrent(surface)):
  print('no OpenGL')
  sys.exit(0)
'''


class TestThatDraw(TestCase):
  """Each in a program of its own, where there is OpenGL."""

  def _run(self, script: str, *parts: str) -> None:
    """Runs a program to its end."""
    for part in parts:
      if part not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % part)
    env = {'QT_QPA_PLATFORM': 'offscreen', **os.environ}
    out = subprocess.run(
        [sys.executable, '-B', '-c', START + script + "\nprint('went on')"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120, env=env)
    self.assertEqual(out.returncode, 0, out.stderr.decode()[-1500:])
    said = out.stdout.decode().strip()
    if said == 'no OpenGL':
      raise SkipTest('no OpenGL here')
    self.assertTrue(said.endswith('went on'), said)

  def test_a_child_that_never_was(self) -> None:
    """Qt made its window while it went. A shown one goes as before, and one
    whose parent is shown later is made then."""
    self._run('''
from cutienator.QtGui import QRasterWindow
from cutienator.QtQuick import QQuickView, QQuickWindow
from cutienator.QtOpenGL import QOpenGLWindow
kinds = (QWindow, QRasterWindow, QQuickWindow, QQuickView, lambda outer: (
    QOpenGLWindow(QOpenGLWindow.UpdateBehavior.NoPartialUpdate, outer)))
for kind in kinds:
  for shown in (False, True):
    for first in ('outer', 'inner', 'both'):
      outer = QWindow()
      if shown:
        outer.show()
      inner = kind(outer)
      inner.show()
      spin(20)
      if first == 'outer':
        del outer
      elif first == 'inner':
        del inner
      else:
        del outer, inner
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
      spin(20)
      outer = inner = None
outer = QWindow()
inner = QWindow(outer)
inner.show()
assert inner.handle() is None and inner.isVisible()
outer.show()
spin()
assert inner.handle() is not None and inner.isVisible()
''', 'QtQuick', 'QtOpenGL')

  def test_no_renderer(self) -> None:
    """What 'createRenderer' raises comes out where Python was, and the item
    draws nothing."""
    self._run('''
from cutienator.QtQuick import QQuickFramebufferObject, QQuickWindow
from cutienator.QtQuick import QSGRendererInterface
QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.OpenGL)
drawn = []
class Draws(QQuickFramebufferObject.Renderer):
  def render(self):
    drawn.append(1)
kept = Draws()
class Item(QQuickFramebufferObject):
  how = 'raises'
  def createRenderer(self):
    if self.how == 'raises':
      raise ZeroDivisionError('mine')
    return kept if self.how == 'gives' else None
for how in ('raises', 'nothing', 'gives'):
  window = QQuickWindow()
  window.resize(60, 60)
  item = Item()
  item.how = how
  item.setParentItem(window.contentItem())
  item.setWidth(30)
  item.setHeight(30)
  window.show()
  try:
    spin(200)
  except ZeroDivisionError as error:
    assert how == 'raises' and str(error) == 'mine'
  else:
    assert how != 'raises'
  spin(100)
  refused(ValueError, lambda: item.updatePaintNode(None, None), 'frame')
assert drawn
''', 'QtQuick')

  def test_a_painted_item(self) -> None:
    """Its node is made in a frame alone; 'super()' goes on doing so."""
    self._run('''
from cutienator.QtQuick import QQuickPaintedItem, QQuickWindow
painted = []
class Item(QQuickPaintedItem):
  def paint(self, painter):
    painted.append(1)
  def updatePaintNode(self, node, data):
    return super().updatePaintNode(node, data)
window = QQuickWindow()
window.resize(60, 60)
item = Item()
item.setParentItem(window.contentItem())
item.setWidth(30)
item.setHeight(30)
window.show()
spin(200)
assert painted
refused(ValueError, lambda: item.updatePaintNode(None, None), 'update()')
''', 'QtQuick')

  def test_a_command_of_opengl(self) -> None:
    """The count and places of what is drawn, read from memory or from a
    buffer: from nothing it ended the program."""
    self._run('''
gl = context.extraFunctions()
command = array.array('I', [3, 1, 0, 0])
more = array.array('I', [3, 1, 0, 0, 0])
INDIRECT = 0x8F3F
for name, mode, held in (('glDrawArraysIndirect', (4,), command),
                         ('glDrawElementsIndirect', (4, 0x1405), more)):
  draw = getattr(gl, name)
  refused(ValueError, lambda: draw(*mode, None))
  refused(ValueError, lambda: draw(*mode, 0), 'no buffer')
  refused(ValueError, lambda: draw(*mode, 300), 'no buffer')
  refused(ValueError, lambda: draw(*mode, held[:2]))
buffers = array.array('I', [0])
gl.glGenBuffers(1, buffers)
gl.glBindBuffer(INDIRECT, buffers[0])
gl.glBufferData(INDIRECT, 16, command, 0x88E4)
refused(ValueError, lambda: gl.glDrawArraysIndirect(4, command))
gl.glDrawArraysIndirect(4, 0)
gl.glBindBuffer(INDIRECT, 0)
refused(ValueError, lambda: gl.glDrawArraysIndirect(4, 0), 'no buffer')
''')

  def test_mip_maps(self) -> None:
    """From a level the texture has."""
    self._run('''
from cutienator.QtGui import QImage
from cutienator.QtOpenGL import QOpenGLTexture
image = QImage(16, 16, QImage.Format.Format_RGBA8888)
image.fill(0)
texture = QOpenGLTexture(image)
assert texture.maximumMipLevels() == 5
texture.generateMipMaps()
texture.generateMipMaps(2)
texture.generateMipMaps(4, False)
for level in (5, 300, -1):
  refused(ValueError, lambda: texture.generateMipMaps(level), '5 mip')
texture.setMipBaseLevel(300)
refused(ValueError, texture.generateMipMaps, 'level 300')
from cutienator.QtOpenGL import QOpenGLFunctions_4_3_Core
gl = QOpenGLFunctions_4_3_Core()
if gl.initializeOpenGLFunctions():
  gl.glInvalidateTexSubImage(texture.textureId(), 0, 0, 0, 0, 1, 1, 1)
  refused(ValueError, lambda: gl.glInvalidateTexSubImage(
      0, 0, 0, 0, 0, 1, 1, 1), 'texture 0')
texture.destroy()
''', 'QtOpenGL')

  def test_a_painter_shared_too_late(self) -> None:
    """Said before the widget is drawn, or not at all."""
    self._run('''
from cutienator.QtCanvasPainter import QCanvasPainterWidget
class Paints(QCanvasPainterWidget):
  def paint(self, painter):
    pass
for early in (True, False):
  widget = Paints()
  widget.setSharedPainter(early)
  assert widget.hasSharedPainter() == early
  widget.resize(60, 60)
  widget.show()
  spin(150)
  widget.setSharedPainter(early)
  if widget.rhi() is not None:
    refused(RuntimeError, lambda: widget.setSharedPainter(not early))
  del widget
  gc.collect()
  spin()
''', 'QtCanvasPainter')
