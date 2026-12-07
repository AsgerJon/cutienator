"""
TestStubsByHandG22QtOpenGL tests the stubs of QtOpenGL written by hand on
2026-12-06 (group g22-qtopengl): 'init' of the backends of OpenGL 1.3 to
3.2, core and deprecated, each on a hand ritual copying Qt's lines, which
asks the context of the backend for the address of each function of OpenGL
the backend holds. A backend is a C++ object Qt makes inside its own code
only; the tests lay one out in memory of Python as C++ lays it out (the
context, the count of references, the array 'functions'), with a real
QOpenGLContext Qt has not created, which gives no address for any
function, and a guard after the array that 'init' must leave alone. They
run against the real target files. Where a check stands on a ritual the
target files here do not have yet (one written by hand on 2026-12-06), it
is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import inspect
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Tuple

#  The backends of the group, each with the count of functions of OpenGL
#  its array 'functions' holds: the entries of its list in Qt's header
#  (QT_OPENGL_1_3_FUNCTIONS, ...), counted there.
COUNTS = {
    'QOpenGLFunctions_1_3_CoreBackend': 9,
    'QOpenGLFunctions_1_3_DeprecatedBackend': 37,
    'QOpenGLFunctions_1_4_CoreBackend': 7,
    'QOpenGLFunctions_1_4_DeprecatedBackend': 38,
    'QOpenGLFunctions_1_5_CoreBackend': 19,
    'QOpenGLFunctions_2_0_CoreBackend': 93,
    'QOpenGLFunctions_2_0_DeprecatedBackend': 36,
    'QOpenGLFunctions_2_1_CoreBackend': 6,
    'QOpenGLFunctions_3_0_CoreBackend': 84,
    'QOpenGLFunctions_3_0_DeprecatedBackend': 20,
    'QOpenGLFunctions_3_1_CoreBackend': 12,
    'QOpenGLFunctions_3_2_CoreBackend': 19,
}  # type: Dict[str, int]

#  What the array holds before 'init', and the guard after it.
JUNK = 0x5A5A5A5A
GUARD = 0xC0FFEE


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once: a QOpenGLContext
  wants one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtGui import QGuiApplication
    found = QGuiApplication(sys.argv[:1])
  return found


def _layout(count: int) -> type:
  """Gives a ctypes structure laid out as C++ lays out a backend whose
  array holds 'count' functions, with a guard after the array."""

  class Backend(ctypes.Structure):
    """The base 'QOpenGLVersionFunctionsBackend' (the context and the
    QAtomicInt 'refs'), then the union of the array and its struct."""
    _fields_ = [
        ('context', ctypes.c_void_p),
        ('refs', ctypes.c_int),
        ('functions', ctypes.c_void_p * count),
        ('guard', ctypes.c_void_p),
    ]

  return Backend


class TestStubsByHandG22QtOpenGL(BaseTest):
  """The stubs of QtOpenGL of group g22-qtopengl, written by hand."""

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
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _backend(self, name: str, context: int) -> Tuple[Any, Any]:
    """Gives memory laid out as a backend of the class 'name', with its
    array full of junk, the context at 'context' (0 for none), and the
    cute backend standing at it."""
    from cutienator import QtOpenGL
    memory = _layout(COUNTS[name])()
    memory.context = context or None
    memory.refs = 1
    for i in range(COUNTS[name]):
      memory.functions[i] = JUNK
    memory.guard = GUARD
    cls = getattr(QtOpenGL, name)
    return memory, cls._cuteAt(ctypes.addressof(memory))

  def test_init_is_a_method(self) -> None:
    """Each 'init' is a function of the backend, taking nothing more,
    and no stub."""
    from cutienator import QtOpenGL
    for name in COUNTS:
      cls = getattr(QtOpenGL, name)
      parameters = inspect.signature(cls.init).parameters
      self.assertEqual([*parameters], ['self'], name)
      self.assertNotIn('has no cute function', cls.init.__doc__, name)
      with self.assertRaises(TypeError):
        cls.init()

  def test_init_asks_the_context(self) -> None:
    """Each 'init' fills the whole array from the context, here with the
    nothing a context Qt has not created gives, and nothing after it."""
    from cutienator.QtGui import QOpenGLContext
    context = QOpenGLContext()
    address = context._addressOf(context)
    for name, count in COUNTS.items():
      memory, backend = self._backend(name, address)
      self.assertIs(backend.context, context)
      self._orSkip(backend.init)
      self.assertEqual(
          [memory.functions[i] for i in range(count)], [None] * count,
          name)
      self.assertEqual(memory.guard, GUARD, name)
      self.assertEqual(memory.context, address, name)
      self.assertEqual(memory.refs, 1, name)
      del backend

  def test_init_without_context(self) -> None:
    """A backend with no context is refused with RuntimeError, and its
    array stays as it was: Qt would read through a null address."""
    for name, count in COUNTS.items():
      memory, backend = self._backend(name, 0)
      self.assertIsNone(backend.context)
      with self.assertRaises(RuntimeError):
        self._orSkip(backend.init)
      self.assertEqual(
          [memory.functions[i] for i in range(count)], [JUNK] * count,
          name)
      self.assertEqual(memory.guard, GUARD, name)
      del backend
