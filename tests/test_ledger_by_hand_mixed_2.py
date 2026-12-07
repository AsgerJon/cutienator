"""
TestLedgerByHandMixed2 tests the items of the ledger of group "mixed-2"
written by hand on 2026-12-07: 'QOpenGLVersionFunctionsStorage.backend'
and 'QAbstractOpenGLFunctionsPrivate.functionsBackend', each on a hand
ritual with Qt's code of the function, and of the 'init()' of each of the
27 backends, copied from Qt's source. The context is a real QOpenGLContext
Qt has not created, which gives no address for any function of OpenGL.
They run against the real target files. Where a check stands on a ritual
the target files here do not have yet (one written by hand on 2026-12-07),
it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once: a QOpenGLContext
  wants one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtGui import QGuiApplication
    found = QGuiApplication(sys.argv[:1])
  return found


def _versions() -> List[Any]:
  """Gives the members of QOpenGLVersionFunctionsBackend.Version that
  have a backend: all but 'OpenGLVersionBackendCount'."""
  from cutienator.QtOpenGL import QOpenGLVersionFunctionsBackend
  version = QOpenGLVersionFunctionsBackend.Version
  return [v for v in version if v is not version.OpenGLVersionBackendCount]


class TestLedgerByHandMixed2(BaseTest):
  """The items of group mixed-2, written by hand."""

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

  def _checkBackend(self, backend: Any, version: Any, context: Any) -> None:
    """The backend is of the cute class of its version, stands for a
    backend of that version with the context, and is held once."""
    from cutienator.QtOpenGL import QOpenGLVersionFunctionsBackend
    name = 'QOpenGLFunctions_%sBackend' % version.name[len('OpenGL_'):]
    self.assertEqual(type(backend).__name__, name)
    self.assertIsInstance(backend, QOpenGLVersionFunctionsBackend)
    self.assertIs(type(backend).versionStatus(), version)
    self.assertIs(backend.context, context)
    #  The QAtomicInt 'refs' (the storage's one reference), read as the
    #  int it holds: the cute QAtomicInt has no function yet.
    refs = backend.refs
    self.assertEqual(ctypes.c_int.from_address(refs._addressOf(refs)).value,
                     1)

  def test_storage_backend_each_version(self) -> None:
    """Each version gives its backend, made at the first ask and the same
    one after, held by the storage."""
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtOpenGL import QOpenGLVersionFunctionsStorage
    context = QOpenGLContext()
    storage = QOpenGLVersionFunctionsStorage()
    self.assertIsNone(storage.backends)
    for version in _versions():
      backend = self._orSkip(lambda: storage.backend(context, version))
      self._checkBackend(backend, version, context)
      again = storage.backend(context, version)
      self.assertEqual(again._addressOf(again), backend._addressOf(backend))
    self.assertIsNotNone(storage.backends)

  def test_storage_backend_holds_the_storage(self) -> None:
    """The cute backend holds the storage, which removes the C++ backend
    with itself: the backend is still there when the program lets go of
    the storage."""
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtOpenGL import (QOpenGLVersionFunctionsBackend,
                                     QOpenGLVersionFunctionsStorage)
    version = QOpenGLVersionFunctionsBackend.Version.OpenGL_3_3_Core
    context = QOpenGLContext()
    storage = QOpenGLVersionFunctionsStorage()
    backend = self._orSkip(lambda: storage.backend(context, version))
    del storage
    gc.collect()
    self._checkBackend(backend, version, context)

  def test_functions_backend_each_version(self) -> None:
    """Each version gives the backend the context keeps, made at the
    first ask and the same one after; another context keeps others."""
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtOpenGL import QAbstractOpenGLFunctionsPrivate
    context, other = QOpenGLContext(), QOpenGLContext()
    for version in _versions():
      backend = self._orSkip(
          lambda: QAbstractOpenGLFunctionsPrivate.functionsBackend(
              context, version))
      self._checkBackend(backend, version, context)
      again = QAbstractOpenGLFunctionsPrivate.functionsBackend(
          context, version)
      self.assertEqual(again._addressOf(again), backend._addressOf(backend))
      apart = QAbstractOpenGLFunctionsPrivate.functionsBackend(
          other, version)
      self._checkBackend(apart, version, other)
      self.assertNotEqual(
          apart._addressOf(apart), backend._addressOf(backend))

  def test_functions_backend_is_not_a_storage_one(self) -> None:
    """The context's backend is not the one a storage of Python makes for
    the same context."""
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtOpenGL import (QAbstractOpenGLFunctionsPrivate,
                                     QOpenGLVersionFunctionsBackend,
                                     QOpenGLVersionFunctionsStorage)
    version = QOpenGLVersionFunctionsBackend.Version.OpenGL_2_0_Core
    context = QOpenGLContext()
    kept = self._orSkip(
        lambda: QAbstractOpenGLFunctionsPrivate.functionsBackend(
            context, version))
    storage = QOpenGLVersionFunctionsStorage()
    made = self._orSkip(lambda: storage.backend(context, version))
    self.assertNotEqual(kept._addressOf(kept), made._addressOf(made))

  def test_functions_backend_goes_with_the_context(self) -> None:
    """Qt removes the context's backends with the context, through the
    copied destructor of its version data; a new context gets new ones."""
    from cutienator.QtCore import QCoreApplication, QEvent
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtOpenGL import (QAbstractOpenGLFunctionsPrivate,
                                     QOpenGLVersionFunctionsBackend)
    version = QOpenGLVersionFunctionsBackend.Version.OpenGL_4_5_Core
    context = QOpenGLContext()
    backend = self._orSkip(
        lambda: QAbstractOpenGLFunctionsPrivate.functionsBackend(
            context, version))
    del backend
    gc.collect()
    context.deleteLater()
    del context
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    fresh = QOpenGLContext()
    backend = QAbstractOpenGLFunctionsPrivate.functionsBackend(
        fresh, version)
    self._checkBackend(backend, version, fresh)

  def test_storage_with_backends_is_not_copied(self) -> None:
    """A storage holding backends is not copied, which would share Qt's
    array of them; one holding none is."""
    import copy
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtOpenGL import (QOpenGLVersionFunctionsBackend,
                                     QOpenGLVersionFunctionsStorage)
    version = QOpenGLVersionFunctionsBackend.Version.OpenGL_1_0_Core
    context = QOpenGLContext()
    storage = QOpenGLVersionFunctionsStorage()
    empty = copy.copy(storage)
    self.assertIsNone(empty.backends)
    backend = self._orSkip(lambda: storage.backend(context, version))
    self._checkBackend(backend, version, context)
    with self.assertRaises(ValueError):
      copy.copy(storage)
    with self.assertRaises(ValueError):
      copy.deepcopy(storage)
    with self.assertRaises(ValueError):
      QOpenGLVersionFunctionsStorage(storage)
    #  A copy noted before, made at its first use after the backend.
    later = QOpenGLVersionFunctionsStorage(QOpenGLVersionFunctionsStorage())
    self.assertIsNone(later.backends)

  def test_functions_backend_lets_the_context_go(self) -> None:
    """The context a program made goes once neither it nor its backend
    is held: functionsBackend does not take it from Python."""
    import weakref
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtOpenGL import (QAbstractOpenGLFunctionsPrivate,
                                     QOpenGLVersionFunctionsBackend)
    version = QOpenGLVersionFunctionsBackend.Version.OpenGL_2_1_Core
    context = QOpenGLContext()
    backend = self._orSkip(
        lambda: QAbstractOpenGLFunctionsPrivate.functionsBackend(
            context, version))
    self._checkBackend(backend, version, context)
    self.assertFalse(context.uglySide.isKept())
    held = weakref.ref(context)
    del context
    gc.collect()
    self.assertIsNotNone(held())
    del backend
    gc.collect()
    self.assertIsNone(held())

  def test_backend_refusals(self) -> None:
    """No context, a version that is no member, and the count of the
    versions are refused before C++, by both."""
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtOpenGL import (QAbstractOpenGLFunctionsPrivate,
                                     QOpenGLVersionFunctionsBackend,
                                     QOpenGLVersionFunctionsStorage)
    version = QOpenGLVersionFunctionsBackend.Version
    context = QOpenGLContext()
    storage = QOpenGLVersionFunctionsStorage()
    calls = (storage.backend,
             QAbstractOpenGLFunctionsPrivate.functionsBackend)
    for call in calls:
      with self.assertRaises(TypeException):
        call(None, version.OpenGL_1_0_Core)
      with self.assertRaises(TypeException):
        call(storage, version.OpenGL_1_0_Core)
      with self.assertRaises(TypeException):
        call(context, 0)
      with self.assertRaises(TypeException):
        call(context, 'OpenGL_1_0_Core')
      with self.assertRaises(TypeException):
        call(context, True)
      with self.assertRaises(TypeException):
        call(context, 1.0)
      with self.assertRaises(ValueError):
        call(context, version.OpenGLVersionBackendCount)
    self.assertIsNone(storage.backends)
