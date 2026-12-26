"""
TestOpenGLAsked asks a context of OpenGL what it is, who shares with it and
what lies beneath it, and has a window show what was drawn. By hand: Charon
leaves what works on the graphics card to it. Where there is no OpenGL all
is skipped.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import copy
import os
import subprocess
import sys
from typing import Any, List

from cutienator.QtCore import QByteArray, Qt
from cutienator.QtGui import QColor, QGuiApplication, QOffscreenSurface
from cutienator.QtGui import QOpenGLContext, QOpenGLContextGroup
from cutienator.QtGui import QOpenGLExtraFunctions, QOpenGLFunctions
from cutienator.QtGui import QSurface, QSurfaceFormat, QWindow

from tests.kept_test import KeptTest

RED = QColor(255, 0, 0)
FRAME, COLOR, FLAT = 0x8D40, 0x8CE0, 0x0DE1

#  A program whose windows share one context, over EGL where that is asked.
SHARING = '''
import sys
from cutienator.QtCore import QCoreApplication, Qt
from cutienator.QtGui import QGuiApplication, QNativeInterface
from cutienator.QtGui import QOffscreenSurface, QOpenGLContext

QCoreApplication.setAttribute(
    Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
app = QGuiApplication(sys.argv[:1])
whole, one, other = (QOpenGLContext.globalShareContext(), QOpenGLContext(),
                     QOpenGLContext())
one.setShareContext(whole)
print(whole.isValid(), one.create(), other.create())
print(QOpenGLContext.areSharing(one, whole),
      QOpenGLContext.areSharing(one, other))
native = one.nativeInterface(QNativeInterface.QEGLContext)
if native is None:
  print('no EGL')
else:
  made = QNativeInterface.QEGLContext.fromNative(
      native.nativeContext(), native.display())
  again = made.nativeInterface(QNativeInterface.QEGLContext)
  print(made.isValid(), again.nativeContext() == native.nativeContext(),
        again.display() == native.display(), bool(native.config()),
        native.nativeContext() != other.nativeInterface(
            QNativeInterface.QEGLContext).nativeContext())
  surface = QOffscreenSurface()
  surface.setFormat(one.format())
  surface.create()
  print(one.makeCurrent(surface))
  one.doneCurrent()
  native.invalidateContext()
  print(one.isValid(), one.makeCurrent(surface))
'''


class TestOpenGLAsked(KeptTest):
  """QOpenGLContext, QOpenGLContextGroup, QOpenGLFunctions,
  QOpenGLExtraFunctions, QSurfaceFormat and the contexts of the system."""

  @classmethod
  def setUpClass(cls) -> None:
    """OpenGL needs an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def context(self, share: Any = None) -> QOpenGLContext:
    """Gives a context that works, current on a surface nobody sees."""
    one, self.surface = QOpenGLContext(), QOffscreenSurface()
    if share is not None:
      one.setShareContext(share)
    if not one.create():
      self.skipTest('there is no OpenGL here')
    self.surface.setFormat(one.format())
    self.surface.create()
    if not one.makeCurrent(self.surface):
      self.skipTest('there is no OpenGL here without a window')
    self.addCleanup(one.doneCurrent)
    return one

  @staticmethod
  def wholes(table: Any, name: int, count: int = 1) -> List[int]:
    """Asks OpenGL for whole numbers."""
    room = array.array('i', [0] * 16)
    table.glGetIntegerv(name, room)
    return [*room][:count]

  def test_what_it_is(self) -> None:
    """A context before it is made, and after it."""
    one, screen = QOpenGLContext(), QGuiApplication.primaryScreen()
    self.assertFalse(one.isValid())
    self.assertIsNone(one.surface())
    one.setScreen(screen)
    self.assertIs(one.screen(), screen)
    self.assertIsNone(one.resolveInterface('QNoSuchContext', 1))
    one = self.context()
    self.assertTrue(one.isValid())
    self.assertIs(one.surface(), self.surface)
    self.assertIs(QOpenGLContext.currentContext(), one)
    table = one.functions()
    self.assertEqual(
        [one.defaultFramebufferObject()], self.wholes(table, 0x8CA6))
    kind = QOpenGLContext.openGLModuleType()
    self.assertIn(kind, [*QOpenGLContext.OpenGLModuleType])
    if not one.isOpenGLES():
      #  A library of OpenGL ES gives no other contexts.
      self.assertEqual(kind, QOpenGLContext.OpenGLModuleType.LibGL)
    names = [bytes(each) for each in one.extensions()]
    self.assertGreater(len(names), 0)
    for name in names[:5]:
      self.assertTrue(one.hasExtension(QByteArray(name)))
    self.assertFalse(one.hasExtension(QByteArray(b'GL_HAY_needle')))
    found = one.getProcAddress('glCreateShader')
    self.assertTrue(found)
    self.assertEqual(
        one.getProcAddress(QByteArray(b'glCreateShader')), found)
    self.assertNotEqual(one.getProcAddress('glCreateProgram'), found)
    one.doneCurrent()
    self.assertIsNone(one.surface())

  def test_shared(self) -> None:
    """Contexts that share are in one group."""
    one = self.context()
    two, alone = self.context(one), self.context()
    self.assertTrue(QOpenGLContext.areSharing(one, two))
    self.assertFalse(QOpenGLContext.areSharing(one, alone))
    self.assertEqual({*one.shareGroup().shares()}, {one, two})
    self.assertIs(
        QOpenGLContextGroup.currentContextGroup(), alone.shareGroup())
    self.assertIsNot(alone.shareGroup(), one.shareGroup())
    self.assertEqual([*alone.shareGroup().shares()], [alone])
    alone.doneCurrent()
    self.assertIsNone(QOpenGLContextGroup.currentContextGroup())

  def test_shown(self) -> None:
    """What was drawn is seen once the buffers change places."""
    window, one = QWindow(), QOpenGLContext()
    window.setSurfaceType(QSurface.SurfaceType.OpenGLSurface)
    window.setFlags(Qt.WindowType.FramelessWindowHint)
    window.setGeometry(100, 100, 60, 40)
    window.show()
    self.addCleanup(window.hide)
    if not one.create():
      self.skipTest('there is no OpenGL here')
    self.until(window.isExposed)
    if not one.makeCurrent(window):
      self.skipTest('there is no OpenGL here for a window')
    self.addCleanup(one.doneCurrent)
    self.assertIs(one.surface(), window)
    table = one.functions()
    table.glClearColor(1.0, 0.0, 0.0, 1.0)
    table.glClear(0x4000)
    self.assertEqual(table.glGetError(), 0)
    one.swapBuffers(window)
    if QGuiApplication.platformName() != 'xcb':
      self.skipTest('a program may not look at the screen there')

    def isRed() -> bool:
      """Looks at one dot."""
      picture = window.screen().grabWindow(window.winId(), 20, 20, 1, 1)
      return picture.toImage().pixelColor(0, 0) == RED

    self.until(isRed)

  def test_can(self) -> None:
    """What the functions say that OpenGL can do here, each by itself and
    all together."""
    one = self.context()
    table, kind = one.functions(), QOpenGLFunctions.OpenGLFeature
    found = table.openGLFeatures()
    self.assertTrue(found & kind.Shaders)
    self.assertTrue(found & kind.Framebuffers)
    for each in kind:
      self.assertIs(bool(found & each), table.hasOpenGLFeature(each))
    self.assertFalse(QOpenGLFunctions.isInitialized(None))
    limit = self.wholes(table, 0x0D33)
    self.assertGreater(limit[0], 63)
    self.assertEqual(self.wholes(QOpenGLFunctions(table), 0x0D33), limit)
    more = one.extraFunctions()
    self.assertEqual(
        self.wholes(QOpenGLExtraFunctions(more), 0x0D33), limit)
    self.assertEqual(self.wholes(copy.copy(more), 0x0D33), limit)

  def test_of_newer_versions(self) -> None:
    """A picture is asked how large it is, and drawn into; places within a
    dot; and where a shape may lie."""
    one = self.context()
    more, room = one.extraFunctions(), array.array('f', [0.0] * 8)
    names = array.array('I', [0, 0, 0])
    if one.format().version() < (3, 2) or one.isOpenGLES():
      self.skipTest('this OpenGL is too old')
    more.glGenTextures(1, names)
    more.glBindTexture(FLAT, names[0])
    more.glTexImage2D(FLAT, 0, 0x8058, 24, 12, 0, 0x1908, 0x1401, None)
    more.glTexParameteri(FLAT, 0x2801, 0x2600)
    more.glGetTexLevelParameterfv(FLAT, 0, 0x1000, room)
    more.glGetTexLevelParameterfv(FLAT, 0, 0x1001, memoryview(room)[1:])
    self.assertEqual([*room][:2], [24.0, 12.0])
    frames, number = array.array('I', [0]), array.array('i', [0])
    more.glGenFramebuffers(1, frames)
    more.glBindFramebuffer(FRAME, frames[0])
    more.glFramebufferTexture(FRAME, COLOR, names[0], 0)
    self.assertEqual(more.glCheckFramebufferStatus(FRAME), 0x8CD5)
    more.glGetFramebufferAttachmentParameteriv(
        FRAME, COLOR, 0x8CD1, number)
    self.assertEqual(number[0], names[0])
    #  A place of four samples for each dot, and where the samples lie.
    more.glGenRenderbuffers(1, frames)
    more.glBindRenderbuffer(0x8D41, frames[0])
    more.glRenderbufferStorageMultisample(0x8D41, 4, 0x8058, 8, 8)
    more.glFramebufferRenderbuffer(FRAME, COLOR, 0x8D41, frames[0])
    self.assertEqual(more.glCheckFramebufferStatus(FRAME), 0x8CD5)
    places = set()
    for at in range(self.wholes(more, 0x80A9)[0]):
      room[0] = room[1] = -1.0
      more.glGetMultisamplefv(0x8E50, at, room)
      self.assertTrue(0.0 <= room[0] <= 1.0 and 0.0 <= room[1] <= 1.0)
      places.add((room[0], room[1]))
    self.assertGreaterEqual(len(places), 4)
    self.assertEqual(more.glGetError(), 0)
    if one.hasExtension(QByteArray(b'GL_ARB_ES3_2_compatibility')):
      box = [-.5, -.25, 0.0, 1.0, .5, .25, .75, 2.0]
      more.glPrimitiveBoundingBox(*box)
      more.glGetFloatv(0x92BE, room)
      self.assertEqual([*room], box)
    if one.hasExtension(QByteArray(b'GL_KHR_blend_equation_advanced')):
      more.glBlendBarrier()
    self.assertEqual(more.glGetError(), 0)
    more.glBindFramebuffer(FRAME, one.defaultFramebufferObject())

  def test_format_of_all(self) -> None:
    """What a program asks for all of its contexts."""
    before = QSurfaceFormat.defaultFormat()
    self.addCleanup(QSurfaceFormat.setDefaultFormat, before)
    shape = QSurfaceFormat()
    shape.setStencilBufferSize(7)
    shape.setSwapInterval(3)
    QSurfaceFormat.setDefaultFormat(shape)
    self.assertTrue(QSurfaceFormat.defaultFormat() == shape)
    self.assertEqual(QOpenGLContext().format().stencilBufferSize(), 7)
    self.assertEqual(QWindow().requestedFormat().swapInterval(), 3)

  def test_beneath(self) -> None:
    """The context of the window system, and one made from it again."""
    one = self.context()
    if QGuiApplication.platformName() != 'xcb':
      self.skipTest('only X11 has these')
    from cutienator.QtGui import QNativeInterface
    kind = QNativeInterface.QGLXContext
    native = one.nativeInterface(kind)
    if native is None:
      self.skipTest('OpenGL comes over EGL here')
    number = native.nativeContext()
    self.assertTrue(number)
    self.assertTrue(one.resolveInterface('QGLXContext', 1))
    made = kind.fromNative(number)
    self.assertIsNot(made, one)
    self.assertTrue(made.isValid())
    self.assertEqual(made.nativeInterface(kind).nativeContext(), number)
    self.assertIsNone(one.nativeInterface(QNativeInterface.QEGLContext))
    #  The same with what X11 knows of its dots: nothing, so Qt asks it.
    again = kind.fromNative(number, None, made)
    self.assertEqual(again.nativeInterface(kind).nativeContext(), number)
    #  Qt hands the other to GLX, and keeps no note of it itself.
    self.assertIsNone(again.shareContext())
    self.assertIsNone(kind.fromNative(None))

  def test_sharing_all(self) -> None:
    """A program may have all of its contexts share with one; over GLX and,
    where X11 has that, over EGL, whose context is made again from its
    numbers and given up."""
    if QGuiApplication.platformName() != 'xcb':
      self.skipTest('it depends on the window system')
    self.context()
    self.assertIsNone(QOpenGLContext.globalShareContext())
    for way in ('xcb_glx', 'xcb_egl'):
      with self.subTest(way=way):
        out = subprocess.run(
            [sys.executable, '-c', SHARING], stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, timeout=100, env=dict(
                os.environ, QT_XCB_GL_INTEGRATION=way,
                PYTHONPATH=os.pathsep.join(sys.path)))
        self.assertEqual(out.returncode, 0, out.stderr.decode())
        lines = out.stdout.decode().splitlines()
        if way == 'xcb_egl' and lines[0] == 'False False False':
          self.skipTest('this X11 has no EGL')
        self.assertEqual(lines[:2], ['True True True', 'True False'])
        self.assertEqual(lines[2:], [
            'True True True True True', 'True', 'False False'] if (
                way == 'xcb_egl') else ['no EGL'])
