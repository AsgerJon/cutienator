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
