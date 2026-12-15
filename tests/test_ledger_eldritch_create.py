"""
TestLedgerEldritchCreate tests what was written by hand on 2026-12-15 so
that a program makes a QRhi that draws, by OpenGL: the structs
QRhiInitParams, QRhiGles2InitParams, QRhiNullInitParams, QRhiNativeHandles,
QRhiGles2NativeHandles and QRhiNullNativeHandles of QtGui, 'create', 'probe'
and 'nativeHandles' of QRhi, and 'nativeHandles' of QRhiCommandBuffer and
QRhiRenderPassDescriptor. They run against the real target files. No QRhi
of OpenGL is made here: none of Qt's platforms for a machine without a
display has OpenGL, and where there is a display it is never used. What
draws was tried on 2026-12-15 on an OpenGL that draws by the processor: a
triangle, into a texture and into a window, came back in its colors, and
what 'create' refuses ended the program before it was refused.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import inspect
import json
import os
import re
import subprocess
import sys
import textwrap
import threading
import weakref
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.desc import ReadOnlyError
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The class, the class it is built on, the stem of its ritual file and how
#  many rituals it has.
_CLASSES = (
  ('QRhiInitParams', 'CuteMixin', 'q_rhi_init_params', 3),
  ('QRhiNullInitParams', 'QRhiInitParams', 'q_rhi_null_init_params', 3),
  ('QRhiGles2InitParams', 'QRhiInitParams', 'q_rhi_gles2_init_params', 12),
  ('QRhiNativeHandles', 'CuteMixin', 'q_rhi_native_handles', 3),
  ('QRhiNullNativeHandles', 'QRhiNativeHandles',
   'q_rhi_null_native_handles', 3),
  ('QRhiGles2NativeHandles', 'QRhiNativeHandles',
   'q_rhi_gles2_native_handles', 5),
)

#  The rituals added to ritual files that were there.
_ADDED = (
  ('q_rhi', (
    'ritual_cute_rhi_create', 'ritual_cute_rhi_probe',
    'ritual_cute_rhi_get_native_handles')),
  ('q_rhi_command_buffer', (
    'ritual_cute_rhi_command_buffer_native_handles',)),
  ('q_rhi_render_pass_descriptor', (
    'ritual_cute_rhi_render_pass_native_handles',)),
)

#  What a program of its own runs, where no display is to be found.
_NO_DISPLAY = """
import sys
from cutienator.QtGui import QGuiApplication, QOffscreenSurface, QRhi
from cutienator.QtGui import QRhiGles2InitParams, QSurfaceFormat
app = QGuiApplication(sys.argv[:1])
%s
surface = params.fallbackSurface
print(type(surface).__name__, surface.isValid(), rhi)
print(QRhi.probe(QRhi.Implementation.OpenGLES2, params))
print(type(params.newFallbackSurface(QSurfaceFormat())).__name__)
print(len(QRhi._cuteRhiKept()[0]))
"""


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


def _removePosted() -> None:
  """Has Qt remove what 'deleteLater' was called on."""
  from cutienator.QtCore import QCoreApplication, QEvent
  QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


def _countKept() -> int:
  """How many QRhi are there that 'QRhi.create' keeps something for."""
  from cutienator.QtGui import QRhi
  return len(QRhi._cuteRhiKept()[0])


class TestLedgerEldritchCreate(BaseTest):
  """A program makes a QRhi that draws."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = _app()

  def setUp(self) -> None:
    """Nothing of an earlier test is left."""
    gc.collect()

  def _createParams(self) -> Any:
    """Parameters for OpenGL with a surface that was never made, so that
    no display is asked for one."""
    from cutienator.QtGui import QOffscreenSurface, QRhiGles2InitParams
    params = QRhiGles2InitParams()
    params.fallbackSurface = QOffscreenSurface()
    return params

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_program_makes_all_six(self) -> None:
    """The six classes are in the package of QtGui, a program makes one of
    each, and each is built on the cute class of Qt's base."""
    from cutienator import QtGui
    from cutienator.cute import MetaCute
    for name, base, _, __ in _CLASSES:
      self.assertIn(name, QtGui.__all__)
      cls = getattr(QtGui, name)
      self.assertEqual(cls.__qt_class__, name)
      self.assertFalse(MetaCute.isEldritch(cls), name)
      self.assertEqual(cls.__mro__[1].__name__, base)
      made = cls()
      self.assertIs(type(made), cls)
      for other in (cls(made), copy.copy(made), copy.deepcopy(made)):
        self.assertIs(type(other), cls)
        self.assertNotEqual(
            other.uglySide.getAddress(), made.uglySide.getAddress())

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the six class files name is in the sigil file of the
    class, and every sigil there is named; the rituals added to three more
    ritual files are written, named and have their sigils."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    for name, _, stem, count in _CLASSES:
      with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        sigils = set(json.load(file)['sigils'])
      self.assertEqual(named, sigils, name)
      self.assertEqual(len(named), count, name)
    for stem, added in _ADDED:
      with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
        text = file.read()
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        sigils = json.load(file)['sigils']
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        written = file.read()
      for ritual in added:
        self.assertIn("'%s'" % ritual, text)
        self.assertIn(ritual, sigils)
        self.assertEqual(written.count('%s(' % ritual), 1, ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRhiGles2InitParams  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_members_of_the_parameters(self) -> None:
    """A new one holds the default format and no object; every member
    gives back the very cute object that was set, and None again."""
    from cutienator.QtGui import QOffscreenSurface, QOpenGLContext
    from cutienator.QtGui import QRhiGles2InitParams, QSurfaceFormat, QWindow
    params = QRhiGles2InitParams()
    self.assertIsInstance(params.format, QSurfaceFormat)
    self.assertEqual(
        params.format.depthBufferSize(),
        QSurfaceFormat.defaultFormat().depthBufferSize())
    for name, made in (
        ('fallbackSurface', QOffscreenSurface()),
        ('fallbackSurface', QWindow()),
        ('window', QWindow()), ('shareContext', QOpenGLContext())):
      self.assertIsNone(getattr(params, name))
      setattr(params, name, made)
      self.assertIs(getattr(params, name), made)
      setattr(params, name, None)
      self.assertIsNone(getattr(params, name))

  def test_the_format_is_read_in_place(self) -> None:
    """A change made through 'format' changes the parameters, which take a
    copy of a format that is set."""
    from cutienator.QtGui import QRhiGles2InitParams, QSurfaceFormat
    params = QRhiGles2InitParams()
    params.format.setDepthBufferSize(24)
    self.assertEqual(params.format.depthBufferSize(), 24)
    given = QSurfaceFormat()
    given.setStencilBufferSize(8)
    params.format = given
    given.setStencilBufferSize(1)
    self.assertEqual(params.format.stencilBufferSize(), 8)
    self.assertNotEqual(params.format.depthBufferSize(), 24)
    inside = params.format
    del params
    gc.collect()
    self.assertEqual(inside.stencilBufferSize(), 8)

  def test_the_parameters_hold_what_is_set(self) -> None:
    """The program need not hold the surface: the parameters do, and so
    does a copy of them, until they go."""
    from cutienator.QtGui import QRhiGles2InitParams
    params = self._createParams()
    seen = weakref.ref(params.fallbackSurface)
    other = QRhiGles2InitParams(params)
    self.assertIs(other.fallbackSurface, seen())
    del params
    gc.collect()
    self.assertIsNot(seen(), None)
    other.fallbackSurface = None
    gc.collect()
    self.assertIsNone(seen())

  def test_the_parameters_refuse_anything_else(self) -> None:
    """Anything but what a member holds raises TypeException and changes
    nothing; the base class has no members to copy."""
    from cutienator.QtGui import QRhiGles2InitParams, QRhiInitParams
    from cutienator.QtGui import QSurfaceFormat
    params = self._createParams()
    surface = params.fallbackSurface
    for name, wrong in (
        ('format', None), ('format', surface), ('fallbackSurface', 3),
        ('fallbackSurface', QSurfaceFormat()), ('window', surface),
        ('shareContext', surface)):
      with self.assertRaises(TypeException, msg=name):
        setattr(params, name, wrong)
    self.assertIs(params.fallbackSurface, surface)
    self.assertIsNone(params.window)
    self.assertIsNone(params.shareContext)
    with self.assertRaises(TypeError):
      QRhiGles2InitParams(QRhiInitParams())

  def test_with_no_opengl_there_is_no_qrhi(self) -> None:
    """The example in the docstring, in a program that finds no display: Qt
    makes the surface, and no QRhi, and nothing is kept for one."""
    from cutienator.QtGui import QRhiGles2InitParams
    doc = inspect.cleandoc(QRhiGles2InitParams.__doc__)
    block, = [one for one in doc.split('What exists')[0].split('\n\n')
              if one.startswith('  ')]
    here = os.path.dirname(os.path.abspath(__file__))
    env = {key: value for key, value in os.environ.items()
           if key not in ('DISPLAY', 'WAYLAND_DISPLAY')}
    env['QT_QPA_PLATFORM'] = 'offscreen'
    env['PYTHONPATH'] = os.pathsep.join(
        (os.path.join(here, '..', 'src'), env.get('PYTHONPATH', '')))
    done = subprocess.run(
        [sys.executable, '-B', '-c', _NO_DISPLAY % textwrap.dedent(block)],
        env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=120)
    self.assertEqual(done.returncode, 0, done.stderr.decode())
    self.assertEqual(done.stdout.decode().split('\n')[:4], [
      'QOffscreenSurface True None', 'False', 'QOffscreenSurface', '0'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRhi.create and QRhi.probe # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_create_wants_the_parameters_of_its_backend(self) -> None:
    """'create' and 'probe' refuse None and the parameters of another
    backend, 'create' the handles of another, before Qt reads them."""
    from cutienator.QtGui import QRhi, QRhiGles2InitParams, QRhiInitParams
    from cutienator.QtGui import QRhiGles2NativeHandles, QRhiNativeHandles
    from cutienator.QtGui import QRhiNullInitParams, QRhiNullNativeHandles
    gl, null = QRhi.Implementation.OpenGLES2, QRhi.Implementation.Null
    none, before = QRhi.Flag.NULL, _countKept()
    for impl, params in (
        (gl, None), (gl, QRhiInitParams()), (gl, QRhiNullInitParams()),
        (null, QRhiInitParams()), (null, QRhiGles2InitParams())):
      for function in (QRhi.create, QRhi.probe):
        with self.assertRaises(TypeException) as caught:
          function(impl, params)
        self.assertIn("'params'", str(caught.exception))
    for impl, params, handles in (
        (gl, self._createParams(), QRhiNativeHandles()),
        (gl, self._createParams(), QRhiNullNativeHandles()),
        (null, None, QRhiGles2NativeHandles())):
      with self.assertRaises(TypeException) as caught:
        QRhi.create(impl, params, none, handles)
      self.assertIn("'importDevice'", str(caught.exception))
    self.assertEqual(_countKept(), before)

  def test_create_wants_a_surface_that_is_there(self) -> None:
    """With no 'fallbackSurface' Qt would end the program: ValueError. With
    one that Qt has removed too: RuntimeError."""
    from cutienator.QtGui import QRhi, QRhiGles2InitParams
    gl, before = QRhi.Implementation.OpenGLES2, _countKept()
    for function in (QRhi.create, QRhi.probe):
      with self.assertRaises(ValueError) as caught:
        function(gl, QRhiGles2InitParams())
      self.assertIn('newFallbackSurface', str(caught.exception))
    params = self._createParams()
    params.fallbackSurface.deleteLater()
    _removePosted()
    for function in (QRhi.create, QRhi.probe):
      with self.assertRaises(RuntimeError):
        function(gl, params)
    self.assertEqual(_countKept(), before)

  def test_the_backends_that_are_not_there_yet(self) -> None:
    """Vulkan, Metal and Direct 3D raise NotImplementedError, which names
    the backend."""
    from cutienator.QtGui import QRhi
    for name in ('Vulkan', 'Metal', 'D3D11', 'D3D12'):
      impl = getattr(QRhi.Implementation, name)
      for function in (QRhi.create, QRhi.probe):
        with self.assertRaises(NotImplementedError) as caught:
          function(impl, None)
        self.assertIn("'%s'" % name, str(caught.exception))

  def test_the_null_backend_takes_its_structs(self) -> None:
    """The Null backend takes None or its own parameters, flags, and None
    or its own handles."""
    from cutienator.QtGui import QRhi, QRhiNullInitParams
    from cutienator.QtGui import QRhiNullNativeHandles
    null, flag = QRhi.Implementation.Null, QRhi.Flag.EnableDebugMarkers
    for given in (
        (None,), (QRhiNullInitParams(),), (None, flag),
        (QRhiNullInitParams(), flag), (None, flag, None),
        (None, flag, QRhiNullNativeHandles()),
        (QRhiNullInitParams(), flag, None),
        (QRhiNullInitParams(), flag, QRhiNullNativeHandles())):
      rhi = QRhi.create(null, *given)
      self.assertIsInstance(rhi, QRhi)
      self.assertIs(rhi.backend(), null)
    self.assertIs(QRhi.probe(null, None), True)
    self.assertIs(QRhi.probe(null, QRhiNullInitParams()), True)

  def test_a_qrhi_goes_on_any_thread(self) -> None:
    """Python lets go of a QRhi on whatever thread: one of the Null backend
    is gone at once, and nothing is kept for it."""
    from cutienator.QtGui import QRhi
    before, gone = _countKept(), []
    held = [QRhi.create(QRhi.Implementation.Null, None)]
    held[0].addCleanupCallback(lambda rhi: gone.append(rhi.backendName()))
    self.assertEqual(_countKept(), before + 1)
    thread = threading.Thread(target=held.clear)
    thread.start()
    thread.join()
    gc.collect()
    self.assertEqual(gone, ['Null'])
    self.assertEqual(_countKept(), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The handles  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_handles_of_the_null_backend(self) -> None:
    """'nativeHandles' of a QRhi of the Null backend gives a
    QRhiNullNativeHandles, which keeps the QRhi alive, and a copy of it
    does not."""
    from cutienator.QtGui import QRhi, QRhiNullNativeHandles
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    handles = rhi.nativeHandles()
    self.assertIs(type(handles), QRhiNullNativeHandles)
    seen = weakref.ref(rhi)
    del rhi
    gc.collect()
    self.assertIsNot(seen(), None)
    other = QRhiNullNativeHandles(handles)
    del handles
    gc.collect()
    self.assertIsNone(seen())
    self.assertIsNotNone(other.uglySide.getAddress())

  def test_the_context_of_the_handles(self) -> None:
    """A program names its OpenGL context in handles of its own, which hold
    it, as a copy does; anything else is refused."""
    from cutienator.QtGui import QOpenGLContext, QRhiGles2NativeHandles
    handles = QRhiGles2NativeHandles()
    self.assertIsNone(handles.context)
    handles.context = QOpenGLContext()
    seen = weakref.ref(handles.context)
    self.assertIsInstance(seen(), QOpenGLContext)
    with self.assertRaises(TypeException):
      handles.context = 3
    self.assertIs(handles.context, seen())
    other = QRhiGles2NativeHandles(handles)
    self.assertIs(other.context, seen())
    handles.context = None
    gc.collect()
    self.assertIsNone(handles.context)
    self.assertIs(other.context, seen())
    del other
    gc.collect()
    self.assertIsNone(seen())

  def test_handles_inside_a_qrhi_are_for_reading(self) -> None:
    """The handles a QRhi gives are inside it: the context is read there,
    its cute object keeps that of the QRhi alive where the QRhi made it,
    and it cannot be set. Shown on handles put inside a QRhi of the Null
    backend by hand, as no OpenGL is here."""
    from cutienator.QtGui import QOpenGLContext, QRhi
    from cutienator.QtGui import QRhiGles2NativeHandles
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    self.assertTrue(rhi.__own_context__)
    own = QRhiGles2NativeHandles()
    own.context = QOpenGLContext()
    inside = QRhiGles2NativeHandles._cuteInside(
        own.uglySide.getAddress(), rhi)
    self.assertIs(inside.context, own.context)
    self.assertIs(inside.context.__kept_rhi__, rhi)
    for value in (None, QOpenGLContext()):
      with self.assertRaises(ReadOnlyError):
        inside.context = value
    self.assertIs(inside.context, own.context)

  def test_a_frame_has_no_handles_of_its_own(self) -> None:
    """'nativeHandles' of a command buffer and of a render pass descriptor
    are None where the graphics API has none, as with the Null backend."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhi, QRhiColorAttachment, QRhiTexture
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    texture = rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(4, 4), 1,
        QRhiTexture.Flag.RenderTarget)
    self.assertTrue(texture.create())
    target = rhi.newTextureRenderTarget(
        QRhiTextureRenderTargetDescription(QRhiColorAttachment(texture)))
    descriptor = target.newCompatibleRenderPassDescriptor()
    self.assertIsNone(descriptor.nativeHandles())
    answer, cb = rhi.beginOffscreenFrame()
    self.assertIs(answer, QRhi.FrameOpResult.FrameOpSuccess)
    self.assertIsNone(cb.nativeHandles())
    rhi.endOffscreenFrame()
    for one in (descriptor, target, texture):
      one.deleteLater()
