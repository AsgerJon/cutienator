"""
TestStubsByHandG23QtOpenGL tests the stubs of QtOpenGL written by hand on
2026-12-06 (group g23-qtopengl): the private 'init' of the backends of
OpenGL 3.3 to 4.5, which Qt's library has no name for and which a ritual
written by hand on Qt's code does: it asks the backend's context for the
address of each function the class declares and keeps them in the
array 'functions' of the backend. They run against the real target
files. Where a check stands on a ritual the target files here do not
have yet (one written by hand on 2026-12-06), it is skipped, saying so:
the four horsemen build them.

Python makes no backend of these classes but by copying one: the C++
constructor that takes a context calls 'init' itself. So the backends
here are cute objects standing at memory Python holds, as 'ctypes'
gives it, of the layout C++ gives the class: the address of the context
and the count 'refs', which take the room of two addresses together,
then the array 'functions'. One more address follows the array in that
memory, and 'init' must leave it as it was.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Tuple

#  The backends, each with the number of functions its class declares
#  and the first and the last of them, as Qt's header names them.
_BACKENDS = (
  ('QOpenGLFunctions_3_3_CoreBackend', 58,
   'VertexAttribP4uiv', 'VertexAttribDivisor'),
  ('QOpenGLFunctions_3_3_DeprecatedBackend', 30,
   'SecondaryColorP3uiv', 'VertexP2ui'),
  ('QOpenGLFunctions_4_0_CoreBackend', 46,
   'GetQueryIndexediv', 'MinSampleShading'),
  ('QOpenGLFunctions_4_1_CoreBackend', 88,
   'GetDoublei_v', 'ReleaseShaderCompiler'),
  ('QOpenGLFunctions_4_2_CoreBackend', 12,
   'TexStorage3D', 'DrawArraysInstancedBaseInstance'),
  ('QOpenGLFunctions_4_3_CoreBackend', 43,
   'TexStorage3DMultisample', 'DebugMessageControl'),
  ('QOpenGLFunctions_4_4_CoreBackend', 9,
   'BindVertexBuffers', 'BufferStorage'),
  ('QOpenGLFunctions_4_5_CoreBackend', 106,
   'TextureBarrier', 'ClipControl'),
  ('QOpenGLFunctions_4_5_DeprecatedBackend', 12,
   'GetnMinmax', 'GetnMapdv'),
)

#  What fills the memory of a backend before 'init': every bit set.
_UNTOUCHED = ctypes.c_size_t(-1).value


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once: a context of
  OpenGL wants one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtGui import QGuiApplication
    found = QGuiApplication(sys.argv[:1])
  return found


class TestStubsByHandG23QtOpenGL(BaseTest):
  """The stubs of QtOpenGL of group g23-qtopengl, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QOpenGLContext wants."""
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet. NotImplementedError
    is a RuntimeError of Python: it is told apart here, first."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _backendAt(self, name: str, count: int) -> Tuple[Any, Any]:
    """A cute backend of the class named, standing at memory Python
    holds, every bit set but those of the context and of 'refs', and
    that memory, as 'ctypes' words of the size of an address."""
    from cutienator import QtOpenGL
    memory = (ctypes.c_size_t * (2 + count + 1))()
    for index in range(len(memory)):
      memory[index] = 0 if index < 2 else _UNTOUCHED
    backendClass = getattr(QtOpenGL, name)
    backend = backendClass._cuteAt(ctypes.addressof(memory))
    self.assertIsInstance(backend, backendClass)
    return backend, memory

  def test_no_context_refused(self) -> None:
    """A backend without a context is refused with RuntimeError, and
    nothing of it is written."""
    for name, count, _, _ in _BACKENDS:
      backend, memory = self._backendAt(name, count)
      with self.assertRaises(RuntimeError) as caught:
        self._orSkip(lambda: backend.init())
      self.assertIn(name, str(caught.exception))
      self.assertIn("'context' is None", str(caught.exception))
      self.assertEqual(list(memory[:2]), [0, 0])
      self.assertEqual(
          list(memory[2:]), [_UNTOUCHED] * (count + 1))

  def test_context_not_created(self) -> None:
    """With a context not created, which has no function, each of the
    functions the class declares is written, as null, and nothing
    beyond them; the context and 'refs' stay as they were."""
    from cutienator.QtGui import QOpenGLContext
    context = QOpenGLContext()
    for name, count, _, _ in _BACKENDS:
      backend, memory = self._backendAt(name, count)
      backend.context = context
      self.assertIs(backend.context, context)
      held = memory[0]
      self.assertNotEqual(held, 0)
      self.assertIsNone(self._orSkip(lambda: backend.init()))
      self.assertEqual(memory[0], held)
      self.assertEqual(memory[1], 0)
      self.assertEqual(list(memory[2:2 + count]), [0] * count)
      self.assertEqual(memory[2 + count], _UNTOUCHED)

  def test_arguments_refused(self) -> None:
    """'init' takes nothing, as in C++."""
    for name, count, _, _ in _BACKENDS:
      backend, memory = self._backendAt(name, count)
      with self.assertRaises(TypeError):
        backend.init(None)
      self.assertEqual(list(memory[:2]), [0, 0])

  def test_context_created(self) -> None:
    """With a context of OpenGL the machine can make, the first and the
    last address written are those the context gives for the names of
    the first and the last function, as Qt's 'init' writes them. Skipped
    where the machine makes no context of OpenGL (Qt's offscreen
    platform of a machine without a display)."""
    from cutienator.QtGui import QOpenGLContext
    context = QOpenGLContext()
    if not context.create():
      self.skipTest('this machine makes no context of OpenGL')
    for name, count, first, last in _BACKENDS:
      backend, memory = self._backendAt(name, count)
      backend.context = context
      self._orSkip(lambda: backend.init())
      self.assertEqual(memory[2] or None,
                       context.getProcAddress('gl%s' % first))
      self.assertEqual(memory[1 + count] or None,
                       context.getProcAddress('gl%s' % last))
      self.assertEqual(memory[2 + count], _UNTOUCHED)
