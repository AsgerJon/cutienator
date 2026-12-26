"""
TestWindowAsked tells a window of Qt3D of its events by hand, as Qt tells
one it made, and looks what the window makes of each. By hand: Charon draws
nothing.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QEvent, QSize
from cutienator.QtGui import QGuiApplication, QOpenGLContext
from cutienator.QtGui import QResizeEvent, QShowEvent

from tests.charon_test import CharonTest
from tests.heard_test import HeardTest

for part in ('Qt3DCore', 'Qt3DRender', 'Qt3DExtras'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.Qt3DCore import QEntity
from cutienator.Qt3DExtras import Qt3DWindow


class TestWindowAsked(HeardTest, CharonTest):
  """Qt3DWindow."""

  @classmethod
  def setUpClass(cls) -> None:
    """A window needs an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def window(self) -> Qt3DWindow:
    """Gives a window that passes for one of Qt, with nothing in it. What
    it writes into the environment of the program is put back."""
    self.putBackLater('QSG_RHI_BACKEND', 'QT3D_RENDERER')
    one = Qt3DWindow()
    self.takeForQts(one)
    self.addCleanup(one.hide)
    return one

  def test_resized(self) -> None:
    """What the camera sees is as wide for its height as the window is, and
    not as the event says."""
    one = self.window()
    camera = one.camera()
    for size in (QSize(300, 100), QSize(100, 200)):
      with self.subTest(size=size.width()):
        one.resize(size)
        camera.setAspectRatio(7.)
        one.resizeEvent(QResizeEvent(QSize(50, 50), size))
        self.assertEqual(camera.aspectRatio(),
                         size.width() / float(size.height()))

  def test_shown(self) -> None:
    """The first time it is told that it is shown it gives its settings to
    the scene, once."""
    if not QOpenGLContext().create():
      self.skipTest('Qt3D has no OpenGL here to draw a scene with')
    one, scene = self.window(), QEntity()
    one.setRootEntity(scene)
    root = scene.parentNode()
    self.assertIsInstance(root, QEntity)
    settings = one.renderSettings()
    self.assertEqual([*root.components()], [])
    one.showEvent(QShowEvent())
    found = [*root.components()]
    self.assertEqual(len(found), 2)
    self.assertIn(settings, found)
    one.showEvent(QShowEvent())
    self.assertEqual([*root.components()], found)

  def test_events(self) -> None:
    """Of the events it says which it has taken, and one to resize comes
    to where it belongs."""
    one = self.window()
    one.resize(QSize(300, 100))
    one.camera().setAspectRatio(7.)
    self.assertIs(
        one.event(QResizeEvent(QSize(300, 100), QSize(9, 9))), True)
    self.assertEqual(one.camera().aspectRatio(), 3.)
    #  It looks at one to draw anew, and leaves it to whoever asked. One of
    #  a program every object of Qt takes.
    self.assertIs(one.event(QEvent(QEvent.Type.UpdateRequest)), False)
    self.assertIs(one.event(QEvent(QEvent.Type.User)), True)
