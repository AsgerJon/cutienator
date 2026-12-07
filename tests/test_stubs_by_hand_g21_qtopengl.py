"""
TestStubsByHandG21QtOpenGL tests the functions of QtOpenGL written by hand
on 2026-12-06 in place of their stubs: the pairs QOpenGLTexture and
QOpenGLVersionProfile give, as tuples; the lists of 64-bit numbers
QOpenGLTimeMonitor gives; and 'init' of six backends of
QOpenGLVersionFunctions, which Qt's library has no name for. They run
against the real target files. Where a check stands on a ritual the target
files here do not have yet (one written by hand on 2026-12-06), it is
skipped, saying so: the four horsemen build them.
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
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestStubsByHandG21QtOpenGL(BaseTest):
  """The stubs of QtOpenGL written by hand on 2026-12-06."""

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

  def test_texture_pairs_as_qt_starts_them(self) -> None:
    """A new texture: the pairs Qt starts with, needing no context."""
    from cutienator.QtOpenGL import QOpenGLTexture
    texture = QOpenGLTexture(QOpenGLTexture.Target.Target2D)
    mipRange = self._orSkip(texture.mipLevelRange)
    self.assertEqual(mipRange, (0, 1000))
    self.assertIsInstance(mipRange, tuple)
    self.assertEqual(
        mipRange, (texture.mipBaseLevel(), texture.mipMaxLevel()))
    filters = self._orSkip(texture.minMagFilters)
    self.assertEqual(filters, (QOpenGLTexture.Filter.Nearest,
                               QOpenGLTexture.Filter.Nearest))
    detail = self._orSkip(texture.levelOfDetailRange)
    self.assertEqual(detail, (-1000.0, 1000.0))
    self.assertEqual(detail, (texture.minimumLevelOfDetail(),
                              texture.maximumLevelOfDetail()))

  def test_texture_pairs_in_order(self) -> None:
    """Each member where Qt keeps it, set through the inside of the
    texture: Qt's setters ask OpenGL, which these tests have not."""
    from cutienator.QtOpenGL import QOpenGLTexture
    texture = QOpenGLTexture(QOpenGLTexture.Target.Target2D)
    inside = texture.d_func()
    inside.baseLevel = 3
    inside.maxLevel = 9
    self.assertEqual(self._orSkip(texture.mipLevelRange), (3, 9))
    inside.baseLevel = -2 ** 31
    inside.maxLevel = 2 ** 31 - 1
    self.assertEqual(texture.mipLevelRange(), (-2 ** 31, 2 ** 31 - 1))
    inside.minFilter = QOpenGLTexture.Filter.LinearMipMapNearest
    inside.magFilter = QOpenGLTexture.Filter.Linear
    self.assertEqual(texture.minMagFilters(), (
        QOpenGLTexture.Filter.LinearMipMapNearest,
        QOpenGLTexture.Filter.Linear,
    ))
    inside.minLevelOfDetail = -2.5
    inside.maxLevelOfDetail = 0.25
    self.assertEqual(texture.levelOfDetailRange(), (-2.5, 0.25))
    inside.minLevelOfDetail = 0.1
    low, high = texture.levelOfDetailRange()
    self.assertEqual(low, ctypes.c_float(0.1).value)

  def test_version_profile_version(self) -> None:
    """The version as a tuple, from a new profile, a set one and one made
    of a QSurfaceFormat."""
    from cutienator.QtGui import QSurfaceFormat
    from cutienator.QtOpenGL import QOpenGLVersionProfile
    profile = QOpenGLVersionProfile()
    self.assertEqual(self._orSkip(profile.version), (0, 0))
    profile.setVersion(4, 5)
    self.assertEqual(profile.version(), (4, 5))
    profile.setVersion(-2 ** 31, 2 ** 31 - 1)
    self.assertEqual(profile.version(), (-2 ** 31, 2 ** 31 - 1))
    surfaceFormat = QSurfaceFormat()
    surfaceFormat.setVersion(3, 2)
    self.assertEqual(QOpenGLVersionProfile(surfaceFormat).version(), (3, 2))

  def test_time_monitor_not_created(self) -> None:
    """Not created, both refuse before C++, where Qt would read timers
    'create' makes."""
    from cutienator.QtOpenGL import QOpenGLTimeMonitor
    monitor = QOpenGLTimeMonitor()
    self.assertFalse(monitor.isCreated())
    with self.assertRaises(RuntimeError):
      monitor.waitForSamples()
    with self.assertRaises(RuntimeError):
      monitor.waitForIntervals()

  def test_backend_init(self) -> None:
    """Each backend's 'init' writes one address for each of its
    functions, asked of its context, and nothing past them; with no
    context it raises. The backend stands in memory of Python, laid out
    as on Linux (the context, the count of references, then the array),
    since these tests have no OpenGL: a context not created gives a null
    address for every name, as Qt's 'getProcAddress' does."""
    if sys.platform != 'linux' or ctypes.sizeof(ctypes.c_void_p) != 8:
      self.skipTest('the layout of the backend is that of 64-bit Linux')
    from cutienator.QtGui import QOpenGLContext
    from cutienator import QtOpenGL
    counts = {
        'QOpenGLFunctions_1_0_CoreBackend': 48,
        'QOpenGLFunctions_1_0_DeprecatedBackend': 258,
        'QOpenGLFunctions_1_1_CoreBackend': 16,
        'QOpenGLFunctions_1_1_DeprecatedBackend': 17,
        'QOpenGLFunctions_1_2_CoreBackend': 6,
        'QOpenGLFunctions_1_2_DeprecatedBackend': 32,
    }
    context = QOpenGLContext()
    marker = 0x5A5A5A5A5A5A5A5A
    #  Each memory lives to the end, so that no address comes twice.
    kept = []
    for name, count in counts.items():
      cls = getattr(QtOpenGL, name)
      memory = (ctypes.c_uint64 * (2 + count + 1))()
      kept.append(memory)
      for i in range(2, 2 + count + 1):
        memory[i] = marker
      backend = cls._cuteAt(ctypes.addressof(memory))
      with self.assertRaises(RuntimeError):
        self._orSkip(backend.init)
      self.assertEqual(memory[2], marker)
      backend.context = context
      self.assertNotEqual(memory[0], 0)
      backend.init()
      self.assertEqual(list(memory[2:2 + count]), [0] * count, name)
      self.assertEqual(memory[2 + count], marker, name)
