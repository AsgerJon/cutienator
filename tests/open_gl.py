"""
OpenGLTest is what the tests of the functions of OpenGL are built on: it
finds the versions of OpenGL there are here, each with a context of its own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import re
import sys
import unittest
from typing import Any, Callable, List, Sequence

from worktoy.work_test import BaseTest

from cutienator import QtGui, QtOpenGL
from cutienator.QtGui import QGuiApplication, QOffscreenSurface
from cutienator.QtGui import QOpenGLContext, QSurfaceFormat

PROFILE = QSurfaceFormat.OpenGLContextProfile
#  The letter an array has for each ending of OpenGL, and the number that
#  stands for 1.0 where whole numbers are taken as parts of one.
KINDS = {'b': ('b', 127), 's': ('h', 32767), 'i': ('i', 2147483647),
         'ub': ('B', 255), 'us': ('H', 65535), 'ui': ('I', 4294967295),
         'f': ('f', 1), 'd': ('d', 1)}


class Version:
  """The functions of one version, on a context of its own."""

  def __init__(self, name: str) -> None:
    """Notes the class; 'open' makes the context."""
    self.name = name
    self.functions = self.context = self.surface = self.helper = None

  def open(self) -> bool:
    """Makes a context that has the version, and says whether there is
    one."""
    major, minor, *kind = [*self.name.split('_')[1:], '2', '1'][:3]
    kind = kind if self.name.endswith('Core') else []
    shape = QSurfaceFormat()
    if kind == ['Core'] or (major, minor) == ('3', '1'):
      shape.setVersion(int(major), int(minor))
      shape.setProfile(PROFILE.CoreProfile)
    else:
      #  Asked for 2.1 a driver gives the newest version that still has all
      #  of the old functions; asked for more, some give one without them.
      shape.setVersion(2, 1)
      shape.setProfile(PROFILE.CompatibilityProfile)
    shape.setDepthBufferSize(24)
    shape.setStencilBufferSize(8)
    self.context = QOpenGLContext()
    self.context.setFormat(shape)
    if not self.context.create():
      return False
    self.surface = QOffscreenSurface()
    self.surface.setFormat(self.context.format())
    self.surface.create()
    if not self.context.makeCurrent(self.surface):
      return False
    if hasattr(QtGui, self.name):
      self.functions = getattr(QtGui, self.name)(self.context)
      #  These two lack what OpenGL ES has not, as most of what only asks: it
      #  is asked by another class, on the same context.
      self.helper = QtOpenGL.QOpenGLFunctions_4_5_Compatibility()
      return self.helper.initializeOpenGLFunctions()
    self.functions = getattr(QtOpenGL, self.name)()
    return self.functions.initializeOpenGLFunctions()

  def close(self) -> None:
    """Lets the context go."""
    if self.context is not None:
      self.context.doneCurrent()

  def has(self, *names: str) -> bool:
    """Says whether the version has functions."""
    return all(hasattr(self.functions, name) for name in names)

  def __getattr__(self, name: str) -> Callable:
    """Gives a function of OpenGL."""
    if self.helper is not None and not hasattr(self.functions, name):
      return getattr(self.helper, name)
    return getattr(self.functions, name)

  def ask(self, kind: str, count: int, name: str, *args: Any) -> List[Any]:
    """Has a function write into memory, and gives what it wrote."""
    room = array.array(kind, [0] * max(count, 16))
    getattr(self, name)(*args, room)
    return [*room][:count]

  def floats(self, pname: int, count: int = 1) -> List[float]:
    """Asks for numbers with a fraction."""
    return self.ask('f', count, 'glGetFloatv', pname)

  def wholes(self, pname: int, count: int = 1) -> List[int]:
    """Asks for whole numbers."""
    return self.ask('i', count, 'glGetIntegerv', pname)


class OpenGLTest(BaseTest):
  """The classes for the versions of OpenGL, on a screen that has it."""

  @classmethod
  def setUpClass(cls) -> None:
    """Looks which versions there are here."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    cls.versions = []
    names = [name for name in QtOpenGL.__all__ if re.match(
        r'QOpenGLFunctions_\d_\d(_Core|_Compatibility)?$', name)]
    #  Those of QtGui have what OpenGL and OpenGL ES both have.
    for name in (*names, 'QOpenGLFunctions', 'QOpenGLExtraFunctions'):
      one = Version(name)
      if one.open():
        cls.versions.append(one)
      one.close()
    if not cls.versions:
      raise unittest.SkipTest('there is no OpenGL here')

  def each(self, *names: str) -> Any:
    """Gives each version that has the functions, its context current and no
    error left behind."""
    for one in self.versions:
      if not one.has(*names):
        continue
      self.assertTrue(one.context.makeCurrent(one.surface))
      with self.subTest(version=one.name):
        while one.glGetError():
          pass
        yield one
        self.assertEqual(one.glGetError(), 0)

  def assertNear(self, given: Sequence[float], wanted: Sequence[float],
                 name: str) -> None:
    """Compares numbers with a fraction."""
    self.assertEqual(len(given), len(wanted), name)
    for one, two in zip(given, wanted):
      self.assertAlmostEqual(one, two, delta=1e-4 + abs(two) * 1e-5,
                             msg='%s: %s and %s' % (name, given, wanted))

  def assertPart(self, given: Sequence[float], values: Sequence[int],
                 name: str) -> None:
    """Compares what whole numbers are as parts of one: of those with a sign
    OpenGL makes one of two things, by the version."""
    kind = next(each for each in ('ub', 'us', 'ui', *KINDS)
                if name.rstrip('v').endswith(each))
    whole = KINDS[kind][1]
    plain = [each / whole for each in values]
    older = [(2 * each + 1) / (2 * whole + 1) for each in values]
    isOlder = kind in ('b', 's', 'i') and abs(given[0] - older[0]) < abs(
        given[0] - plain[0])
    self.assertNear(given, older if isOlder else plain, name)
