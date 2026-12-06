"""
TestFunctionTemplatesRestGuiQml tests templates of Qt written by hand on
2026-12-06 in QtGui and QtQuick: 'nativeInterface' of QWindow, QScreen,
QOpenGLContext, QOffscreenSurface and QSGTexture, whose type is an
argument, as 'nativeInterface<QNativeInterface::QWaylandScreen>()' is
'nativeInterface(QNativeInterface.QWaylandScreen)'; and
QPlatformIntegration's 'call', whose function comes after the arguments
for it. They run against the real target files, on the platform the
tests run on: a window, a screen and a context have a native interface
only of the platform that made them, and none on 'offscreen', where None
comes back; a texture has its own on every platform. What Python refuses
before C++ is checked everywhere. Where a check stands on a ritual the
target file of the machine does not have, as one written by hand on
2026-12-06 before the four horsemen built it, or one of another system,
it is skipped, saying so. What stays a stub is checked to say so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Tuple


def _app() -> Any:
  """Gives the application of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtGui import QGuiApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestFunctionTemplatesRestGuiQml(BaseTest):
  """The native interfaces, and the functions of them Qt calls on the
  platform integration."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a window and a screen want."""
    cls.app = _app()

  def setUp(self) -> None:
    """A window wants an application of QtGui: one made before these
    tests by tests of QtCore alone is none."""
    from cutienator.QtGui import QGuiApplication
    if not isinstance(self.app, QGuiApplication):
      self.skipTest('needs a QGuiApplication, and a QCoreApplication was '
                    'made before these tests')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target file of this machine does not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('the target file here has no ritual for it (the four '
                    'horsemen build it): %s' % str(missing)[:120])

  @staticmethod
  def _orElsewhere(call: Callable) -> Any:
    """Gives what 'call' gives, or NotImplemented where the target file
    of this machine has no ritual for it: Qt declares the native
    interface asked for on another system only."""
    try:
      return call()
    except NotImplementedError:
      return NotImplemented

  @staticmethod
  def _createTexture() -> Any:
    """Gives a QSGTexture of a class of Python, which writes what Qt
    leaves to a class built on it."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import QSGTexture

    class Texture(QSGTexture):
      """A texture of 4 by 4 with nothing to draw."""

      def comparisonKey(self) -> int:
        """One key for every texture of this class."""
        return 7

      def textureSize(self) -> QSize:
        """The size of the texture."""
        return QSize(4, 4)

      def hasAlphaChannel(self) -> bool:
        """It has none."""
        return False

      def hasMipmaps(self) -> bool:
        """It has none."""
        return False

    return Texture()

  def test_window(self) -> None:
    """A window has no native interface before 'create', then that of
    its platform alone, and none again after 'destroy'."""
    from cutienator.QtGui import QNativeInterface, QWindow
    private = QNativeInterface.Private
    classes = dict(xcb=private.QXcbWindow, wayland=private.QWaylandWindow)
    window = QWindow()
    for cls in classes.values():
      found = self._orElsewhere(lambda: window.nativeInterface(cls))
      self.assertIn(found, (None, NotImplemented))
      if sys.platform.startswith('linux'):
        self.assertIsNone(found)
    window.create()
    for platform, cls in classes.items():
      found = self._orElsewhere(lambda: window.nativeInterface(cls))
      if platform == self.app.platformName():
        self.assertIsInstance(found, cls)
        self.assertIs(window.nativeInterface(cls), found)
      else:
        self.assertIn(found, (None, NotImplemented))
    window.destroy()
    for cls in classes.values():
      found = self._orElsewhere(lambda: window.nativeInterface(cls))
      self.assertIn(found, (None, NotImplemented))

  def test_screen(self) -> None:
    """A screen has the native interface of its platform alone. The one
    of X11 is declared in a header apart, and stands on a ritual of
    2026-12-06."""
    from cutienator.QtGui import QNativeInterface
    screen = self.app.primaryScreen()
    platform = self.app.platformName()
    wayland = QNativeInterface.QWaylandScreen
    found = self._orElsewhere(lambda: screen.nativeInterface(wayland))
    if platform == 'wayland':
      self.assertIsInstance(found, wayland)
      self.assertIs(screen.nativeInterface(wayland), found)
    else:
      self.assertIn(found, (None, NotImplemented))
    if sys.platform.startswith('linux'):
      self.assertIsNot(found, NotImplemented)
    #  No system cutienator is built on has Renesas' VSP2 screens.
    with self.assertRaises(NotImplementedError):
      screen.nativeInterface(QNativeInterface.Private.QVsp2Screen)
    xcb = QNativeInterface.Private.QXcbScreen
    if not sys.platform.startswith('linux'):
      with self.assertRaises(NotImplementedError):
        screen.nativeInterface(xcb)
      return
    found = self._orSkip(lambda: screen.nativeInterface(xcb))
    if platform == 'xcb':
      self.assertIsInstance(found, xcb)
    else:
      self.assertIsNone(found)

  def test_context(self) -> None:
    """A context has no native interface before 'create', and then that
    of the one way to OpenGL it was made by."""
    from cutienator.QtGui import QNativeInterface, QOpenGLContext
    classes = (QNativeInterface.QEGLContext, QNativeInterface.QGLXContext)
    context = QOpenGLContext()
    for cls in classes:
      found = self._orElsewhere(lambda: context.nativeInterface(cls))
      self.assertIn(found, (None, NotImplemented))
    if not context.create():
      #  The platform has no OpenGL, as 'offscreen' without X11.
      for cls in classes:
        found = self._orElsewhere(lambda: context.nativeInterface(cls))
        self.assertIn(found, (None, NotImplemented))
      return
    there = []
    for cls in classes:
      found = self._orElsewhere(lambda: context.nativeInterface(cls))
      if found is None or found is NotImplemented:
        continue
      self.assertIsInstance(found, cls)
      self.assertIs(context.nativeInterface(cls), found)
      there.append(found)
    self.assertLessEqual(len(there), 1)

  def test_offscreen_surface(self) -> None:
    """Qt declares one native interface for a QOffscreenSurface, on
    Android alone, and cutienator has no cute class of it: every class
    is refused, as the C++ compiler refuses every class there."""
    from cutienator.QtGui import QNativeInterface, QOffscreenSurface
    surface = QOffscreenSurface()
    surface.create()
    wrongs = (QNativeInterface.QWaylandScreen, QNativeInterface.QEGLContext,
              QOffscreenSurface, int, None, 'QAndroidOffscreenSurface')
    for wrong in wrongs:
      with self.assertRaises(TypeError) as caught:
        surface.nativeInterface(wrong)
      self.assertIn('QAndroidOffscreenSurface', str(caught.exception))

  def test_texture(self) -> None:
    """A texture has a native interface for each way of drawing the Qt
    of the machine has, whatever draws the texture: each is the object
    Qt's own 'resolveInterface' names, one for each class."""
    from cutienator.QtQuick import QNativeInterface
    texture = self._orSkip(self._createTexture)
    names = ('QSGOpenGLTexture', 'QSGVulkanTexture', 'QSGMetalTexture')
    there = []
    for name in names:
      cls = getattr(QNativeInterface, name)
      found = self._orElsewhere(lambda: texture.nativeInterface(cls))
      if found is NotImplemented:
        continue
      self.assertIsInstance(found, cls)
      self.assertIs(texture.nativeInterface(cls), found)
      #  1 is the revision Qt 6.12 declares each of them with.
      self.assertEqual(found.uglySide.getAddress(),
                       texture.resolveInterface(name, 1))
      there.append(found)
    self.assertTrue(there)
    addresses = {found.uglySide.getAddress() for found in there}
    self.assertEqual(len(addresses), len(there))
    if sys.platform.startswith('linux'):
      #  Qt for Linux is built with OpenGL and Vulkan, and without Metal.
      self.assertEqual(len(there), 2)
      with self.assertRaises(NotImplementedError):
        texture.nativeInterface(QNativeInterface.QSGMetalTexture)

  def _holders(self) -> Tuple[Tuple[Any, type], ...]:
    """Gives an object of each class with a 'nativeInterface', each with
    a cute class of a native interface Qt declares for it, or for
    another class where cutienator has none."""
    from cutienator.QtGui import QNativeInterface as Gui
    from cutienator.QtGui import QOffscreenSurface, QOpenGLContext, QWindow
    from cutienator.QtQuick import QNativeInterface as Quick
    texture = self._orElsewhere(self._createTexture)
    holders = (
        (QWindow(), Gui.Private.QXcbWindow),
        (self.app.primaryScreen(), Gui.QWaylandScreen),
        (QOpenGLContext(), Gui.QEGLContext),
        (QOffscreenSurface(), Gui.QX11Application),
        (texture, Quick.QSGOpenGLTexture),
    )
    return (*(pair for pair in holders if pair[0] is not NotImplemented),)

  def test_refusals(self) -> None:
    """What is no cute class of a native interface Qt declares for the
    class at hand is refused with TypeError before C++, and says what Qt
    takes: no class, another class, a native interface of another class,
    and a class of a program built on a right one."""
    holders = self._holders()
    self.assertGreaterEqual(len(holders), 4)
    for place, (holder, right) in enumerate(holders):
      other = holders[place - 1][1]

      class Mine(right):
        """A class of a program built on a cute native interface."""

      for wrong in (int, object, type(holder), other, Mine, 5, None,
                    right.__name__, (right,), right.TypeInfo):
        with self.assertRaises(TypeError) as caught:
          holder.nativeInterface(wrong)
        self.assertIn('QNativeInterface::', str(caught.exception))
      with self.assertRaises(TypeError):
        holder.nativeInterface()
      with self.assertRaises(TypeError):
        holder.nativeInterface(right, right)

  def test_integration_call_refusals(self) -> None:
    """What the C++ compiler refuses of 'call', Python refuses before
    C++ with TypeError: no function, a function of no cute class, and
    arguments the function does not take. A function of a cute class
    cutienator has no ritual of 'call' for says so."""
    from cutienator.QtGui import QGuiApplicationPrivate, QNativeInterface
    from cutienator.QtGui import QScreen
    integration = QGuiApplicationPrivate.platformIntegration()
    self.assertIsNotNone(integration)
    egl = QNativeInterface.Private.QEGLIntegration.createOpenGLContext
    glx = QNativeInterface.Private.QGLXIntegration.createOpenGLContext
    wrongs = (
        (),
        (None, None, None),
        (None, None, None, 'createOpenGLContext'),
        (None, None, None, len),
        (None, None, None, lambda *args: None),
        (None, None, None, QNativeInterface.Private.QEGLIntegration),
        (None, None, None, egl.__get__(integration)),
        (egl,),
        (None, None, egl),
        (None, None, None, None, egl),
        (None, None, 5, egl),
        (None, None, integration, egl),
        ('context', None, None, egl),
        (None, [1, 2], None, egl),
        (2.5, None, None, glx),
        (True, None, None, glx),
        ('context', None, None, glx),
        (None, (1, 2), None, glx),
        (egl, None, None, None),
    )
    for wrong in wrongs:
      with self.assertRaises(TypeError):
        integration.call(*wrong)
    #  A whole number that is no address of the machine.
    most = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p))
    wrongs = (
        (-1, None, None, glx),
        (most, None, None, glx),
        (None, -1, None, glx),
        (most * 64, None, None, egl),
        (None, -4096, None, egl),
    )
    for wrong in wrongs:
      with self.assertRaises(OverflowError):
        integration.call(*wrong)
    with self.assertRaises(NotImplementedError) as caught:
      integration.call(QScreen.name)
    self.assertIn('QScreen::name', str(caught.exception))
    self.assertIn('QEGLIntegration', str(caught.exception))

  def test_integration_call(self) -> None:
    """Qt's template asks whether the integration is of the interface:
    the one of 'offscreen' is of neither, so nothing is called and
    nothing comes back, whatever is handed over."""
    from cutienator.QtGui import QGuiApplicationPrivate, QNativeInterface
    from cutienator.QtGui import QOpenGLContext
    if self.app.platformName() != 'offscreen':
      self.skipTest('the integration of this platform may be of the '
                    'interface, and would then make a context')
    integration = QGuiApplicationPrivate.platformIntegration()
    egl = QNativeInterface.Private.QEGLIntegration.createOpenGLContext
    glx = QNativeInterface.Private.QGLXIntegration.createOpenGLContext
    share = QOpenGLContext()
    for function in (egl, glx):
      found = self._orSkip(
          lambda: integration.call(None, None, None, function))
      self.assertIsNone(found)
      self.assertIsNone(integration.call(0, None, None, function))
      self.assertIsNone(integration.call(4096, None, share, function))
      most = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
      self.assertIsNone(integration.call(most, most, None, function))
      self.assertIsNone(
          integration.call(None, bytearray(8), share, function))
    self.assertIsNone(
        integration.call(bytearray(8), bytearray(8), None, egl))

  def test_what_stays_a_stub(self) -> None:
    """Where cutienator has no form of the type Qt gives or takes, the
    function still says so: QGenericMatrix, which 'toGenericMatrix'
    gives, and QJSList, which the iterators of QtQml take."""
    from cutienator.QtGui import QMatrix4x4
    from cutienator.QtQml import QJSListForInIterator, QJSListForOfIterator
    with self.assertRaises(NotImplementedError):
      QMatrix4x4().toGenericMatrix(3, 3)
    with self.assertRaises(NotImplementedError):
      QJSListForInIterator().init([1, 2, 3])
    with self.assertRaises(NotImplementedError):
      QJSListForOfIterator().hasNext([1, 2, 3])
    with self.assertRaises(NotImplementedError):
      QJSListForOfIterator().next([1, 2, 3])
